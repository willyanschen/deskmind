//! GERADO por hardware/modelo/avatar (extrai4.py): 9 quadros da folha `robo-pixelado-4.jpeg`, 128x120 RGB565 LE.
//! Ordem: 0 neutro, 1 ouvindo, 2 pensando, 3 surpreso, 4 feliz, 5 falando, 6 confuso, 7 bateria fraca, 8 foco.

pub const QW: usize = 128;
pub const QH: usize = 120;
pub const VISOR565: u16 = 6373;
pub static Q: [&[u8]; 9] = [
    include_bytes!("../assets/ref4/q0.bin"),
    include_bytes!("../assets/ref4/q1.bin"),
    include_bytes!("../assets/ref4/q2.bin"),
    include_bytes!("../assets/ref4/q3.bin"),
    include_bytes!("../assets/ref4/q4.bin"),
    include_bytes!("../assets/ref4/q5.bin"),
    include_bytes!("../assets/ref4/q6.bin"),
    include_bytes!("../assets/ref4/q7.bin"),
    include_bytes!("../assets/ref4/q8.bin"),
];

/// Caixas dos olhos (x0,y0,x1,y1 em pixels do quadro) para a piscada; so nos quadros de olhos redondos.
pub fn olhos(k: usize) -> Option<[(i32, i32, i32, i32); 2]> {
    match k {
        0 => Some([(39, 53, 53, 71), (71, 53, 85, 71)]),
        1 => Some([(42, 53, 56, 70), (75, 55, 88, 72)]),
        3 => Some([(36, 53, 54, 72), (71, 53, 88, 72)]),
        _ => None,
    }
}

#[inline]
pub fn px(k: usize, x: usize, y: usize) -> u16 {
    let i = (y * QW + x) * 2;
    let b = Q[k];
    u16::from_le_bytes([b[i], b[i + 1]])
}

/// Camada de mao articulada (pixel art): recortada dos quadros 2 e 4 ou desenhada (oculos). `px`,`py` = pivo em coords da camada.
pub struct Camada {
    pub x0: i32,
    pub y0: i32,
    pub w: i32,
    pub h: i32,
    pub px: f32,
    pub py: f32,
    pub dados: &'static [u8],
}

/// 0-2 pensando (antebraco, mao, dedos) | 3-5 joinha (antebraco, punho, polegar) | 6-8 mao do oculos (antebraco, mao, indicador).
pub static CAMADAS: [Camada; 9] = [
    Camada { x0: 24, y0: 98, w: 28, h: 22, px: 6.0, py: 20.0, dados: include_bytes!("../assets/ref4/m20.bin") },
    Camada { x0: 43, y0: 94, w: 15, h: 19, px: 4.0, py: 12.0, dados: include_bytes!("../assets/ref4/m21.bin") },
    Camada { x0: 45, y0: 86, w: 24, h: 22, px: 10.0, py: 9.0, dados: include_bytes!("../assets/ref4/m22.bin") },
    Camada { x0: 96, y0: 106, w: 20, h: 14, px: 9.0, py: 18.0, dados: include_bytes!("../assets/ref4/m40.bin") },
    Camada { x0: 102, y0: 95, w: 19, h: 21, px: 8.0, py: 16.0, dados: include_bytes!("../assets/ref4/m41.bin") },
    Camada { x0: 105, y0: 88, w: 7, h: 12, px: 3.0, py: 10.0, dados: include_bytes!("../assets/ref4/m42.bin") },
    Camada { x0: 0, y0: 0, w: 24, h: 46, px: 11.0, py: 44.0, dados: include_bytes!("../assets/ref4/m80.bin") },
    Camada { x0: 0, y0: 0, w: 24, h: 46, px: 11.0, py: 27.0, dados: include_bytes!("../assets/ref4/m81.bin") },
    Camada { x0: 0, y0: 0, w: 24, h: 46, px: 9.0, py: 14.0, dados: include_bytes!("../assets/ref4/m82.bin") },
];

/// Pixel da camada `id` na posicao (x,y) da camada; `None` se transparente ou fora.
#[inline]
pub fn camada_px(id: usize, x: i32, y: i32) -> Option<u16> {
    let c = &CAMADAS[id];
    if x < 0 || y < 0 || x >= c.w || y >= c.h {
        return None;
    }
    let i = (y as usize * c.w as usize + x as usize) * 2;
    let v = u16::from_le_bytes([c.dados[i], c.dados[i + 1]]);
    if v == 1 { None } else { Some(v) }
}

/// Placas: o quadro sem olhos/boca (visor limpo) para piscada e boca fechando. Existem para os quadros 0, 1, 3 e 5.
pub static PLACAS: [Option<&[u8]>; 9] = [
    Some(include_bytes!("../assets/ref4/p0.bin")),
    Some(include_bytes!("../assets/ref4/p1.bin")),
    None,
    Some(include_bytes!("../assets/ref4/p3.bin")),
    None,
    Some(include_bytes!("../assets/ref4/p5.bin")),
    None,
    None,
    None,
];

#[inline]
pub fn px_placa(k: usize, x: usize, y: usize) -> u16 {
    match PLACAS[k] {
        Some(b) => {
            let i = (y * QW + x) * 2;
            u16::from_le_bytes([b[i], b[i + 1]])
        }
        None => VISOR565,
    }
}

/// Linha do pescoco de cada quadro: acima = cabeca (antena, orelhas, visor, rosto); daqui para baixo = corpo.
pub const CORTE: [i32; 9] = [96, 96, 97, 96, 96, 96, 95, 102, 97];

/// Silhueta da cabeca de cada quadro (1 byte por pixel, 128x120).
static SIL: [&[u8]; 9] = [
    include_bytes!("../assets/ref4/s0.bin"),
    include_bytes!("../assets/ref4/s1.bin"),
    include_bytes!("../assets/ref4/s2.bin"),
    include_bytes!("../assets/ref4/s3.bin"),
    include_bytes!("../assets/ref4/s4.bin"),
    include_bytes!("../assets/ref4/s5.bin"),
    include_bytes!("../assets/ref4/s6.bin"),
    include_bytes!("../assets/ref4/s7.bin"),
    include_bytes!("../assets/ref4/s8.bin"),
];

/// `true` se (u,v) do quadro `k` pertence a cabeca.
#[inline]
pub fn cab(k: usize, u: i32, v: i32) -> bool {
    u >= 0 && v >= 0 && u < QW as i32 && v < QH as i32 && SIL[k][v as usize * QW + u as usize] != 0
}
