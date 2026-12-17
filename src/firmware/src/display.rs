//! Quadro em RAM (back buffer), composicao de sprites com transicoes e envio ao painel.
//!
//! O robo e desenhado em vetor com anti-aliasing (`robo.rs`/`vec.rs`) direto neste quadro.
//! Todo desenho acontece em `FrameBuf` (240x240 RGB565 em RAM) e o painel recebe o quadro inteiro
//! de uma vez em `flush`: nao ha tearing visivel por composicao parcial. NAO ha DMA nem render
//! parcial nesta versao (ver README).

use embedded_graphics::{
    pixelcolor::{raw::RawU16, Rgb565},
    prelude::*,
    primitives::Rectangle,
};


pub const W: usize = 240;
pub const H: usize = 240;

pub const fn rgb565(r: u8, g: u8, b: u8) -> u16 {
    (((r as u16) & 0xF8) << 8) | (((g as u16) & 0xFC) << 3) | ((b as u16) >> 3)
}
pub const BG: u16 = rgb565(30, 21, 27); // marrom bem escuro (folha de ref. 4); sem degrade: RGB565 faz faixas nos tons escuros
pub const CIANO: u16 = rgb565(70, 220, 240);

pub fn cor(v: u16) -> Rgb565 {
    Rgb565::from(RawU16::new(v))
}

pub struct FrameBuf {
    pub px: &'static mut [u16; W * H],
}

impl FrameBuf {
    pub fn limpa(&mut self, v: u16) {
        self.px.fill(v);
    }
}

impl OriginDimensions for FrameBuf {
    fn size(&self) -> Size {
        Size::new(W as u32, H as u32)
    }
}

impl DrawTarget for FrameBuf {
    type Color = Rgb565;
    type Error = core::convert::Infallible;

    fn draw_iter<I>(&mut self, pixels: I) -> Result<(), Self::Error>
    where
        I: IntoIterator<Item = Pixel<Rgb565>>,
    {
        for Pixel(p, c) in pixels {
            if p.x >= 0 && p.y >= 0 && (p.x as usize) < W && (p.y as usize) < H {
                self.px[p.y as usize * W + p.x as usize] = c.into_storage();
            }
        }
        Ok(())
    }
}

/// Envia o quadro inteiro ao painel (qualquer driver `mipidsi`).
pub fn flush<D: DrawTarget<Color = Rgb565>>(d: &mut D, fb: &FrameBuf) -> Result<(), D::Error> {
    let area = Rectangle::new(Point::zero(), Size::new(W as u32, H as u32));
    d.fill_contiguous(&area, fb.px.iter().map(|&v| cor(v)))
}
