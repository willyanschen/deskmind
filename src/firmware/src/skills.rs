//! Skills do DeskMind: Pomodoro, Chat (voz), Clima, Alarme e Hardware.
//!
//! Cada skill guarda o proprio estado, decide qual pose pedir ao `Avatar` em `update` e desenha
//! seus elementos por cima do robo em `draw`. So uma skill fica ativa por vez (`Skill`).
//! Posicoes pensadas para a tela REDONDA 240x240: textos e icones ficam dentro do circulo.

use core::fmt::Write;
use embedded_graphics::{
    mono_font::{
        iso_8859_1::{FONT_10X20, FONT_7X13, FONT_8X13},
        MonoTextStyle,
    },
    prelude::*,
    primitives::{PrimitiveStyle, Rectangle, RoundedRectangle},
    text::{Baseline, Text},
};
use heapless::{String, Vec};

use crate::avatar::{self, Avatar, SkillMode, State};
use crate::display::{cor, rgb565, FrameBuf, CIANO, W};
use crate::protocol::{PetCmd, WeatherKind};

const TINTA: u16 = rgb565(30, 40, 60);
const VERMELHO: u16 = rgb565(230, 60, 60);
const AMARELO: u16 = rgb565(255, 200, 40);
const AZUL: u16 = rgb565(60, 130, 220);
const CINZA: u16 = rgb565(170, 185, 200);
const VERDE: u16 = rgb565(60, 200, 110);
const CLARO: u16 = rgb565(200, 222, 242); // texto sobre o fundo escuro

fn texto(fb: &mut FrameBuf, s: &str, x: i32, y: i32, grande: bool, c: u16) {
    let _ = if grande {
        Text::with_baseline(s, Point::new(x, y), MonoTextStyle::new(&FONT_10X20, cor(c)), Baseline::Top).draw(fb)
    } else {
        Text::with_baseline(s, Point::new(x, y), MonoTextStyle::new(&FONT_7X13, cor(c)), Baseline::Top).draw(fb)
    };
}

/// Texto centralizado na horizontal (largura do caractere: 10 ou 7 px).
fn texto_centro(fb: &mut FrameBuf, s: &str, y: i32, grande: bool, c: u16) {
    let lw = if grande { 10 } else { 7 };
    let w = s.chars().count() as i32 * lw;
    texto(fb, s, (W as i32 - w) / 2, y, grande, c);
}

fn traco(c: u16, l: u32) -> PrimitiveStyle<embedded_graphics::pixelcolor::Rgb565> {
    PrimitiveStyle::with_stroke(cor(c), l)
}
fn cheio(c: u16) -> PrimitiveStyle<embedded_graphics::pixelcolor::Rgb565> {
    PrimitiveStyle::with_fill(cor(c))
}

/// Placa escura atras dos textos informativos (o torso branco do busto apagaria texto claro) e
/// dentro do circulo util da tela.
fn placa(fb: &mut FrameBuf) {
    let r = RoundedRectangle::with_equal_corners(Rectangle::new(Point::new(48, 172), Size::new(144, 50)), Size::new(14, 14));
    let _ = r.into_styled(cheio(rgb565(22, 16, 21))).draw(fb);
    let _ = r.into_styled(traco(rgb565(70, 56, 64), 1)).draw(fb);
}

/// Quebra `s` em linhas de ate `cols` caracteres, em limites de palavra.
fn quebra<'a>(s: &'a str, cols: usize, out: &mut Vec<&'a str, 12>) {
    let (mut ini, mut n, mut pos) = (0usize, 0usize, 0usize);
    for palavra in s.split(' ') {
        let w = palavra.chars().count();
        if n == 0 {
            n = w;
        } else if n + 1 + w <= cols {
            n += 1 + w;
        } else {
            let _ = out.push(&s[ini..pos - 1]);
            ini = pos;
            n = w;
        }
        pos += palavra.len() + 1;
    }
    let _ = out.push(&s[ini..]);
}

