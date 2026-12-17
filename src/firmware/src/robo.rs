//! Desenho do robo DeskMind em BUSTO (cabeca + ombros), vetor com anti-aliasing, guiado pelo `Avatar`.
//! Estilo da folha de referencia `robo-pixelado-4.jpeg`: capacete branco com costuras, visor preto,
//! olhos em anel ciano com pupila e brilho, orelhas com faixa ciano, antena com bolinha.
//!
//! Coordenadas locais: origem no centro da base do busto (tela x=120, y=240); y negativo = para cima.
//! O corpo passa por squash & stretch (escala em torno da base), respiracao e salto; a cabeca ainda gira
//! em torno do pescoco. As maos seguem alvos (IK de dois ossos): o cotovelo e calculado.

use libm::{cosf, sinf, sqrtf};

use crate::avatar::*;
use crate::display::FrameBuf;
use crate::vec::*;

const SAIDA: Cor = Cor(20, 34, 52);
const PRATA: Cor = Cor(226, 234, 243);
const SOMBRA: Cor = Cor(150, 168, 194);
const JUNTA: Cor = Cor(98, 114, 140);
const VISOR: Cor = Cor(8, 14, 24);
const CIANO: Cor = Cor(58, 232, 250);
const BRANCO: Cor = Cor(255, 255, 255);
const AMARELO: Cor = Cor(255, 208, 64);
const VERM: Cor = Cor(240, 80, 70);
const AZUL: Cor = Cor(90, 160, 255);
const PRETO: Cor = Cor(0, 0, 0);

const GR: f32 = 0.017453292;
/// Escala geral do busto (1.0 = preenche a tela). Menor = robo "mais atras", com folga em volta.
pub const ESCALA: f32 = 0.82;
const OX: f32 = 120.0;
const OY: f32 = 240.0;

struct Cx {
    ox: f32,
    oy: f32,
    sx: f32,
    sy: f32,
    hx: f32,
    hy: f32,
    rot: f32,
}

impl Cx {
    fn p(&self, x: f32, y: f32) -> (f32, f32) {
        (self.ox + x * self.sx, self.oy + y * self.sy)
    }
    /// Ponto do quadro (u,v) na tela com a transformacao atual do boneco (usa os mesmos parametros do sprite).
    fn s(&self, u: f32, v: f32) -> (f32, f32) {
        let (qx, qy) = (2.0 * u - 8.0, 2.0 * v);
        let (px, py) = (120.0f32, 215.0f32);
        let (dx, dy) = ((qx - px) * ESCALA * self.sx, (qy - py) * ESCALA * self.sy);
        let (cs, sn) = (cosf(self.rot), sinf(self.rot));
        (px + dx * cs - dy * sn + self.ox - OX + self.hx, py + dx * sn + dy * cs + self.oy - OY + self.hy * 0.5 + 25.0 * (1.0 - ESCALA))
    }
    /// Ponto na cabeca (relativo ao centro da cabeca), girando em torno do pescoco.
    fn c(&self, x: f32, y: f32) -> (f32, f32) {
        let (nx, ny) = (0.0, -58.0);
        let (lx, ly) = (self.hx + x, -128.0 + self.hy + y);
        let (dx, dy) = (lx - nx, ly - ny);
        let (cs, sn) = (cosf(self.rot), sinf(self.rot));
        self.p(nx + dx * cs - dy * sn, ny + dx * sn + dy * cs)
    }
}

fn corpo(fb: &mut FrameBuf, c: (f32, f32), hw: f32, hh: f32, r: f32, rot: f32, cor: Cor) {
    rrect(fb, c.0, c.1, hw + 3.0, hh + 3.0, r + 3.0, rot, SAIDA, 1.0);
    rrect(fb, c.0, c.1, hw, hh, r, rot, cor, 1.0);
}

/// Braco de dois ossos com IK: a mao vai ao alvo e o cotovelo cai para fora/baixo.
fn braco(fb: &mut FrameBuf, cx: &Cx, lado: f32, alvo: (f32, f32), fecha: bool) -> (f32, f32) {
    let (l1, l2) = (46.0, 50.0);
    let s = cx.p(lado * 68.0, -30.0);
    let h = cx.p(alvo.0, alvo.1);
    let (dx, dy) = (h.0 - s.0, h.1 - s.1);
    let d = sqrtf(dx * dx + dy * dy).clamp(14.0, l1 + l2 - 1.0);
    let (ux, uy) = (dx / sqrtf(dx * dx + dy * dy).max(1e-3), dy / sqrtf(dx * dx + dy * dy).max(1e-3));
    let a = (l1 * l1 - l2 * l2 + d * d) / (2.0 * d);
    let hh = sqrtf((l1 * l1 - a * a).max(0.0));
    let base = (s.0 + ux * a, s.1 + uy * a);
    let (e1, e2) = ((base.0 - uy * hh, base.1 + ux * hh), (base.0 + uy * hh, base.1 - ux * hh));
    let e = if e1.1 > e2.1 { e1 } else { e2 }; // cotovelo para baixo
    let m = (s.0 + ux * d, s.1 + uy * d);
    capsula(fb, s.0, s.1, e.0, e.1, 14.5, SAIDA, 1.0);
    capsula(fb, e.0, e.1, m.0, m.1, 12.5, SAIDA, 1.0);
    capsula(fb, s.0, s.1, e.0, e.1, 11.5, PRATA, 1.0);
    capsula(fb, e.0, e.1, m.0, m.1, 9.6, PRATA, 1.0);
    circulo(fb, e.0, e.1, 8.0, SAIDA, 1.0);
    circulo(fb, e.0, e.1, 6.0, JUNTA, 1.0);
    // mao em punho (dedos) ; polegar para cima quando `fecha`
    corpo(fb, m, 11.0, 11.5, 7.0, 0.0, PRATA);
    for k in [-4.0f32, 0.0, 4.0] {
        capsula(fb, m.0 + k, m.1 + 1.0, m.0 + k, m.1 + 9.0, 0.9, SOMBRA, 0.9);
    }
    if fecha {
        capsula(fb, m.0 - lado * 7.0, m.1 - 6.0, m.0 - lado * 5.0, m.1 - 19.0, 4.0, SAIDA, 1.0);
        capsula(fb, m.0 - lado * 7.0, m.1 - 6.0, m.0 - lado * 5.0, m.1 - 19.0, 2.4, PRATA, 1.0);
    }
    m
}

