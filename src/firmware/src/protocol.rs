//! Protocolo serial: uma linha ASCII/UTF-8 por comando, terminada em `\n` (aceita `\r\n`).
//!
//! `CMD:` e opcional e o nome do comando nao diferencia maiusculas de minusculas.
//! Respostas do firmware: `OK`, `OK <dado>` ou `ERR <motivo>`.
//!
//! ```text
//! CMD:IDLE | LISTEN | THINK | UNDERSTOOD | WAIT | SEARCH | TALK | SUCCESS | ERROR
//! CMD:TEXT:<mensagem>                 resposta com texto digitado na tela (Latin-1: acentos ok)
//! CMD:SKILL:POMODORO:START:<foco>[:<pausa>] | PAUSE | STOP   (legado: POMODORO:<foco>[:<pausa>])
//! CMD:VOICE:LISTEN | THINK | RESPOND:<texto>
//! CMD:SKILL:MONITOR:CPU:<n>:TEMP:<n>:BAT:<n>   (qualquer subconjunto)
//! CMD:PET:FEED | PLAY | PET     (ou CMD:SKILL:PET para so abrir)
//! CMD:SKILL:CHAT
//! CMD:SKILL:WEATHER:<SUNNY|CLOUDY|RAIN|STORM|SNOW>[:<temp C>]
//! CMD:SKILL:ALARM:TRIGGER:<rotulo>   (legado: ALARM[:<rotulo>])
//! CMD:SKILL:HW[:<cpu%>:<bateria%>]
//! CMD:SKILL:OFF                       encerra a skill atual
//! CMD:HW:CPU:<n> | CMD:HW:BAT:<n>     atualiza so um valor (ativa a skill HW)
//! CMD:DISMISS                         dispensa alarme/notificacao
//! CMD:STATUS                          o firmware responde com estado e skill
//! ```
//! Os comandos curtos antigos (`LISTEN`, `THINK`, `SUCCESS`, `TALK`, `IDLE`) continuam valendo.

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum WeatherKind {
    Sunny,
    Cloudy,
    Rain,
    Storm,
    Snow,
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum PoseCmd {
    Idle,
    Listen,
    Think,
    Understood,
    Wait,
    Search,
    Talk,
    Success,
    Error,
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum PetCmd {
    Feed,
    Play,
    Pet,
}

#[derive(Debug)]
pub enum Command<'a> {
    Pose(PoseCmd),
    Text(&'a str),
    Pomodoro { focus_min: u16, break_min: u16 },
    PomodoroPausa, // alterna pausar/retomar
    Chat,
    Weather(WeatherKind, Option<i16>),
    Alarm(&'a str),
    Hardware { cpu: Option<u8>, temp: Option<u8>, bat: Option<u8> },
    Pet(Option<PetCmd>),
    SkillOff,
    Dismiss,
    Status,
}

#[derive(Debug, Clone, Copy)]
pub enum ParseError {
    Empty,
    Unknown,
    BadNumber,
    BadWeather,
}

impl ParseError {
    pub fn as_str(self) -> &'static str {
        match self {
            ParseError::Empty => "ERR vazio",
            ParseError::Unknown => "ERR comando desconhecido",
            ParseError::BadNumber => "ERR numero invalido",
            ParseError::BadWeather => "ERR clima (SUNNY|CLOUDY|RAIN|STORM|SNOW)",
        }
    }
}

fn eq(a: &str, b: &str) -> bool {
    a.eq_ignore_ascii_case(b)
}

fn num(s: &str) -> Result<u16, ParseError> {
    s.trim().parse::<u16>().map_err(|_| ParseError::BadNumber)
}

fn pct(s: &str) -> Result<u8, ParseError> {
    let v = num(s)?;
    Ok(v.min(100) as u8)
}

/// Divide `s` no primeiro `:`; devolve (cabeca, resto). Sem `:`, o resto e "".
fn corta(s: &str) -> (&str, &str) {
    match s.split_once(':') {
        Some((a, b)) => (a, b),
        None => (s, ""),
    }
}

pub fn parse(linha: &str) -> Result<Command<'_>, ParseError> {
    let mut s = linha.trim();
    if s.is_empty() {
        return Err(ParseError::Empty);
    }
    if s.len() >= 4 && s.is_char_boundary(4) && eq(&s[..4], "CMD:") {
        s = &s[4..];
    }
    let (cab, resto) = corta(s);
    let pose = |p| Ok(Command::Pose(p));
    if eq(cab, "IDLE") {
        return pose(PoseCmd::Idle);
    }
    if eq(cab, "LISTEN") {
        return pose(PoseCmd::Listen);
    }
    if eq(cab, "THINK") {
        return pose(PoseCmd::Think);
    }
    if eq(cab, "UNDERSTOOD") {
        return pose(PoseCmd::Understood);
    }
    if eq(cab, "WAIT") {
        return pose(PoseCmd::Wait);
    }
    if eq(cab, "SEARCH") {
        return pose(PoseCmd::Search);
    }
    if eq(cab, "TALK") {
        return pose(PoseCmd::Talk);
    }
    if eq(cab, "SUCCESS") {
        return pose(PoseCmd::Success);
    }
    if eq(cab, "ERROR") {
        return pose(PoseCmd::Error);
    }
    if eq(cab, "DISMISS") {
        return Ok(Command::Dismiss);
    }
    if eq(cab, "STATUS") {
        return Ok(Command::Status);
    }
    if eq(cab, "TEXT") {
        return Ok(Command::Text(resto)); // o texto pode conter ':'
    }
    if eq(cab, "HW") {
        let (campo, valor) = corta(resto);
        if eq(campo, "CPU") {
            return Ok(Command::Hardware { cpu: Some(pct(valor)?), temp: None, bat: None });
        }
        if eq(campo, "BAT") {
            return Ok(Command::Hardware { cpu: None, temp: None, bat: Some(pct(valor)?) });
        }
        return Err(ParseError::Unknown);
    }
    if eq(cab, "VOICE") {
        let (acao, texto) = corta(resto);
        if eq(acao, "LISTEN") {
            return pose(PoseCmd::Listen);
        }
        if eq(acao, "THINK") {
            return pose(PoseCmd::Think);
        }
        if eq(acao, "RESPOND") {
            return Ok(Command::Text(texto));
        }
        return Err(ParseError::Unknown);
    }
    if eq(cab, "PET") {
        return match resto.trim() {
            a if eq(a, "FEED") => Ok(Command::Pet(Some(PetCmd::Feed))),
            a if eq(a, "PLAY") => Ok(Command::Pet(Some(PetCmd::Play))),
            a if eq(a, "PET") => Ok(Command::Pet(Some(PetCmd::Pet))),
            _ => Err(ParseError::Unknown),
        };
    }
    if eq(cab, "SKILL") {
        let (nome, args) = corta(resto);
        if eq(nome, "OFF") {
            return Ok(Command::SkillOff);
        }
        if eq(nome, "CHAT") {
            return Ok(Command::Chat);
        }
        if eq(nome, "PET") {
            return Ok(Command::Pet(None));
        }
        if eq(nome, "ALARM") {
            let (a, b) = corta(args);
            return Ok(Command::Alarm(if eq(a, "TRIGGER") { b } else { args }));
        }
        if eq(nome, "MONITOR") {
            // MONITOR:CPU:42:TEMP:65:BAT:80 (qualquer subconjunto, qualquer ordem)
            let (mut cpu, mut temp, mut bat) = (None, None, None);
            let mut it = args.split(':');
            while let Some(campo) = it.next() {
                let v = it.next().unwrap_or("");
                if eq(campo, "CPU") {
                    cpu = Some(pct(v)?);
                } else if eq(campo, "TEMP") {
                    temp = Some(num(v)?.min(255) as u8);
                } else if eq(campo, "BAT") {
                    bat = Some(pct(v)?);
                } else if !campo.is_empty() {
                    return Err(ParseError::Unknown);
                }
            }
            return Ok(Command::Hardware { cpu, temp, bat });
        }
        if eq(nome, "POMODORO") {
            let (primeiro, resto2) = corta(args);
            if eq(primeiro, "STOP") {
                return Ok(Command::SkillOff);
            }
            if eq(primeiro, "PAUSE") || eq(primeiro, "RESUME") {
                return Ok(Command::PomodoroPausa);
            }
            // START:25[:5] ou (legado) 25[:5]
            let args2 = if eq(primeiro, "START") { resto2 } else { args };
            let (foco, pausa) = corta(args2);
            let focus_min = if foco.is_empty() { 25 } else { num(foco)? };
            let break_min = if pausa.is_empty() { 5 } else { num(pausa)? };
            return Ok(Command::Pomodoro { focus_min: focus_min.max(1), break_min });
        }
        if eq(nome, "WEATHER") {
            let (tipo, temp) = corta(args);
            let k = match tipo.trim() {
                a if eq(a, "SUNNY") => WeatherKind::Sunny,
                a if eq(a, "CLOUDY") => WeatherKind::Cloudy,
                a if eq(a, "RAIN") || eq(a, "RAINY") => WeatherKind::Rain,
                a if eq(a, "STORM") => WeatherKind::Storm,
                a if eq(a, "SNOW") => WeatherKind::Snow,
                _ => return Err(ParseError::BadWeather),
            };
            let temp = if temp.trim().is_empty() { None } else { Some(temp.trim().parse::<i16>().map_err(|_| ParseError::BadNumber)?) };
            return Ok(Command::Weather(k, temp));
        }
        if eq(nome, "HW") {
            if args.is_empty() {
                return Ok(Command::Hardware { cpu: None, temp: None, bat: None });
            }
            let (cpu, bat) = corta(args);
            return Ok(Command::Hardware { cpu: Some(pct(cpu)?), temp: None, bat: if bat.is_empty() { None } else { Some(pct(bat)?) } });
        }
        return Err(ParseError::Unknown);
    }
    Err(ParseError::Unknown)
}