/// Balao de texto "digitando": mostra `visiveis` caracteres e rola. Fica DENTRO do circulo util da tela
/// (cantos de um retangulo cheio seriam cortados pela borda redonda) e usa fonte 8x13 (~1,7 mm de altura,
/// legivel em 7,4 px/mm). O robo sobe ~14 px enquanto o balao aparece (`Avatar::balao`).
fn balao(fb: &mut FrameBuf, s: &str, visiveis: usize) {
    let fim = s.char_indices().nth(visiveis).map(|(i, _)| i).unwrap_or(s.len());
    let parte = &s[..fim];
    let (x, y, w, h) = (46, 176, 148, 46);
    let r = Size::new(16, 16);
    let _ = RoundedRectangle::with_equal_corners(Rectangle::new(Point::new(x, y), Size::new(w, h)), r).into_styled(cheio(rgb565(250, 252, 255))).draw(fb);
    let _ = RoundedRectangle::with_equal_corners(Rectangle::new(Point::new(x, y), Size::new(w, h)), r).into_styled(traco(CIANO, 2)).draw(fb);
    let mut linhas: Vec<&str, 12> = Vec::new();
    quebra(parte, 16, &mut linhas);
    let max = 3usize;
    let ini = linhas.len().saturating_sub(max);
    for (i, l) in linhas[ini..].iter().enumerate() {
        let _ = Text::with_baseline(l, Point::new(x + 10, y + 5 + i as i32 * 13), MonoTextStyle::new(&FONT_8X13, cor(TINTA)), Baseline::Top).draw(fb);
    }
    if visiveis < s.chars().count() && (visiveis / 2) % 2 == 0 {
        let _ = Rectangle::new(Point::new(x + w as i32 - 18, y + h as i32 - 14), Size::new(6, 9)).into_styled(cheio(CIANO)).draw(fb);
    }
}

// ---------------------------------------------------------------- Pomodoro

#[derive(Clone, Copy, PartialEq, Eq)]
enum Fase {
    Foco,
    Comemora,
    Descanso,
    Fim,
}

/// Foco de trabalho: o robo segura um livro e le com os olhos meio fechados; ao acabar comemora com
/// sinos e vai descansar ("REST", dormindo Zzz). `CMD:SKILL:POMODORO:PAUSE` pausa/retoma.
pub struct Pomodoro {
    foco_ms: u64,
    pausa_ms: u64,
    t0: u64,
    fase: Fase,
    pausado_em: Option<u64>,
    pedida: bool,
}

