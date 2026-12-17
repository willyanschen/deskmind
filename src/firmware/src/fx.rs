//! Efeitos (VFX) em pixel art, desenhados SEPARADOS do boneco, na mesma grade de pixels dos quadros
//! (cada "celula" = 1 pixel do quadro = `2 * ESCALA` px de tela). Posicoes em coordenadas do quadro (128x120),
//! tiradas da folha `robo-pixelado-4.jpeg`. Efeitos "ancorados na cabeca" recebem o deslocamento do boneco;
//! os soltos (engrenagens, brilhos, bateria) ficam fixos na tela.

use libm::{atan2f, cosf, roundf, sinf, sqrtf};

use crate::display::{rgb565, FrameBuf};
use crate::robo::ESCALA;

const CIANO: u16 = rgb565(58, 232, 250);
const CIANO_M: u16 = rgb565(36, 156, 176);
const CIANO_F: u16 = rgb565(26, 96, 112);
const BRANCO: u16 = rgb565(214, 252, 255);
const ENG: u16 = rgb565(112, 130, 152);
const ENG_B: u16 = rgb565(58, 72, 92);
const ENG_L: u16 = rgb565(172, 188, 206);
const CINZA: u16 = rgb565(150, 170, 190);
const ESCURO: u16 = rgb565(24, 34, 48);

/// Mapeamento quadro -> tela, com deslocamento (dx, dy) em px de tela.
#[derive(Clone, Copy)]
pub struct G {
    pub dx: f32,
    pub dy: f32,
}

impl G {
    pub const FIXO: G = G { dx: 0.0, dy: 0.0 };
    fn sx(&self, u: f32) -> f32 {
        120.0 + ((2.0 * u - 8.0) - 120.0) * ESCALA + self.dx
    }
    fn sy(&self, v: f32) -> f32 {
        240.0 + (2.0 * v - 240.0) * ESCALA + self.dy
    }
    /// Posicao fixa (sem deslocamento) de um ponto do quadro na tela.
    pub fn fixo(u: f32, v: f32) -> (f32, f32) {
        (G::FIXO.sx(u), G::FIXO.sy(v))
    }
    /// Pinta a celula (u,v) do quadro.
    pub fn cel(&self, fb: &mut FrameBuf, u: i32, v: i32, c: u16) {
        let x0 = roundf(self.sx(u as f32)) as i32;
        let x1 = roundf(self.sx(u as f32 + 1.0)) as i32;
        let y0 = roundf(self.sy(v as f32)) as i32;
        let y1 = roundf(self.sy(v as f32 + 1.0)) as i32;
        for y in y0.max(0)..y1.min(240) {
            for x in x0.max(0)..x1.min(240) {
                fb.px[y as usize * 240 + x as usize] = c;
            }
        }
    }
    /// Linha entre duas celulas.
    fn linha(&self, fb: &mut FrameBuf, a: (i32, i32), b: (i32, i32), c: u16) {
        let n = (b.0 - a.0).abs().max((b.1 - a.1).abs()).max(1);
        for i in 0..=n {
            let u = a.0 + (b.0 - a.0) * i / n;
            let v = a.1 + (b.1 - a.1) * i / n;
            self.cel(fb, u, v, c);
        }
    }
}

fn fr(x: f32) -> f32 {
    x - libm::floorf(x)
}

/// Engrenagem pixelada: `rb` raio do corpo, `n` dentes, `rot` giro (rad).
fn engrenagem(g: &G, fb: &mut FrameBuf, cu: f32, cv: f32, rb: f32, n: f32, rot: f32) {
    let r_max = rb + 2.6;
    let (u0, u1) = ((cu - r_max) as i32 - 1, (cu + r_max) as i32 + 1);
    let (v0, v1) = ((cv - r_max) as i32 - 1, (cv + r_max) as i32 + 1);
    for v in v0..=v1 {
        for u in u0..=u1 {
            let (dx, dy) = (u as f32 + 0.5 - cu, v as f32 + 0.5 - cv);
            let r = sqrtf(dx * dx + dy * dy);
            let th = atan2f(dy, dx);
            let dente = cosf(n * (th - rot)) > 0.15;
            let rr = rb + if dente { 2.2 } else { 0.0 };
            if r > rr || r < rb * 0.32 {
                continue;
            }
            let c = if r > rr - 1.0 {
                ENG_B
            } else if dx + dy < -0.6 * rb * 0.5 && r < rb - 0.5 {
                ENG_L
            } else {
                ENG
            };
            g.cel(fb, u, v, c);
        }
    }
}

