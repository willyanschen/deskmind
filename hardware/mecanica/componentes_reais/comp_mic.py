# -*- coding: utf-8 -*-
"""TDK InvenSense ICS-43434 (LGA_CAV 6 terminais) sobre a flex EV_ICS-43434-FX.
OFICIAL (datasheet DS-000069 rev 1.1, fig. 15, p.19): corpo 3,50 x 2,65 x 0,98; tampa 0,75 (3,20 x 2,35; topo plano 2,88 x 2,03; R0,16); substrato 0,23;
5 pads 0,600 x 0,522 (passo 0,900; margem 0,125; 2a fileira a 0,947 da borda); porta Ø0,375 em (1,325; 1,040 da borda); anéis Ø1,025 e Ø1,625 (vista de baixo).
FLEX (OFICIAL, TDK/InvenSense AN-000088 rev 1.0, fig. 3, lida em 2026-12-15): comprimento 25,00 (x -2,29..22,71, origem na porta do mic); cabeça 4,40 de largura (+-2,20) até x=6,20; pescoço 3,50+-0,07 (+-1,75) com R0,40 (2 cantos de transição); chanfros 45 graus x 0,30 na ponta (2); stiffener 6,0 na cauda (x 16,71..22,71, face inferior); espessura na borda dos contatos 0,30; ZIF 6 vias passo 0,5 (Molex 0527450697). EST: espessura do filme 0,10, traços e contatos.
Quadro: z=0 = face inferior do chip (pads); a flex fica abaixo (z<0); X ao longo da flex; mic com o lado de 3,50 ao longo de Y."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_mic"); os.makedirs(OUT, exist_ok=True)
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
MX = 0.0                                             # centro do mic na cabeça da flex (EST)
# --- chip (coordenadas locais: x 2,65 de largura, y 3,50; origem no centro; vista de CIMA)
sub = box(-1.325, 1.325, -1.75, 1.75, 0.0, 0.23).edges("|Z").fillet(0.125)
tampa = box(-1.175, 1.175, -1.60, 1.60, 0.23, 0.98).edges("|Z").fillet(0.24).faces(">Z").edges().fillet(0.16)
# pads (vista de baixo: x_baixo medido da esquerda; em vista de cima o x espelha): linha 1 = 3 pads, linha 2 = 2 pads
pads = None
def pad(xb, yt):                                      # xb: borda esquerda em vista de baixo; yt: distância da borda superior (vista de baixo)
    cx_b = xb + 0.3; cy_b = yt + 0.261
    x = -(cx_b - 1.325); y = 1.75 - cy_b             # espelha x para vista de cima
    return box(x-0.3, x+0.3, y-0.261, y+0.261, -0.05, 0.0)
for xb in (0.125, 1.025, 1.925): pads = pad(xb, 0.125) if pads is None else pads.union(pad(xb, 0.125))
for xb in (0.125, 1.925): pads = pads.union(pad(xb, 0.947))
px, py = -(1.325 - 1.325), 1.75 - (3.50 - 1.040)      # porta em (1,325; 1,040 da borda inferior) -> centro em x=0, y = 1,75 - 2,46
porta = cq.Workplane("XY").circle(0.1875).extrude(0.4).translate((px, py, -0.1))
sub = sub.cut(porta)
anel = cq.Workplane("XY").circle(0.8125).circle(0.5125).extrude(0.02).translate((px, py, -0.02)).cut(porta)    # anel de contato/máscara (EST: raios internos)
chip = {"substrato": sub, "tampa": tampa, "pads": pads, "anel": anel}
# --- flex (EST): filme âmbar 0,12; cabeça 6,2 x 3,5; cauda até 25 mm; stiffener 0,2 na ponta ZIF; 6 traços cobre; contatos ouro
FT = 0.10; XA, XB = MX - 2.29, MX + 22.71                                  # flex: x -2,29..22,71 (oficial)
import math
def contorno(x0, x1, hw_c, hw_p, xt, xf, ch):
    """contorno da flex (meia-largura hw_c na cabeça até xt, hw_p no pescoço; transição com R0,40; chanfro ch na ponta xf)"""
    r = 0.40; d = hw_c - hw_p                                              # degrau 0,45; dois arcos de R0,4 (aprox. por 5 segmentos)
    sup = [(x0, hw_c), (xt - r, hw_c)]
    for k in range(1, 6): a = k*math.pi/10; sup.append((xt - r + r*math.sin(a), hw_c - r*(1 - math.cos(a))*(d/r if d < r else 1)))
    sup.append((xt + r, hw_p)); sup.append((xf - ch, hw_p)); sup.append((xf, hw_p - ch))
    inf = [(x, -y) for x, y in reversed(sup)]
    return sup + inf
def prisma(pts, z0, z1): return cq.Workplane("XY").workplane(offset=z0).polyline(pts).close().extrude(z1 - z0)
film = prisma(contorno(XA, XB, 2.2, 1.75, MX + 6.2, XB, 0.30), -FT, 0.0)                              # contorno oficial (R0,40 e chanfro 45 x 0,30 aproximados por segmentos)
stiff = prisma([(MX + 16.71, 1.75), (XB - 0.3, 1.75), (XB, 1.45), (XB, -1.45), (XB - 0.3, -1.75), (MX + 16.71, -1.75)], -FT - 0.20, -FT)   # 6,0 (oficial); 0,20 EST
film = film.cut(cq.Workplane("XY").circle(0.3).extrude(0.5).translate((MX + px, py, -0.3)))            # furo de som Ø0,6 (EST) sob a porta
tr = None
for i in range(6):
    y = (i - 2.5)*0.5
    t_ = box(MX + 1.8, XB - 0.2, y - 0.1, y + 0.1, 0.0, 0.015)
    tr = t_ if tr is None else tr.union(t_)
cont = None
for i in range(6):
    y = (i - 2.5)*0.5
    c = box(XB - 5.0, XB - 0.2, y - 0.15, y + 0.15, 0.0, 0.02); cont = c if cont is None else cont.union(c)     # dedos de contato (a foto oficial mostra ~5 mm)
fl = {"flex_filme": film, "flex_stiffener": stiff, "flex_tracos": tr, "flex_contatos": cont}
parts = {}
for n, w in chip.items(): parts[n] = w.translate((MX, 0, 0))
parts.update(fl)
for n, w in parts.items():
    v = w.val(); print(n, "valido", v.isValid(), "vol", round(v.Volume(), 3), "faces", len(v.Faces()))
    cq.exporters.export(w, os.path.join(OUT, n + ".stl"), tolerance=0.003, angularTolerance=0.05)
b = chip["tampa"].union(sub).val().BoundingBox()
json.dump({"id": "mic", "componente": "ICS-43434 + flex EV_ICS-43434-FX",
           "parts": {"substrato": "pcb_preto", "tampa": "laminado", "pads": "ouro", "anel": "estanho", "flex_filme": "fita_ambar", "flex_stiffener": "fita_ambar", "flex_tracos": "cobre", "flex_contatos": "ouro"},
           "chip_bbox": [round(b.xlen, 3), round(b.ylen, 3), round(b.zmax, 3)], "chip_centro": [MX, 0, 0.5]}, open(os.path.join(D, "mic.json"), "w"), indent=1)
print("MIC OK", round(b.xlen, 3), round(b.ylen, 3), round(b.zmax, 3))
