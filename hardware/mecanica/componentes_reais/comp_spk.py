# -*- coding: utf-8 -*-
"""Soberton SP-1511S-2 v2 (8 ohm, 0,7 W). FONTES: datasheet oficial Soberton (SP-1511S-2, rev. B/2018, p.5) + 4 fotos do fabricante (frente, trás, lado, canto).
OFICIAL (desenho, tol. +-0,5 salvo nota): 15 +-0,15 x 11 +-0,15; altura 3,8 +-0,2 (molas livres) / 2,7 +-0,2 (em uso); 2,8 +-0,2 e 2,5 +-0,2; pad de adesivo 0,3; pads de solda: eixos a +-6 / 4 do centro e 6..8 do centro ao longo do comprimento; lista de materiais (yoke ferro, ima NdFeB, mola SUS, frame PPA, diafragma PEEK, tampa PPA, pad PE).
LIDO NAS FOTOS (estimado): janela do anel 11,8 x 8,7 (r 1,6), aba do adesivo 2,6 x 1,3, placa traseira 12,6 x 8,8 com cantos cortados, 2 fendas no extremo das molas (2,0 de largura), tiras de mola 0,9 x 0,12 e ponta dourada.
Eixos: x = comprimento 15, y = largura 11; z=0 = face traseira (placa de ferro); +z = face frontal (membrana). Molas atras (z<0) ate -1,0 (livre)."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_spk"); os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
L, W, HB, HP = 15.0, 11.0, 2.5, 0.3
# frame preto (PPA)
frame = box(-L/2, L/2, -W/2, W/2, 0.0, HB).edges("|Z").fillet(0.5)
frame = frame.cut(box(-5.9, 5.9, -4.35, 4.35, 1.9, HB + 0.1).edges("|Z").fillet(1.6))                    # câmara da membrana
frame = frame.cut(box(-6.4, 6.4, -4.6, 4.6, -0.1, 0.35))                                                   # rebaixo da placa traseira
for sy in (-1, 1): frame = frame.cut(box(5.4, 7.6, sy*1.6 - 1.0, sy*1.6 + 1.0, -0.1, 1.2))                  # 2 fendas no extremo das molas (fotos)
frame = frame.cut(box(-7.6, -6.9, -1.0, 1.0, -0.1, 0.7))                                                   # entalhe central no extremo oposto
# anel branco de adesivo (PE) 0,3 + aba
pad = box(-L/2, L/2, -W/2, W/2, HB, HB + HP).edges("|Z").fillet(0.5).cut(box(-5.9, 5.9, -4.35, 4.35, HB - 0.1, HB + HP + 0.1).edges("|Z").fillet(1.6))
pad = pad.union(box(-L/2 - 1.3, -L/2 + 0.5, -1.3, 1.3, HB, HB + HP).edges("|Z").fillet(0.45))
# membrana PEEK (levemente abaulada) e anel/borda de gaxeta
diaf = box(-5.55, 5.55, -4.0, 4.0, 2.0, 2.42).edges("|Z").fillet(1.35).faces(">Z").edges().fillet(0.2)
gax = box(-5.9, 5.9, -4.35, 4.35, 1.95, 2.28).edges("|Z").fillet(1.6).cut(box(-5.5, 5.5, -3.95, 3.95, 1.9, 2.4).edges("|Z").fillet(1.3))
# placa traseira de ferro/niquel, cantos cortados
placa = box(-6.3, 6.3, -4.4, 4.4, -0.15, 0.2).edges("|Z").chamfer(0.6).faces("<Z").edges().fillet(0.04)
# molas: LÂMINAS EM PÉ (como nas fotos) rente às bordas longas; correm de x=-6,6 a 5,6 e a ponta DOURADA dobra para fora no extremo +x (altura da lâmina 0,85 -> total ~3,8)
def lamina(pts, esp, alt, zc):
    path = cq.Workplane("XY").polyline(pts)
    prof = cq.Workplane("YZ").workplane(offset=pts[0][0]).center(pts[0][1], zc).rect(esp, alt)
    return prof.sweep(path, transition="round")
molas = ouro = None
for sy in (-1, 1):
    a = lamina([(-6.6, sy*5.0), (5.7, sy*5.0)], 0.13, 0.85, -0.55)
    b = lamina([(5.6, sy*5.0), (6.9, sy*5.0), (7.45, sy*5.55)], 0.15, 0.85, -0.55)
    molas = a if molas is None else molas.union(a); ouro = b if ouro is None else ouro.union(b)
parts = {"frame": frame, "pad": pad, "membrana": diaf, "gaxeta": gax, "placa": placa, "molas": molas, "pontas": ouro}
mats = {"frame": "plastico_preto_b3f", "pad": "pad_prata", "membrana": "peek_membrana", "gaxeta": "preto_fosco", "placa": "niquel_ouro", "molas": "mola_prata", "pontas": "ouro"}
for n, w in parts.items(): cq.exporters.export(w, os.path.join(OUT, n + ".stl"), tolerance=0.004, angularTolerance=0.05)
sol = frame.union(pad).union(placa).union(molas); b = sol.val().BoundingBox()
json.dump({"id": "spk", "componente": "Soberton SP-1511S-2 v2", "parts": mats, "bbox": [round(b.xlen, 2), round(b.ylen, 2), round(b.zmin, 2), round(b.zmax, 2)]}, open(os.path.join(D, "spk.json"), "w"), indent=1)
print("SPK v2 OK", round(b.xlen, 2), round(b.ylen, 2), round(b.zmin, 2), round(b.zmax, 2))
