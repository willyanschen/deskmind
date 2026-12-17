# -*- coding: utf-8 -*-
"""LiPo 603040 (pouch). Sem datasheet oficial (varejo: 6 x 30 x 40 nominal, 800 mAh).
OFICIAL: nenhum. VAREJO: 6,0 x 30 x 40 (corpo). ESTIMADO: tudo o mais (selagem 3,0 dobrada, abas Ni 3,0 x 0,1, PCM 28 x 4,5 x 0,8, fios Ø0,8, etiqueta).
Quadro: X largura 30, Y comprimento 40 (extremidade das abas em +Y), Z espessura 6 (z=0 = face inferior)."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_bat"); os.makedirs(OUT, exist_ok=True)
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
T, WD, LN = 6.0, 30.0, 40.0
SEAL = 3.0                                                      # selagem de topo (EST)
corpo = box(-WD/2, WD/2, -LN/2, LN/2 - SEAL, 0.0, T).edges("|Y").fillet(1.1).edges("|Z").fillet(0.6)            # bolsa (EST: filetes)
etiqueta = box(-WD/2 + 1.2, WD/2 - 1.2, -LN/2 + 2.0, LN/2 - SEAL - 2.0, T, T + 0.06)                              # etiqueta de papel na face superior (EST)
selo_t = box(-WD/2 + 0.4, WD/2 - 0.4, LN/2 - SEAL, LN/2, T/2 - 0.22, T/2 + 0.22)                                   # selagem de topo plana (EST)
dobras = box(-WD/2, -WD/2 + 0.7, -LN/2 + 0.3, LN/2 - SEAL, 0.6, T - 0.6).union(box(WD/2 - 0.7, WD/2, -LN/2 + 0.3, LN/2 - SEAL, 0.6, T - 0.6))  # aba lateral dobrada (EST)
abas = box(-6.0, -3.0, LN/2 - 1.0, LN/2 + 3.5, T/2 - 0.05, T/2 + 0.05).union(box(3.0, 6.0, LN/2 - 1.0, LN/2 + 3.5, T/2 - 0.05, T/2 + 0.05))   # abas de níquel 3,0 x 0,1 (EST)
pcm_pcb = box(-9.0, 9.0, LN/2 + 3.0, LN/2 + 7.5, T/2 - 0.4, T/2 + 0.4)                                            # placa de proteção 18 x 4,5 x 0,8 (EST)
pcm_ci = box(-2.0, 2.0, LN/2 + 4.0, LN/2 + 6.5, T/2 + 0.4, T/2 + 1.1).union(box(-7.0, -4.0, LN/2 + 4.2, LN/2 + 6.3, T/2 + 0.4, T/2 + 0.9)).union(box(4.0, 7.0, LN/2 + 4.2, LN/2 + 6.3, T/2 + 0.4, T/2 + 0.9))   # CI SOT-23-6 e 2 MOSFET (EST)
fio_r = box(7.5, 8.3, LN/2 + 7.5, LN/2 + 22.0, T/2 - 0.4, T/2 + 0.4); fio_k = box(-8.3, -7.5, LN/2 + 7.5, LN/2 + 22.0, T/2 - 0.4, T/2 + 0.4)    # fios 0,8 (EST)
parts = {"bolsa": corpo.union(dobras), "etiqueta": etiqueta, "selagem": selo_t, "abas": abas, "pcm_pcb": pcm_pcb, "pcm_componentes": pcm_ci, "fio_vermelho": fio_r, "fio_preto": fio_k}
for n, w in parts.items(): cq.exporters.export(w, os.path.join(OUT, n + ".stl"), tolerance=0.01, angularTolerance=0.1)
json.dump({"id": "bat", "componente": "LiPo 603040", "parts": {"bolsa": "pouch_aluminio", "etiqueta": "etiqueta_papel", "selagem": "pouch_aluminio", "abas": "estanho", "pcm_pcb": "pcb_verde", "pcm_componentes": "epoxi_preto", "fio_vermelho": "fio_vermelho", "fio_preto": "preto_fosco"}}, open(os.path.join(D, "bat.json"), "w"), indent=1)
print("BAT OK")