/// Pensando: duas engrenagens que giram sozinhas, soltas no canto (a cabeca nao mexe com elas).
pub fn engrenagens(fb: &mut FrameBuf, t: f32, k: f32) {
    if k < 0.15 {
        return;
    }
    let e = k.min(1.0);
    let rot = t / 650.0;
    engrenagem(&G::FIXO, fb, 98.0, 21.0, 9.0 * e, 8.0, rot);
    engrenagem(&G::FIXO, fb, 114.0, 36.0, 5.6 * e, 6.0, -rot * 8.0 / 6.0 * 9.0 / 5.6 + 0.5);
}

/// Pensando: duas setas orbitando a antena (arco de elipse + ponta de seta).
pub fn orbita(g: &G, fb: &mut FrameBuf, t: f32, k: f32, cu: f32, cv: f32) {
    if k < 0.15 {
        return;
    }
    let (rx, ry) = (13.0f32, 3.8f32);
    let f0 = t / 600.0;
    for par in 0..2 {
        let ini = f0 + par as f32 * 3.14159;
        let passos = 16;
        for i in 0..=passos {
            let f = ini + 2.2 * i as f32 / passos as f32;
            let (u, v) = (cu + rx * cosf(f), cv + ry * sinf(f));
            let atras = sinf(f) < 0.0; // meia orbita de tras: mais escura (profundidade)
            let c = if atras { CIANO_F } else if i > passos / 2 { CIANO } else { CIANO_M };
            g.cel(fb, roundf(u) as i32, roundf(v) as i32, c);
        }
        // ponta de seta no fim do arco
        let fe = ini + 2.2;
        let (eu, ev) = (cu + rx * cosf(fe), cv + ry * sinf(fe));
        let (tx, ty) = (-rx * sinf(fe), ry * cosf(fe));
        let n = sqrtf(tx * tx + ty * ty).max(1e-3);
        let (tx, ty) = (tx / n, ty / n);
        for (a, b) in [(-1.6f32, 1.3f32), (-1.6, -1.3), (-3.0, 2.0), (-3.0, -2.0)] {
            let (pu, pv) = (eu + tx * a - ty * b, ev + ty * a + tx * b);
            g.cel(fb, roundf(pu) as i32, roundf(pv) as i32, BRANCO);
        }
    }
}

/// Ouvindo: o som CHEGA ao ouvido: arcos ")" que vem de fora e se fecham na tampa da orelha.
pub fn ondas(g: &G, fb: &mut FrameBuf, t: f32, k: f32, cu: f32, cv: f32) {
    if k < 0.15 {
        return;
    }
    for i in 0..3 {
        let f = fr(t / 1000.0 + i as f32 / 3.0);
        let r = 3.0 + 17.0 * (1.0 - f); // de fora para dentro
        let c = if f < 0.3 { CIANO_F } else if f < 0.75 { CIANO_M } else { CIANO };
        let (u0, u1) = ((cu + r * 0.3) as i32 - 1, (cu + r + 1.0) as i32 + 1);
        for v in (cv - r) as i32..=(cv + r) as i32 {
            for u in u0..=u1 {
                let (dx, dy) = (u as f32 + 0.5 - cu, v as f32 + 0.5 - cv);
                let d = sqrtf(dx * dx + dy * dy);
                if (d - r).abs() < 0.75 && dx > 0.0 && dy.abs() < dx * 0.9 {
                    g.cel(fb, u, v, c);
                }
            }
        }
    }
}

