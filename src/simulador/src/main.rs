//! Simulador do DeskMind no PC. Reaproveita os modulos do firmware por `#[path]`.
//! Comandos: digite linhas CMD:... neste terminal OU use as teclas da janela (lista impressa ao abrir).

#[path = "../../firmware/src/avatar.rs"]
mod avatar;
#[path = "../../firmware/src/display.rs"]
mod display;
#[path = "../../firmware/src/protocol.rs"]
mod protocol;
#[path = "../../firmware/src/fx.rs"]
mod fx;
#[path = "../../firmware/src/quadros.rs"]
mod quadros;
#[path = "../../firmware/src/robo.rs"]
mod robo;
#[path = "../../firmware/src/skills.rs"]
mod skills;
#[path = "../../firmware/src/vec.rs"]
mod vec;

use std::io::BufRead;
use std::sync::mpsc;
use std::time::{Duration, Instant};

use minifb::{Key, KeyRepeat, Window, WindowOptions};

use avatar::{Avatar, State};
use display::{FrameBuf, BG, H, W};
use protocol::{Command, PoseCmd};
use skills::{Alarme, Chat, Clima, Hardware, Pet, Pomodoro, Skill};

fn garante_chat(skill: &mut Skill) -> &mut Chat {
    if !matches!(skill, Skill::Chat(_)) {
        *skill = Skill::Chat(Chat::new());
    }
    match skill {
        Skill::Chat(c) => c,
        _ => unreachable!(),
    }
}

fn aplica(cmd: Command, now: u64, av: &mut Avatar, skill: &mut Skill) -> String {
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
                return "ERR pomodoro nao esta ativo".to_string();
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
            return format!("OK STATE={} SKILL={} UP_MS={}", av.state.nome(), skill.nome(), now);
        }
    }
    "OK".to_string()
}

fn executa(linha: &str, now: u64, av: &mut Avatar, skill: &mut Skill) {
    match protocol::parse(linha) {
        Ok(cmd) => println!("{}", aplica(cmd, now, av, skill)),
        Err(protocol::ParseError::Empty) => {}
        Err(e) => println!("{}", e.as_str()),
    }
}

const TECLAS: &[(Key, &str, &str)] = &[
    (Key::Key1, "CMD:IDLE", "1 idle"),
    (Key::Key2, "CMD:LISTEN", "2 escutando"),
    (Key::Key3, "CMD:THINK", "3 pensando"),
    (Key::Key4, "CMD:UNDERSTOOD", "4 entendi"),
    (Key::Key5, "CMD:WAIT", "5 esperando"),
    (Key::Key6, "CMD:SEARCH", "6 pesquisando"),
    (Key::Key7, "CMD:TALK", "7 falando"),
    (Key::Key8, "CMD:SUCCESS", "8 sucesso"),
    (Key::Key9, "CMD:ERROR", "9 erro"),
    (Key::V, "CMD:VOICE:LISTEN", "V voz: escutar"),
    (Key::T, "CMD:TEXT:Bom dia! Hoje o tempo está ótimo para trabalhar.", "T texto digitado"),
    (Key::P, "CMD:SKILL:POMODORO:START:1:1", "P pomodoro 1/1 min"),
    (Key::W, "CMD:SKILL:WEATHER:RAINY:19", "W clima (chuva)"),
    (Key::S, "CMD:SKILL:WEATHER:SUNNY:28", "S clima (sol)"),
    (Key::A, "CMD:SKILL:ALARM:TRIGGER:Reunião", "A alarme"),
    (Key::H, "CMD:SKILL:MONITOR:CPU:20:TEMP:45:BAT:80", "H monitor (CPU baixa)"),
    (Key::B, "CMD:HW:BAT:10", "B bateria 10%"),
    (Key::D, "CMD:DISMISS", "D dispensar"),
    (Key::Q, "CMD:STATUS", "Q status"),
    (Key::M, "CMD:SKILL:MONITOR:CPU:92:TEMP:81:BAT:60", "M monitor (CPU alta)"),
    (Key::N, "CMD:SKILL:MONITOR:CPU:10:TEMP:40:BAT:10", "N monitor (bateria fraca)"),
    (Key::F, "CMD:PET:FEED", "F pet comer"),
    (Key::G, "CMD:PET:PLAY", "G pet brincar"),
    (Key::C, "CMD:PET:PET", "C pet carinho"),
    (Key::R, "CMD:SKILL:WEATHER:STORM", "R tempestade"),
    (Key::O, "CMD:SKILL:POMODORO:PAUSE", "O pausa pomodoro"),
];