/// Quadro (sprite da folha de referencia) que representa a pose atual.
fn quadro_de(s: State, av: &Avatar) -> usize {
    if av.sonolento && (av.mask >> BAT) & 1 == 1 {
        return 7; // bateria fraca (antena caida, icone, suor)
    }
    if av.foco {
        return 8;
    }
    match s {
        State::Idle | State::Waiting => 0,
        State::Listening => 1,
        State::Thinking => 2,
        State::Understood | State::Shock => 3,
        State::Success | State::Happy => 4,
        State::Responding => 5,
        State::Error => 6,
        State::Searching => 8,
        State::Sleepy => 0, // neutro de olhos fechados (ver `abre`)
    }
}

#[inline]
fn janela(x: f32, c: f32, h: f32) -> f32 {
    let d = ((x - c).abs() / h).min(1.0);
    let k = cosf(d * 1.5708);
    k * k
}

/// Fase (0..1) do ciclo do oculos (3,6 s): desce pelo nariz, a mao sobe, empurra, recua.
pub fn fase_oculos(t: f32) -> f32 {
    fr_t(t / 3600.0)
}

/// Deslizar do oculos (em celulas): desce devagar; a mao o empurra para cima em 0,80-0,85.
pub fn desliza(t: f32) -> f32 {
    let ph = fase_oculos(t);
    if ph < 0.72 {
        1.8 * ph / 0.72
    } else if ph < 0.80 {
        1.8
    } else if ph < 0.85 {
        1.8 - 2.4 * (ph - 0.80) / 0.05
    } else {
        -0.6 * (1.0 - (ph - 0.85) / 0.15)
    }
}

#[inline]
fn fr_t(x: f32) -> f32 {
    x - libm::floorf(x)
}

/// Peca articulada: camada `id` com o pivo em (x,y) (coords do quadro) e giro absoluto `ang` (rad).
#[derive(Clone, Copy)]
struct Art {
    id: usize,
    x: f32,
    y: f32,
    ang: f32,
}

/// Camadas de mao ativas (de CIMA para BAIXO), ate 6: sao testadas nessa ordem em cada pixel.
struct Rig {
    n: usize,
    a: [Art; 6],
}

#[inline]
fn repouso(id: usize) -> (f32, f32) {
    let c = &crate::quadros::CAMADAS[id];
    (c.x0 as f32 + c.px, c.y0 as f32 + c.py)
}

/// Articulacao: o pivo do filho acompanha o giro do pai (junta), e o filho ainda gira `rel` por conta propria.
fn filho(pai: Art, id: usize, rel: f32, extra: (f32, f32)) -> Art {
    let (r, p) = (repouso(id), repouso(pai.id));
    let (dx, dy) = (r.0 - p.0, r.1 - p.1);
    let (cs, sn) = (cosf(pai.ang), sinf(pai.ang));
    Art { id, x: pai.x + cs * dx - sn * dy + extra.0, y: pai.y + sn * dx + cs * dy + extra.1, ang: pai.ang + rel }
}

impl Rig {
    fn vazio() -> Rig {
        Rig { n: 0, a: [Art { id: 0, x: 0.0, y: 0.0, ang: 0.0 }; 6] }
    }
    fn poe(&mut self, a: Art) {
        if self.n < 6 {
            self.a[self.n] = a;
            self.n += 1;
        }
    }

    /// Monta as maos articuladas do quadro `k` no instante `t`. Ordem de empilhamento: dedos/polegar > mao > antebraco.
    fn novo(k: usize, t: f32, ajusta: bool) -> Rig {
        let mut g = Rig::vazio();
        if ajusta {
            g.oculos(k, t);
        }
        match k {
            2 => {
                // coca o queixo em rajadas com pausas: o pulso gira, o antebraco acompanha de leve e os dedos "tamborilam"
                let gate = (1.6 * sinf(t / 1300.0) + 0.5).clamp(0.0, 1.0);
                let w = t / 105.0;
                let (rx, ry) = repouso(0);
                let ante = Art { id: 0, x: rx, y: ry, ang: 0.035 * sinf(w + 0.9) * gate };
                let mao = filho(ante, 1, 0.15 * sinf(w) * gate, (0.0, 0.0));
                let dedos = filho(mao, 2, 0.30 * sinf(w + 1.2) * gate + 0.10 * sinf(t / 260.0) * (1.0 - gate) + 0.06, (0.0, 0.0));
                g.poe(dedos);
                g.poe(mao);
                g.poe(ante);
            }
            4 => {
                // joinha: duas bombeadas (antebraco inclina, punho sobe e gira) e o polegar balanca; depois pausa
                let p = fr_t(t / 2400.0);
                let w = if p < 0.5 { sinf(6.28318 * p / 0.25) } else { 0.0 };
                let wp = w.max(0.0);
                let gp = if p < 0.5 { 1.0 } else { (1.0 - (p - 0.5) / 0.12).clamp(0.0, 1.0) };
                let (rx, ry) = repouso(3);
                let ante = Art { id: 3, x: rx, y: ry, ang: 0.045 * wp + 0.02 * sinf(t / 900.0) };
                let punho = filho(ante, 4, 0.10 * w, (0.0, -1.2 * wp));
                let poleg = filho(punho, 5, 0.28 * sinf(t / 95.0) * gp, (0.0, 0.0));
                g.poe(poleg);
                g.poe(punho);
                g.poe(ante);
            }
            _ => {}
        }
        g
    }

