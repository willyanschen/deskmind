"""DeskMind v0.6 (opção B: amplificador próprio ao lado da bateria; puck mais fino; bordas arredondadas) — corpo, tampa, anel, parafusos, envelopes e dock em CadQuery, com export STEP.

Uso (venv com cadquery): python cad_v05.py [T=7.5] [A=0]
Mesmas cotas, eixos e posições do blockout_v04.py (X direita, Y cima, Z da tampa traseira à tela; mm).
T = espessura placa+tela (PADRÃO ASSUMIDO, não medida); A = anel espaçador. Saídas na pasta do script:
deskmind_puck_v06.step, relatorio-cad-v06.json (o dock está em cad_dock_v05.py). Sem dobradiça/pino/detente; USB-C 13,8x4,5 estimado.
"""
import sys, os, math, json
import cadquery as cq

AQUI = os.path.dirname(os.path.abspath(__file__))
T = float(sys.argv[1]) if len(sys.argv) > 1 else 7.5
A = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
R_EXT, PAREDE, TAMPA, GAP = 30.0, 2.0, 1.5, 0.3
FRENTE = 1.2                       # placa frontal (parede da tela); v0.6b: 1,2 (3 perímetros de 0,4)
JAN_R, BIS_R = 36.2/2, 24.0        # janela da tela Ø35,4 (mostra o vidro do módulo) e anel de bisel preto até Ø48 (como o vidro preto da prancha)
BIS_T = 0.6                        # espessura do bisel (embutido, rente à face)
R_INT = R_EXT - PAREDE
# v0.6: o amplificador (placa própria, PROJETO, a desenhar) fica NA MESMA CAMADA da bateria, na faixa livre à direita dela
Z_BAT0 = TAMPA + GAP; Z_BAT1 = Z_BAT0 + 6.5
Z_AMP0 = Z_BAT0; Z_AMP1 = Z_AMP0 + 2.0          # PCB 1,0 + CI 0,75 (+ passivos 0,5): envelope 2,0
AMP_X, AMP_Y = (16.0, 23.5), (-12.0, 2.0)        # placa 7,5 x 14,0 (PROJETO: dimensões escolhidas, não de datasheet)
Z_PLC0 = Z_BAT1 + GAP; Z_PLC1 = Z_PLC0 + T
H = Z_PLC1 + 0.1          # v0.6c: vidro da tela rente à face (rebaixo de 0,1): H = 16,2 + (T - 7,5)
Z_IN0, Z_IN1 = TAMPA, H - FRENTE
Z_PCB1 = Z_PLC1 - T + 5.0          # topo do PCB da placa (v0.6c; mesma conta de componentes_v06: ZF - (T-1) + 2,4 + 1,6)
Z_B0 = Z_IN0 + A
BOSS_ANG = (40, 130, 195, 335); BOSS_R = 27.0
POS_PTT, POS_MUTE, POS_MIC = (55.0, 24.5), (-63.0, 24.5), (-120.0, 26.0)
SPK = (0.0, 23.75)
BOT_Z = (Z_BAT0 + Z_PLC0) / 2

def pol(ang, r):
    a = math.radians(ang); return r*math.sin(a), r*math.cos(a)

def cil(r, z0, z1, x=0.0, y=0.0):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(r).extrude(z1 - z0)

def box(cx, cy, cz, sx, sy, sz, rz=0.0):
    b = cq.Workplane("XY").box(sx, sy, sz)
    if rz: b = b.rotate((0, 0, 0), (0, 0, 1), rz)
    return b.translate((cx, cy, cz))

def furo_radial(ang, diam, z, r0=R_INT-1.0, r1=R_EXT+1.0):
    a = math.radians(ang); d = cq.Vector(math.sin(a), math.cos(a), 0)
    s = cq.Solid.makeCylinder(diam/2, r1 - r0, cq.Vector(r0*d.x, r0*d.y, z), d)
    return cq.Workplane("XY").add(s)