fn folha(caminho: &str) {
    // grava uma folha de contato PPM (4x4) sem abrir janela; cada pose roda 1,3 s de animacao
    use avatar::{BAT, GUARDA, LENTES, OCULOS, SUOR};
    let casos: [(State, u32, bool, bool, &str); 16] = [
        (State::Idle, 0, false, false, "idle"),
        (State::Listening, 0, false, false, "escutando"),
        (State::Thinking, 0, false, false, "pensando"),
        (State::Understood, 0, false, false, "entendi"),
        (State::Waiting, 0, false, false, "esperando"),
        (State::Searching, 0, false, false, "pesquisando"),
        (State::Responding, 0, false, false, "falando"),
        (State::Success, 0, false, false, "sucesso"),
        (State::Error, 0, false, false, "confuso"),
        (State::Happy, 0, false, false, "feliz"),
        (State::Sleepy, 0, false, false, "sono"),
        (State::Shock, 0, false, false, "surpreso"),
        (State::Idle, (1 << BAT) | (1 << SUOR), true, false, "bateria fraca"),
        (State::Idle, (1 << LENTES) | (1 << SUOR), false, true, "foco"),
        (State::Idle, 1 << GUARDA, false, false, "chuva"),
        (State::Happy, 1 << OCULOS, false, false, "sol"),
    ];
    let (cols, linhas) = (4usize, 4usize);
    let px: &'static mut [u16; W * H] = Box::leak(Box::new([BG; W * H]));
    let mut fb = FrameBuf { px };
    let mut img = vec![0u8; cols * W * linhas * H * 3];
    for (i, &(s, mask, sono, foco, _)) in casos.iter().enumerate() {
        let mut av = Avatar::new(0, 7);
        av.mask = mask;
        av.sonolento = sono;
        av.foco = foco;
        av.request(s);
        if s == State::Responding {
            av.talking = true;
        }
        let mut now = 0u64;
        while now < 1300 {
            now += 16;
            av.tick(now);
        }
        fb.limpa(BG);
        robo::desenha(&mut fb, &av, now);
        let (ox, oy) = ((i % cols) * W, (i / cols) * H);
        for y in 0..H {
            for x in 0..W {
                let v = fb.px[y * W + x] as u32;
                let (r, g, b) = (((v >> 11) & 31) * 255 / 31, ((v >> 5) & 63) * 255 / 63, (v & 31) * 255 / 31);
                let o = ((oy + y) * W * cols + ox + x) * 3;
                img[o] = r as u8;
                img[o + 1] = g as u8;
                img[o + 2] = b as u8;
            }
        }
    }
    let ini = std::time::Instant::now();
    let mut av = Avatar::new(0, 7);
    for k in 0..100u64 {
        av.tick(k * 16);
        fb.limpa(BG);
        robo::desenha(&mut fb, &av, k * 16);
    }
    println!("render medio no PC: {:.2} ms/quadro", ini.elapsed().as_secs_f64() * 10.0);
    let mut out = format!("P6\n{} {}\n255\n", W * cols, H * linhas).into_bytes();
    out.extend_from_slice(&img);
    std::fs::write(caminho, out).expect("grava");
}