    /// Mao que arruma o oculos: sobe inclinada pela direita, o indicador empurra a ponte e a mao recua (junto com `desliza`).
    fn oculos(&mut self, k: usize, t: f32) {
        let ph = fase_oculos(t);
        let q = if ph < 0.72 {
            0.0
        } else if ph < 0.80 {
            (ph - 0.72) / 0.08
        } else if ph < 0.88 {
            1.0
        } else if ph < 0.96 {
            1.0 - (ph - 0.88) / 0.08
        } else {
            0.0
        };
        if q <= 0.02 {
            return;
        }
        let e = q * q * (3.0 - 2.0 * q);
        let env = if (0.80..0.86).contains(&ph) { sinf(3.14159 * (ph - 0.80) / 0.06) } else { 0.0 };
        let (tx, ty) = if k == 8 { (67.0, 77.0) } else { (64.0, 64.0) };
        // cotovelo (pivo do antebraco) tal que a ponta do indicador fique em (tx,ty) com os angulos em zero
        let (ex, ey) = (tx + 2.0 + (1.0 - e) * 16.0, ty + 43.0 + (1.0 - e) * 40.0 - 2.0 * env);
        let ante = Art { id: 6, x: ex, y: ey, ang: 0.28 * (1.0 - e) };
        let mao = filho(ante, 7, -0.10 * (1.0 - e) + 0.05 * env, (0.0, 0.0));
        let dedo = filho(mao, 8, 0.18 * env - 0.06 * (1.0 - e), (0.0, 0.0));
        self.poe(dedo);
        self.poe(mao);
        self.poe(ante);
    }
}

/// Pixel de uma camada articulada em (u,v), ou `None` se transparente.
#[inline]
fn sobrepoe(a: &Art, u: i32, v: i32) -> Option<u16> {
    let c = &crate::quadros::CAMADAS[a.id];
    let (px, py) = (u as f32 + 0.5 - a.x, v as f32 + 0.5 - a.y);
    let (cs, sn) = (cosf(a.ang), sinf(a.ang));
    let (lx, ly) = (cs * px + sn * py, -sn * px + cs * py);
    crate::quadros::camada_px(a.id, libm::floorf(lx + c.px) as i32, libm::floorf(ly + c.py) as i32)
}

#[inline]
fn mao_sobre(rig: &Rig, u: i32, v: i32) -> Option<u16> {
    for i in 0..rig.n {
        if let Some(c) = sobrepoe(&rig.a[i], u, v) {
            return Some(c);
        }
    }
    None
}

/// Deformacao local da CABECA: o oculos desliza (quadro 8).
#[inline]
fn deforma_cab(k: usize, u: i32, v: i32, tt: f32) -> (i32, i32) {
    if k == 8 {
        let w = janela(u as f32, 67.0, 31.0) * janela(v as f32, 74.0, 10.0);
        (u, v - libm::roundf(desliza(tt) * w) as i32)
    } else {
        (u, v)
    }
}

/// Deformacao local do CORPO: a garganta desce ao engolir (quadro 3, a cada 1,5 s).
#[inline]
fn deforma_corpo(k: usize, u: i32, v: i32, tt: f32) -> (i32, i32) {
    if k == 3 {
        let p = fr_t(tt / 1500.0);
        let s = if p < 0.22 { sinf(3.14159 * p / 0.22) } else { 0.0 };
        let w1 = janela(u as f32, 64.0, 14.0) * janela(v as f32, 103.0, 9.0);
        (u, v - libm::roundf(2.4 * s * w1) as i32)
    } else {
        (u, v)
    }
}

/// Abertura da boca (1 = como no quadro): falando (quadro 5) e engolindo (quadro 3: fecha na hora e reabre depois).
fn boca_de(k: usize, av: &Avatar, t: f32) -> f32 {
    match k {
        5 if av.talking => 0.3 + 0.7 * av.m[BOCA].x.clamp(0.0, 1.0),
        3 => {
            let p = fr_t(t / 1500.0);
            let env = if p < 0.05 {
                p / 0.05
            } else if p < 0.26 {
                1.0
            } else if p < 0.36 {
                1.0 - (p - 0.26) / 0.10
            } else {
                0.0
            };
            1.0 - 0.88 * env
        }
        _ => 1.0,
    }
}

/// Caixa da boca do quadro: (u0, u1, linha de cima, linha de baixo).
fn boca_caixa(k: usize) -> Option<(i32, i32, i32, i32)> {
    match k {
        3 => Some((54, 74, 77, 88)),
        5 => Some((54, 77, 77, 88)),
        _ => None,
    }
}