# ---- corpo
corpo = cil(R_EXT, Z_B0, H).faces('>Z').edges().fillet(2.0).cut(cil(R_INT, Z_B0 - 0.01, Z_IN1)).cut(cil(JAN_R, Z_IN1 - 0.1, H + 0.1)).cut(cil(BIS_R + 0.1, H - BIS_T, H + 0.1))
for ang in BOSS_ANG:
    x, y = pol(ang, BOSS_R)
    corpo = corpo.union(cil(2.75, Z_B0, Z_IN1, x, y)).cut(cil(1.6, Z_B0 - 0.01, Z_B0 + 4.5, x, y))
Z_USB = Z_PCB1 - 0.8                       # conector mid-mount no meio do PCB (estimado)
corpo = corpo.cut(box(-R_EXT + PAREDE/2, 0, Z_USB, PAREDE + 2, 13.8, 4.5))   # USB-C (estimada)
corpo = corpo.cut(furo_radial(160, 3.5, (Z_IN0 + Z_IN1)/2))                                  # alça
for ang, _ in (POS_PTT, POS_MUTE): corpo = corpo.cut(furo_radial(ang, 3.5, BOT_Z))            # botões
corpo = corpo.cut(furo_radial(POS_MIC[0], 1.0, BOT_Z))                                       # mic
for dx in (-4, -2, 0, 2, 4):                                                                  # grelha do speaker
    corpo = corpo.cut(furo_radial(math.degrees(math.atan2(SPK[0] + dx, SPK[1])), 1.2, (Z_IN0 + Z_IN1)/2))

corpo = corpo.union(cil(19.0, Z_PCB1 + 0.1, Z_IN1 + 0.01).cut(cil(JAN_R, Z_PCB1, Z_IN1 + 0.1)))   # colar: prende o aro do PCB (r 18,25) por cima; vidro e módulo (r 17,5) passam pela janela

# ---- bisel preto (anel Ø35,4–Ø44, 0,6, embutido na face; imprimir em preto ou pintar)
bisel = cil(BIS_R, H - BIS_T, H).cut(cil(JAN_R, H - BIS_T - 0.1, H + 0.1))
# v0.6-T6,7: o módulo LCD do STEP oficial tem uma ABA de vidro/FPC (x_step ±7,7 -> y_puck ±7,7; y_step -21,0 -> x_puck -21,0) no nível do vidro, que bate na placa frontal e no bisel.
# Rebaixo (bolso) para a aba, aberto na frente: x_puck -21,4..-17,6; y_puck ±7,9; z do vidro (Z_PLC1-1,9) até a face.
BOLSO_ABA = cq.Workplane("XY").box(5.9, 15.8, H + 0.1 - (Z_PLC1 - 1.9), centered=(True, True, False)).translate((-18.45, 0.0, Z_PLC1 - 1.9))
corpo = corpo.cut(BOLSO_ABA); bisel = bisel.cut(BOLSO_ABA)

# ---- tampa (lábio com entalhes nas bossas, cabeça do parafuso rebaixada)
tampa = cil(R_EXT, 0, TAMPA).faces('<Z').edges().fillet(1.2)
lab = cil(R_INT - 0.15, TAMPA - 0.01, TAMPA + 1.0).cut(cil(R_INT - 1.0, TAMPA - 0.1, TAMPA + 1.1))
for ang in BOSS_ANG:
    x, y = pol(ang, BOSS_R)
    lab = lab.cut(cil(3.1, TAMPA - 0.1, TAMPA + 1.1, x, y))
    tampa = tampa.cut(cil(1.6, -0.1, TAMPA + 0.1, x, y)).cut(cil(1.9, -0.1, 1.2, x, y))
tampa = tampa.union(lab)
for sg in (1, -1):                                            # entalhes de alavanca (90° e 270°): expõem a face do tubo
    tampa = tampa.cut(box(sg*29.25, 0, TAMPA/2, 2.5, 8.0, TAMPA + 0.2))