impl Pomodoro {
    pub fn new(now: u64, foco_min: u16, pausa_min: u16) -> Self {
        Pomodoro { foco_ms: foco_min as u64 * 60_000, pausa_ms: pausa_min as u64 * 60_000, t0: now, fase: Fase::Foco, pausado_em: None, pedida: false }
    }
    pub fn alterna_pausa(&mut self, now: u64) {
        match self.pausado_em.take() {
            Some(p) => self.t0 += now.saturating_sub(p), // retoma: empurra o inicio pelo tempo parado
            None => self.pausado_em = Some(now),
        }
    }
    fn duracao(&self) -> u64 {
        match self.fase {
            Fase::Foco => self.foco_ms,
            Fase::Descanso => self.pausa_ms,
            Fase::Comemora | Fase::Fim => 3000,
        }
    }
    fn update(&mut self, now: u64, av: &mut Avatar) -> bool {
        let ref_t = self.pausado_em.unwrap_or(now);
        let dec = ref_t.saturating_sub(self.t0);
        match self.fase {
            Fase::Foco => {
                if !self.pedida {
                    av.request(State::Idle);
                    av.mask |= 1 << avatar::LENTES; // oculos de leitura + sobrancelhas de foco
                    av.foco = true;
                    self.pedida = true;
                }
                if dec >= self.foco_ms {
                    self.fase = Fase::Comemora;
                    self.t0 = now;
                    self.pedida = false;
                }
            }
            Fase::Comemora => {
                if !self.pedida {
                    av.mask = 1 << avatar::SINO; // sinos digitais
                    av.foco = false;
                    av.request(State::Success);
                    self.pedida = true;
                }
                if dec >= 3000 {
                    self.fase = Fase::Descanso;
                    self.t0 = now;
                    self.pedida = false;
                }
            }
            Fase::Descanso => {
                if !self.pedida {
                    av.mask = 0;
                    av.sonolento = true;
                    av.request(State::Sleepy); // descansando: Zzz
                    self.pedida = true;
                }
                if dec >= self.pausa_ms {
                    self.fase = Fase::Fim;
                    self.t0 = now;
                    av.sonolento = false;
                    av.request(State::Success);
                }
            }
            Fase::Fim => {
                if dec >= 3000 {
                    av.mask = 0;
                    av.foco = false;
                    av.sonolento = false;
                    return true;
                }
            }
        }
        false
    }
    fn draw(&self, fb: &mut FrameBuf, now: u64) {
        let ref_t = self.pausado_em.unwrap_or(now);
        let dur = self.duracao().max(1);
        let dec = ref_t.saturating_sub(self.t0).min(dur);
        let frac = dec as f32 / dur as f32;
        // anel de progresso na borda (a partir do topo, sentido horario) com anti-aliasing
        use crate::vec::{arco, Cor};
        let falta = 360.0 * (1.0 - frac); // a barra de energia DIMINUI
        arco(fb, 120.0, 120.0, 112.0, 0.0, 360.0, 4.0, Cor(60, 46, 54), 1.0);
        let cor_anel = if self.fase == Fase::Foco { Cor(0, 229, 255) } else { Cor(80, 220, 140) };
        if matches!(self.fase, Fase::Foco | Fase::Descanso) {
            arco(fb, 120.0, 120.0, 112.0, -90.0, -90.0 + falta, 5.0, cor_anel, 1.0);
        }
        let rest = (dur - dec + 999) / 1000;
        let mut s: String<8> = String::new();
        let _ = write!(s, "{:02}:{:02}", rest / 60, rest % 60);
        let rot = match self.fase {
            Fase::Foco => "FOCO",
            Fase::Descanso => "REST",
            Fase::Comemora | Fase::Fim => "PRONTO!",
        };
        placa(fb);
        if self.pausado_em.is_some() {
            texto_centro(fb, "PAUSADO", 177, false, AMARELO);
        } else {
            texto_centro(fb, rot, 177, false, CLARO);
        }
        texto_centro(fb, &s, 194, true, CLARO);
    }
}

// ---------------------------------------------------------------- Chat (voz)

#[derive(Clone, Copy, PartialEq, Eq)]
enum FaseChat {
    Ocioso,
    Escutando,
    Pensando,
    Falando,
    Segura,
}

pub struct Chat {
    fase: FaseChat,
    t0: u64,
    msg: String<192>,
}

impl Chat {
    pub fn new() -> Self {
        Chat { fase: FaseChat::Ocioso, t0: 0, msg: String::new() }
    }
    pub fn escutar(&mut self, now: u64, av: &mut Avatar) {
        self.fase = FaseChat::Escutando;
        self.t0 = now;
        av.talking = false;
        av.balao = false;
        av.request(State::Listening);
    }
    pub fn pensar(&mut self, now: u64, av: &mut Avatar) {
        self.fase = FaseChat::Pensando;
        self.t0 = now;
        av.talking = false;
        av.balao = false;
        av.request(State::Thinking);
    }
    pub fn falar(&mut self, now: u64, texto: &str, av: &mut Avatar) {
        self.msg.clear();
        for c in texto.chars().take(190) {
            if self.msg.push(c).is_err() {
                break;
            }
        }
        self.fase = FaseChat::Falando;
        av.balao = !self.msg.is_empty();
        self.t0 = now + 600; // espera a transicao terminar antes de digitar
        av.talking = true;
        av.request(State::Responding);
    }
    fn visiveis(&self, now: u64) -> usize {
        (now.saturating_sub(self.t0) / 40) as usize // ~25 caracteres por segundo
    }
    fn update(&mut self, now: u64, av: &mut Avatar) -> bool {
        match self.fase {
            FaseChat::Falando => {
                if self.visiveis(now) >= self.msg.chars().count() {
                    av.talking = false;
                    self.fase = FaseChat::Segura;
                    self.t0 = now;
                }
            }
            FaseChat::Segura => {
                if now.saturating_sub(self.t0) > 5000 {
                    av.balao = false;
                    av.request(State::Idle);
                    self.fase = FaseChat::Ocioso;
                    return true;
                }
            }
            _ => {}
        }
        false
    }
    fn draw(&self, fb: &mut FrameBuf, now: u64) {
        if matches!(self.fase, FaseChat::Falando | FaseChat::Segura) && !self.msg.is_empty() {
            balao(fb, &self.msg, self.visiveis(now));
        }
    }
}

