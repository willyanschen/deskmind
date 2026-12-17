//! DeskMind: avatar animado + Skills no ESP32-S3 (esp-hal 1.x, no_std).
//!
//! Alvo padrao: Waveshare ESP32-S3-LCD-1.28 (GC9A01A 240x240, pinos oficiais da wiki da Waveshare)
//! com comandos pela USB-C (USB-Serial-JTAG). Para a bancada, veja as features do Cargo.toml.
//! NAO COMPILADO nem testado em hardware: a toolchain Xtensa (espup) nao esta instalada nesta maquina.

#![no_std]
#![no_main]

mod avatar;
mod display;
mod fx;
mod protocol;
mod quadros;
mod robo;
mod skills;
mod vec;

#[cfg(all(feature = "entrada-usb", feature = "entrada-uart0"))]
compile_error!("escolha UMA entrada: entrada-usb OU entrada-uart0");
#[cfg(not(any(feature = "entrada-usb", feature = "entrada-uart0")))]
compile_error!("escolha uma entrada: entrada-usb ou entrada-uart0");
#[cfg(all(feature = "tela-gc9a01", feature = "tela-st7789"))]
compile_error!("escolha UMA tela: tela-gc9a01 OU tela-st7789");
#[cfg(not(any(feature = "tela-gc9a01", feature = "tela-st7789")))]
compile_error!("escolha uma tela: tela-gc9a01 ou tela-st7789");

use core::fmt::Write as _;
use core::ptr::addr_of_mut;

use embedded_hal_bus::spi::ExclusiveDevice;
use esp_backtrace as _;
use esp_hal::{
    delay::Delay,
    gpio::{Level, Output, OutputConfig},
    main,
    spi::{
        master::{Config as SpiConfig, Spi},
        Mode as SpiMode,
    },
    time::{Instant, Rate},
    Blocking,
};
use heapless::{String, Vec};
use mipidsi::{
    interface::SpiInterface,
    models,
    options::{ColorInversion, ColorOrder},
    Builder,
};

#[cfg(feature = "entrada-uart0")]
use esp_hal::uart::{Config as UartConfig, Uart};
#[cfg(feature = "entrada-usb")]
use esp_hal::usb::usb_serial_jtag::{Config as UsbConfig, UsbSerialJtag};

use avatar::{Avatar, State};
use display::{flush, FrameBuf, BG, H, W};
use protocol::{Command, PoseCmd};
use skills::{Alarme, Chat, Clima, Hardware, Pet, Pomodoro, Skill};

esp_bootloader_esp_idf::esp_app_desc!();

/// Quadros por segundo alvo (o envio bloqueante ao painel pode limitar abaixo disso).
const QUADRO_MS: u64 = 33;

// AJUSTE NA PRIMEIRA IMAGEM: se as cores aparecerem negativas, troque INVERTER; se azul<->vermelho, troque BGR.
const INVERTER: bool = true;
const BGR: bool = true;
/// Clock da SPI do painel. 40 MHz envia um quadro cheio em ~23 ms (max. ~43 quadros/s); 80 MHz dobra isso,
/// mas a estabilidade do GC9A01A a 80 MHz NAO foi verificada nesta placa: comece em 40.
const SPI_MHZ: u32 = 40;

/// Back buffer do painel (115 200 bytes em RAM interna).
static mut FB: [u16; W * H] = [0; W * H]; // .bss (zero): o quadro e limpo com BG a cada ciclo

/// Porta de comandos: USB-Serial-JTAG (Waveshare) ou UART0 (DevKitC-1), conforme a feature.
struct Serie {
    #[cfg(feature = "entrada-usb")]
    porta: UsbSerialJtag<'static, Blocking>,
    #[cfg(feature = "entrada-uart0")]
    porta: Uart<'static, Blocking>,
}

impl Serie {
    /// Le o que estiver disponivel SEM bloquear; devolve quantos bytes entraram em `buf`.
    fn le(&mut self, buf: &mut [u8]) -> usize {
        if !self.porta.read_ready() {
            return 0;
        }
        self.porta.read(buf).unwrap_or(0)
    }

    /// Resposta curta ao host (descartada se a porta USB nao estiver pronta, para nao travar o loop).
    fn escreve(&mut self, s: &str) {
        #[cfg(feature = "entrada-usb")]
        if !self.porta.write_ready() {
            return;
        }
        let _ = self.porta.write(s.as_bytes());
        let _ = self.porta.write(b"\r\n");
    }
}