/// Surpreso: tracinhos radiando da bolinha da antena.
pub fn sustos(g: &G, fb: &mut FrameBuf, t: f32, k: f32, cu: f32, cv: f32) {
    if k < 0.15 {
        return;
    }
    let pulso = 1.0 + 1.6 * (0.5 + 0.5 * sinf(t / 80.0));
    for ang in [160.0f32, 200.0, 20.0, -20.0] {
        let a = ang * 0.017453292;
        let (c0, s0) = (cosf(a), sinf(a));
        let p0 = (roundf(cu + 7.0 * c0) as i32, roundf(cv - 7.0 * s0) as i32);
        let p1 = (roundf(cu + (11.0 + pulso * 1.5) * c0) as i32, roundf(cv - (11.0 + pulso * 1.5) * s0) as i32);
        g.linha(fb, p0, p1, CIANO);
    }
}

fn estrela(g: &G, fb: &mut FrameBuf, u: i32, v: i32, tam: i32) {
    if tam <= 0 {
        g.cel(fb, u, v, CIANO_M);
        return;
    }
    for i in 1..=tam {
        let c = if i == tam { CIANO_M } else { CIANO };
        g.cel(fb, u + i, v, c);
        g.cel(fb, u - i, v, c);
        g.cel(fb, u, v + i, c);
        g.cel(fb, u, v - i, c);
    }
    if tam >= 3 {
        for (dx, dy) in [(1, 1), (-1, 1), (1, -1), (-1, -1)] {
            g.cel(fb, u + dx, v + dy, CIANO);
        }
    }
    g.cel(fb, u, v, BRANCO);
}

/// Sucesso: brilhos piscando em volta.
pub fn brilhos(fb: &mut FrameBuf, t: f32, k: f32) {
    if k < 0.15 {
        return;
    }
    let lista: [(i32, i32, i32, f32); 5] = [(102, 24, 6, 0.0), (20, 30, 3, 1.7), (111, 38, 3, 3.1), (14, 42, 1, 4.2), (89, 17, 1, 5.3)];
    for (u, v, base, ph) in lista {
        let s = 0.5 + 0.5 * sinf(t / 230.0 + ph);
        let tam = roundf(base as f32 * (0.35 + 0.65 * s)) as i32;
        if s > 0.12 {
            estrela(&G::FIXO, fb, u, v, tam);
        }
    }
}

/// Falando: tracinhos no alto e ondinhas ao lado da mao, no ritmo da fala.
pub fn fala(fb: &mut FrameBuf, t: f32, g: &G) {
    let on = (t / 180.0) as i32 % 2 == 0;
    let c = if on { CIANO } else { CIANO_M };
    g.linha(fb, (102, 32), (105, 28), c);
    g.linha(fb, (107, 28), (111, 26), c);
    for i in 0..2 {
        let f = fr(t / 700.0 + i as f32 * 0.5);
        let r = 3.0 + 6.0 * f;
        let cc = if f < 0.5 { CIANO } else { CIANO_F };
        for v in 76..=96 {
            for u in 106..=121 {
                let (dx, dy) = (u as f32 + 0.5 - 104.0, v as f32 + 0.5 - 86.0);
                let d = sqrtf(dx * dx + dy * dy);
                if (d - r).abs() < 0.7 && dx > 0.0 && dy.abs() < dx {
                    g.cel(fb, u, v, cc);
                }
            }
        }
    }
}

const INTERR: [u8; 11] = [
    0b0011100, 0b0110110, 0b1100011, 0b1100011, 0b0000011, 0b0000110, 0b0001100, 0b0001100, 0b0000000, 0b0001100, 0b0001100,
];

