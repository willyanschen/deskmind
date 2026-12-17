# -*- coding: utf-8 -*-
"""Omron B3F-1000 v2 (tátil 6 x 6, plunger plano), refeito a partir de 3 fotos reais (LCSC C93157: frente, trás, ampliação).
OFICIAL (desenho Omron via listagens): corpo 6 ±0,2 e altura 4,3 ±0,2. LIDO NAS FOTOS: chapa de topo de aço polido fina (sem tampa envolvente), laterais do corpo de plástico preto liso,
4 rebites pretos nos cantos da chapa (Ø~1,0), êmbolo marfim em cúpula, terminais saem da lateral e descem com a ponta curvada, 4 pés baixos na base,
texto 'OMRON' e 'B3F' impresso na face inferior. ESTIMADO: todas as cotas internas (alturas de cada camada, largura/espessura dos terminais, raios). z=0 = assento no PCB."""
import os, json, cadquery as cq
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "stl_b3f"); os.makedirs(OUT, exist_ok=True)
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
B = 6.0; FOOT = 0.35; BODY_TOP = 3.1; PLATE_T = 0.25; TOP = 4.1          # TOP 4,1 = limite inferior da tolerância oficial (4,3 ±0,2), a pedido do usuário (êmbolo mais baixo)
# corpo preto: miolo + 4 pés nos cantos (estimado); cantos arredondados
body = box(-B/2, B/2, -B/2, B/2, FOOT, BODY_TOP).edges("|Z").fillet(0.25).faces(">Z").edges().fillet(0.12)
# FUNDO (lido na foto ampliada): 2 nervuras elevadas ao longo de lados opostos (a de +y leva 'OMRON' em relevo), 4 pés nos cantos, rebaixo central com 'B3F'
for sy in (-1, 1): body = body.union(box(-B/2, B/2, sy*2.0, sy*2.95, 0.0, FOOT + 0.02))                      # nervuras 0,95 de largura x 0,35 (EST)
for sx in (-1, 1):
    for sy in (-1, 1): body = body.union(box(sx*B/2, sx*(B/2 - 1.25), sy*B/2, sy*(B/2 - 1.25), 0.0, FOOT + 0.12))   # pés dos cantos 1,25 x 1,25, 0,12 mais altos (EST)
# ranhuras verticais nos cantos por onde cada terminal sai (lidas na foto): 0,8 de largura, 0,35 de fundo, do fundo até z 1,95 (EST)
for sx in (-1, 1):
    for sy in (-1, 1): body = body.cut(box(sx*(B/2 - 0.3), sx*(B/2 + 0.1), sy*2.25 - 0.42, sy*2.25 + 0.42, -0.1, 1.95))
body = body.cut(cq.Workplane("XY").rect(B + 1, B + 1).rect(B - 0.08, B - 0.08).extrude(0.05).translate((0, 0, 1.75)))      # linha de partição do molde (EST: sulco 0,04)
# chapa de topo: aço polido, 5,9 x 5,9 com chanfro; furo do êmbolo Ø3,9
plate = box(-2.95, 2.95, -2.95, 2.95, BODY_TOP, BODY_TOP + PLATE_T).edges("|Z").fillet(0.3).faces(">Z").edges().chamfer(0.06)
plate = plate.cut(cq.Workplane("XY").circle(2.3).extrude(1).translate((0, 0, BODY_TOP - 0.2)))
abas = None                                                                                                                  # abas de fixação da chapa dobradas sobre a lateral (visíveis nas fotos nos cantos; EST 0,5 x 0,4 x 0,1)
for sx, sy in ((1, 0.0), (-1, 0.0), (0.0, 1), (0.0, -1)):
    a = box(sx*2.95 - (0.05 if sx else 0.25), sx*2.95 + (0.05 if sx else 0.25), sy*2.95 - (0.05 if sy else 0.25), sy*2.95 + (0.05 if sy else 0.25), BODY_TOP - 0.45, BODY_TOP)
    abas = a if abas is None else abas.union(a)