/// Pixel do quadro `k` em camadas: maos (coords do corpo) > cabeca (coords da cabeca, com rosto) > corpo.
/// `(u,v)` = coords da cabeca; `(ub,vb)` = coords do corpo; cada uma vem da sua propria transformacao.
#[inline]
fn amostra(k: usize, u: i32, v: i32, ub: i32, vb: i32, abre: f32, gx: i32, gy: i32, boca: f32, tt: f32, rig: &Rig) -> u16 {
    use crate::quadros::*;
    if let Some(c) = mao_sobre(rig, ub, vb) {
        return c;
    }
    let (mut u, mut v) = deforma_cab(k, u, v, tt);
    if cab(k, u, v) {
        let (ui, vi) = (u, v);
        // boca: abre/fecha dentro do proprio quadro (comprime para o labio de cima; o resto vem da placa limpa)
        if let Some((u0, u1, top, bot)) = boca_caixa(k) {
            if boca < 0.97 && u >= u0 && u <= u1 && v >= top && v <= bot + 1 {
                let nv = top as f32 + (v - top) as f32 / boca.max(0.10);
                if nv > bot as f32 {
                    return px_placa(k, u as usize, v as usize);
                }
                v = nv as i32;
            }
        }
        if abre < 0.97 || gx != 0 || gy != 0 {
            if let Some(o) = olhos(k) {
                for e in o.iter() {
                    if u >= e.0 - 5 && u <= e.2 + 5 && v >= e.1 - 5 && v <= e.3 + 5 {
                        // o olhar desloca o CONTEUDO do olho dentro do visor
                        let (u2, v2) = (u - gx, v - gy);
                        if u2 < e.0 || u2 > e.2 || v2 < e.1 || v2 > e.3 {
                            return px_placa(k, ui as usize, vi as usize);
                        }
                        u = u2;
                        v = v2;
                        if abre < 0.97 {
                            let cy = (e.1 + e.3) as f32 * 0.5;
                            let nv = cy + (v as f32 - cy) / abre.max(0.06);
                            if nv < (e.1 - 1) as f32 || nv > (e.3 + 1) as f32 {
                                return px_placa(k, ui as usize, vi as usize); // visor limpo atras do olho
                            }
                            v = nv as i32;
                        }
                        break;
                    }
                }
            }
        }
        return px(k, u as usize, v as usize);
    }
    // corpo (tronco, ombros, bracos); as 4 linhas acima do corte repetem a linha do pescoco, para a cabeca poder subir sem abrir um buraco
    let (ub, mut vb) = deforma_corpo(k, ub, vb, tt);
    let corte = CORTE[k];
    if ub < 0 || ub >= QW as i32 || vb < 0 || vb >= QH as i32 {
        return crate::display::BG;
    }
    if vb < corte {
        if vb < corte - 4 {
            return crate::display::BG;
        }
        vb = corte;
    }
    px(k, ub as usize, vb as usize)
}

/// Ruido deterministico em [0,1) por celula do quadro.
#[inline]
fn hash(u: i32, v: i32) -> f32 {
    let mut x = (u as u32).wrapping_mul(0x9E37_79B1) ^ (v as u32).wrapping_mul(0x85EB_CA6B);
    x ^= x >> 15;
    x = x.wrapping_mul(0x2C1B_3C6D);
    x ^= x >> 12;
    (x & 0xFFFF) as f32 / 65536.0
}

/// Amostragem suave dos sprites: `true` = bilinear "nitido" (borda entre dois pixels do sprite vira ~1 px de tela; largura uniforme).
/// `false` = vizinho mais proximo (mais barato). Custo no ESP32 ainda nao medido.
const SUAVE: bool = false;
/// Pixels de tela por pixel do sprite (2 * ESCALA, sem squash).
const NITIDEZ: f32 = 2.0 * ESCALA;

#[inline]
fn mistura(a: u16, b: u16, w: f32) -> u16 {
    if w <= 0.0 || a == b {
        return a;
    }
    if w >= 1.0 {
        return b;
    }
    let ch = |sh: u32, bits: u32| -> u16 {
        let m = (1u32 << bits) - 1;
        let (x, y) = (((a as u32 >> sh) & m) as f32, ((b as u32 >> sh) & m) as f32);
        libm::roundf(x + (y - x) * w) as u16
    };
    (ch(11, 5) << 11) | (ch(5, 6) << 5) | ch(0, 5)
}

#[inline]
fn nitido(f: f32) -> f32 {
    ((f - 0.5) * NITIDEZ + 0.5).clamp(0.0, 1.0)
}

/// Pixel do quadro em (uf,vf) (cabeca) e (ubf,vbf) (corpo), em coordenadas fracionarias, com deslocamento `(dx,dy)` da transicao.
#[inline]
fn suave(k: usize, uf: f32, vf: f32, ubf: f32, vbf: f32, dx: i32, dy: i32, abre: f32, gx: i32, gy: i32, boca: f32, t: f32, rig: &Rig) -> u16 {
    let (pu, pv, pub_, pvb) = (uf - 0.5, vf - 0.5, ubf - 0.5, vbf - 0.5);
    let (iu, iv) = (libm::floorf(pu) as i32, libm::floorf(pv) as i32);
    let (ib, jb) = (libm::floorf(pub_) as i32, libm::floorf(pvb) as i32);
    let (wx, wy) = if SUAVE { (nitido(pu - iu as f32), nitido(pv - iv as f32)) } else { (0.0, 0.0) };
    let s = |du: i32, dv: i32| amostra(k, iu + du - dx, iv + dv - dy, ib + du - dx, jb + dv - dy, abre, gx, gy, boca, t, rig);
    let c00 = s(0, 0);
    if wx <= 0.0 && wy <= 0.0 {
        return c00;
    }
    let top = if wx > 0.0 { mistura(c00, s(1, 0), wx) } else { c00 };
    if wy <= 0.0 {
        return top;
    }
    let c01 = s(0, 1);
    let bot = if wx > 0.0 { mistura(c01, s(1, 1), wx) } else { c01 };
    mistura(top, bot, wy)
}

