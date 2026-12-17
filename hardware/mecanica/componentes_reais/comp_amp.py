# -*- coding: utf-8 -*-
"""Placa PRÓPRIA do amplificador (projeto v0.6): 7,5 x 14,0 x 1,0 com MAX98357A (TQFN-16 3 x 3 x 0,75), 3 passivos e 9 pads na borda oeste (passo 1,3).
OFICIAL: CI 3 x 3 x 0,75 / 16 pinos (datasheet Analog/Maxim, p.1). PROJETO (nosso): placa e pads (DIMENSOES.md v0.6). ESTIMADO: passo/tamanho dos pinos do TQFN (0,5 / 0,25 x 0,4),
passivos 0603 (1,6 x 0,8 x 0,45), posições. Quadro: x=0 borda oeste dos pads; z=0 = face inferior da placa."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_amp"); os.makedirs(OUT, exist_ok=True)
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
PW, PL, PT = 7.5, 14.0, 1.0
pcb = box(0, PW, 0, PL, 0, PT).edges("|Z").fillet(0.3)
ys = [1.5, 2.8, 4.1, 5.4, 6.7, 8.0, 9.5, 10.8, 12.1]                       # VIN GND SD DIN BCLK LRC OUT- OUT+ GAIN (projeto)
pads = None
for y in ys:
    p = box(0.15, 1.25, y - 0.45, y + 0.45, PT, PT + 0.04); pads = p if pads is None else pads.union(p)
    pads = pads.union(box(0.0, 0.15, y - 0.45, y + 0.45, 0.0, PT + 0.04))   # pad em borda (face oeste metalizada)
CX, CY = 4.3, 7.0
ci = box(CX - 1.5, CX + 1.5, CY - 1.5, CY + 1.5, PT + 0.03, PT + 0.03 + 0.75).edges("|Z").fillet(0.08)
ci = ci.cut(cq.Workplane("XY").circle(0.18).extrude(0.1).translate((CX - 1.05, CY + 1.05, PT + 0.03 + 0.68)))   # marca do pino 1 (EST)
leads = None
for i in range(4):
    o = -0.75 + 0.5*i + 0.0
    for (x0, x1, y0, y1) in ((CX - 1.55, CX - 1.4, CY + o - 0.125, CY + o + 0.125), (CX + 1.4, CX + 1.55, CY + o - 0.125, CY + o + 0.125),
                             (CX + o - 0.125, CX + o + 0.125, CY - 1.55, CY - 1.4), (CX + o - 0.125, CX + o + 0.125, CY + 1.4, CY + 1.55)):
        l = box(x0, x1, y0, y1, PT + 0.03, PT + 0.03 + 0.2); leads = l if leads is None else leads.union(l)
passivos = None
for (cx, cy, rot) in ((CX - 2.6, CY - 3.6, 0), (CX + 0.0, CY + 3.3, 0), (CX - 2.5, CY + 4.5, 90)):
    w, d = (1.6, 0.8) if rot == 0 else (0.8, 1.6)
    p = box(cx - w/2, cx + w/2, cy - d/2, cy + d/2, PT + 0.03, PT + 0.03 + 0.45).edges().fillet(0.05); passivos = p if passivos is None else passivos.union(p)
parts = {"pcb": pcb, "pads": pads, "ci": ci, "ci_pinos": leads, "passivos": passivos}
for n, w in parts.items(): cq.exporters.export(w, os.path.join(OUT, n + ".stl"), tolerance=0.005, angularTolerance=0.05)
json.dump({"id": "amp", "componente": "Placa amplificador MAX98357A (projeto v0.6)", "parts": {"pcb": "pcb_preto", "pads": "ouro", "ci": "epoxi_preto", "ci_pinos": "estanho", "passivos": "ceramica"}}, open(os.path.join(D, "amp.json"), "w"), indent=1)
print("AMP OK")