plate = plate.union(abas)
# marcas estampadas na chapa (lidas na foto ampliada): dois traços perto da borda e um símbolo anelar tipo logotipo
marcas = None                                                                                                                # sem caracteres na chapa (pedido do usuário, 15/12/2026)
# rebites pretos (estimado Ø1,0 x 0,3, cúpula) nos 4 cantos
riv = None
for sx in (-1, 1):
    for sy in (-1, 1):
        r = cq.Workplane("XY").circle(0.58).extrude(0.1).translate((sx*2.2, sy*2.2, BODY_TOP + PLATE_T - 0.02)).union(cq.Workplane("XY").circle(0.5).extrude(0.28).translate((sx*2.2, sy*2.2, BODY_TOP + PLATE_T + 0.06)).faces(">Z").edges().fillet(0.13))
        riv = r if riv is None else riv.union(r)
# êmbolo marfim: haste que atravessa a chapa + cúpula (Ø3,5) até 4,3
pl = cq.Workplane("XY").circle(2.05).extrude(TOP - (BODY_TOP - 0.5)).translate((0, 0, BODY_TOP - 0.5)).faces(">Z").edges().fillet(0.3)
# (sem disco de base: a foto não mostra flange)
# terminais: saem da lateral em z=1,8, descem até -3,2, ponta curva para dentro (estimado: 0,7 de largura x 0,3 de espessura)
terms = None
def perna(sx, sy):
    # trajetória no plano XZ (x>0): sai da lateral em z=1,85, desce com joelho em V suave (desvio ~0,5 mm) e ponta curvada para dentro (EST; curvatura aprovada pelo usuário, 15/12/2026)
    pts = [(2.6, 1.85), (3.05, 1.85), (3.30, 1.55), (3.56, 0.5), (3.82, -0.6), (3.76, -1.5), (3.58, -2.4), (3.32, -3.05), (3.05, -3.3)]
    path = cq.Workplane("XZ").spline(pts, includeCurrent=False)
    prof = cq.Workplane("YZ").workplane(offset=2.6).center(0, 1.85).rect(0.56, 0.2)
    w = prof.sweep(path, transition="round")
    if sx < 0: w = w.mirror("YZ")
    return w.translate((0, sy*2.25, 0))
for sx in (-1, 1):
    for sy in (-1, 1):
        t_ = perna(sx, sy); terms = t_ if terms is None else terms.union(t_)
# texto impresso na face inferior (z=FOOT, voltado para baixo): tinta branca fosca 0,02
tp = cq.Plane(origin=(0, 0, 0.0), xDir=(1, 0, 0), normal=(0, 0, -1))
tp2 = cq.Plane(origin=(0, 0, FOOT), xDir=(0, 1, 0), normal=(0, 0, -1))
try:
    t1 = cq.Workplane(tp).center(0.0, 2.47).text("OMRON", 0.62, 0.03, kind="bold", halign="center", valign="center")      # relevo 0,03 sobre a nervura
    t2 = cq.Workplane(tp2).center(0.0, 0.3).text("B3F", 0.95, 0.03, kind="bold", halign="center", valign="center")            # no rebaixo, ao longo de y
    marca2 = box(1.6, 2.4, -2.7, -2.25, -0.03, 0.0).union(box(1.6, 1.9, -2.7, -2.1, -0.03, 0.0))                              # marca pequena na nervura -y (ilegível na foto; forma EST)
    texto = t1.union(t2).union(marca2)
except Exception as e:
    print("TEXTO falhou:", e); texto = None
parts = {"corpo": body, "chapa": plate, "rebites": riv, "embolo": pl, "terminais": terms}
if texto is not None: parts["texto_inferior"] = texto
for n, w in parts.items(): cq.exporters.export(w, os.path.join(OUT, n + ".stl"), tolerance=0.004, angularTolerance=0.05)
b = body.union(plate).union(pl).union(terms).val().BoundingBox()
mats = {"marcas_chapa": "inox_marca", "corpo": "plastico_preto_b3f", "chapa": "inox_polido", "rebites": "plastico_preto_b3f", "embolo": "plastico_marfim", "terminais": "estanho", "texto_inferior": "tinta_cinza"}
json.dump({"id": "b3f", "componente": "Omron B3F-1000 v2", "parts": {k: mats[k] for k in parts}, "bbox": [round(b.xlen, 2), round(b.ylen, 2), round(b.zmin, 2), round(b.zmax, 2)]}, open(os.path.join(D, "b3f.json"), "w"), indent=1)
print("B3F v2 OK", round(b.xlen, 2), round(b.ylen, 2), round(b.zmin, 2), round(b.zmax, 2), "texto" if texto is not None else "sem texto")