# ---- anel espaçador (A > 0) e parafusos M2 x (4 + A)
anel = None
if A > 0:
    anel = cil(R_EXT, Z_IN0, Z_B0).cut(cil(R_INT, Z_IN0 - 0.01, Z_B0 + 0.01))
    for ang in BOSS_ANG:
        x, y = pol(ang, BOSS_R)
        anel = anel.union(cil(2.75, Z_IN0, Z_B0, x, y)).cut(cil(1.6, Z_IN0 - 0.01, Z_B0 + 0.01, x, y))
L_PAR = 4.0 + A
parafusos = []
for ang in BOSS_ANG:
    x, y = pol(ang, BOSS_R)
    parafusos.append(cil(1.0, 1.2, 1.2 + L_PAR, x, y).union(cil(1.9, 0.0, 1.2, x, y)))

# ---- envelopes dos componentes
zc = (Z_IN0 + Z_IN1)/2
env = {
  "Placa_Waveshare_D36.5": cil(18.25, Z_PLC0, Z_PCB1).union(cil(17.5, Z_PCB1 - 0.01, Z_PLC1)),
  "Placa_USB-C": box(-(18.25 + 1.5), 0, Z_USB, 3.0, 12.81, 3.26),
  "Bateria_603040": box(-2.0, 0, (Z_BAT0 + Z_BAT1)/2, 31.0, 41.0, 6.5),
  "Amp_MAX98357A": box((AMP_X[0] + AMP_X[1])/2, (AMP_Y[0] + AMP_Y[1])/2, (Z_AMP0 + Z_AMP1)/2, AMP_X[1] - AMP_X[0], AMP_Y[1] - AMP_Y[0], Z_AMP1 - Z_AMP0),
  "Speaker_SP-1511S-2": box(SPK[0], SPK[1], zc, 15.0, 2.85, 11.0),
  "Botao_PTT": box(*pol(*POS_PTT), BOT_Z, 6.0, 4.3, 6.0, rz=-POS_PTT[0]),
  "Botao_Mute": box(*pol(*POS_MUTE), BOT_Z, 6.0, 4.3, 6.0, rz=-POS_MUTE[0]),
  "Mic_flex_ICS-43434": box(*pol(*POS_MIC), BOT_Z, 6.2, 1.3, 3.5, rz=-POS_MIC[0]),
}

def vol(w):
    return sum(s.Volume() for s in w.vals())

rel = {"T": T, "A": A, "H": H, "Z": {"amp": [Z_AMP0, Z_AMP1], "bateria": [Z_BAT0, Z_BAT1], "placa": [Z_PLC0, Z_PLC1]},
       "volumes_mm3": {"corpo": round(vol(corpo), 1), "tampa": round(vol(tampa), 1)}, "interseccoes_mm3": {}, "ok": True}
pecas_casca = {"corpo": corpo, "tampa": tampa, "bisel": bisel}
if anel is not None: pecas_casca["anel"] = anel
for k, p in enumerate(parafusos, 1): pecas_casca[f"parafuso{k}"] = p
ignora = {("Placa_USB-C", "corpo")}          # a aba do USB-C entra na abertura da parede (não conta)
for n, e in env.items():
    for c, p in pecas_casca.items():
        if c.startswith("parafuso") and n.startswith("Placa"): pass
        iv = vol(e.intersect(p))
        if iv > 0.01 and (n, c) not in ignora:
            rel["interseccoes_mm3"][f"{n} x {c}"] = round(iv, 3); rel["ok"] = False
json.dump(rel, open(os.path.join(AQUI, "relatorio-cad-v06.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- STEP do puck (montagem)
asm = cq.Assembly(name="DeskMind_puck")
for n, p in pecas_casca.items(): asm.add(p, name=n, color=cq.Color(0.8, 0.8, 0.82))
for n, e in env.items(): asm.add(e, name="env_" + n, color=cq.Color(0.2, 0.5, 0.9, 0.35))
asm.save(os.path.join(AQUI, "deskmind_puck_v06.step"))
print("RESULTADO", "OK" if rel["ok"] else "INTERSECCOES", json.dumps(rel, ensure_ascii=False))