/// Confuso: "?" grande no ar: aparece crescendo, balanca como pendulo preso embaixo, flutua e brilha.
pub fn interrogacao(g: &G, fb: &mut FrameBuf, t: f32, k: f32) {
    if k < 0.15 {
        return;
    }
    let esc = if k < 0.6 { 1 } else { 2 };
    let bob = roundf(1.6 * sinf(t / 430.0)) as i32;
    let balanco = 2.6 * sinf(t / 520.0); // celulas de deslocamento no topo
    let brilho = 0.5 + 0.5 * sinf(t / 240.0);
    let (u0, v0) = (94i32, 8i32);
    for (j, linha) in INTERR.iter().enumerate() {
        let desl = roundf(balanco * (1.0 - j as f32 / 11.0)) as i32; // o topo balanca mais que a base
        for b in 0..7 {
            if linha >> (6 - b) & 1 == 1 {
                // cores: realce no canto superior esquerdo, sombra no inferior direito
                let borda_dir = b == 6 || (linha >> (5 - b)) & 1 == 0;
                let c = if j <= 1 && b <= 3 { if brilho > 0.5 { BRANCO } else { CIANO } } else if borda_dir || j >= 6 { CIANO_M } else { CIANO };
                for dv in 0..esc {
                    for du in 0..esc {
                        g.cel(fb, u0 + desl + b * esc + du, v0 + bob + j as i32 * esc + dv, c);
                    }
                }
            }
        }
    }
    // faiscas pequenas em volta
    let s = (t / 300.0) as i32 % 3;
    let pts = [(u0 - 3, v0 + 4), (u0 + 16, v0 + 2), (u0 + 8, v0 - 3)];
    let (pu, pv) = pts[s as usize];
    g.cel(fb, pu, pv + bob, CIANO_M);
}

/// Foco: brilho que varre as lentes logo depois do oculos subir.
pub fn brilho_lentes(g: &G, fb: &mut FrameBuf, t: f32) {
    let ph = t / 3600.0 - libm::floorf(t / 3600.0);
    if ph < 0.84 {
        return;
    }
    let s = (ph - 0.84) / 0.16;
    for lado in [-1.0f32, 1.0] {
        let cu = 67.0 + lado * 14.0 - 9.0 + 18.0 * s;
        for i in -3..=3 {
            g.cel(fb, roundf(cu) as i32 + i, 72 - i, BRANCO);
        }
        g.cel(fb, roundf(cu) as i32 + 1, 72, CIANO_M);
    }
}

/// Bateria fraca: icone piscando no canto.
pub fn bateria(fb: &mut FrameBuf, t: f32, k: f32) {
    if k < 0.15 {
        return;
    }
    let g = G::FIXO;
    let (u0, v0, u1, v1) = (101, 24, 116, 32);
    for u in u0..=u1 {
        g.cel(fb, u, v0, CINZA);
        g.cel(fb, u, v1, CINZA);
    }
    for v in v0..=v1 {
        g.cel(fb, u0, v, CINZA);
        g.cel(fb, u1, v, CINZA);
    }
    for v in v0 + 1..v1 {
        for u in u0 + 1..u1 {
            g.cel(fb, u, v, ESCURO);
        }
    }
    for v in 27..=29 {
        g.cel(fb, u1 + 1, v, CINZA);
        g.cel(fb, u1 + 2, v, CINZA);
    }
    // a carga cai aos poucos (3 -> 0 barras a cada 4,5 s) e fica vermelha no fim; nada pisca
    let p = t / 4500.0 - libm::floorf(t / 4500.0);
    let n = 3 - ((p * 4.0) as i32).min(3);
    let cor = if n <= 1 { rgb565(240, 80, 70) } else { CIANO };
    for i in 0..n {
        for v in v0 + 2..v1 - 1 {
            g.cel(fb, u0 + 2 + i * 4, v, cor);
            g.cel(fb, u0 + 3 + i * 4, v, cor);
        }
    }
}

const AMBAR: u16 = rgb565(255, 208, 64);
const AMBAR_D: u16 = rgb565(206, 140, 36);
const VIDRO: u16 = rgb565(120, 160, 182);
const TAMPA: u16 = rgb565(150, 170, 190);