// ---------------------------------------------------------------- Clima

pub struct Clima {
    kind: WeatherKind,
    temp: Option<i16>,
    pedida: bool,
}

impl Clima {
    pub fn new(kind: WeatherKind, temp: Option<i16>) -> Self {
        Clima { kind, temp, pedida: false }
    }
    fn update(&mut self, av: &mut Avatar) {
        if !self.pedida {
            let (pose, mask) = match self.kind {
                WeatherKind::Sunny => (State::Happy, 1 << avatar::OCULOS), // oculos escuros
                WeatherKind::Cloudy => (State::Idle, 0),
                WeatherKind::Rain => (State::Idle, 1 << avatar::GUARDA), // guarda-chuva e gotas
                WeatherKind::Storm => (State::Shock, 1 << avatar::RAIO), // assustado, raio ao fundo
                WeatherKind::Snow => (State::Happy, 0),
            };
            av.mask = mask;
            av.request(pose);
            self.pedida = true;
        }
    }
    fn draw(&self, fb: &mut FrameBuf, now: u64) {
        use crate::vec::{circulo, fr, Cor};
        let _ = now;
        match self.kind {
            WeatherKind::Sunny => {
                // solzinho no topo, girando os raios
                let (cx, cy) = (60.0f32, 54.0f32);
                circulo(fb, cx, cy, 20.0, Cor(255, 200, 40), 0.2);
                circulo(fb, cx, cy, 13.0, Cor(255, 208, 64), 1.0);
                for i in 0..8 {
                    let a = now as f32 / 1500.0 + i as f32 * 0.7854;
                    let (c, s) = (libm::cosf(a), libm::sinf(a));
                    crate::vec::capsula(fb, cx + 18.0 * c, cy + 18.0 * s, cx + 25.0 * c, cy + 25.0 * s, 1.8, Cor(255, 208, 64), 1.0);
                }
            }
            WeatherKind::Snow => {
                for i in 0..14 {
                    let f = fr((now as f32 / 3200.0) + i as f32 * 0.0714);
                    let x = 30.0 + (i as f32 * 37.0) % 180.0 + 6.0 * libm::sinf(now as f32 / 500.0 + i as f32);
                    circulo(fb, x, 20.0 + 190.0 * f, 2.6, Cor(220, 235, 255), 0.9);
                }
            }
            WeatherKind::Cloudy => {
                for (dx, dy, r) in [(-14.0f32, 2.0f32, 11.0f32), (0.0, -6.0, 15.0), (15.0, 2.0, 11.0)] {
                    circulo(fb, 58.0 + dx, 54.0 + dy, r, Cor(150, 168, 190), 1.0);
                }
            }
            _ => {}
        }
        let nome = match self.kind {
            WeatherKind::Sunny => "ENSOLARADO",
            WeatherKind::Cloudy => "NUBLADO",
            WeatherKind::Rain => "CHUVA",
            WeatherKind::Storm => "TEMPESTADE",
            WeatherKind::Snow => "NEVE",
        };
        placa(fb);
        if let Some(t) = self.temp {
            let mut s: String<12> = String::new();
            let _ = write!(s, "{}°C", t);
            texto_centro(fb, nome, 177, false, CLARO);
            texto_centro(fb, &s, 194, true, CLARO);
        } else {
            texto_centro(fb, nome, 190, true, CLARO);
        }
    }
}