pub fn desenha(fb: &mut FrameBuf, av: &Avatar, now: u64) {
    let t = now as f32;
    let m = &av.m;
    let kresp = if av.state == State::Idle || av.state == State::Sleepy { 1.0 } else { 0.45 };
    let resp = sinf(t / 200.0) * kresp;
    let tre = if av.tremor > 0.0 { av.tremor * sinf(t / 18.0) } else { 0.0 };
    let cx = Cx {
        ox: OX + av.extra_dx as f32 + tre,
        oy: OY + av.extra_dy as f32 - av.salto + av.sobe.x,
        sx: m[SX].x * (1.0 - 0.015 * resp),
        sy: m[SY].x * (1.0 + 0.02 * resp),
        hx: m[HX].x,
        hy: m[HY].x + resp * 2.5,
        rot: m[ROT].x * GR * 0.8,
    };
    // ---- sprite da referencia com transformacao por mola (squash/stretch, giro, deslocamento) ----
    // direto: q = tela sem transformar (q = 2u-8, 2v); direto D = piv + R S (q - piv) + tr
    let piv = (120.0f32, 215.0f32);
    let (cs, sn) = (cosf(cx.rot), sinf(cx.rot));
    let tr = (cx.ox - OX + cx.hx, cx.oy - OY + cx.hy * 0.5 + 25.0 * (1.0 - ESCALA)); // base ancorada na borda de baixo
    let (isx, isy) = (1.0 / (cx.sx * ESCALA), 1.0 / (cx.sy * ESCALA));
    // corpo: transformacao amortecida (a cabeca balanca e gira mais; o tronco so respira e acompanha de leve)
    let (csb, snb) = (cosf(cx.rot * 0.3), sinf(cx.rot * 0.3));
    let (isxb, isyb) = (1.0 / ((1.0 + (cx.sx - 1.0) * 0.5) * ESCALA), 1.0 / ((1.0 + (cx.sy - 1.0) * 0.5) * ESCALA));
    let trb = (cx.ox - OX + cx.hx * 0.3, cx.oy - OY + cx.hy * 0.15 + 25.0 * (1.0 - ESCALA));
    let k1 = quadro_de(av.state, av);
    let k0 = quadro_de(av.de, av);
    // transicao por MOVIMENTO DE PIXELS (320 ms): onda da esquerda para a direita; cada pixel se solta do quadro
    // antigo, desloca (acima, para os lados) e se reagrupa ja no quadro novo.
    const TR_MS: f32 = 320.0;
    let fase = if av.varre_t0 != 0 && k0 != k1 { now.saturating_sub(av.varre_t0) as f32 } else { TR_MS + 1.0 };
    let em_trans = fase <= TR_MS;
    let p_tr = (fase / TR_MS).min(1.0);
    let (gx, gy) = (libm::roundf(av.gx.x) as i32, libm::roundf(av.gy.x) as i32);
    let abre = if av.state == State::Sleepy && !av.sonolento { 0.1 } else { m[OLHO].x.clamp(0.0, 1.0) };
    let boca1 = boca_de(k1, av, t);
    let boca0 = boca_de(k0, av, t);
    let base = k1;
    let oc = av.pr[OCULOS].x > 0.5;
    let rig1 = Rig::novo(k1, t, k1 == 8 || oc);
    let rig0 = if em_trans { Rig::novo(k0, t, k0 == 8 || oc) } else { Rig::vazio() };
    for y in 0..240usize {
        let dy = y as f32 - tr.1 - piv.1;
        let row = &mut fb.px[y * 240..y * 240 + 240];
        for (x, o) in row.iter_mut().enumerate() {
            let dx = x as f32 - tr.0 - piv.0;
            // inversa: R^-1 depois S^-1
            let qx = piv.0 + (dx * cs + dy * sn) * isx;
            let qy = piv.1 + (-dx * sn + dy * cs) * isy;
            let (ufl, vfl) = ((qx + 8.0) * 0.5, qy * 0.5);
            let u = ufl as i32;
            let v = vfl as i32;
            let (dxb, dyb) = (x as f32 - trb.0 - piv.0, y as f32 - trb.1 - piv.1);
            let qxb = piv.0 + (dxb * csb + dyb * snb) * isxb;
            let qyb = piv.1 + (-dxb * snb + dyb * csb) * isyb;
            let (ubfl, vbfl) = ((qxb + 8.0) * 0.5, qyb * 0.5);
            let ub = ubfl as i32;
            let vb = vbfl as i32;
            if (qx < -8.0 || qy < 0.0) && (qxb < -8.0 || qyb < 0.0) {
                *o = crate::display::BG;
                continue;
            }
            *o = if em_trans {
                let h = hash(u, v);
                let g = (u as f32 / 128.0) * 0.75 + h * 0.25; // frente da onda: esquerda -> direita, com ruido
                let l = ((p_tr - 0.5 * g) / 0.5).clamp(0.0, 1.0);
                let amp = 5.0 * sinf(3.14159 * l);
                // linhas inteiras deslizam de lado (coerente, como pixel art) e alguns pixels sobem
                let hl = hash(v, 7);
                let hs = hash(u / 2 + 11, v / 2);
                let (dx, dy) = (libm::roundf((hl - 0.5) * 2.0 * amp) as i32, libm::roundf(-hs * amp * 0.6) as i32);
                if l < 0.5 {
                    suave(k0, ufl, vfl, ubfl, vbfl, dx, dy, 1.0, 0, 0, boca0, t, &rig0)
                } else {
                    suave(base, ufl, vfl, ubfl, vbfl, dx, dy, abre, gx, gy, boca1, t, &rig1)
                }
            } else {
                suave(base, ufl, vfl, ubfl, vbfl, 0, 0, abre, gx, gy, boca1, t, &rig1)
            };
        }
    }
    let _ = (resp, tre);
    let mao_e = (cx.ox - 70.0, 190.0);
    let mao_d = (cx.ox + 70.0, 190.0);
    efeitos(fb, av, &cx, now);
    props(fb, av, &cx, mao_e, mao_d, now);
}