/// Esperando: ampulheta em pixel art. A areia desce (6,5 s) e a ampulheta vira (0,45 s) em loop.
pub fn ampulheta(fb: &mut FrameBuf, t: f32, k: f32) {
    if k < 0.15 {
        return;
    }
    let g = G::FIXO;
    let (cu, cv) = (110.0f32, 26.0f32);
    let (alt, larg) = (11.0f32, 5.2f32); // meia-altura da camara e meia-largura maxima
    let ciclo = 6500.0f32;
    let giro = 450.0f32;
    let ph = t - libm::floorf(t / ciclo) * ciclo;
    let f = (ph / (ciclo - giro)).min(1.0);
    let s = if ph < ciclo - giro { 1.0 } else { cosf(3.14159 * (ph - (ciclo - giro)) / giro) };
    let linhas = alt - 0.5;
    let mapv = |lv: f32| roundf(cv + lv * s) as i32;
    let ci = roundf(cu) as i32;
    for lv in [-(alt + 1.0), alt + 1.0] {
        for du in -(larg as i32 + 1)..=(larg as i32 + 1) {
            g.cel(fb, ci + du, mapv(lv), TAMPA);
            g.cel(fb, ci + du, mapv(lv + if lv < 0.0 { 1.0 } else { -1.0 }), VIDRO);
        }
    }
    let n_lin = alt as i32;
    for lvi in -n_lin..=n_lin {
        let lv = lvi as f32;
        let hw = 0.6 + (larg - 0.6) * sqrtf(lv.abs() / alt);
        let vv = mapv(lv);
        let n = roundf(hw) as i32;
        for du in -n..=n {
            let borda = du.abs() == n;
            let sobe = if lvi < 0 { (-lvi) as f32 <= (1.0 - f) * linhas } else { (n_lin - lvi) as f32 <= f * linhas };
            let c = if borda {
                VIDRO
            } else if sobe {
                if du < 0 { AMBAR } else { AMBAR_D }
            } else {
                ESCURO
            };
            g.cel(fb, ci + du, vv, c);
        }
    }
    if f < 1.0 && ph < ciclo - giro {
        let fim = roundf(alt - f * linhas) as i32;
        for lvi in 0..=fim {
            g.cel(fb, ci, mapv(lvi as f32), AMBAR);
        }
    }
}

const Z: [u8; 5] = [0b11111, 0b00010, 0b00100, 0b01000, 0b11111];

/// Dormindo: "Z" em pixel art subindo e sumindo, tres em fila.
pub fn zzz(g: &G, fb: &mut FrameBuf, t: f32, k: f32) {
    if k < 0.15 {
        return;
    }
    for i in 0..3 {
        let f = fr(t / 2600.0 + i as f32 / 3.0);
        let esc = if f < 0.45 { 1 } else { 2 }; // cresce ao subir
        let u0 = 84 + (f * 20.0) as i32 + (2.0 * sinf(t / 500.0 + i as f32)) as i32;
        let v0 = 30 - (f * 26.0) as i32;
        let c = if f < 0.6 { CIANO } else if f < 0.85 { CIANO_M } else { CIANO_F };
        for (j, linha) in Z.iter().enumerate() {
            for b in 0..5 {
                if linha >> (4 - b) & 1 == 1 {
                    for dv in 0..esc {
                        for du in 0..esc {
                            g.cel(fb, u0 + b * esc + du, v0 + j as i32 * esc + dv, c);
                        }
                    }
                }
            }
        }
    }
}

const PELE: u16 = rgb565(226, 234, 243);
const PELE_S: u16 = rgb565(150, 168, 194);
const CONTORNO: u16 = rgb565(20, 34, 52);

fn ret(g: &G, fb: &mut FrameBuf, u0: i32, v0: i32, u1: i32, v1: i32, c: u16) {
    for v in v0..=v1 {
        for u in u0..=u1 {
            g.cel(fb, u, v, c);
        }
    }
}

/// Surpreso: o "pomo de adao" desce pela garganta a cada gole (a cada 1,5 s).
pub fn garganta(g: &G, fb: &mut FrameBuf, t: f32) {
    let p = fr(t / 1500.0);
    if p >= 0.22 {
        return;
    }
    let y = 96 + roundf(10.0 * p / 0.22) as i32;
    ret(g, fb, 62, y - 1, 66, y + 2, CONTORNO);
    ret(g, fb, 63, y, 65, y + 1, PELE);
    g.cel(fb, 63, y, BRANCO);
}