// ---------------------------------------------------------------- Alarme

pub struct Alarme {
    rotulo: String<32>,
    t0: u64,
    pedida: bool,
}

impl Alarme {
    pub fn new(now: u64, rotulo: &str) -> Self {
        let mut r: String<32> = String::new();
        for c in rotulo.trim().chars().take(20) {
            let _ = r.push(c);
        }
        Alarme { rotulo: r, t0: now, pedida: false }
    }
    fn update(&mut self, now: u64, av: &mut Avatar) -> bool {
        if !self.pedida {
            av.mask = 1 << avatar::SINO; // sinos piscando
            av.request(State::Success);
            self.pedida = true;
        }
        av.tremor = 2.2; // tremor/vibracao fisica
        let ph = (now % 520) as i32;
        let meio = if ph < 260 { ph } else { 520 - ph };
        av.extra_dy = -((meio * 10 / 260) as i16); // pula
        if now.saturating_sub(self.t0) > 20_000 {
            av.tremor = 0.0;
            av.extra_dy = 0;
            av.mask = 0;
            return true; // desiste sozinho depois de 20 s
        }
        false
    }
    fn draw(&self, fb: &mut FrameBuf, now: u64) {
        use crate::vec::{arco, Cor};
        let c = if (now / 250) % 2 == 0 { Cor(240, 80, 70) } else { Cor(255, 208, 64) };
        arco(fb, 120.0, 120.0, 112.0, 0.0, 360.0, 5.0, c, 1.0);
        placa(fb);
        texto_centro(fb, "ALARME", 176, true, if (now / 250) % 2 == 0 { VERMELHO } else { AMARELO });
        if !self.rotulo.is_empty() {
            texto_centro(fb, &self.rotulo, 201, false, CLARO);
        }
    }
}

// ---------------------------------------------------------------- Monitor de hardware

pub struct Hardware {
    cpu: u8,
    temp: u8,
    bat: u8,
    pose: Option<State>,
}

impl Hardware {
    pub fn new(cpu: Option<u8>, temp: Option<u8>, bat: Option<u8>) -> Self {
        Hardware { cpu: cpu.unwrap_or(0), temp: temp.unwrap_or(0), bat: bat.unwrap_or(100), pose: None }
    }
    pub fn atualiza(&mut self, cpu: Option<u8>, temp: Option<u8>, bat: Option<u8>) {
        if let Some(c) = cpu {
            self.cpu = c;
        }
        if let Some(t) = temp {
            self.temp = t;
        }
        if let Some(b) = bat {
            self.bat = b;
        }
    }
    fn baixa(&self) -> bool {
        self.bat < 15
    }
    fn update(&mut self, av: &mut Avatar) {
        // bateria fraca > CPU alta > CPU baixa (relaxado) > normal
        let (quer, mask, sono) = if self.baixa() {
            (State::Idle, (1 << avatar::BAT) | (1 << avatar::SUOR), true) // triste: olhos caidos, antena curvada, bateria piscando
        } else if self.cpu > 85 {
            (State::Idle, (1 << avatar::SUOR) | (1 << avatar::LENTES), false) // modo foco: oculos, sobrancelhas franzidas, suor
        } else if self.cpu < 30 {
            (State::Happy, 0, false) // relaxado
        } else {
            (State::Idle, 0, false)
        };
        av.mask = mask;
        av.sonolento = sono;
        av.foco = !sono && self.cpu > 85;
        if self.pose != Some(quer) {
            av.request(quer);
            self.pose = Some(quer);
        }
    }
    fn barra(fb: &mut FrameBuf, rotulo: &str, v: u8, y: i32, c: u16) {
        texto(fb, rotulo, 60, y, false, CLARO);
        let _ = Rectangle::new(Point::new(86, y + 2), Size::new(78, 8)).into_styled(traco(CINZA, 1)).draw(fb);
        let w = 76 * v.min(100) as u32 / 100;
        let _ = Rectangle::new(Point::new(87, y + 3), Size::new(w, 6)).into_styled(cheio(c)).draw(fb);
        let mut s: String<5> = String::new();
        let _ = write!(s, "{}%", v);
        texto(fb, &s, 166, y, false, CLARO);
    }
    fn draw(&self, fb: &mut FrameBuf, now: u64) {
        let _ = now;
        placa(fb);
        Self::barra(fb, "CPU", self.cpu, 177, if self.cpu > 85 { VERMELHO } else { CIANO });
        Self::barra(fb, "BAT", self.bat, 191, if self.baixa() { VERMELHO } else { VERDE });
        let mut s: String<16> = String::new();
        let _ = write!(s, "TEMP {}°C", self.temp);
        texto_centro(fb, &s, 205, false, if self.temp >= 80 { VERMELHO } else { CLARO });
    }
}