fn skills_folha(caminho: &str) {
    // 3x2: chat com balao, pomodoro, clima, monitor, pet, alarme (t = 2,5 s)
    let px: &'static mut [u16; W * H] = Box::leak(Box::new([BG; W * H]));
    let mut fb = FrameBuf { px };
    let cmds = ["CMD:VOICE:RESPOND:Bom dia! Hoje o tempo esta otimo para trabalhar.", "CMD:SKILL:POMODORO:START:25", "CMD:SKILL:WEATHER:SUNNY:28", "CMD:SKILL:MONITOR:CPU:92:TEMP:81:BAT:60", "CMD:PET:FEED", "CMD:SKILL:ALARM:TRIGGER:Reuniao"];
    let mut img = vec![0u8; 3 * W * 2 * H * 3];
    for (i, c) in cmds.iter().enumerate() {
        let mut av = Avatar::new(0, 7);
        let mut skill = Skill::None;
        let mut now = 0u64;
        executa(c, now, &mut av, &mut skill);
        while now < 2800 {
            now += 16;
            skill.update(now, &mut av);
            av.tick(now);
        }
        fb.limpa(BG);
        robo::desenha(&mut fb, &av, now);
        skill.draw(&mut fb, now);
        let (ox, oy) = ((i % 3) * W, (i / 3) * H);
        for y in 0..H {
            for x in 0..W {
                let v = fb.px[y * W + x] as u32;
                let (r, g, b) = (((v >> 11) & 31) * 255 / 31, ((v >> 5) & 63) * 255 / 63, (v & 31) * 255 / 31);
                let o = ((oy + y) * W * 3 + ox + x) * 3;
                img[o] = r as u8;
                img[o + 1] = g as u8;
                img[o + 2] = b as u8;
            }
        }
    }
    let mut out = format!("P6\n{} {}\n255\n", W * 3, H * 2).into_bytes();
    out.extend_from_slice(&img);
    std::fs::write(caminho, out).expect("grava");
}

fn trans_folha(caminho: &str, de: State, para: State) {
    // tira de 8 quadros de uma transicao (t = 0, 30, 60, 100, 140, 180, 220, 320 ms apos o pedido)
    let px: &'static mut [u16; W * H] = Box::leak(Box::new([BG; W * H]));
    let mut fb = FrameBuf { px };
    let mut av = Avatar::new(0, 7);
    av.request(de);
    let mut now = 0u64;
    while now < 1500 {
        now += 16;
        av.tick(now);
    }
    av.request(para);
    let t0 = now;
    let marcos = [0u64, 30, 60, 100, 140, 180, 220, 320];
    let mut img = vec![0u8; 8 * W * H * 3];
    let mut i = 0;
    av.tick(now);
    while i < 8 {
        if now - t0 >= marcos[i] {
            fb.limpa(BG);
            robo::desenha(&mut fb, &av, now);
            for y in 0..H {
                for x in 0..W {
                    let v = fb.px[y * W + x] as u32;
                    let (r, g, b) = (((v >> 11) & 31) * 255 / 31, ((v >> 5) & 63) * 255 / 63, (v & 31) * 255 / 31);
                    let o = (y * W * 8 + i * W + x) * 3;
                    img[o] = r as u8;
                    img[o + 1] = g as u8;
                    img[o + 2] = b as u8;
                }
            }
            i += 1;
            continue;
        }
        now += 10;
        av.tick(now);
    }
    let mut out = format!("P6\n{} {}\n255\n", W * 8, H).into_bytes();
    out.extend_from_slice(&img);
    std::fs::write(caminho, out).expect("grava");
}

