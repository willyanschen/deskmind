"""DeskMind v0.6 — dock mais fino e arredondado (base em D com cantos grandes, orelhas redondas, escora em quadro vazado) — dock com dobradiça (orelhas + pinos) e escora, com a CARCAÇA REAL do puck (cad_v05.py), nas poses
fechada e aberta (CadQuery). Exporta STEP e STL por peça para a montagem no Blender (montagem_v05.py).

Uso: python cad_dock_v05.py [theta=67.5] [a=20] [b_aberto=35] [T=7.5] [A=0]
Quadro do dock: X lateral, Y da borda frontal da base para trás, Z para cima (mesa em z=0).
Quadro do puck (p): x lateral, y_p do ponto mais baixo do círculo (0) ao topo (60), z_p da face traseira à tela.
Pinos Ø2 em dois tocos; pinos da escora e detente NÃO modelados; sem folga de impressão além de 0,2.
Saídas em stl/ e na pasta do script: deskmind_dock_{aberto,fechado}.step, relatorio-dock.json.
"""
import sys, os, math, json, runpy
import cadquery as cq

AQUI = os.path.dirname(os.path.abspath(__file__))
TH = float(sys.argv[1]) if len(sys.argv) > 1 else 67.5
A_PIV = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
B_AB = float(sys.argv[3]) if len(sys.argv) > 3 else 35.0
T_ = sys.argv[4] if len(sys.argv) > 4 else "7.5"
A_ = sys.argv[5] if len(sys.argv) > 5 else "0"

# ---- carcaça real (executa cad_v05.py e recolhe as peças)
_argv = sys.argv; sys.argv = ["cad_v06.py", T_, A_]
ns = runpy.run_path(os.path.join(AQUI, "cad_v06.py"), run_name="cad_v05")
sys.argv = _argv
corpo0, tampa0, anel0, parafusos0, env0, bisel0 = ns["corpo"], ns["tampa"], ns["anel"], ns["parafusos"], ns["env"], ns["bisel"]
H_PUCK = ns["H"]

BASE_W, BASE_D, BASE_H = 66.0, 64.0, 6.0
R_TRAS, R_FRENTE = 20.0, 9.0                   # raios dos cantos (vista de cima): atrás grande, na frente menor (forma de "D")
GW, GD, G0, G1 = 38.0, 4.6, 14.0, 58.0         # canal da escora: largura, profundidade, y inicial e final
ESC_W, ESC_E = 36.0, 3.2                       # escora em quadro vazado: largura (x) e espessura
POCKET = 0.8                                   # rebaixo no piso do canal que trava o pé na posição aberta
Z_ESC = BASE_H - GD + ESC_E/2 + 0.5            # centro da escora deitada no canal (0,3 de folga do piso)
R_PE = ESC_E/2                                 # pontas da escora arredondadas (raio = metade da espessura)
HOLE, PIN_D = 2.2, 2.0                         # furo e pino (haste de 2 mm: filamento 1,75 não serve, usar haste de 2 mm)
LUG_Z = 1.5                                    # eixo acima da face traseira (z_p); raio da aba redonda
Z_AX = BASE_H + LUG_Z                          # eixo no quadro do dock (y = 0)
CT, LIP_H, PUCK_Y, BASE_Y0, BAR_R, BAR_X = 3.0, 2.5, 34.0, 3.2, 3.0, 20.5   # berço (cradle): espessura, aro de retenção, centro do puck em y, frente da base, barril
LUG_X = (17.0, 20.5); EAR_X = (20.8, 27.8); PIN_X0 = 16.0; EAR_R = 4.6
TAB_Z = Z_ESC - BASE_H                         # pivô da escora (z_p)
TAB_R = 1.9                                    # aba da escora: cilindro em volta do furo (não pode descer abaixo do piso)
TAB_BASE = TAB_Z - TAB_R

def bx(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))

def cyl_x(r, x0, x1, y, z):
    return cq.Workplane("YZ").workplane(offset=x0).center(y, z).circle(r).extrude(x1-x0)

def vol(w): return sum(s.Volume() for s in w.vals())

def pivo_escora(theta):
    t = math.radians(theta); ry, rz = A_PIV, TAB_Z - LUG_Z
    return (ry*math.cos(t) - rz*math.sin(t), Z_AX + ry*math.sin(t) + rz*math.cos(t))
P_ab = pivo_escora(TH); F_ab = (B_AB, Z_ESC - POCKET)            # aberto: pé sentado no rebaixo
L = math.hypot(P_ab[0]-F_ab[0], P_ab[1]-F_ab[1])
P_fe = pivo_escora(0.0); F_fe = (P_fe[0] + L, Z_ESC)             # fechado: escora deitada no canal