// ---------------------------------------------------------------- Pet (tamagotchi)

/// Tres necessidades (0..=100) que caem sozinhas: fome (energia), humor e descanso.
/// `FEED` da energia (robo come uma bateria), `PLAY` da humor (bola), `PET` da carinho (coracoes).
pub struct Pet {
    fome: f32,
    humor: f32,
    descanso: f32,
    ultimo: u64,
    reacao_ate: u64,
    texto: String<16>,
    pose: Option<State>,
}

impl Pet {
    pub fn new(now: u64) -> Self {
        Pet { fome: 70.0, humor: 70.0, descanso: 80.0, ultimo: now, reacao_ate: 0, texto: String::new(), pose: None }
    }
    pub fn comando(&mut self, c: PetCmd, now: u64, av: &mut Avatar) {
        self.texto.clear();
        match c {
            PetCmd::Feed => {
                self.fome = (self.fome + 10.0).min(100.0);
                av.mask = (1 << avatar::BAT) | (1 << avatar::CORACAO);
                av.request(State::Happy);
                let _ = self.texto.push_str("+10 ENERGIA");
            }
            PetCmd::Play => {
                self.humor = (self.humor + 15.0).min(100.0);
                self.descanso = (self.descanso - 5.0).max(0.0);
                av.mask = 1 << avatar::BOLA;
                av.request(State::Success);
                let _ = self.texto.push_str("+15 HUMOR");
            }
            PetCmd::Pet => {
                self.humor = (self.humor + 8.0).min(100.0);
                av.mask = 1 << avatar::CORACAO;
                av.request(State::Happy);
                let _ = self.texto.push_str("+8 AFETO");
            }
        }
        self.reacao_ate = now + 3500;
        self.pose = None;
    }
    fn update(&mut self, now: u64, av: &mut Avatar) {
        let dt = now.saturating_sub(self.ultimo) as f32 / 1000.0;
        self.ultimo = now;
        self.fome = (self.fome - dt * 0.12).max(0.0); // ~14 min por 100 pontos (acelere para testar)
        self.humor = (self.humor - dt * 0.09).max(0.0);
        self.descanso = (self.descanso - dt * 0.05).max(0.0);
        if now < self.reacao_ate {
            return;
        }
        // necessidades: pede comida (bateria fraca), brincadeira (bola) ou dorme
        let (quer, mask, sono) = if self.fome < 25.0 {
            (State::Error, 1 << avatar::BAT, true)
        } else if self.humor < 25.0 {
            (State::Waiting, 1 << avatar::BOLA, false)
        } else if self.descanso < 20.0 {
            (State::Sleepy, 0, true)
        } else {
            (State::Idle, 0, false)
        };
        av.mask = mask;
        av.sonolento = sono;
        if self.pose != Some(quer) {
            av.request(quer);
            self.pose = Some(quer);
        }
        self.texto.clear();
    }
    fn draw(&self, fb: &mut FrameBuf, now: u64) {
        placa(fb);
        if now < self.reacao_ate && !self.texto.is_empty() {
            texto_centro(fb, &self.texto, 188, true, VERDE);
            return;
        }
        let barras = [("FOME", self.fome, VERMELHO), ("HUMOR", self.humor, AMARELO), ("DESC", self.descanso, AZUL)];
        for (i, (nome, v, c)) in barras.iter().enumerate() {
            let y = 177 + i as i32 * 14;
            texto(fb, nome, 62, y, false, CLARO);
            let _ = Rectangle::new(Point::new(106, y + 2), Size::new(66, 8)).into_styled(traco(CINZA, 1)).draw(fb);
            let w = (64.0 * v / 100.0) as u32;
            let _ = Rectangle::new(Point::new(107, y + 3), Size::new(w, 6)).into_styled(cheio(*c)).draw(fb);
        }
        if self.fome < 25.0 && (now / 600) % 2 == 0 {
            texto_centro(fb, "COM FOME!", 160, false, VERMELHO);
        } else if self.humor < 25.0 {
            texto_centro(fb, "VAMOS BRINCAR?", 160, false, AMARELO);
        }
    }
}