fn garante_chat(skill: &mut Skill) -> &mut Chat {
    if !matches!(skill, Skill::Chat(_)) {
        *skill = Skill::Chat(Chat::new());
    }
    match skill {
        Skill::Chat(c) => c,
        _ => unreachable!(),
    }
}

fn aplica(cmd: Command, now: u64, av: &mut Avatar, skill: &mut Skill, serie: &mut Serie) {
    match cmd {
        Command::Pose(PoseCmd::Listen) => garante_chat(skill).escutar(now, av),
        Command::Pose(PoseCmd::Think) => garante_chat(skill).pensar(now, av),
        Command::Pose(PoseCmd::Talk) => garante_chat(skill).falar(now, "", av),
        Command::Text(t) => garante_chat(skill).falar(now, t, av),
        Command::Pose(p) => {
            *skill = Skill::None; // um comando de pose manual encerra a skill
            Skill::limpa_avatar(av);
            av.request(match p {
                PoseCmd::Understood => State::Understood,
                PoseCmd::Wait => State::Waiting,
                PoseCmd::Search => State::Searching,
                PoseCmd::Success => State::Success,
                PoseCmd::Error => State::Error,
                _ => State::Idle,
            });
        }
        Command::Pomodoro { focus_min, break_min } => {
            Skill::limpa_avatar(av);
            *skill = Skill::Pomodoro(Pomodoro::new(now, focus_min, break_min));
        }
        Command::PomodoroPausa => {
            if let Skill::Pomodoro(p) = &mut *skill {
                p.alterna_pausa(now);
            } else {
                serie.escreve("ERR pomodoro nao esta ativo");
            }
        }
        Command::Chat => {
            garante_chat(skill);
        }
        Command::Weather(k, temp) => {
            Skill::limpa_avatar(av);
            *skill = Skill::Clima(Clima::new(k, temp));
        }
        Command::Alarm(rotulo) => {
            Skill::limpa_avatar(av);
            *skill = Skill::Alarme(Alarme::new(now, rotulo));
        }
        Command::Hardware { cpu, temp, bat } => {
            if let Skill::Hardware(h) = &mut *skill {
                h.atualiza(cpu, temp, bat);
            } else {
                Skill::limpa_avatar(av);
                *skill = Skill::Hardware(Hardware::new(cpu, temp, bat));
            }
        }
        Command::Pet(c) => {
            if !matches!(skill, Skill::Pet(_)) {
                Skill::limpa_avatar(av);
                *skill = Skill::Pet(Pet::new(now));
            }
            if let (Skill::Pet(p), Some(c)) = (&mut *skill, c) {
                p.comando(c, now, av);
            }
        }
        Command::SkillOff | Command::Dismiss => {
            *skill = Skill::None;
            Skill::limpa_avatar(av);
            av.request(State::Idle);
        }
        Command::Status => {
            let mut s: String<96> = String::new();
            let _ = write!(s, "OK STATE={} SKILL={} UP_MS={}", av.state.nome(), skill.nome(), now);
            serie.escreve(&s);
            return;
        }
    }
    serie.escreve("OK");
}

/// Consome os bytes disponiveis, monta linhas e executa os comandos. Nunca bloqueia.
fn servir_serie(serie: &mut Serie, linha: &mut Vec<u8, 256>, estourou: &mut bool, now: u64, av: &mut Avatar, skill: &mut Skill) {
    let mut buf = [0u8; 64];
    loop {
        let n = serie.le(&mut buf);
        if n == 0 {
            return;
        }
        for &b in &buf[..n] {
            if b == b'\n' {
                if *estourou {
                    serie.escreve("ERR linha longa demais");
                } else if let Ok(txt) = core::str::from_utf8(linha) {
                    match protocol::parse(txt) {
                        Ok(cmd) => aplica(cmd, now, av, skill, serie),
                        Err(protocol::ParseError::Empty) => {}
                        Err(e) => serie.escreve(e.as_str()),
                    }
                } else {
                    serie.escreve("ERR utf8");
                }
                linha.clear();
                *estourou = false;
            } else if b != b'\r' && !*estourou && linha.push(b).is_err() {
                *estourou = true;
            }
        }
    }
}

