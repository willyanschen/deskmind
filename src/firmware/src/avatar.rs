//! Animador do avatar: estados, molas (spring dynamics) e eventos de transicao.
//!
//! Nao ha "troca de imagem": cada parametro do robo (inclinacao da cabeca, angulo dos bracos, abertura
//! dos olhos, escala do corpo...) e uma MOLA amortecida que persegue o alvo da pose atual. Trocar de
//! pose so muda os alvos (+ um impulso de squash e uma piscada); o corpo "chega" la com overshoot.
//! Os adereços (engrenagem, lampada, lupa, guarda-chuva...) tambem sao molas de opacidade (fade).

use libm::sinf;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
#[repr(usize)]
pub enum State {
    Idle = 0,
    Listening = 1,
    Thinking = 2,
    Understood = 3,
    Waiting = 4,
    Searching = 5,
    Responding = 6,
    Success = 7,
    Error = 8,
    Happy = 9,
    Sleepy = 10,
    Shock = 11,
}

impl State {
    pub fn nome(self) -> &'static str {
        match self {
            State::Idle => "IDLE",
            State::Listening => "LISTENING",
            State::Thinking => "THINKING",
            State::Understood => "UNDERSTOOD",
            State::Waiting => "WAITING",
            State::Searching => "SEARCHING",
            State::Responding => "RESPONDING",
            State::Success => "SUCCESS",
            State::Error => "ERROR",
            State::Happy => "HAPPY",
            State::Sleepy => "SLEEPY",
            State::Shock => "SHOCK",
        }
    }
}