/// Efeitos em pixel art separados do boneco (ver `fx.rs`).
fn efeitos(fb: &mut FrameBuf, av: &Avatar, cx: &Cx, now: u64) {
    use crate::fx::{self, G};
    let t = now as f32;
    let pr = &av.pr;
    // deslocamento do boneco num ponto ancora (cabeca): posicao transformada - posicao parada
    let segue = |u: f32, v: f32| {
        let (a, b) = cx.s(u, v);
        let (c, d) = G::fixo(u, v);
        G { dx: a - c, dy: b - d }
    };
    fx::engrenagens(fb, t, pr[GEAR].x);
    fx::orbita(&segue(66.0, 8.0), fb, t, pr[GEAR].x, 66.0, 8.0);
    fx::ondas(&segue(108.5, 65.0), fb, t, pr[ONDAS].x, 108.5, 65.0); // centro: tampa da orelha direita
    fx::ampulheta(fb, t, pr[HOURG].x);
    if av.state == State::Shock {
        fx::sustos(&segue(66.0, 8.0), fb, t, 1.0, 66.0, 8.0);
    }
    fx::brilhos(fb, t, pr[FAISCA].x);
    if av.state == State::Responding && av.talking {
        fx::fala(fb, t, &segue(100.0, 60.0));
    }
    fx::interrogacao(&segue(100.0, 20.0), fb, t, pr[INTERR].x);
    fx::bateria(fb, t, pr[BAT].x);
    if quadro_de(av.state, av) == 8 {
        fx::brilho_lentes(&segue(67.0, 74.0), fb, t);
    }
    if av.state == State::Shock {
        fx::garganta(&segue(64.0, 100.0), fb, t);
    }
    fx::zzz(&segue(84.0, 30.0), fb, t, pr[ZZZ].x);
}

