# -*- coding: utf-8 -*-
"""Waveshare ESP32-S3-LCD-1.28 a partir do STEP OFICIAL do fabricante (wiki Waveshare, recebido em 2026-12-15): geometria 100% oficial.
Quadro do STEP: z=0 = frente do vidro, componentes atrás (z<0); y negativo = aba do USB-C. Agrupamento por geometria (o STEP não trouxe cores/nomes utilizáveis): ESTIMADO.
Grupos: lcd (módulo, z -1,7..0), pcb (1,6 mm, z -3,4..-1,8), headers (2 x 3,0x13,1x4,5), usb, botoes, mx125, ic (chips e módulos), passivos (v<3 mm³)."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_wav2"); os.makedirs(OUT, exist_ok=True)
STEP = os.path.join(D, "..", "..", "datasheets", "placas", "waveshare_wiki_20261215", "zip_hw", "ESP32-S3-LCD-1.28", "ESP32-S3-LCD-1_28.stp")
s = cq.importers.importStep(STEP)
g = {"lcd": [], "pcb": [], "headers": [], "usb": [], "botoes": [], "mx125": [], "ic": [], "passivos": []}
for so in s.solids().vals():
    b = so.BoundingBox(); v = so.Volume(); acima = -3.4 - b.zmin       # altura acima do PCB (lado dos componentes)
    if v > 1000 and b.zmax > -0.1: g["lcd"].append(so)
    elif v > 1000: g["pcb"].append(so)
    elif 120 < v < 130 and abs(b.xmin) > 11.9: g["headers"].append(so)
    elif b.ymax < -13.0 and b.ymin < -20.0 and v > 40: g["usb"].append(so)
    elif 25 < v < 35 and acima >= 2.0: g["botoes"].append(so)                      # corpos das chaves BOOT/RESET (tácteis 3,35 x 5,2 x 2,5, EST pela geometria)
    elif 45 < v < 50 and b.xmin < -3 and b.xmax < -3: g["mx125"].append(so)        # conector da bateria MX1.25 (corpo branco, EST)
    elif v < 3.0: g["passivos"].append(so)
    else: g["ic"].append(so)
mats = {"lcd": "tela_vidro", "pcb": "pcb_foto", "headers": "plastico_preto", "usb": "inox_escovado", "botoes": "inox_escovado", "mx125": "conn_foto", "ic": "comp_foto", "passivos": "comp_foto"}
parts = {}
for k, lst in g.items():
    if not lst: continue
    w = cq.Workplane("XY").newObject([cq.Compound.makeCompound(lst)])
    cq.exporters.export(w, os.path.join(OUT, k + ".stl"), tolerance=(0.003 if k in ('lcd', 'pcb') else 0.04), angularTolerance=(0.03 if k in ('lcd', 'pcb') else 0.4)); parts[k] = mats[k]
    print(k, len(lst))
json.dump({"id": "wav2", "componente": "Waveshare ESP32-S3-LCD-1.28 (STEP oficial)", "parts": parts, "bbox": [36.52, 39.51, -7.9, 0.0]}, open(os.path.join(D, "wav2.json"), "w"), indent=1)
print("WAV2 OK")