fn anim_folha(caminho: &str, estado: State, ini: u64, dt: u64, talking: bool) {
    // 8 quadros de uma pose estavel, a partir de `ini` ms, de `dt` em `dt` ms
    let px: &'static mut [u16; W * H] = Box::leak(Box::new([BG; W * H]));
    let mut fb = FrameBuf { px };
    let mut av = Avatar::new(0, 7);
    av.request(estado);
    av.talking = talking;
    let mut now = 0u64;
    let mut img = vec![0u8; 8 * W * H * 3];
    let mut i = 0;
    while i < 8 {
        now += 16;
        av.tick(now);
        if now >= ini + i as u64 * dt {
            fb.limpa(BG);
            robo::desenha(&mut fb, &av, now);
            for y in 0..H {
                for x in 0..W {
                    let v = fb.px[y * W + x] as u32;
                    let (r, g, b) = (((v >> 11) & 31) * 255 / 31, ((v >> 5) & 63) * 255 / 63, (v & 31) * 255 / 31);
                    let o = (y * W * 8 + i * W + x) * 3;
                    img[o] = r as u8;
                    img[o + 1] = g as u8;
                    img[o + 2] = b as u8;
                }
            }
            i += 1;
        }
    }
    let mut out = format!("P6\n{} {}\n255\n", W * 8, H).into_bytes();
    out.extend_from_slice(&img);
    std::fs::write(caminho, out).expect("grava");
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.len() == 6 && args[1] == "--anim" {
        let est = match args[3].as_str() {
            "listen" => State::Listening,
            "think" => State::Thinking,
            "wait" => State::Waiting,
            "success" => State::Success,
            "error" => State::Error,
            "shock" => State::Shock,
            "speak" => State::Responding,
            "search" => State::Searching,
            "sleep" => State::Sleepy,
            _ => State::Idle,
        };
        anim_folha(&args[2], est, args[4].parse().unwrap_or(1500), args[5].parse().unwrap_or(100), args[3] == "speak");
        return;
    }
    if args.len() == 5 && args[1] == "--trans" {
        let pega = |n: &str| match n {
            "idle" => State::Idle,
            "listen" => State::Listening,
            "think" => State::Thinking,
            "success" => State::Success,
            "error" => State::Error,
            "shock" => State::Shock,
            "speak" => State::Responding,
            _ => State::Idle,
        };
        trans_folha(&args[2], pega(&args[3]), pega(&args[4]));
        return;
    }
    if args.len() == 3 && args[1] == "--skills" {
        skills_folha(&args[2]);
        return;
    }
    if args.len() == 3 && args[1] == "--folha" {
        folha(&args[2]);
        return;
    }
    println!("DeskMind simulador. Teclas na janela:");
    for (_, _, d) in TECLAS {
        println!("  {d}");
    }
    println!("Ou digite aqui linhas como CMD:SKILL:POMODORO:25  (Esc fecha a janela)");

    let (tx, rx) = mpsc::channel::<String>();
    std::thread::spawn(move || {
        for l in std::io::stdin().lock().lines().map_while(Result::ok) {
            if tx.send(l).is_err() {
                break;
            }
        }
    });

    let esc = 2usize; // janela 240 x 2 = 480 px
    let mut win = Window::new("DeskMind (simulador)", W * esc, H * esc, WindowOptions::default()).expect("janela");
    win.set_target_fps(30);

    let px: &'static mut [u16; W * H] = Box::leak(Box::new([BG; W * H]));
    let mut fb = FrameBuf { px };
    let t0 = Instant::now();
    let agora = || t0.elapsed().as_millis() as u64;
    let mut av = Avatar::new(agora(), 0x9E37_79B9 ^ (t0.elapsed().as_nanos() as u32));
    let mut skill = Skill::None;
    let mut saida = vec![0u32; W * esc * H * esc];

    while win.is_open() && !win.is_key_down(Key::Escape) {
        let now = agora();
        for &(k, cmd, _) in TECLAS {
            if win.is_key_pressed(k, KeyRepeat::No) {
                println!("> {cmd}");
                executa(cmd, now, &mut av, &mut skill);
            }
        }
        while let Ok(l) = rx.try_recv() {
            executa(&l, now, &mut av, &mut skill);
        }

        if skill.update(now, &mut av) {
            skill = Skill::None;
            Skill::limpa_avatar(&mut av);
        }
        av.tick(now);
        fb.limpa(BG);
        robo::desenha(&mut fb, &av, now);
        skill.draw(&mut fb, now);

        // RGB565 -> 0RGB, ampliado 2x, com mascara redonda como a tela GC9A01.
        let (cx, cy, r2) = (W as i32 / 2, H as i32 / 2, (W as i32 / 2) * (W as i32 / 2));
        for y in 0..H {
            for x in 0..W {
                let (dx, dy) = (x as i32 - cx, y as i32 - cy);
                let c = if dx * dx + dy * dy > r2 {
                    0x0000_0000
                } else {
                    let v = fb.px[y * W + x] as u32;
                    let (r, g, b) = ((v >> 11) & 31, (v >> 5) & 63, v & 31);
                    ((r * 255 / 31) << 16) | ((g * 255 / 63) << 8) | (b * 255 / 31)
                };
                for oy in 0..esc {
                    for ox in 0..esc {
                        saida[(y * esc + oy) * W * esc + x * esc + ox] = c;
                    }
                }
            }
        }
        win.update_with_buffer(&saida, W * esc, H * esc).expect("atualiza");
        std::thread::sleep(Duration::from_millis(1));
    }
}