# ---- base com canal, rebaixo, orelhas e tocos de pino
base = bx(-BASE_W/2, BASE_W/2, BASE_Y0, BASE_D, 0, BASE_H)
base = base.edges("|Z and >Y").fillet(R_TRAS).edges("|Z and <Y").fillet(R_FRENTE)
base = base.faces(">Z").edges().fillet(1.6).faces("<Z").edges().fillet(0.8)            # bordas macias (topo 1,6, fundo 0,8)
canal = bx(-GW/2, GW/2, G0, G1, BASE_H-GD, BASE_H+0.5).edges("|Z").fillet(4.0)
base = base.cut(canal)
base = base.cut(bx(-GW/2, GW/2, B_AB - R_PE - 0.2, B_AB + R_PE + 0.3, BASE_H-GD-POCKET, BASE_H-GD+0.01))
for sg in (1, -1):
    x0, x1 = sorted((sg*EAR_X[0], sg*EAR_X[1]))
    orelha = bx(x0, x1, -EAR_R, EAR_R, 0.0, Z_AX).union(cyl_x(EAR_R, x0, x1, 0.0, Z_AX))   # barril: topo redondo em volta do eixo
    base = base.union(orelha.cut(cyl_x(1.1, x0-0.1, x1+0.1, 0.0, Z_AX)))
pins = None
for sg in (1, -1):
    x0, x1 = sorted((sg*PIN_X0, sg*(EAR_X[1]-0.5)))
    p = cyl_x(1.0, x0, x1, 0.0, Z_AX); pins = p if pins is None else pins.union(p)

# ---- carcaça no quadro p: translada o centro para y_p = 30, funde as abas na carcaça, aba da escora na tampa
# berço em arco (como na prancha): placa com topo redondo que segura o puck + aro de retenção + barril da dobradiça entre as orelhas
arco = cq.Workplane("XY").circle(33.0).extrude(CT).translate((0, PUCK_Y, 0)).union(bx(-33.0, 33.0, 4.8, PUCK_Y, 0.0, CT).edges("|Z and <Y").fillet(6.0))
arco = arco.union(bx(-BAR_X, BAR_X, -BAR_R - 0.6, 5.0, 0.0, CT))                 # lingueta entre as orelhas (|x| < 20,5) até o barril
arco = arco.faces(">Z").edges().fillet(0.8)
aro = cq.Workplane("XY").workplane(offset=CT).center(0, PUCK_Y).circle(33.0).circle(30.35).extrude(LIP_H).edges().fillet(0.5)
barril = cyl_x(BAR_R, -BAR_X, BAR_X, 0.0, LUG_Z)
cradle = arco.union(aro).union(barril).cut(cyl_x(1.1, -BAR_X-0.1, BAR_X+0.1, 0.0, LUG_Z))
tab = bx(-2.5, 2.5, A_PIV-1.6, A_PIV+1.6, TAB_Z, 0.0).union(cyl_x(TAB_R, -2.5, 2.5, A_PIV, TAB_Z))
tab = tab.cut(cyl_x(HOLE/2, -3.0, 3.0, A_PIV, TAB_Z))
casca = {"cradle": cradle.union(tab), "corpo": corpo0.translate((0, PUCK_Y, CT)), "tampa": tampa0.translate((0, PUCK_Y, CT)), "bisel": bisel0.translate((0, PUCK_Y, CT))}
if anel0 is not None: casca["anel"] = anel0.translate((0, PUCK_Y, CT))
for k, p in enumerate(parafusos0, 1): casca[f"parafuso{k}"] = p.translate((0, PUCK_Y, CT))

def pose(w, theta):
    w = w.translate((0, 0, -LUG_Z)).rotate((0, 0, 0), (1, 0, 0), theta)   # eixo na origem; y_p -> (cos, sin)
    return w.translate((0, 0, Z_AX))

def escora(P, F):
    d = math.hypot(F[0]-P[0], F[1]-P[1]); ang = math.degrees(math.atan2(F[1]-P[1], F[0]-P[0]))
    e = cq.Workplane("XY").box(ESC_W, d, ESC_E).translate((0, d/2, 0))                      # P na origem, F em y = d
    e = e.union(cyl_x(R_PE, -ESC_W/2, ESC_W/2, 0, 0)).union(cyl_x(R_PE, -ESC_W/2, ESC_W/2, d, 0))   # pontas redondas
    e = e.cut(bx(-2.7, 2.7, -R_PE-0.1, 3.5, -ESC_E, ESC_E))                                  # fenda do garfo (abraça a aba)
    jan = bx(-ESC_W/2 + 4.5, ESC_W/2 - 4.5, 7.0, d - 6.0, -ESC_E, ESC_E).edges("|Z").fillet(3.0)   # janela: quadro com 4,5 de trilho
    e = e.cut(jan)
    e = e.cut(cyl_x(HOLE/2, -ESC_W/2-1, ESC_W/2+1, 0, 0))                                    # furo do pino da escora
    return e.rotate((0, 0, 0), (1, 0, 0), ang).translate((0, P[0], P[1]))

def pino_escora(P):
    return cyl_x(PIN_D/2, -4.8, 4.8, P[0], P[1])

os.makedirs(os.path.join(AQUI, "stl_v06"), exist_ok=True)
def stl(w, nome):
    cq.exporters.export(w, os.path.join(AQUI, "stl_v06", nome + ".stl"), tolerance=0.02, angularTolerance=0.1)

