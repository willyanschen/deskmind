//! Primitivas vetoriais com ANTI-ALIASING (distancia assinada) sobre o `FrameBuf` RGB565.
//!
//! Cada forma percorre so a propria caixa e calcula a cobertura do pixel (0..1) pela distancia ao
//! contorno; a raiz quadrada so e usada na faixa de ~1 px da borda (o miolo e decidido por d^2).

use libm::{cosf, floorf, sinf, sqrtf};

/// Parte fracionaria (`f32::fract` nao existe em no_std).
pub fn fr(x: f32) -> f32 {
    x - floorf(x)
}

use crate::display::{rgb565, FrameBuf, H, W};

#[derive(Clone, Copy)]
pub struct Cor(pub u8, pub u8, pub u8);

#[inline]
fn poe(fb: &mut FrameBuf, x: i32, y: i32, c: Cor, a: f32) {
    if a <= 0.0 || x < 0 || y < 0 || x >= W as i32 || y >= H as i32 {
        return;
    }
    let a = if a > 1.0 { 1.0 } else { a };
    let i = y as usize * W + x as usize;
    let d = fb.px[i];
    let dr = (((d >> 11) & 31) as f32) * 8.2258;
    let dg = (((d >> 5) & 63) as f32) * 4.0476;
    let db = ((d & 31) as f32) * 8.2258;
    let r = dr + (c.0 as f32 - dr) * a;
    let g = dg + (c.1 as f32 - dg) * a;
    let b = db + (c.2 as f32 - db) * a;
    fb.px[i] = rgb565(r as u8, g as u8, b as u8);
}

#[inline]
fn caixa(x0: f32, y0: f32, x1: f32, y1: f32) -> (i32, i32, i32, i32) {
    let mx = |v: f32, hi: i32| (v as i32).clamp(0, hi);
    (mx(x0 - 1.0, W as i32 - 1), mx(y0 - 1.0, H as i32 - 1), mx(x1 + 2.0, W as i32 - 1), mx(y1 + 2.0, H as i32 - 1))
}

pub fn circulo(fb: &mut FrameBuf, cx: f32, cy: f32, r: f32, c: Cor, a: f32) {
    let (x0, y0, x1, y1) = caixa(cx - r, cy - r, cx + r, cy + r);
    let ri = if r > 0.5 { r - 0.5 } else { 0.0 };
    let ro = r + 0.5;
    for y in y0..=y1 {
        for x in x0..=x1 {
            let (dx, dy) = (x as f32 + 0.5 - cx, y as f32 + 0.5 - cy);
            let d2 = dx * dx + dy * dy;
            if d2 >= ro * ro {
                continue;
            }
            let cov = if d2 <= ri * ri { 1.0 } else { (ro - sqrtf(d2)).clamp(0.0, 1.0) };
            poe(fb, x, y, c, a * cov);
        }
    }
}

/// Segmento com pontas redondas (braco, perna, traco).
pub fn capsula(fb: &mut FrameBuf, ax: f32, ay: f32, bx: f32, by: f32, r: f32, c: Cor, a: f32) {
    let (x0, y0, x1, y1) = caixa(ax.min(bx) - r, ay.min(by) - r, ax.max(bx) + r, ay.max(by) + r);
    let (vx, vy) = (bx - ax, by - ay);
    let l2 = (vx * vx + vy * vy).max(1e-4);
    let ri = if r > 0.5 { r - 0.5 } else { 0.0 };
    let ro = r + 0.5;
    for y in y0..=y1 {
        for x in x0..=x1 {
            let (px, py) = (x as f32 + 0.5 - ax, y as f32 + 0.5 - ay);
            let t = ((px * vx + py * vy) / l2).clamp(0.0, 1.0);
            let (dx, dy) = (px - t * vx, py - t * vy);
            let d2 = dx * dx + dy * dy;
            if d2 >= ro * ro {
                continue;
            }
            let cov = if d2 <= ri * ri { 1.0 } else { (ro - sqrtf(d2)).clamp(0.0, 1.0) };
            poe(fb, x, y, c, a * cov);
        }
    }
}

