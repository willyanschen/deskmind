# -*- coding: utf-8 -*-
"""Waveshare ESP32-S3-LCD-1.28 (SKU 26541, sem toque). Quadro da FOTO oficial (vista por trás): X direita, Y para o lado do USB-C, após o espelhamento final: z=0 = face da tela do PCB; componentes do dorso em z>0 (vista da foto = olhar de +z); tela em z<0.
OFICIAL (wiki, desenho 'Dimensions'): PCB R 18,25; USB-C 12,81 de largura; aba 18,37; 5,48; headers H1/H2 2x10 passo 1,27 a 27,00 entre centros; tela 1,28" GC9A01, área ativa Ø32,4 (registro do projeto).
MEDIDO na foto (escala R 18,25 = 13,34 px/mm, ±0,3): posições de todos os componentes do dorso. ESTIMADO: espessuras (PCB 1,2; módulo LCD 2,0; vidro 0,5), alturas dos componentes, conectores, flex."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_wav"); os.makedirs(OUT, exist_ok=True)
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
def cb(xc, yc, dx, dy, z0, z1): return box(xc-dx/2, xc+dx/2, yc-dy/2, yc+dy/2, z0, z1)
R = 18.25; PT = 1.2
pcb = cq.Workplane("XY").circle(R).extrude(PT).union(box(-9.185, 9.185, 12.0, 20.4, 0.0, PT)).edges("|Z").fillet(0.4)    # aba do USB-C (EST: topo em y 20,4)
usb = box(-6.405, 6.405, 12.9, 21.25, -3.26 + 0.9, 0.9 + 0.0).edges("|Y").fillet(0.9)                                      # USB-C 12,81 (oficial), ponta em y 21,25 (registro), altura 3,26 (EST), mid-mount
usb_boca = box(-4.17, 4.17, 17.5, 21.4, -1.6, -0.1).edges("|Y").fillet(0.6)
usb = usb.cut(usb_boca)
lcd = cq.Workplane("XY").circle(R - 0.3).extrude(2.0).translate((0, 0, PT))                                               # módulo da tela (EST: Ø35,9 x 2,0)
glass = cq.Workplane("XY").circle(R - 0.55).extrude(0.5).translate((0, 0, PT + 2.0)).faces(">Z").edges().fillet(0.15)    # vidro (EST Ø35,4 x 0,5)
ativa = cq.Workplane("XY").circle(16.2).extrude(0.02).translate((0, 0, PT + 2.5))                                          # área ativa Ø32,4 (oficial)
flex = box(-5.2, 5.2, 11.4, 17.0, PT + 0.0, PT + 1.3).union(box(-4.8, 4.8, 14.0, 18.4, PT + 0.0, PT + 0.15))                # fita do LCD saindo pela aba (EST)
# dorso (z < 0), posições medidas
esp = cb(-3.5, -7.7, 7.0, 7.0, -0.85, 0.0).edges("|Z").fillet(0.1)                                                      # ESP32-S3R2 QFN 7x7 (datasheet)
flash = cb(5.1, -6.2, 5.3, 5.3, -1.9, 0.0).union(cb(5.1, -6.2, 5.3, 7.9, -0.25, 0.0))                                     # Winbond SOIC-8 208 mil
boot = cb(-10.4, -9.7, 3.6, 3.6, -1.5, 0.0); reset = cb(10.5, -9.7, 3.6, 3.6, -1.5, 0.0)
tacteis_top = cb(-10.4, -9.7, 2.4, 2.4, -1.65, -1.5).union(cb(10.5, -9.7, 2.4, 2.4, -1.65, -1.5))
imu = cb(-2.0, 1.0, 2.5, 3.0, -0.9, 0.0); aux1 = cb(-5.6, 1.1, 3.0, 3.0, -1.0, 0.0); aux2 = cb(0.7, -0.2, 3.0, 3.0, -1.0, 0.0); reg = cb(-0.4, 6.1, 3.0, 2.6, -1.1, 0.0)
mx = cb(-6.1, 8.4, 5.0, 4.7, -3.4, 0.0).cut(cb(-6.1, 9.6, 2.2, 3.4, -3.0, -0.4))                                          # MX1.25 (posição medida; corpo EST)
hdrs = None
for sx in (-1, 1):
    h = cb(sx*13.5, 0.3, 5.0, 12.7, -3.4, 0.0)                                                                           # H1/H2 fêmea 2x10 (altura EST/TBD)
    for r in range(10):
        for c in (-0.635, 0.635): h = h.cut(cq.Workplane("XY").rect(0.7, 0.7).extrude(2.0).translate((sx*13.5 + c, 0.3 + (r - 4.5)*1.27, -3.45)))
    hdrs = h if hdrs is None else hdrs.union(h)
passivos = None                                                                                                            # passivos 0402 espalhados (EST)
import random; random.seed(7)
for _ in range(34):
    x = random.uniform(-11, 11); y = random.uniform(-14, 14)
    if x*x + y*y > 15.5**2: continue
    if abs(x) > 9.0 and abs(y) < 8.0: continue
    if any(abs(x - a) < 3.2 and abs(y - b) < 3.2 for a, b in ((-3.5, -7.7), (5.1, -6.2), (-2, 1), (-5.6, 1.1), (0.7, -0.2), (-0.4, 6.1), (-6.1, 8.4), (-10.4, -9.7), (10.5, -9.7))): continue
    p = cb(x, y, 1.0, 0.5, -0.4, 0.0); passivos = p if passivos is None else passivos.union(p)
antena = cb(0.0, -14.7, 6.0, 1.8, -0.7, 0.0)                                                                                # peça vermelha 'C3' do desenho = faixa na borda sul (marca da foto) (EST)
parts = {"pcb": pcb, "usb": usb, "lcd_modulo": lcd, "lcd_vidro": glass, "lcd_ativa": ativa, "lcd_flex": flex, "esp32": esp, "flash": flash, "tacteis": boot.union(reset),
         "tacteis_topo": tacteis_top, "ci_imu": imu.union(aux1).union(aux2).union(reg), "mx125": mx, "headers": hdrs, "passivos": passivos, "marca_c3": antena}
parts = {n: (w.mirror("XY") if w is not None else w) for n, w in parts.items()}      # quiralidade: a foto é a vista por TRÁS; dorso em z>0 (voltado ao observador), tela em z<0
for n, w in parts.items(): cq.exporters.export(w, os.path.join(OUT, n + ".stl"), tolerance=0.01, angularTolerance=0.08)
json.dump({"id": "wav", "componente": "Waveshare ESP32-S3-LCD-1.28", "parts": {"pcb": "pcb_azul", "usb": "inox_escovado", "lcd_modulo": "preto_fosco", "lcd_vidro": "tela_vidro", "lcd_ativa": "tela_ativa", "lcd_flex": "fita_ambar",
 "esp32": "epoxi_preto", "flash": "epoxi_preto", "tacteis": "plastico_preto", "tacteis_topo": "inox_escovado", "ci_imu": "epoxi_preto", "mx125": "polimero_branco", "headers": "plastico_preto", "passivos": "ceramica", "marca_c3": "vermelho_mascara"}}, open(os.path.join(D, "wav.json"), "w"), indent=1)
print("WAV OK")