rel = {"T": float(T_), "A": float(A_), "theta": TH, "a": A_PIV, "b_aberto": B_AB, "L_escora": round(L, 2),
       "pe_fechado_y": round(F_fe[0], 2), "canal": [G0, G1], "eixo_z": Z_AX, "H_puck": H_PUCK, "poses": {}, "ok": True}
stl(base, "base"); stl(pins, "pinos")
for nome, th, P, F in (("aberto", TH, P_ab, F_ab), ("fechado", 0.0, P_fe, F_fe)):
    pc = {k: pose(v, th) for k, v in casca.items()}
    es = escora(P, F); pe = pino_escora(P)
    corpo_total = pc["corpo"].union(pc["tampa"]).union(pc["cradle"])
    r = {"casca x base": round(vol(corpo_total.intersect(base)), 3), "escora x base": round(vol(es.intersect(base)), 3),
         "casca x pinos": round(vol(corpo_total.intersect(pins)), 3), "escora x pino_escora_ok(furo)": round(vol(es.intersect(pe)), 3), "escora x casca": round(vol(es.intersect(corpo_total)), 3),
         "z_topo": round(corpo_total.val().BoundingBox().zmax, 2), "y_max": round(corpo_total.val().BoundingBox().ymax, 2),
         "pe_dentro_do_canal": bool(G0 + R_PE <= F[0] <= G1 - R_PE)}
    r["ok"] = r["casca x base"] < 0.5 and r["escora x base"] < 0.5 and r["escora x casca"] < 0.5 and r["casca x pinos"] < 0.5 and r["pe_dentro_do_canal"]
    rel["poses"][nome] = r; rel["ok"] &= r["ok"]
    asm = cq.Assembly(name=f"DeskMind_dock_{nome}")
    asm.add(base, name="base", color=cq.Color(0.6, 0.6, 0.6)); asm.add(pins, name="pinos", color=cq.Color(0.8, 0.8, 0.2))
    asm.add(es, name="escora", color=cq.Color(0.9, 0.5, 0.1)); asm.add(pe, name="pino_escora", color=cq.Color(0.8, 0.8, 0.2))
    for k, v in pc.items(): asm.add(v, name=k, color=cq.Color(0.85, 0.85, 0.88))
    asm.save(os.path.join(AQUI, f"deskmind_dock_{nome}_v06.step"))
    stl(es, f"escora_{nome}"); stl(pe, f"pino_escora_{nome}")
    for k, v in pc.items(): stl(v, f"{k}_{nome}")
    for n, e in env0.items(): stl(pose(e.translate((0, PUCK_Y, CT)), th), f"env_{n}_{nome}")
json.dump(rel, open(os.path.join(AQUI, "relatorio-dock-v06.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("RESULTADO", "OK" if rel["ok"] else "FALHA", json.dumps(rel, ensure_ascii=False))

# ---- arquivos para impressão (orientação de impressão, origem no canto da placa; sem fatiamento)
imp = os.path.join(AQUI, "impressao_v06"); os.makedirs(imp, exist_ok=True)
def stl_imp(w, nome, dx=0.0, dy=0.0):
    bb = w.val().BoundingBox()
    w2 = w.translate((dx - bb.xmin, dy - bb.ymin, -bb.zmin))
    cq.exporters.export(w2, os.path.join(imp, nome + ".stl"), tolerance=0.01, angularTolerance=0.05)
    b2 = w2.val().BoundingBox()
    return {"x": round(b2.xlen, 2), "y": round(b2.ylen, 2), "z": round(b2.zlen, 2), "volume_cm3": round(w2.val().Volume()/1000, 2)}
esc_print = escora(P_fe, F_fe)                       # fechada = deitada: já está na orientação de impressão
dims = {"dock_base": stl_imp(base, "dock_base"), "dock_escora": stl_imp(esc_print, "dock_escora")}
rel["impressao"] = dims
json.dump(rel, open(os.path.join(AQUI, "relatorio-dock-v06.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("IMPRESSAO", json.dumps(dims, ensure_ascii=False))

# ---- STL do puck para impressão (corpo e tampa viram 180° em X: corpo com a frente na mesa; tampa com a face traseira
#      e a aba da escora para cima e o lábio para baixo). Parafusos e insertos NÃO se imprimem.
def imp_flip(w):
    return w.rotate((0, 0, 0), (1, 0, 0), 180)
dims_puck = {"dock_berco": stl_imp(casca["cradle"], "dock_berco"), "puck_corpo": stl_imp(imp_flip(casca["corpo"]), "puck_corpo"),
             "puck_tampa": stl_imp(imp_flip(casca["tampa"]), "puck_tampa"),
             "puck_bisel": stl_imp(imp_flip(casca["bisel"]), "puck_bisel")}
if "anel" in casca: dims_puck["puck_anel"] = stl_imp(casca["anel"], "puck_anel")
rel["impressao_puck"] = dims_puck
json.dump(rel, open(os.path.join(AQUI, "relatorio-dock-v06.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("IMPRESSAO_PUCK", json.dumps(dims_puck, ensure_ascii=False))