/// Retangulo arredondado centrado em (cx, cy), meia-largura `hw`, meia-altura `hh`, raio `r`,
/// girado de `rot` radianos (sentido horario na tela).
pub fn rrect(fb: &mut FrameBuf, cx: f32, cy: f32, hw: f32, hh: f32, r: f32, rot: f32, c: Cor, a: f32) {
    let r = r.min(hw).min(hh).max(0.0);
    let e = sqrtf(hw * hw + hh * hh);
    let (x0, y0, x1, y1) = caixa(cx - e, cy - e, cx + e, cy + e);
    let (cs, sn) = (cosf(rot), sinf(rot));
    for y in y0..=y1 {
        for x in x0..=x1 {
            let (px, py) = (x as f32 + 0.5 - cx, y as f32 + 0.5 - cy);
            let lx = cs * px + sn * py;
            let ly = -sn * px + cs * py;
            let qx = lx.abs() - (hw - r);
            let qy = ly.abs() - (hh - r);
            let sd = if qx > 0.0 && qy > 0.0 { sqrtf(qx * qx + qy * qy) - r } else { qx.max(qy) - r };
            if sd >= 0.5 {
                continue;
            }
            poe(fb, x, y, c, a * (0.5 - sd).clamp(0.0, 1.0));
        }
    }
}

pub fn elipse(fb: &mut FrameBuf, cx: f32, cy: f32, rx: f32, ry: f32, c: Cor, a: f32) {
    let (x0, y0, x1, y1) = caixa(cx - rx, cy - ry, cx + rx, cy + ry);
    let m = rx.min(ry);
    for y in y0..=y1 {
        for x in x0..=x1 {
            let (nx, ny) = ((x as f32 + 0.5 - cx) / rx, (y as f32 + 0.5 - cy) / ry);
            let n2 = nx * nx + ny * ny;
            if n2 >= 1.2 {
                continue;
            }
            let sd = (sqrtf(n2) - 1.0) * m;
            if sd >= 0.5 {
                continue;
            }
            poe(fb, x, y, c, a * (0.5 - sd).clamp(0.0, 1.0));
        }
    }
}

/// Meio disco superior (domo de guarda-chuva).
pub fn domo(fb: &mut FrameBuf, cx: f32, cy: f32, r: f32, c: Cor, a: f32) {
    let (x0, y0, x1, y1) = caixa(cx - r, cy - r, cx + r, cy);
    for y in y0..=y1 {
        for x in x0..=x1 {
            let (dx, dy) = (x as f32 + 0.5 - cx, y as f32 + 0.5 - cy);
            if dy > 0.0 {
                continue;
            }
            let d2 = dx * dx + dy * dy;
            if d2 >= (r + 0.5) * (r + 0.5) {
                continue;
            }
            poe(fb, x, y, c, a * (r + 0.5 - sqrtf(d2)).clamp(0.0, 1.0));
        }
    }
}

/// Arco por segmentos (ondas sonoras, anel de progresso). Angulos em graus, 0 = direita, horario.
pub fn arco(fb: &mut FrameBuf, cx: f32, cy: f32, raio: f32, g0: f32, g1: f32, esp: f32, c: Cor, a: f32) {
    let n = (((g1 - g0).abs() / 6.0) as i32).max(2);
    let k = 0.017453292;
    let mut ant = (cx + raio * cosf(g0 * k), cy + raio * sinf(g0 * k));
    for i in 1..=n {
        let g = g0 + (g1 - g0) * i as f32 / n as f32;
        let p = (cx + raio * cosf(g * k), cy + raio * sinf(g * k));
        capsula(fb, ant.0, ant.1, p.0, p.1, esp * 0.5, c, a);
        ant = p;
    }
}

/// Estrela de 4 pontas (brilho).
pub fn brilho(fb: &mut FrameBuf, cx: f32, cy: f32, r: f32, c: Cor, a: f32) {
    capsula(fb, cx - r, cy, cx + r, cy, 1.1, c, a);
    capsula(fb, cx, cy - r, cx, cy + r, 1.1, c, a);
    circulo(fb, cx, cy, r * 0.28, c, a);
}

/// Grade de "papel quadriculado tecnico" do fundo (linhas finas a cada 30 px), como na folha de referencia.
pub fn grade(fb: &mut FrameBuf) {
    let c = Cor(58, 86, 114);
    for k in 0..8 {
        let p = (k * 30 + 15) as i32;
        for i in 0..W as i32 {
            poe(fb, i, p, c, 0.45);
            poe(fb, p, i, c, 0.45);
        }
    }
}