// ---------------------------------------------------------------- Dispatcher

pub enum Skill {
    None,
    Pomodoro(Pomodoro),
    Chat(Chat),
    Clima(Clima),
    Alarme(Alarme),
    Hardware(Hardware),
    Pet(Pet),
}

impl Skill {
    #[allow(dead_code)]
    pub fn mode(&self) -> SkillMode {
        match self {
            Skill::None => SkillMode::None,
            Skill::Pomodoro(_) => SkillMode::Pomodoro,
            Skill::Chat(_) => SkillMode::Chat,
            Skill::Clima(_) => SkillMode::Weather,
            Skill::Alarme(_) => SkillMode::Alarm,
            Skill::Hardware(_) => SkillMode::Hardware,
            Skill::Pet(_) => SkillMode::Pet,
        }
    }
    pub fn nome(&self) -> &'static str {
        match self {
            Skill::None => "NONE",
            Skill::Pomodoro(_) => "POMODORO",
            Skill::Chat(_) => "CHAT",
            Skill::Clima(_) => "WEATHER",
            Skill::Alarme(_) => "ALARM",
            Skill::Hardware(_) => "MONITOR",
            Skill::Pet(_) => "PET",
        }
    }
    /// Limpa adereços/efeitos que a skill deixou no avatar (chamar ao trocar ou encerrar a skill).
    pub fn limpa_avatar(av: &mut Avatar) {
        av.mask = 0;
        av.sonolento = false;
        av.foco = false;
        av.tremor = 0.0;
        av.talking = false;
        av.balao = false;
        av.extra_dx = 0;
        av.extra_dy = 0;
    }
    /// Devolve `true` quando a skill terminou e deve ser desligada.
    pub fn update(&mut self, now: u64, av: &mut Avatar) -> bool {
        match self {
            Skill::None => false,
            Skill::Pomodoro(s) => s.update(now, av),
            Skill::Chat(s) => s.update(now, av),
            Skill::Clima(s) => {
                s.update(av);
                false
            }
            Skill::Alarme(s) => s.update(now, av),
            Skill::Hardware(s) => {
                s.update(av);
                false
            }
            Skill::Pet(s) => {
                s.update(now, av);
                false
            }
        }
    }
    pub fn draw(&self, fb: &mut FrameBuf, now: u64) {
        match self {
            Skill::None => {}
            Skill::Pomodoro(s) => s.draw(fb, now),
            Skill::Chat(s) => s.draw(fb, now),
            Skill::Clima(s) => s.draw(fb, now),
            Skill::Alarme(s) => s.draw(fb, now),
            Skill::Hardware(s) => s.draw(fb, now),
            Skill::Pet(s) => s.draw(fb, now),
        }
    }
}