fn props(fb: &mut FrameBuf, av: &Avatar, cx: &Cx, mao_e: (f32, f32), mao_d: (f32, f32), now: u64) {
    let t = now as f32;
    let pr = &av.pr;
    let h = |x: f32, y: f32| cx.c(x, y);
    let a = 0.0 * pr[GEAR].x; // ja desenhado no quadro de referencia
    if a > 0.01 {
        // engrenagens grandes e pequena no canto + setas girando sobre a antena
        let rot = t / 520.0;
        for (gx, gy, rg, sgn) in [(194.0f32, 52.0f32, 12.0f32, 1.0f32), (208.0, 78.0, 8.0, -1.0)] {
            for i in 0..8 {
                let an = rot * sgn * (12.0 / rg) + i as f32 * 0.7854;
                capsula(fb, gx + rg * cosf(an), gy + rg * sinf(an), gx + (rg + 4.5) * cosf(an), gy + (rg + 4.5) * sinf(an), 3.0, JUNTA, a);
            }
            circulo(fb, gx, gy, rg + 1.0, JUNTA, a);
            circulo(fb, gx, gy, rg * 0.38, Cor(30, 21, 27), a);
        }
        let ap = h(0.0, -92.0);
        arco(fb, ap.0, ap.1, 22.0, t / 4.0, t / 4.0 + 130.0, 2.4, CIANO, a * 0.9);
        arco(fb, ap.0, ap.1, 22.0, t / 4.0 + 180.0, t / 4.0 + 310.0, 2.4, CIANO, a * 0.9);
    }
    let a = 0.0 * pr[BULB].x; // sem lampada
    if a > 0.01 {
        let (bx, by) = (192.0, 52.0 - 4.0 * a);
        let pisca = if (now / 200) % 2 == 0 { 1.0 } else { 0.85 };
        circulo(fb, bx, by, 24.0, AMARELO, 0.18 * a * pisca);
        circulo(fb, bx, by, 14.0, SAIDA, a);
        circulo(fb, bx, by, 12.0, AMARELO, a * pisca);
        circulo(fb, bx - 4.0, by - 4.0, 3.4, BRANCO, 0.7 * a);
        rrect(fb, bx, by + 15.0, 5.5, 3.5, 1.5, 0.0, JUNTA, a);
        for i in 0..5 {
            let an = -2.2 + i as f32 * 0.55;
            capsula(fb, bx + 18.0 * cosf(an), by + 18.0 * sinf(an), bx + 24.0 * cosf(an), by + 24.0 * sinf(an), 1.4, AMARELO, a * pisca);
        }
    }
    let a = 0.0 * pr[HOURG].x; // ampulheta agora em fx.rs
    if a > 0.01 {
        let (hx, hy) = (196.0, 66.0);
        rrect(fb, hx, hy - 19.0, 12.0, 2.8, 1.5, 0.0, CIANO, a);
        rrect(fb, hx, hy + 19.0, 12.0, 2.8, 1.5, 0.0, CIANO, a);
        let fase = fr(t / 3000.0);
        for k in 0..8 {
            let u = k as f32 / 7.0;
            let w_sup = 9.0 * (1.0 - u);
            let w_inf = 9.0 * u;
            if u <= 1.0 - fase {
                capsula(fb, hx - w_sup, hy - 16.0 + 15.0 * u, hx + w_sup, hy - 16.0 + 15.0 * u, 1.0, AMARELO, a * 0.9);
            }
            if u <= fase {
                capsula(fb, hx - w_inf, hy + 1.0 + 15.0 * u, hx + w_inf, hy + 1.0 + 15.0 * u, 1.0, AMARELO, a * 0.9);
            }
        }
        for (sx, sy) in [(-1.0f32, -1.0f32), (1.0, -1.0), (-1.0, 1.0), (1.0, 1.0)] {
            capsula(fb, hx + sx * 9.0, hy + sy * 17.0, hx, hy, 1.2, BRANCO, 0.45 * a);
        }
    }
    let a = 0.0 * pr[LUPA].x;
    if a > 0.01 {
        let (lx, ly) = (mao_d.0 + 14.0 + 3.0 * sinf(t / 230.0), mao_d.1 - 16.0 + 3.0 * cosf(t / 230.0));
        capsula(fb, mao_d.0, mao_d.1, lx, ly, 4.0, SAIDA, a);
        circulo(fb, lx + 7.0, ly - 7.0, 25.0, SAIDA, a);
        circulo(fb, lx + 7.0, ly - 7.0, 21.5, Cor(170, 230, 245), a * 0.8);
        circulo(fb, lx - 1.0, ly - 15.0, 4.0, BRANCO, a * 0.9);
    }
    let a = 0.0 * pr[INTERR].x; // ja desenhado no quadro de referencia
    if a > 0.01 {
        let q = av.m[INTY].x;
        let (qx, qy) = (184.0, 40.0 + q * 0.6);
        arco(fb, qx, qy, 10.0, 190.0, 380.0, 4.6, CIANO, a);
        capsula(fb, qx + 10.0, qy, qx, qy + 13.0, 2.3, CIANO, a);
        circulo(fb, qx, qy + 22.0, 3.1, CIANO, a);
    }
    let a = 0.0 * pr[FAISCA].x;
    if a > 0.01 {
        for i in 0..7 {
            let ph = fr((t / 1400.0) + i as f32 * 0.143);
            let x = 40.0 + (i as f32 * 53.0) % 160.0 + 8.0 * sinf(t / 300.0 + i as f32);
            let y = 150.0 - 130.0 * ph;
            let k = a * (1.0 - ph) * (0.6 + 0.4 * sinf(t / 90.0 + i as f32 * 2.0));
            if i % 2 == 0 {
                brilho(fb, x, y, 8.0, if i % 4 == 0 { AMARELO } else { CIANO }, k);
            } else {
                circulo(fb, x, y, 2.6, CIANO, k);
            }
        }
    }
    let a = 0.0 * pr[ONDAS].x; // ja desenhado no quadro de referencia
    if a > 0.01 {
        let c = h(88.0, 6.0);
        for i in 0..3 {
            let f = fr((t / 900.0) + i as f32 / 3.0);
            arco(fb, c.0, c.1, 14.0 + 38.0 * f, -45.0, 45.0, 3.4, CIANO, a * (1.0 - f));
        }
    }
    let a = pr[OCULOS].x;
    if a > 0.01 {
        let yy = 240.0 - 116.0 * ESCALA - 12.0 * (1.0 - a) + cx.oy - OY + cx.hy * 0.5 + desliza(t) * 2.0 * ESCALA;
        for lado in [-1.0f32, 1.0] {
            let p = (cx.ox + lado * 32.0 * ESCALA + cx.hx, yy);
            rrect(fb, p.0, p.1, 27.0 * ESCALA, 22.0 * ESCALA, 10.0, cx.rot, Cor(210, 220, 235), a);
            rrect(fb, p.0, p.1, 24.5 * ESCALA, 19.5 * ESCALA, 8.5, cx.rot, Cor(4, 4, 8), a);
            capsula(fb, p.0 - 14.0, p.1 - 8.0, p.0 - 6.0, p.1 - 14.0, 2.0, BRANCO, a * 0.7);
        }
        capsula(fb, cx.ox - 6.0 + cx.hx, yy - 2.0, cx.ox + 6.0 + cx.hx, yy - 2.0, 2.4, Cor(210, 220, 235), a);
        let ph = fr_t(t / 3600.0);
        if ph > 0.84 {
            let s = (ph - 0.84) / 0.16; // brilho varrendo as lentes logo depois de ajustar
            for lado in [-1.0f32, 1.0] {
                let x = cx.ox + lado * 32.0 * ESCALA + cx.hx - 18.0 + 36.0 * s;
                capsula(fb, x - 4.0, yy + 8.0, x + 4.0, yy - 8.0, 2.0, BRANCO, a * (1.0 - (s - 0.5).abs() * 1.6).max(0.0));
            }
        }
    }
    let a = 0.0 * pr[LENTES].x; // ja desenhado no quadro de referencia
    if a > 0.01 {
        // oculos finos de leitura (modo foco): so o aro, com a ponte
        for lado in [-1.0f32, 1.0] {
            aro(fb, &h, lado * 38.0, 7.0, 29.0, 22.0, 10.0, Cor(150, 235, 250), 2.4, a);
        }
        let a1 = h(-9.0, 2.0);
        let b1 = h(9.0, 2.0);
        capsula(fb, a1.0, a1.1, b1.0, b1.1, 1.6, Cor(150, 235, 250), a);
    }
    let a = pr[GUARDA].x;
    if a > 0.01 {
        // toldo "de chapeu" sobre a cabeca (a haste ficaria cruzando o rosto) e gotas caindo
        let (ux, uy) = (cx.ox, 46.0 + cx.oy - OY - 14.0 * (1.0 - a));
        capsula(fb, ux, uy - 56.0, ux, uy - 66.0, 2.0, SAIDA, a);
        domo(fb, ux, uy, 62.0, SAIDA, a);
        domo(fb, ux, uy, 59.0, Cor(60, 120, 230), a);
        for k in [-1.0f32, 0.0, 1.0] {
            capsula(fb, ux + k * 40.0, uy - 1.0, ux + k * 20.0, uy - 52.0, 1.2, Cor(30, 80, 190), a * 0.7);
        }
        for i in 0..9 {
            let f = fr((t / 650.0) + i as f32 * 0.111);
            let x = 36.0 + (i as f32 * 41.0) % 170.0;
            let y = 20.0 + 200.0 * f;
            capsula(fb, x, y, x - 2.0, y + 9.0, 1.4, AZUL, a * 0.85);
        }
    }
    let a = pr[RAIO].x;
    if a > 0.01 {
        let flash = if (now / 160) % 7 == 0 { 1.0 } else { 0.8 };
        let (bx, by) = (40.0, 50.0);
        let pts = [(bx + 9.0, by), (bx - 7.0, by + 20.0), (bx + 3.0, by + 20.0), (bx - 9.0, by + 46.0)];
        for w in pts.windows(2) {
            capsula(fb, w[0].0, w[0].1, w[1].0, w[1].1, 3.8, AMARELO, a * flash);
        }
        circulo(fb, bx, by + 22.0, 30.0, AMARELO, 0.08 * a * flash);
    }
    let a = pr[LIVRO].x;
    if a > 0.01 {
        let c = cx.p(0.0, -18.0);
        corpo(fb, (c.0, c.1 + 8.0 * (1.0 - a)), 34.0, 20.0, 4.0, 0.0, Cor(40, 90, 170));
        capsula(fb, c.0, c.1 - 18.0 + 8.0 * (1.0 - a), c.0, c.1 + 20.0 + 8.0 * (1.0 - a), 1.4, SAIDA, a);
    }
    let a = 0.0 * pr[SUOR].x; // ja desenhado no quadro de referencia
    if a > 0.01 {
        let f = fr(t / 900.0).min(1.0);
        let p = h(72.0, -34.0 + 56.0 * f);
        circulo(fb, p.0, p.1 + 4.0, 5.6, AZUL, a * (1.0 - 0.6 * f));
        capsula(fb, p.0, p.1 - 8.0, p.0, p.1, 2.4, AZUL, a * (1.0 - 0.6 * f));
    }
    let a = 0.0 * pr[ZZZ].x; // Z em pixel art agora em fx.rs
    if a > 0.01 {
        for i in 0..3 {
            let f = fr((t / 2000.0) + i as f32 / 3.0);
            let (zx, zy) = (168.0 + 24.0 * f + 5.0 * sinf(t / 400.0 + i as f32), 70.0 - 44.0 * f);
            let s = 6.0 + 7.0 * f;
            let k = a * (1.0 - f);
            capsula(fb, zx - s, zy - s, zx + s, zy - s, 1.8, CIANO, k);
            capsula(fb, zx + s, zy - s, zx - s, zy + s, 1.8, CIANO, k);
            capsula(fb, zx - s, zy + s, zx + s, zy + s, 1.8, CIANO, k);
        }
    }
    let a = pr[BOLA].x;
    if a > 0.01 {
        let quica = (sinf(t / 170.0)).abs() * 30.0;
        let (bx, by) = (mao_d.0 + 6.0, 196.0 - quica);
        elipse(fb, bx, 220.0, 11.0 - quica * 0.1, 3.0, PRETO, 0.3 * a);
        circulo(fb, bx, by, 13.0, SAIDA, a);
        circulo(fb, bx, by, 11.0, VERM, a);
        arco(fb, bx, by, 6.5, 200.0, 330.0, 2.2, BRANCO, a * 0.7);
        circulo(fb, bx - 3.5, by - 4.5, 2.4, BRANCO, 0.7 * a);
    }
    let a = pr[CORACAO].x;
    if a > 0.01 {
        for i in 0..4 {
            let f = fr((t / 1600.0) + i as f32 * 0.25);
            let x = 70.0 + 30.0 * i as f32 + 8.0 * sinf(t / 260.0 + i as f32 * 1.7);
            let y = 170.0 - 130.0 * f;
            let s = 7.0 + 3.0 * (1.0 - f);
            let k = a * (1.0 - f * f);
            circulo(fb, x - s * 0.5, y - s * 0.3, s * 0.6, VERM, k);
            circulo(fb, x + s * 0.5, y - s * 0.3, s * 0.6, VERM, k);
            rrect(fb, x, y + s * 0.15, s * 0.62, s * 0.62, 1.0, 0.7854, VERM, k);
        }
    }
    let a = 0.0 * pr[BAT].x; // ja desenhado no quadro de referencia
    if a > 0.01 {
        let pisca = if (now / 380) % 2 == 0 { 1.0 } else { 0.25 };
        let (bx, by) = (186.0, 52.0);
        rrect(fb, bx, by, 19.0, 11.0, 3.0, 0.0, VERM, a * pisca);
        rrect(fb, bx, by, 16.5, 8.5, 2.0, 0.0, Cor(30, 21, 27), a * pisca);
        rrect(fb, bx + 22.0, by, 2.6, 4.4, 1.0, 0.0, VERM, a * pisca);
        rrect(fb, bx - 11.0, by, 3.8, 5.6, 1.0, 0.0, VERM, a * pisca);
    }
    let a = pr[SINO].x;
    if a > 0.01 {
        for (i, sx) in [46.0f32, 194.0].iter().enumerate() {
            let sw = 0.35 * sinf(t / 90.0 + i as f32 * 2.0);
            let (px, py) = (*sx, 62.0);
            let (dx, dy) = (sinf(sw) * 5.0, cosf(sw) * 5.0);
            circulo(fb, px + dx, py + 5.0 + dy, 14.0, SAIDA, a);
            circulo(fb, px + dx, py + 5.0 + dy, 12.0, AMARELO, a);
            rrect(fb, px + dx, py + 17.0 + dy, 13.0, 2.8, 1.0, 0.0, AMARELO, a);
            circulo(fb, px + dx * 2.0, py + 22.0 + dy, 3.2, SAIDA, a);
        }
    }
    let _ = mao_e;
}