/// Fase interna da pose (hierarquia State + SubState + skill ativa em `skills.rs`).
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum SubState {
    Steady,
    Leaving,
    Insight,
    Settling,
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum SkillMode {
    None,
    Pomodoro,
    Chat,
    Weather,
    Alarm,
    Hardware,
    Pet,
}

// ---- indices dos parametros (molas) ----
pub const HX: usize = 0; // deslocamento da cabeca (px)
pub const HY: usize = 1;
pub const ROT: usize = 2; // inclinacao da cabeca (graus, + = horario)
pub const SY: usize = 3; // escala do corpo (squash & stretch)
pub const SX: usize = 4;
pub const HLX: usize = 5; // posicao ALVO da mao esquerda (px, relativa ao chao centro; o cotovelo sai por IK)
pub const HLY: usize = 6;
pub const HRX: usize = 7;
pub const HRY: usize = 8;
pub const OLHO: usize = 9; // abertura dos olhos 0..1
pub const FELIZ: usize = 10; // olhos em arco ^ ^
pub const PREOC: usize = 11; // sobrancelhas preocupadas
pub const BOCA: usize = 12; // boca aberta 0..1
pub const SORR: usize = 13; // sorriso -1..1
pub const OLX: usize = 14; // para onde os olhos olham (px)
pub const OLY: usize = 15;
pub const INTY: usize = 16; // "?" oscilando (mola)
pub const LID: usize = 17; // palpebra superior cobrindo o olho 0..1
pub const LIDT: usize = 18; // inclinacao da palpebra: + raiva/foco, - triste
pub const NP: usize = 19;

// ---- adereços (opacidade 0..1) ----
pub const GEAR: usize = 0;
pub const BULB: usize = 1;
pub const HOURG: usize = 2;
pub const LUPA: usize = 3;
pub const INTERR: usize = 4;
pub const FAISCA: usize = 5;
pub const ONDAS: usize = 6;
pub const OCULOS: usize = 7;
pub const GUARDA: usize = 8;
pub const RAIO: usize = 9;
pub const LIVRO: usize = 10;
pub const SUOR: usize = 11;
pub const ZZZ: usize = 12;
pub const BOLA: usize = 13;
pub const CORACAO: usize = 14;
pub const BAT: usize = 15;
pub const SINO: usize = 16;
pub const LENTES: usize = 17;
pub const NPR: usize = 18;

#[derive(Clone, Copy)]
pub struct Mola {
    pub x: f32,
    pub v: f32,
    pub alvo: f32,
    k: f32,
    c: f32,
}

impl Mola {
    pub const fn new(x: f32, k: f32, c: f32) -> Self {
        Mola { x, v: 0.0, alvo: x, k, c }
    }
    fn passo(&mut self, dt: f32) {
        let a = self.k * (self.alvo - self.x) - self.c * self.v;
        self.v += a * dt;
        self.x += self.v * dt;
    }
}

/// Alvos de cada pose. Ordem = indices acima. Maos em coordenadas locais (x p/ direita, y p/ baixo
/// a partir do chao da tela; o busto fica acima): fora da tela = braco "pendurado".
fn alvos(s: State) -> [f32; NP] {
    //        HX   HY  ROT  SY   SX   HLX    HLY  HRX   HRY  OLHO FEL PRE BOCA SORR OLX OLY INTY LID LIDT
    let mut a = [0.0, 0.0, 0.0, 1.0, 1.0, -86.0, 30.0, 86.0, 30.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0];
    match s {
        State::Idle => {}
        State::Listening => {
            a[HX] = 5.0;
            a[HY] = 3.0;
            a[ROT] = -5.0; // inclina atento
            a[OLX] = 4.0;
        }
        State::Thinking => {
            a[HY] = 4.0;
            a[SY] = 0.98;
            a[ROT] = 4.0;
            a[LID] = 0.42; // olhos semicerrados, analisando
            a[LIDT] = 0.25;
            a[OLX] = -3.0;
            a[OLY] = -3.0;
            a[HRX] = 24.0;
            a[HRY] = -50.0; // mao no queixo
        }
        State::Understood => {
            a[SORR] = 0.7;
            a[SY] = 1.03;
            a[OLHO] = 1.08;
            a[HRX] = 100.0;
            a[HRY] = -78.0;
        }
        State::Waiting => {
            a[OLX] = 5.0;
            a[OLY] = -5.0;
            a[ROT] = 3.0;
        }
        State::Searching => {
            a[ROT] = 3.0;
            a[HY] = 2.0;
            a[HRX] = 104.0;
            a[HRY] = -62.0;
        }
        State::Responding => {
            a[SORR] = 0.4;
            a[SY] = 1.02;
            a[HRX] = 102.0;
            a[HRY] = -58.0;
        }
        State::Success => {
            a[FELIZ] = 1.0;
            a[SORR] = 0.6;
            a[HRX] = 100.0;
            a[HRY] = -78.0; // joinha
            a[HX] = -9.0; // desloca o busto p/ esquerda e para cima: o joinha fica dentro do circulo util da tela
            a[HY] = -10.0;
        }
        State::Error => {
            a[ROT] = 8.0;
            a[HY] = 3.0;
            a[SY] = 0.98;
            a[OLX] = 3.0;
            a[HLX] = -100.0;
            a[HLY] = -50.0; // maos abertas: "nao entendi"
            a[HRX] = 100.0;
            a[HRY] = -50.0;
        }
        State::Happy => {
            a[FELIZ] = 1.0;
            a[SORR] = 0.6;
        }
        State::Sleepy => {
            a[OLHO] = 0.5;
            a[LID] = 0.75;
            a[LIDT] = -0.25;
            a[ROT] = 7.0;
            a[HY] = 5.0;
            a[SY] = 0.98;
        }
        State::Shock => {
            a[OLHO] = 1.12;
            a[BOCA] = 0.65;
            a[HY] = -3.0;
            a[SY] = 1.04;
            a[HLX] = -98.0;
            a[HLY] = -60.0;
            a[HRX] = 98.0;
            a[HRY] = -60.0;
        }
    }
    a
}

/// Adereços ligados a cada pose (mascara de bits sobre os indices `GEAR..`).
fn props_da_pose(s: State) -> u32 {
    match s {
        State::Listening => 1 << ONDAS,
        State::Thinking => 1 << GEAR,
        State::Waiting => 1 << HOURG,
        State::Searching => 1 << LUPA,
        State::Success => 1 << FAISCA,
        State::Error => 1 << INTERR,
        State::Sleepy => 1 << ZZZ,
        _ => 0,
    }
}

pub struct Avatar {
    pub state: State,
    pub sub: SubState,
    /// Deslocamentos extras pedidos pelas skills (px).
    pub extra_dx: i16,
    pub extra_dy: i16,
    /// `true` enquanto o robo "fala".
    pub talking: bool,
    /// Adereços pedidos por skills (bits dos indices `GEAR..`), somados aos da pose.
    pub mask: u32,
    /// Olhos sonolentos (bateria fraca, descanso).
    pub sonolento: bool,
    /// Amplitude (px) do tremor de alarme.
    pub tremor: f32,
    /// Foco de leitura (pomodoro): sobrancelhas franzidas.
    pub foco: bool,
    /// `true` enquanto ha balao de texto: o busto sobe para liberar a parte de baixo da tela.
    pub balao: bool,
    pub sobe: Mola,
    /// Direcao do olhar (px do quadro) para os quadros de olhos redondos.
    pub gx: Mola,
    pub gy: Mola,
    pub m: [Mola; NP],
    pub pr: [Mola; NPR],
    /// Salto balistico (altura em px, velocidade em px/s).
    pub salto: f32,
    salto_v: f32,
    pub de: State,
    /// Varredura ciano no visor: instante de inicio (0 = parada).
    pub varre_t0: u64,
    insight: Option<(State, u64)>,
    prox_salto: u64,
    piscando_ate: u64,
    prox_piscada: u64,
    /// Comportamento ocioso em curso (0 = nenhum), inicio e proximo sorteio.
    acao: u8,
    acao_t0: u64,
    prox_acao: u64,
    /// Instante do ultimo pedido de pose (para movimentos de entrada).
    ent_t0: u64,
    ultimo: u64,
    rng: u32,
}

impl Avatar {
    pub fn new(now: u64, seed: u32) -> Self {
        let mut m = [Mola::new(0.0, 170.0, 13.0); NP];
        let a = alvos(State::Idle);
        for i in 0..NP {
            m[i].x = a[i];
            m[i].alvo = a[i];
        }
        m[SY] = Mola { x: 1.0, v: 0.0, alvo: 1.0, k: 240.0, c: 9.0 }; // quica mais: squash & stretch
        m[SX] = Mola { x: 1.0, v: 0.0, alvo: 1.0, k: 240.0, c: 9.0 };
        m[OLHO] = Mola { x: 1.0, v: 0.0, alvo: 1.0, k: 1100.0, c: 58.0 }; // palpebra rapida (~100 ms)
        m[INTY] = Mola { x: 0.0, v: 0.0, alvo: 0.0, k: 90.0, c: 3.5 }; // "?" bem elastico
        let pr = [Mola::new(0.0, 110.0, 21.0); NPR];
        let mut a = Avatar {
            state: State::Idle,
            sub: SubState::Steady,
            extra_dx: 0,
            extra_dy: 0,
            talking: false,
            mask: 0,
            sonolento: false,
            tremor: 0.0,
            foco: false,
            balao: false,
            sobe: Mola { x: 0.0, v: 0.0, alvo: 0.0, k: 120.0, c: 15.0 },
            gx: Mola { x: 0.0, v: 0.0, alvo: 0.0, k: 300.0, c: 24.0 },
            gy: Mola { x: 0.0, v: 0.0, alvo: 0.0, k: 300.0, c: 24.0 },
            m,
            pr,
            salto: 0.0,
            salto_v: 0.0,
            de: State::Idle,
            varre_t0: 0,
            insight: None,
            prox_salto: 0,
            piscando_ate: 0,
            prox_piscada: 0,
            acao: 0,
            acao_t0: 0,
            prox_acao: now + 2500,
            ent_t0: 0,
            ultimo: now,
            rng: seed | 1,
        };
        a.prox_piscada = now + a.sorteia(3000, 6000);
        a
    }

    fn sorteia(&mut self, min: u64, max: u64) -> u64 {
        let mut x = self.rng;
        x ^= x << 13;
        x ^= x >> 17;
        x ^= x << 5;
        self.rng = x;
        min + (x as u64) % (max - min + 1)
    }

    pub fn ocupado(&self) -> bool {
        self.insight.is_some() || self.varre_t0 != 0
    }

    /// Pede uma pose nova: so muda alvos e dispara os efeitos de transicao (piscada de 2 quadros,
    /// impulso de squash, varredura ciano). Pensando -> execucao passa por um "insight" de 380 ms.
    pub fn request(&mut self, para: State) {
        self.request_em(para, self.ultimo);
    }

    fn request_em(&mut self, para: State, now: u64) {
        if para == self.state && self.insight.is_none() {
            return;
        }
        let de = self.state;
        let mut destino = para;
        self.insight = None;
        if de == State::Thinking && matches!(para, State::Searching | State::Responding | State::Success) {
            self.insight = Some((para, now + 380));
            destino = State::Understood;
            self.sub = SubState::Insight;
        } else {
            self.sub = SubState::Leaving;
        }
        self.de = de;
        self.state = destino;
        self.piscando_ate = now + 70; // piscada de transicao: 2 quadros
        self.m[SY].v -= 4.5; // antecipacao: agacha e depois estica (a mola faz o overshoot)
        self.m[SX].v += 2.0;
        // varredura ciano so ao ENTRAR em pose de trabalho (Pensando -> Respondendo/Pesquisando) ou ao voltar
        self.varre_t0 = now.max(1);
        self.entrada(destino, now);
    }

    /// Impulso de entrada diferente para cada destino: a pose "chega" de um jeito proprio.
    fn entrada(&mut self, destino: State, now: u64) {
        self.ent_t0 = now;
        self.acao = 0;
        self.prox_acao = now + 2500;
        match destino {
            State::Success | State::Happy => self.m[SY].v += 2.0, // so um leve "pop"; quem se mexe e a mao
            State::Listening => {
                self.m[ROT].v -= 110.0; // inclina para "ouvir"
                self.m[HY].v += 25.0;
            }
            State::Thinking => self.m[ROT].v += 90.0,
            State::Understood | State::Shock => {
                if self.salto <= 0.01 {
                    self.salto_v = 95.0; // susto / insight: pulinho
                }
                self.m[SY].v += 6.0;
            }
            State::Responding => self.m[HY].v += 35.0, // assente antes de falar
            State::Idle | State::Waiting => self.m[SY].v += 3.0, // solta o ar
            State::Sleepy => {
                self.m[HY].v += 25.0;
                self.m[SY].v -= 2.0;
            }
            _ => {}
        }
    }

    /// Avanca fisica e temporizadores. Chamar uma vez por quadro com o relogio em ms.
    pub fn tick(&mut self, now: u64) {
        let mut dt = (now.saturating_sub(self.ultimo)) as f32 / 1000.0;
        self.ultimo = now;
        if dt > 0.05 {
            dt = 0.05;
        }
        if let Some((para, ate)) = self.insight {
            if now >= ate {
                self.insight = None;
                self.de = State::Understood;
                self.state = para;
                self.sub = SubState::Settling;
                self.piscando_ate = now + 70;
                self.m[SY].v -= 3.0;
                self.varre_t0 = now.max(1);
                self.entrada(para, now);
            }
        }
        if self.varre_t0 != 0 && now.saturating_sub(self.varre_t0) > 320 {
            self.varre_t0 = 0;
            if self.sub != SubState::Insight {
                self.sub = SubState::Steady;
            }
        }
        // ---- alvos da pose + micro-movimentos procedurais ----
        let t = now as f32;
        let mut a = alvos(self.state);
        match self.state {
            State::Thinking => {
                a[HX] = 0.8 * sinf(t / 900.0); // quase parado: o movimento e a mao coçando o queixo
                a[ROT] += 0.7 * sinf(t / 1100.0);
            }
            State::Listening => a[ROT] += 1.2 * sinf(t / 260.0),
            State::Responding => {
                a[HRY] += 12.0 * sinf(t / 240.0); // gesticula com bounce elastico da mola
                a[HRX] += 8.0 * sinf(t / 240.0 + 1.2);
                a[HX] = 3.0 * sinf(t / 330.0);
                a[OLHO] = 0.8 + 0.2 * sinf(t / 170.0); // olhos "falando"
            }
            State::Success => {
                a[HY] += 0.8 * sinf(t / 320.0); // sem pulos: o joinha e a mao que se mexe (ver `deforma`)
            }
            State::Error => {
                a[HLY] += 5.0 * sinf(t / 400.0);
                let e = now.saturating_sub(self.ent_t0) as f32;
                if e < 900.0 {
                    let k = 1.0 - e / 900.0; // balanca a cabeca "nao entendi", amortecendo
                    a[HX] += 5.0 * sinf(e / 60.0) * k;
                    a[ROT] += 6.0 * sinf(e / 60.0) * k;
                }
            }
            State::Understood => a[HRY] += 6.0 * sinf(t / 200.0),
            State::Shock => {
                a[HX] = 0.6 * sinf(t / 45.0); // tremor leve
                let p = (t / 1500.0) - libm::floorf(t / 1500.0);
                if p < 0.22 {
                    a[HY] += 1.8 * sinf(3.14159 * p / 0.22); // queixo desce junto com o gole
                }
            }
            State::Sleepy => {
                a[HY] += 3.0 * (0.5 + 0.5 * sinf(t / 2500.0)); // cabeca pesa e volta
                a[ROT] += 1.5 * sinf(t / 2500.0);
            }
            _ => {}
        }
        if self.state == State::Listening {
            a[HY] += 1.2 * sinf(t / 310.0);
        }
        if self.state == State::Responding {
            a[HY] += 2.0 * sinf(t / 150.0); // balanca no ritmo da fala
            a[ROT] += 2.0 * sinf(t / 420.0);
        }
        // ---- olhar e comportamentos ociosos (so quando parado e acordado) ----
        let mut gt = (0.0f32, 0.0f32);
        match self.state {
            State::Listening => gt = (1.5 * sinf(t / 900.0), -1.0),
            State::Shock => gt = (0.8 * sinf(t / 30.0), 0.0),
            _ => {}
        }
        let parado = matches!(self.state, State::Idle | State::Waiting) && !self.talking && !self.sonolento && self.sub == SubState::Steady;
        if parado {
            if self.acao == 0 && now >= self.prox_acao {
                self.acao = 1 + self.sorteia(0, 6) as u8;
                self.acao_t0 = now;
                if self.acao == 5 && self.salto <= 0.01 {
                    self.salto_v = 75.0; // pulinho
                }
            }
        } else if self.acao != 0 {
            self.acao = 0;
        }
        if self.acao != 0 {
            let dur: f32 = match self.acao {
                1 | 2 => 1400.0,
                3 => 1500.0,
                4 => 900.0,
                5 => 700.0,
                6 => 700.0,
                _ => 1800.0,
            };
            let u = now.saturating_sub(self.acao_t0) as f32 / dur;
            if u >= 1.0 {
                self.acao = 0;
                self.prox_acao = now + self.sorteia(2500, 6500);
            } else {
                let env = sinf(3.14159 * u);
                match self.acao {
                    1 => {
                        gt = (-3.0 * env, 0.0);
                        a[HX] -= 5.0 * env;
                        a[ROT] -= 2.0 * env;
                    }
                    2 => {
                        gt = (3.0 * env, 0.0);
                        a[HX] += 5.0 * env;
                        a[ROT] += 2.0 * env;
                    }
                    3 => {
                        a[ROT] += 7.0 * env; // curioso: inclina e olha para cima
                        a[HY] -= 2.0 * env;
                        gt = (2.0 * env, -2.5 * env);
                    }
                    4 => a[HY] += 3.5 * sinf(4.0 * 3.14159 * u) * env, // assente duas vezes
                    6 => {
                        if (u > 0.0 && u < 0.18) || (u > 0.38 && u < 0.56) {
                            self.piscando_ate = now + 16; // piscada dupla
                        }
                    }
                    7 => {
                        a[SY] += 0.035 * env; // suspiro: enche e solta
                        a[HY] -= 1.5 * env;
                    }
                    _ => {}
                }
            }
        }
        self.gx.alvo = gt.0;
        self.gy.alvo = gt.1;
        // olhos: sonolento (caidos, tristes) / foco (franzidos) / piscada
        if self.sonolento {
            a[LID] = a[LID].max(0.5);
            a[LIDT] = -0.55;
        } else if self.foco {
            a[LID] = a[LID].max(0.36);
            a[LIDT] = 0.65;
        }
        // bateria fraca: cochila (cabeca cai devagar) e leva um tranco ao "acordar"; sem piscadas
        if self.sonolento && (self.mask >> BAT) & 1 == 1 {
            let p = (t / 4500.0) - libm::floorf(t / 4500.0);
            if p < 0.72 {
                let e = p / 0.72;
                a[HY] += 7.0 * e * e;
                a[ROT] += 3.5 * e * e;
            }
            self.prox_piscada = now + 3000;
        }
        if now >= self.prox_piscada {
            self.piscando_ate = now + 110;
            self.prox_piscada = now + 110 + self.sorteia(3000, 6000);
        }
        if now < self.piscando_ate {
            a[OLHO] = 0.0;
        }
        if self.talking && self.state == State::Responding {
            a[BOCA] = 0.5 + 0.5 * sinf(t / 75.0);
        }
        if self.sonolento {
            a[SORR] = 0.0;
        }
        for i in 0..NP {
            if i == INTY {
                continue;
            }
            self.m[i].alvo = a[i];
        }
        // "?" oscila com mola: alvo alterna entre -9 e +9
        self.m[INTY].alvo = if (now / 700) % 2 == 0 { -9.0 } else { 9.0 };
        self.sobe.alvo = if self.balao { -16.0 } else { 0.0 };
        let ligados = props_da_pose(self.state) | self.mask;
        for i in 0..NPR {
            self.pr[i].alvo = if ligados & (1 << i) != 0 { 1.0 } else { 0.0 };
        }
        // ---- integra (2 sub-passos para estabilidade) ----
        let h = dt * 0.5;
        for _ in 0..2 {
            for m in self.m.iter_mut() {
                m.passo(h);
            }
            for m in self.pr.iter_mut() {
                m.passo(h);
            }
            self.sobe.passo(h);
            self.gx.passo(h);
            self.gy.passo(h);
            if self.salto > 0.0 || self.salto_v > 0.0 {
                self.salto_v -= 820.0 * h; // gravidade
                self.salto += self.salto_v * h;
                if self.salto <= 0.0 {
                    let pouso = -self.salto_v;
                    self.salto = 0.0;
                    self.salto_v = if pouso > 60.0 { pouso * 0.28 } else { 0.0 }; // amortecimento/bounce
                    if pouso > 40.0 {
                        self.m[SY].v -= pouso * 0.03; // squash no pouso
                    }
                }
            }
        }
    }
}