#[main]
fn main() -> ! {
    let p = esp_hal::init(esp_hal::Config::default());

    // ---- Pinos do painel -------------------------------------------------------------------
    // Waveshare ESP32-S3-LCD-1.28 (wiki oficial, "Pin Connections"): DC=8 CS=9 CLK=10 MOSI=11 RST=12 BL=40.
    #[cfg(feature = "tela-gc9a01")]
    let (sck, mosi, cs, dc, rst, bl) = (p.GPIO10, p.GPIO11, p.GPIO9, p.GPIO8, p.GPIO12, p.GPIO40);
    // Bancada (DevKitC-1 + ST7789 1,69"): PINOS DE EXEMPLO, AJUSTE ao seu fio.
    #[cfg(feature = "tela-st7789")]
    let (sck, mosi, cs, dc, rst, bl) = (p.GPIO12, p.GPIO11, p.GPIO10, p.GPIO9, p.GPIO8, p.GPIO7);

    let _bl = Output::new(bl, Level::High, OutputConfig::default());
    let spi = Spi::new(p.SPI2, SpiConfig::default().with_frequency(Rate::from_mhz(SPI_MHZ)).with_mode(SpiMode::_0))
        .unwrap()
        .with_sck(sck)
        .with_mosi(mosi);
    let cs = Output::new(cs, Level::High, OutputConfig::default());
    let dev = ExclusiveDevice::new_no_delay(spi, cs).unwrap();
    let dc = Output::new(dc, Level::Low, OutputConfig::default());
    let rst = Output::new(rst, Level::High, OutputConfig::default());
    let mut buffer = [0u8; 512];
    let di = SpiInterface::new(dev, dc, &mut buffer);
    let mut delay = Delay::new();

    let inversao = if INVERTER { ColorInversion::Inverted } else { ColorInversion::Normal };
    let ordem = if BGR { ColorOrder::Bgr } else { ColorOrder::Rgb };
    #[cfg(feature = "tela-gc9a01")]
    let mut tela = Builder::new(models::GC9A01, di).reset_pin(rst).invert_colors(inversao).color_order(ordem).init(&mut delay).ok().unwrap();
    #[cfg(feature = "tela-st7789")]
    let mut tela = Builder::new(models::ST7789, di)
        .reset_pin(rst)
        .display_size(240, 280)
        .display_offset(0, 20)
        .invert_colors(inversao)
        .color_order(ordem)
        .init(&mut delay)
        .ok()
        .unwrap();

    // ---- Porta de comandos -------------------------------------------------------------------
    #[cfg(feature = "entrada-usb")]
    let mut serie = Serie { porta: UsbSerialJtag::new(p.USB_DEVICE, p.GPIO20, p.GPIO19, UsbConfig::default()).unwrap() };
    #[cfg(feature = "entrada-uart0")]
    let mut serie = Serie {
        porta: Uart::new(p.UART0, UartConfig::default().with_baudrate(115_200)).unwrap().with_tx(p.GPIO43).with_rx(p.GPIO44),
    };

    // ---- Estado ------------------------------------------------------------------------------
    let t0 = Instant::now();
    let agora = || (Instant::now() - t0).as_millis();
    let mut fb = FrameBuf { px: unsafe { &mut *addr_of_mut!(FB) } };
    let mut av = Avatar::new(agora(), 0x9E37_79B9 ^ (Instant::now() - t0).as_micros() as u32);
    let mut skill = Skill::None;
    let mut linha: Vec<u8, 256> = Vec::new();
    let mut estourou = false;

    serie.escreve("DeskMind pronto. Comandos: CMD:LISTEN CMD:THINK CMD:TEXT:Ola CMD:SKILL:POMODORO:25 ...");

    loop {
        let inicio = agora();
        servir_serie(&mut serie, &mut linha, &mut estourou, inicio, &mut av, &mut skill);

        if skill.update(inicio, &mut av) {
            skill = Skill::None;
            Skill::limpa_avatar(&mut av);
        }
        av.tick(inicio);

        fb.limpa(BG);
        robo::desenha(&mut fb, &av, inicio);
        skill.draw(&mut fb, inicio);
        let _ = flush(&mut tela, &fb);

        // espera o proximo quadro SEM deixar de ler a serial
        while agora() < inicio + QUADRO_MS {
            let t = agora();
            servir_serie(&mut serie, &mut linha, &mut estourou, t, &mut av, &mut skill);
        }
    }
}
