# -*- coding: utf-8 -*-
"""LiPo 603040 v2 — modelada a partir da FOTO do vendedor (OpenELAB/ZECA 603040 3,7 V 600 mAh 2,22 Wh; fotos_referencia/lipo_603040_openelab.jpg).
OFICIAL: nenhum datasheet. VAREJO: nominal 6 x 30 x 40 (nome 603040). FOTO (escala assumindo corpo prateado = 40 mm): corpo prateado ~40 x 30,6; o lado do PCM (fita âmbar/kapton) soma
~11,9 mm -> comprimento total ~51,9 mm COM o PCM enrolado em fita (EST; difere do envelope 31 x 41 do CAD v0.6 — risco de encaixe). Espessura 6,0 nominal (vendedores: 5,8-6,0). Conector: 2 vias, branco ~5 x 3,5 x 3 (EST, passo não identificado).
A textura (etiqueta, CE, lixeira, sobreposição da fita) é a foto, mapeada de cima. Quadro: X largura, Y comprimento (PCM/fios em +Y), z=0 face inferior."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_bat"); os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
T = 6.0; XW = 15.3; Y0, YS, Y1 = -20.0, 20.0, 31.85
bolsa = box(-XW, XW, Y0, YS, 0, T).edges("|Y").fillet(1.3).edges("|Z").fillet(0.5)
kapton = box(-XW, XW, YS - 0.2, Y1, 0.35, T - 0.35).edges("|Y").fillet(1.0).edges("|Z").fillet(0.6)       # PCM + abas dentro da fita
dobras = box(-XW - 0.1, -XW + 0.9, Y0 + 0.3, YS, 0.9, T - 0.9).union(box(XW - 0.9, XW + 0.1, Y0 + 0.3, YS, 0.9, T - 0.9))   # aba lateral dobrada (visível na foto como friso)
def fio(x, z):                                                                                         # fio Ø0,8 saindo do canto, para +Y (EST)
    return box(x - 0.4, x + 0.4, Y1 - 1.0, Y1 + 14.0, z - 0.4, z + 0.4)
fio_v = fio(-1.6, 3.0); fio_p = fio(-2.6, 3.0)
fios_conn = box(-3.4, -0.8, Y1 + 14.0, Y1 + 14.0 + 5.0, 3.0 - 1.75, 3.0 + 1.75).cut(box(-3.0, -1.2, Y1 + 18.0, Y1 + 19.5, 1.7, 4.3))
parts = {"bolsa": bolsa.union(dobras), "kapton": kapton, "fio_vermelho": fio_v, "fio_preto": fio_p, "conector": fios_conn}
for n, w in parts.items(): cq.exporters.export(w, os.path.join(OUT, n + ".stl"), tolerance=0.01, angularTolerance=0.1)
json.dump({"id": "bat", "componente": "LiPo 603040 (foto ZECA 603040 3,7 V 600 mAh)", "parts": {"bolsa": "bat_foto", "kapton": "bat_kapton", "fio_vermelho": "fio_vermelho", "fio_preto": "preto_fosco", "conector": "polimero_branco"}},
          open(os.path.join(D, "bat.json"), "w"), indent=1)
print("BAT v2 OK", 2*XW, Y1 - Y0 + 14 + 5)
