# -*- coding: utf-8 -*-
"""Soberton SP-1511S-2 (8 ohm, 700 mW, porta no topo, terminais de mola, ímã Nd-Fe-B).
FONTE (listagem DigiKey): 15,00 x 11,00 mm, altura 2,85. PDF do fabricante bloqueado nesta sessão -> porta, terminais, gaxeta, grade: ESTIMADOS.
O irmão SP-1511-2 (sem 'S') lista altura 3,5: conferir no desenho. z=0 = face traseira; z=2,85 = face da porta."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_spk"); os.makedirs(OUT, exist_ok=True)
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
L, W, H = 15.0, 11.0, 2.85
frame = box(-L/2, L/2, -W/2, W/2, 0.0, H).edges("|Z").fillet(1.4).faces(">Z").edges().fillet(0.2)
PX, PY = 9.2, 4.6                                              # janela da porta (EST)
frame = frame.cut(box(-PX/2, PX/2, -PY/2, PY/2, H-0.9, H+0.1).edges("|Z").fillet(1.0))
frame = frame.cut(box(-L/2-0.1, -L/2+0.9, -2.8, 2.8, 0.0, 0.8))                              # nicho dos terminais na lateral -X (EST)
grade = box(-PX/2+0.2, PX/2-0.2, -PY/2+0.2, PY/2-0.2, H-0.55, H-0.45).edges("|Z").fillet(0.8)   # tela de proteção (EST)
gax = box(-L/2+0.45, L/2-0.45, -W/2+0.45, W/2-0.45, H, H+0.12).edges("|Z").fillet(1.0).cut(box(-PX/2-0.5, PX/2+0.5, -PY/2-0.5, PY/2+0.5, H-0.1, H+0.2).edges("|Z").fillet(1.3))   # gaxeta de espuma em volta da porta (EST)
# terminais de mola dourados (EST): duas lâminas que saem do nicho
terms = None
for sy in (-1, 1):
    t = box(-L/2-0.6, -L/2+1.6, sy*1.8-0.5, sy*1.8+0.5, 0.15, 0.45).union(box(-L/2+1.2, -L/2+1.6, sy*1.8-0.5, sy*1.8+0.5, 0.15, 0.9))
    terms = t if terms is None else terms.union(t)
parts = {"frame": frame, "grade": grade, "gaxeta": gax, "terminais": terms}
for n, w in parts.items(): cq.exporters.export(w, os.path.join(OUT, n + ".stl"), tolerance=0.005, angularTolerance=0.05)
sol = frame.union(gax).union(terms); b = sol.val().BoundingBox()
json.dump({"id": "spk", "componente": "Soberton SP-1511S-2", "parts": {"frame": "plastico_preto", "grade": "inox_escovado", "gaxeta": "preto_fosco", "terminais": "ouro"},
           "bbox": [round(b.xlen, 2), round(b.ylen, 2), round(b.zlen, 2)]}, open(os.path.join(D, "spk.json"), "w"), indent=1)
print("SPK OK", round(b.xlen, 2), round(b.ylen, 2), round(b.zmax, 2))