/// Aro (so o contorno) de retangulo arredondado na cabeca, por segmentos de capsula.
#[allow(clippy::too_many_arguments)]
fn aro(fb: &mut FrameBuf, h: &dyn Fn(f32, f32) -> (f32, f32), x: f32, y: f32, hw: f32, hh: f32, r: f32, cor: Cor, esp: f32, a: f32) {
    let r = r.min(hw).min(hh);
    let cantos = [(hw - r, -(hh - r), 270.0f32), (hw - r, hh - r, 0.0), (-(hw - r), hh - r, 90.0), (-(hw - r), -(hh - r), 180.0)];
    let mut ant: Option<(f32, f32)> = None;
    let mut primeiro: Option<(f32, f32)> = None;
    for (cx0, cy0, g0) in cantos {
        for i in 0..=5 {
            let g = (g0 + 90.0 * i as f32 / 5.0) * 0.017453292;
            let p = h(x + cx0 + r * libm::cosf(g), y + cy0 + r * libm::sinf(g));
            if let Some(q) = ant {
                capsula(fb, q.0, q.1, p.0, p.1, esp * 0.5, cor, a);
            } else {
                primeiro = Some(p);
            }
            ant = Some(p);
        }
    }
    if let (Some(q), Some(p)) = (ant, primeiro) {
        capsula(fb, q.0, q.1, p.0, p.1, esp * 0.5, cor, a);
    }
}
