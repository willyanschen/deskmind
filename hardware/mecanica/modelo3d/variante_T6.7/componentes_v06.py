"""DeskMind v0.6 (opção B: amplificador em placa própria ao lado da bateria) — componentes detalhados + fiação (CadQuery). Usa as posições dos envelopes de cad_v05.py.

Uso: python componentes_v05.py [T=7.5] [A=0]      (T da carcaça; a placa é modelada com T_PLACA = 6.5, proxy)
Quadro: o do puck (X direita, Y cima, Z da face traseira para a tela).
Saídas (pasta do script): stl_comp/*.stl (um por peça), fiacao-v05.json (fios, flex, netlist, pontos de ligação),
relatorio-fiacao.json (colisões fio x peça e fio x fio), impressao/botao_pino_x2.stl.

FONTE DAS COTAS: hardware/mecanica/DIMENSOES.md. Tudo que NÃO está lá é marcado EST (estimado) e vai para o relatório.
"""
import sys, os, math, json, runpy, itertools
import numpy as np
import cadquery as cq

AQUI = os.path.dirname(os.path.abspath(__file__))
T_ = sys.argv[1] if len(sys.argv) > 1 else "7.5"
A_ = sys.argv[2] if len(sys.argv) > 2 else "0"
SUF = sys.argv[3] if len(sys.argv) > 3 else ""          # ex.: _T9.5 (pastas e arquivos de saída)
_argv = sys.argv; sys.argv = ["cad_v06.py", T_, A_]
ns = runpy.run_path(os.path.join(AQUI, "cad_v06.py"), run_name="cad_v05")
sys.argv = _argv
pol, R_INT, R_EXT = ns["pol"], ns["R_INT"], ns["R_EXT"]
AMP_X, AMP_Y = ns["AMP_X"], ns["AMP_Y"]
Z_AMP0, Z_BAT0, Z_BAT1, Z_PLC0, Z_PLC1 = ns["Z_AMP0"], ns["Z_BAT0"], ns["Z_BAT1"], ns["Z_PLC0"], ns["Z_PLC1"]
BOT_Z, SPK, POS_PTT, POS_MUTE, POS_MIC = ns["BOT_Z"], ns["SPK"], ns["POS_PTT"], ns["POS_MUTE"], ns["POS_MIC"]
Z_IN0, Z_IN1 = ns["Z_IN0"], ns["Z_IN1"]
corpo, tampa, anel, parafusos = ns["corpo"], ns["tampa"], ns["anel"], ns["parafusos"]

EST = []                                   # cotas estimadas (nada disso vem do registro)
def est(txt): EST.append(txt)

def W(s): return cq.Workplane("XY").newObject([s])
def lbox(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
def cyl(r, p0, d, h):
    return W(cq.Solid.makeCylinder(r, h, cq.Vector(*p0), cq.Vector(*d)))
def cylz(r, z0, z1, x=0.0, y=0.0): return cyl(r, (x, y, z0), (0, 0, 1), z1 - z0)
def place(w, ang, r, z):                   # quadro local (+Y radial para fora, X tangencial) -> puck
    return w.rotate((0, 0, 0), (0, 0, 1), -ang).translate((*pol(ang, r), z))
def lp(ang, r, z, lx, ly, lz=0.0):         # ponto local -> puck (z absoluto = z + lz)
    a = math.radians(ang); cx, cy = pol(ang, r)
    return (cx + lx*math.cos(a) + ly*math.sin(a), cy - lx*math.sin(a) + ly*math.cos(a), z + lz)

P = {}                                      # peças: nome -> solid
HDR_H = 3.4                                 # altura dos headers fêmea 2x10 (TBD: sem cota oficial; 3,4 é o máximo que cabe sob o dorso sem tocar a bateria)
# ============ Placa Waveshare ESP32-S3-LCD-1.28 (frente alinhada em Z_PLC1; espessura PROXY 6,5; divisão interna EST)
T_PLACA = float(T_) - 1.0; ZF = Z_PLC1                       # dorso fixo (1 mm acima do fundo da cavidade da placa)
z_pcb0 = ZF - T_PLACA + 2.4; z_pcb1 = z_pcb0 + 1.6; z_disp0 = z_pcb1
est(f"Placa: espessura total {T_PLACA} (proxy = T - 1; registro: TBD); divisão componentes 2,4 / PCB 1,6 / tela o resto, estimada")
P["Placa_PCB_D36.5"] = cylz(18.25, z_pcb0, z_pcb1)                                        # Ø36,5 (registro, oficial)
P["Placa_Tela_modulo"] = cylz(17.5, z_disp0, ZF - 0.4)                                    # EST: Ø35
P["Placa_Tela_vidro"] = cylz(17.5, ZF - 0.4, ZF)                                          # EST: Ø35 (aparece pela janela Ø35,4)
P["Placa_Tela_area_ativa"] = cylz(16.2, ZF, ZF + 0.02)                                    # Ø32,4 (registro, oficial)
est("Tela: módulo e vidro Ø35 estimados (área ativa Ø32,4 é oficial)")
usb_z = (z_pcb0 + z_pcb1)/2                                                               # EST: conector mid-mount
usb = lbox(-21.25, -13.0, -6.405, 6.405, usb_z - 1.63, usb_z + 1.63)                      # 12,81 de largura, ponta em -21,25 (registro)
usb = usb.cut(lbox(-21.3, -14.0, -4.17, 4.17, usb_z - 1.0, usb_z + 1.0))                  # boca 8,34 x 2,0 (EST, só visual)
P["Placa_USB-C"] = usb
est("USB-C: altura 3,26, profundidade 8,25 e boca estimadas; z no meio do PCB (mid-mount presumido)")
# --- dorso da placa, posições MEDIDAS na foto oficial com cotas (Waveshare wiki, desenho 'Dimensions'; escala = R 18,25 -> 13,34 px/mm,
# centro do círculo em (477;397) px; precisão ~0,3 mm). Foto = vista por trás; no puck a placa está girada 90 graus: x_puck = -y_foto, y_puck = -x_foto (corrigido na v0.6e).
def pic(xf, yf): return (-yf, -xf)       # v0.6e: quiralidade CORRIGIDA (a foto é a vista por trás; rotação de 90 graus, sem espelhar)
def pbox(xf, yf, dx, dy, h, rot=False):          # caixa centrada em (xf;yf) da foto, dx/dy no quadro da foto, altura h abaixo do dorso do PCB
    cx, cy = pic(xf, yf); wx, wy = (dy, dx)
    return lbox(cx - wx/2, cx + wx/2, cy - wy/2, cy + wy/2, z_pcb0 - h, z_pcb0)
P["Placa_MX1.25_bateria"] = pbox(-6.1, 8.4, 4.7, 5.0, 3.4).cut(pbox(-6.1, 9.9, 3.6, 2.2, 3.0))  # posição medida; corpo 4,7 x 5,0 EST; h 3,4 EST
est("Conector MX1.25: posição medida na foto (x_foto -6,1; y_foto 8,4); tamanho EST (registro: TBD); pino 1 = VBAT a conferir")
P["Placa_ESP32-S3_QFN56"] = pbox(-3.5, -7.7, 7.0, 7.0, 0.85)                                       # QFN56 7x7 (datasheet Espressif); posição medida
P["Placa_Flash_SOP8"] = pbox(5.1, -6.2, 5.3, 5.3, 1.9).union(pbox(5.1, -6.2, 5.3, 7.9, 0.25))      # Winbond 25Q128JVSQ (SOIC-8 208 mil): corpo 5,3 x 5,3, terminais 7,9; altura EST 1,9
P["Placa_BOOT"] = pbox(-10.4, -9.7, 3.6, 3.6, 1.5); P["Placa_RESET"] = pbox(10.5, -9.7, 3.6, 3.6, 1.5)  # tácteis SMD: 3,6 x 3,6 x 1,5 EST
P["Placa_IMU_QMI8658"] = pbox(-2.0, 1.0, 2.5, 3.0, 0.9); P["Placa_CI_aux1"] = pbox(-5.6, 1.1, 3.0, 3.0, 1.0); P["Placa_CI_aux2"] = pbox(0.7, -0.2, 3.0, 3.0, 1.0)
P["Placa_Regulador_SOT23"] = pbox(-0.4, 6.1, 3.0, 2.6, 1.1)
import os
if os.environ.get("DESKMIND_HDR") == "1":      # OPCIONAL: com os headers a fiação atual (pads nominais) atravessa os corpos; refazer após o pinout real
    P["Placa_Conn_H1_2x10"] = pbox(-13.5, 0.3, 5.0, 12.7, HDR_H); P["Placa_Conn_H2_2x10"] = pbox(13.5, 0.3, 5.0, 12.7, HDR_H)  # fêmea 2x10 passo 1,27 (foto/NuttX); 27,00 entre os centros (oficial); altura EST
est(f"Dorso: QFN 7x7 e flash 208 mil (datasheets) e posições medidas na foto; tácteis, CIs auxiliares e IMU com tamanho EST; headers fêmea 2x10: corpo 5,0 x 12,7 medido na foto, ALTURA {HDR_H} EST/TBD")
# pads de solda (posição nominal por conveniência; ORDEM REAL DOS PINOS = TBD)
PADZ = z_pcb0
# v0.6-T6,7: furos REAIS dos headers (STEP: colunas x_step ±12,865/±14,135, passo 1,27; linhas a partir de y_step -5,535) com a pinagem H1/H2 do esquema V1.1.
# SUPOSIÇÕES (sem fonte): pino 1 na ponta do lado do USB-C (silk "H1"/"H2" fica nessa ponta na foto) e pinos ímpares na coluna EXTERNA. Mapa STEP->puck: x_puck = y_step; y_puck = -x_step.
def furo(header, pino):
    lin = (pino - 1)//2; ext = (pino % 2 == 1)
    xs = (14.135 if ext else 12.865)*(1 if header == "H2" else -1)
    return (round(-5.535 + 1.27*lin, 3), round(-xs, 3))
pads = {"GND": furo("H2", 2), "3V3": furo("H2", 4), "I2S_BCLK": furo("H2", 18), "I2S_WS": furo("H2", 20), "MIC_SD": furo("H2", 19),
        "AMP_DIN": furo("H1", 19), "SD_MODE": furo("H1", 13), "PTT": furo("H1", 17), "MUTE": furo("H1", 15), "GND_BTN": furo("H1", 20)}
est("Pads GPIO: posição e ordem nominais (rows de headers a ±13,5 inferidas de 'furos a 27,00'); pinout real TBD")
padsol = None
for n, (x, y) in pads.items():
    c = lbox(x - 0.55, x + 0.55, y - 0.55, y + 0.55, PADZ - 0.1, PADZ)
    padsol = c if padsol is None else padsol.union(c)
P["Placa_pads_GPIO"] = padsol

# ---- v0.6-T6,7: placa a partir do STEP OFICIAL da Waveshare (sem os headers), no lugar da placa modelada à mão
for _k in [k for k in P if k.startswith("Placa_") and k != "Placa_pads_GPIO"]: del P[_k]
_STEP = os.path.join(AQUI, "..", "..", "..", "datasheets", "placas", "waveshare_wiki_20261215", "zip_hw", "ESP32-S3-LCD-1.28", "ESP32-S3-LCD-1_28.stp")
_g = {"Placa_Tela_modulo": [], "Placa_PCB_STEP": [], "Placa_USB-C": [], "Placa_botoes": [], "Placa_MX1.25": [], "Placa_CI": [], "Placa_passivos": []}
for _so in cq.importers.importStep(_STEP).solids().vals():
    _b = _so.BoundingBox(); _v = _so.Volume(); _ac = -3.4 - _b.zmin
    if _v > 1000 and _b.zmax > -0.1: _k = "Placa_Tela_modulo"
    elif _v > 1000: _k = "Placa_PCB_STEP"
    elif 120 < _v < 130 and abs(_b.xmin) > 11.9: continue                                   # headers: fora (decisão: 6,7 mm)
    elif _b.ymax < -13.0 and _b.ymin < -20.0 and _v > 40: _k = "Placa_USB-C"
    elif 25 < _v < 35 and _ac >= 2.0: _k = "Placa_botoes"
    elif 45 < _v < 50 and _b.xmin < -3 and _b.xmax < -3: _k = "Placa_MX1.25"
    elif _v < 3.0: _k = "Placa_passivos"
    else: _k = "Placa_CI"
    _g[_k].append(_so.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), -90).translate(cq.Vector(0, 0, ZF)))   # x_puck = y_step; y_puck = -x_step; frente em z = ZF
for _k, _l in _g.items(): P[_k] = cq.Workplane("XY").newObject([cq.Compound.makeCompound(_l)])
est("Placa: geometria do STEP OFICIAL Waveshare (agrupada por tamanho/posição; sem headers); mapeamento STEP->puck: x=y_step, y=-x_step, z=ZF+z_step")

# ============ Bateria LiPo 603040 (célula nominal 6 x 30 x 40; envelope 31 x 41 x 6,5 do CAD)
bz = (Z_BAT0 + Z_BAT1)/2
cel = lbox(-2 - 15.0, -2 + 15.0, -20.0, 20.0, bz - 3.0, bz + 3.0).edges("|Z").fillet(1.0)
P["Bateria_603040_celula"] = cel
BAT_POS_X, BAT_NEG_X = 9.5, 12.0
tabs = lbox(BAT_NEG_X - 1.0, BAT_NEG_X + 1.0, -23.0, -20.0, bz - 0.05, bz + 0.05).union(lbox(BAT_POS_X - 1.0, BAT_POS_X + 1.0, -23.0, -20.0, bz - 0.05, bz + 0.05))
P["Bateria_603040_abas"] = tabs
est("Bateria: abas (2,0 de largura, 3,0 de saída, em x=+9,5 e +12,0) estimadas; PCM de proteção NÃO modelado (tamanho TBD; risco de precisar mais comprimento)")

# ============ Amplificador MAX98357A em PLACA PRÓPRIA (PROJETO v0.6: 7,5 x 14,0 x 1,0, ao lado da bateria; a desenhar no KiCad)
az0 = Z_AMP0; AMP_TOP = az0 + 1.0
P["Amp_PCB"] = lbox(AMP_X[0], AMP_X[1], AMP_Y[0], AMP_Y[1], az0, AMP_TOP)
acx, acy = (AMP_X[0] + AMP_X[1])/2 + 0.8, (AMP_Y[0] + AMP_Y[1])/2
P["Amp_CI_MAX98357A"] = lbox(acx - 1.5, acx + 1.5, acy - 1.5, acy + 1.5, AMP_TOP, AMP_TOP + 0.75)       # QFN 3 x 3 x 0,75 (datasheet, oficial)
# 7 passivos 0603 (o 7o: 2 kohm em série com SD_MODE, exigido pelo datasheet quando VDD < VDDIO)
# (6 originais:) (1,6 x 0,8 x 0,5), todos na borda de 7,5 mm da placa (o antigo da direita invadia 0,25 mm): 10 uF e 100 nF (desacoplamento VIN, SUPOSTO), 2 x 33 ohm (série em BCLK e DIN, SUPOSTO), 100 k (pull-down de MIC_SD, SUPOSTO)
_pas = [(-3.2, -1.6, 2.2, 3.0), (-0.8, 0.8, 2.2, 3.0), (1.2, 2.8, 2.2, 3.0), (-3.2, -1.6, -3.4, -2.6), (-0.8, 0.8, -3.4, -2.6), (1.0, 2.6, -3.4, -2.6), (-0.8, 0.8, 3.4, 4.2)]   # o 7o (2 k em série com SD_MODE) numa terceira linha
P["Amp_passivos"] = None
for _x0, _x1, _y0, _y1 in _pas:
    _c = lbox(acx + _x0, acx + _x1, acy + _y0, acy + _y1, AMP_TOP, AMP_TOP + 0.5)
    P["Amp_passivos"] = _c if P["Amp_passivos"] is None else P["Amp_passivos"].union(_c)
amp_pads = {"VIN": -10.5, "GND": -9.2, "SD": -7.9, "GAIN": None, "DIN": -6.6, "BCLK": -5.3, "LRC": -4.0, "OUT+": -1.2, "OUT-": -2.5}   # y dos pads (coluna na borda oeste)
amp_pads = {k: v for k, v in amp_pads.items() if v is not None}
AMP_PAD_X = AMP_X[0] + 0.7
ap = None
for n, y in amp_pads.items():
    c = lbox(AMP_PAD_X - 0.6, AMP_PAD_X + 0.6, y - 0.5, y + 0.5, AMP_TOP, AMP_TOP + 0.08)
    ap = c if ap is None else ap.union(c)
P["Amp_pads"] = ap
est("Amp: placa própria (PROJETO, não existe ainda): 7,5 x 14,0 x 1,0, CI QFN 3x3x0,75 (oficial), 6 passivos 0603 1,6x0,8x0,5 (10 uF, 100 nF, 2x33 ohm, 100 k: valores SUPOSTOS) e 8 pads (passo 1,3) na borda oeste, todos estimados; GAIN fica sem ligar (9 dB padrão, 100 k a definir)")

# ============ Alto-falante SP-1511S-2 (15,0 x 11,0 x 2,85)
zc = (Z_IN0 + Z_IN1)/2
spk = lbox(-7.5, 7.5, -1.425, 1.425, zc - 5.5, zc + 5.5)
spk = spk.cut(lbox(-6.5, 6.5, 1.125, 1.5, zc - 4.5, zc + 4.5))                              # rebaixo da membrana (EST)
P["Speaker_SP-1511S-2"] = place(spk, 0.0, SPK[1], 0.0)
SPK_TAB_Z = zc - 4.0
spk_tabs = lbox(-6.0, -5.0, -1.9, -1.425, SPK_TAB_Z - 0.5, SPK_TAB_Z + 0.5).union(lbox(5.0, 6.0, -1.9, -1.425, SPK_TAB_Z - 0.5, SPK_TAB_Z + 0.5))
P["Speaker_terminais"] = place(spk_tabs, 0.0, SPK[1], 0.0)
est("Speaker: rebaixo da membrana e terminais (1,0 x 0,5 x 1,0) estimados; PDF do fabricante não obtido")

# ============ Botões B3F-1000 (6 x 6; 4,3 de altura) + pino atuador impresso
def botao(ang, nome):
    b = lbox(-3.0, 3.0, -2.15, 0.85, BOT_Z - 3.0 - BOT_Z, BOT_Z + 3.0 - BOT_Z)
    b = b.union(W(cq.Solid.makeCylinder(1.75, 1.3, cq.Vector(0, 0.85, 0), cq.Vector(0, 1, 0))))
    legs = None
    for lx in (-2.25, 2.25):
        for lz in (-2.25, 2.25):
            l = lbox(lx - 0.25, lx + 0.25, -3.15, -2.15, lz - 0.25, lz + 0.25)
            legs = l if legs is None else legs.union(l)
    b = b.union(legs)
    P[f"Botao_{nome}"] = place(b.translate((0, 0, 0)), ang, 24.5, BOT_Z)
    pino = W(cq.Solid.makeCylinder(1.4, 3.05, cq.Vector(0, 2.15, 0), cq.Vector(0, 1, 0))).union(
        W(cq.Solid.makeCylinder(2.2, 0.8, cq.Vector(0, 2.15, 0), cq.Vector(0, 1, 0))))
    P[f"Botao_{nome}_pino"] = place(pino, ang, 24.5, BOT_Z)
    return pino
pino_local = botao(POS_PTT[0], "PTT"); botao(POS_MUTE[0], "Mute")
est("B3F-1000: corpo 3,0 + êmbolo Ø3,5 x 1,3 e 4 terminais 0,5 x 1,0 estimados (só a caixa 6 x 6 x 4,3 é do registro)")
est("Pino atuador impresso Ø2,8 (novo): sem ele o êmbolo fica a 3,35 mm da face externa e o dedo não o alcança no furo Ø3,5")

# ============ Microfone ICS-43434 em flex EV_ICS-43434-FX (cabeça 6,2 x 3,5; cauda 25)
mic_plate = lbox(-2.2, 2.2, 0.35, 0.65, -2.29, 6.2)       # cabeça OFICIAL AN-000088: 8,49 x 4,40 (eixo longo ao longo de z, para o lado da cauda: z -2,29..6,20 a partir da porta).cut(W(cq.Solid.makeCylinder(0.3, 0.5, cq.Vector(0, 0.3, 0), cq.Vector(0, 1, 0))))
mic_chip = lbox(-1.75, 1.75, -0.63, 0.35, -1.325, 1.325)                                      # 3,5 x 2,65 x 0,98 (datasheet, oficial)
P["Mic_flex_cabeca"] = place(mic_plate, POS_MIC[0], POS_MIC[1], BOT_Z)
P["Mic_ICS-43434_chip"] = place(mic_chip, POS_MIC[0], POS_MIC[1], BOT_Z)
est("Mic: espessura da cabeça 1,3 e furo de som Ø0,6 estimados; cauda de 3,5 de largura e 0,3 de espessura (largura estimada)")

# ============ carcaça no quadro do puck (para a vista interna) e exportação
CASCA = {"Casca_corpo": corpo, "Casca_tampa": tampa, "Casca_bisel": ns["bisel"]}
if anel is not None: CASCA["Casca_anel"] = anel
for k, p_ in enumerate(parafusos, 1): CASCA[f"Casca_parafuso{k}"] = p_
# ============ exporta peças
os.makedirs(os.path.join(AQUI, "stl_comp_v06" + SUF), exist_ok=True)
for n, sol in list(P.items()) + list(CASCA.items()):
    cq.exporters.export(sol, os.path.join(AQUI, "stl_comp_v06" + SUF, n + ".stl"), tolerance=0.01, angularTolerance=0.1)

# ============ FIAÇÃO (polilinhas no quadro do puck, mm). Fio: Ø0,6 (EST); fios da bateria Ø0,8 (EST)
D_FIO, D_BAT, D_MIC = 0.6, 0.8, 0.25
SH = Z_BAT1 - 12.0                          # deslocamento vertical em relação à v0.5 (bateria agora termina em 8,5)
ZW = 13.0 + SH                              # corredor entre o topo da bateria e o dorso da placa
ZA = AMP_TOP + 0.4                          # nível dos fios sobre o amp
wires = []
def add(nome, net, cor, pts, d=D_FIO, own=()):
    wires.append({"nome": nome, "net": net, "cor": cor, "d": d, "pts": [list(map(float, p)) for p in pts], "own": list(own)})
def pad3(nome): x, y = pads[nome]; return (x, y, PADZ)

# --- cauda do flex do mic (fita) : sobe pela parede, dobra para dentro, corre no corredor até perto do centro
ang_m = POS_MIC[0]; r_flex = POS_MIC[1] + 0.5
head_top = BOT_Z + 6.2; FLEX_L = 25.0 - 2.29 - 6.2; z_fx = 12.75 + SH + 0.0
len_v = z_fx - head_top
len_h = FLEX_L - len_v
r_end = r_flex - len_h
_p = lp(ang_m, r_flex, z_fx, 0, 0)
flex_pts = [lp(ang_m, r_flex, head_top, 0, 0), _p, (_p[0] + len_h, _p[1], z_fx)]     # v0.6d: corre para LESTE ao longo da fileira de pads (y ~ -13), fora do MX1.25 real (medido na foto)
flex = {"pts": [list(map(float, p)) for p in flex_pts], "largura": 3.5, "espessura": 0.3, "L": FLEX_L, "cor": "ambar"}
est("Fios do mic Ø0,25 (fio esmaltado AWG 34-36; passo dos contatos 0,5 não aceita fio de Ø0,6); demais fios Ø0,6 (AWG 28-30) e bateria Ø0,8, todos estimados")
est("Flex do mic: caminho (sobe pela parede, dobra, corre no corredor) escolhido por mim; 6 contatos assumidos a 0,5 mm de passo")
# contatos na ponta (6 vias, passo 0,5, ao longo da tangente)
ang_r = math.radians(ang_m)
tdir = (0.0, 1.0)
ex, ey, ez = flex_pts[-1]
contatos = [(ex + tdir[0]*off, ey + tdir[1]*off, z_fx + 0.15) for off in (-1.25, -0.75, -0.25, 0.25, 0.75, 1.25)]
# --- fios do mic: 3V3, GND(+LR), SCK(BCLK), WS, SD -> escolhe a atribuição contato->pad que não cruza
mic_nets = [("MIC_3V3", "3V3", "vermelho"), ("MIC_GND", "GND", "preto"), ("MIC_SCK", "I2S_BCLK", "verde"),
            ("MIC_WS", "I2S_WS", "azul"), ("MIC_SD", "MIC_SD", "amarelo")]
def cross2d(a, b, c, d):
    def o(p, q, r): return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    return o(a, b, c)*o(a, b, d) < 0 and o(c, d, a)*o(c, d, b) < 0
# v0.6-T6,7: ordem REAL dos contatos da flex (AN-000088): 1 LR, 2 WS, 3 SD, 4 SCK, 5 VDD, 6 GND (índices 0..5). Sentido ao longo da tangente: DESKMIND_FLIPPIN=1 inverte.
_ordem = {"MIC_3V3": 4, "MIC_GND": 5, "MIC_SCK": 3, "MIC_WS": 1, "MIC_SD": 2}
_perm = tuple((5 - _ordem[n]) if os.environ.get("DESKMIND_FLIPPIN") == "1" else _ordem[n] for n, _, _ in mic_nets)
best = ((0, 0.0), _perm)
for i, (nome, padn, cor) in enumerate(mic_nets):
    c = contatos[best[1][i]]; p = pad3(padn)
    zl = [(10.0, 10.45, 10.9, 11.35, 11.8)[int(c)] for c in os.environ.get("DESKMIND_ML", "24130")][i]         # níveis a 0,3 mm (corredor da v0.6b: 8,3 a 9,6)                      # níveis diferentes no corredor (fios vizinhos não se tocam)
    add(nome, padn, cor, [c, (c[0], c[1], zl), (p[0], p[1] + 0.4*(i % 2 + 1), zl), (p[0], p[1] + 0.4*(i % 2 + 1), p[2])], d=D_MIC, own=("Mic_flex",))

_lr = 0 if os.environ.get("DESKMIND_FLIPPIN") != "1" else 5
_gd = best[1][1]
_cl, _cg = contatos[_lr], contatos[_gd]
add("MIC_LR_JUMPER", "GND", "preto", [_cl, (_cl[0], _cl[1], _cl[2] + 0.6), (_cg[0], _cg[1], _cg[2] + 0.6), _cg], d=D_MIC, own=("Mic_flex",))     # LR (pino 1) -> GND (pino 6): obrigatório, senão o canal fica flutuante
est("Mic: pino LR ligado ao GND por jumper sobre a flex (AN-000088: pino 1 = LR, pino 6 = GND)")

# --- amp <-> placa (5 fios): pad -> corredor -> raia ao sul (y<-14,5) -> desce ao lado da bateria (x=14,2) -> pad na borda oeste do amp
XV = 14.2
raias = {"GND": -18.6, "SD_MODE": -17.8, "I2S_BCLK": -17.0, "I2S_WS": -16.2, "AMP_DIN": -15.4}      # v0.6-T6,7: a raia mais ao sul é a do fio com menor x (sem cruzamentos)
XOFF = {"GND": 0.0, "SD_MODE": 0.0, "I2S_BCLK": 0.0, "I2S_WS": 0.0, "AMP_DIN": -1.05}      # deslocamento do trilho vertical (pads de mesmo x)
ZWA = ZW + 0.2                                  # nível dos fios do amp (botões ficam em ZW-0,2)      # raia mais ao sul = perna final mais baixa
nivel = {"GND": 3.45, "SD_MODE": 4.30, "I2S_BCLK": 5.15, "I2S_WS": 6.00, "AMP_DIN": 6.85}      # nível cresce com a raia para o norte (o fio mais ao norte desce menos)            # altura da perna final (empilhadas na faixa x=14,2)
for nome, padn, ampn, cor in (("AMP_GND", "GND", "GND", "preto"), ("AMP_SD", "SD_MODE", "SD", "laranja"),
                              ("AMP_DIN", "AMP_DIN", "DIN", "cinza"), ("AMP_BCLK", "I2S_BCLK", "BCLK", "verde"),
                              ("AMP_LRC", "I2S_WS", "LRC", "azul")):
    y_p = amp_pads[ampn]; p = pad3(padn); xw = p[0] - 0.35 - XOFF[padn]; yl = raias[padn]; zk = nivel[padn]
    add(nome, padn, cor, [(xw, p[1], p[2]), (xw, p[1], ZWA), (xw, yl, ZWA), (XV, yl, ZWA), (XV, yl, zk), (XV, y_p, zk), (AMP_PAD_X, y_p, zk), (AMP_PAD_X, y_p, AMP_TOP)], own=("Amp",))
# --- alimentação do amp (VBAT) direto da aba da bateria, por fora (y=-22,6), sobe pela borda leste da bateria
zv = bz + 0.9                                  # VIN sobe um pouco para passar por cima da aba negativa
add("AMP_VIN_VBAT", "VBAT", "vermelho", [(BAT_POS_X, -22.0, bz), (BAT_POS_X, -22.0, zv), (BAT_POS_X, -21.4, zv), (15.0, -21.4, zv), (15.0, amp_pads["VIN"], zv), (AMP_PAD_X, amp_pads["VIN"], zv),
                                         (AMP_PAD_X, amp_pads["VIN"], AMP_TOP)], own=("Bateria_603040_abas", "Amp"))   # VSYS (H2-3) testado e DESCARTADO no CAD: o furo cai sobre os contatos da flex do mic (colisão de fios)

# --- bateria -> MX1.25 da placa
MXX, MXY0 = -8.4, 3.75                       # MX1.25 real (puck, após corrigir a quiralidade): centro x -8,4; y +6,1; face sul em y +3,75 (pinos escalonados em x, EST; pino 1 = VBAT a confirmar)
ZM = z_pcb0 - 1.7                            # meia altura do conector
add("BAT_POS", "VBAT", "vermelho", [(BAT_POS_X, -22.0, bz), (BAT_POS_X, -21.8, bz), (BAT_POS_X, -21.8, ZM), (-12.4, -21.8, ZM), (-12.4, 2.9, ZM), (MXX - 2.0, 2.9, ZM), (MXX - 2.0, MXY0 + 0.3, ZM)],
    d=D_BAT, own=("Bateria_603040_abas", "Placa_MX1.25"))
add("BAT_NEG", "GND", "preto", [(BAT_NEG_X, -22.0, bz), (BAT_NEG_X, -22.8, bz), (BAT_NEG_X, -22.8, ZM - 0.9), (-11.4, -22.8, ZM - 0.9), (-11.4, 2.2, ZM - 0.9), (MXX - 0.8, 2.2, ZM - 0.9), (MXX - 0.8, MXY0 + 0.3, ZM - 0.9)],
    d=D_BAT, own=("Bateria_603040_abas", "Placa_MX1.25"))
# --- speaker: amp OUT± (borda oeste) -> sobe por fora da bateria (x=14,0 / 15,0) -> corredor sobre a bateria -> terminais
ZS = ZW - 0.25                                # nível de corredor dos fios do speaker (sob o dorso da placa)
for nome, pad_, xs, xr, lane, xt, cor in (("SPK_POS", "OUT+", 15.0, 15.0, 17.0, 5.5, "vermelho"), ("SPK_NEG", "OUT-", 14.0, 14.0, 15.0, -5.5, "preto")):
    yo = amp_pads[pad_]; y_up = 21.4
    add(nome, "SPK" + ("+" if nome.endswith("POS") else "-"), cor,
        [(AMP_PAD_X, yo, AMP_TOP), (AMP_PAD_X, yo, ZA), (xr, yo, ZA), (xr, lane, ZA), (xr, lane, ZS), (xt, lane, ZS), (xt, y_up, ZS), (xt, y_up, SPK_TAB_Z),
         (xt, SPK[1] - 1.425 - 0.45, SPK_TAB_Z)], own=("Amp", "Speaker_terminais"))
# --- botões: GPIO e GND até as pernas internas (z superior)
def perna(ang, lx, lz): return lp(ang, 24.5, BOT_Z, lx, -3.15, lz)
for ang, nome, padn in ((POS_PTT[0], "PTT", "PTT"), (POS_MUTE[0], "MUTE", "MUTE")):
    pa_, pg_ = pad3(padn), pad3("GND_BTN")
    opcoes = []
    for lsig, lgnd in ((-2.25, 2.25), (2.25, -2.25)):
        ps, pg = perna(ang, lsig, 2.25), perna(ang, lgnd, 2.25)
        opcoes.append((int(cross2d(pa_[:2], ps[:2], pg_[:2], pg[:2])), math.dist(pa_[:2], ps[:2]) + math.dist(pg_[:2], pg[:2]), ps, pg))
    _, _, ps, pg = min(opcoes, key=lambda o: o[:2])
    for tipo, pn, cor, pe in (("SIG", padn, "amarelo", ps), ("GND", "GND_BTN", "preto", pg)):
        p = pad3(pn)
        add(f"{nome}_{tipo}", pn, cor, [(p[0], p[1], p[2]), (p[0], p[1], ZW - 0.5), (pe[0], pe[1], ZW - 0.5), pe], own=(f"Botao_{nome.capitalize() if nome == 'MUTE' else nome}",))

# ============ verificações: fio x peça (cilindros) e fio x fio
def seg_solid(a, b, d):
    v = np.array(b) - np.array(a); L = float(np.linalg.norm(v))
    return None if L < 1e-6 else cyl(d/2, a, tuple(v/L), L)
shell = {"corpo": corpo, "tampa": tampa}
if anel is not None: shell["anel"] = anel
for k, p in enumerate(parafusos, 1): shell[f"parafuso{k}"] = p
alvos = dict(shell); alvos.update({k: v for k, v in P.items() if not k.endswith("_pino")})
rel = {"fios": {}, "colisoes_fio_peca": [], "fio_fio_min": [], "ok": True, "estimados": EST}
def vol(w): return sum(s.Volume() for s in w.vals())
def pts_shorten(pts, e=0.6):
    a, b = np.array(pts[0]), np.array(pts[1]); u = (b - a)/np.linalg.norm(b - a); pts = [tuple(a + u*e)] + pts[1:]
    a, b = np.array(pts[-1]), np.array(pts[-2]); u = (b - a)/np.linalg.norm(b - a); pts = pts[:-1] + [tuple(a + u*e)]
    return pts
for w in wires:
    pts = [tuple(p) for p in w["pts"]]
    L = sum(math.dist(pts[i], pts[i+1]) for i in range(len(pts) - 1))
    rel["fios"][w["nome"]] = {"net": w["net"], "comprimento_mm": round(L, 1)}
    chk = pts_shorten(pts)
    for i in range(len(chk) - 1):
        s = seg_solid(chk[i], chk[i+1], w["d"])
        if s is None: continue
        for nome, a in alvos.items():
            if any(nome.startswith(o) for o in w["own"]): continue
            v = vol(s.intersect(a))
            if v > 0.005:
                rel["colisoes_fio_peca"].append(f'{w["nome"]} seg{i} x {nome}: {v:.3f} mm3'); rel["ok"] = False
def segdist(p1, p2, q1, q2):
    p1, p2, q1, q2 = map(np.array, (p1, p2, q1, q2)); d1, d2, r = p2 - p1, q2 - q1, p1 - q1
    a, e, f = d1 @ d1, d2 @ d2, d2 @ r; c = d1 @ r; b = d1 @ d2; den = a*e - b*b
    s = 0.0 if den < 1e-12 else min(1, max(0, (b*f - c*e)/den)); t = (b*s + f)/e if e > 1e-12 else 0.0
    if t < 0: t = 0.0; s = min(1, max(0, -c/a)) if a > 1e-12 else 0.0
    elif t > 1: t = 1.0; s = min(1, max(0, (b - c)/a)) if a > 1e-12 else 0.0
    return float(np.linalg.norm((p1 + d1*s) - (q1 + d2*t)))
fio_fio = []
for i, j in itertools.combinations(range(len(wires)), 2):
    FA, FB = wires[i], wires[j]; dm = 1e9
    pa, pb = pts_shorten([tuple(p) for p in FA["pts"]], 1.2), pts_shorten([tuple(p) for p in FB["pts"]], 1.2)
    for a in range(len(pa) - 1):
        for b in range(len(pb) - 1): dm = min(dm, segdist(pa[a], pa[a+1], pb[b], pb[b+1]))
    folga = dm - (FA["d"] + FB["d"])/2
    if folga < 0.05 and FA["net"] != FB["net"]:
        fio_fio.append((FA["nome"], FB["nome"], round(folga, 2))); rel["ok"] = False
rel["fio_fio_min"] = fio_fio
# fita do flex x peças (usa caixa fina)
nflex = len(flex_pts)
for i in range(nflex - 1):
    a, b = np.array(flex_pts[i]), np.array(flex_pts[i+1]); u = (b - a)/np.linalg.norm(b - a)
    s = seg_solid(tuple(a + u*0.3), tuple(b - u*0.3), 0.3)
    for nome, t in alvos.items():
        if nome.startswith("Mic_flex") or nome.startswith("Mic_ICS"): continue
        v = vol(s.intersect(t))
        if v > 0.005: rel["colisoes_fio_peca"].append(f"flex seg{i} x {nome}: {v:.3f} mm3"); rel["ok"] = False

nets = {"VBAT": ["Bateria +", "Placa MX1.25 pino 1 (a confirmar)", "Amp VIN"], "GND": ["Bateria -", "Placa GND", "Amp GND", "Mic GND+LR", "PTT GND", "Mute GND"],
        "3V3": ["Placa 3V3", "Mic VDD"], "I2S_BCLK": ["Placa GPIO4", "Amp BCLK", "Mic SCK"], "I2S_WS": ["Placa GPIO5", "Amp LRC", "Mic WS"],
        "MIC_SD": ["Placa GPIO13", "Mic SD"], "AMP_DIN": ["Placa GPIO14", "Amp DIN"], "SD_MODE": ["Placa GPIO17", "Amp SD"],
        "PTT": ["Placa GPIO15", "Botão PTT"], "MUTE": ["Placa GPIO16", "Botão Mute"], "SPK+": ["Amp OUT+", "Speaker +"], "SPK-": ["Amp OUT-", "Speaker -"]}
json.dump({"fios": wires, "flex": flex, "contatos_flex": contatos, "nets": nets, "pads": {k: list(v) for k, v in pads.items()},
           "T": float(T_), "A": float(A_)}, open(os.path.join(AQUI, f"fiacao-v06{SUF}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rel, open(os.path.join(AQUI, f"relatorio-fiacao-v06{SUF}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# pino atuador para impressão (deitado, 2 peças)
os.makedirs(os.path.join(AQUI, "impressao_v06"), exist_ok=True)
pino = W(cq.Solid.makeCylinder(2.2, 0.8, cq.Vector(0, 0, 0), cq.Vector(0, 0, 1))).union(W(cq.Solid.makeCylinder(1.4, 3.85, cq.Vector(0, 0, 0.0), cq.Vector(0, 0, 1))))
two = pino.union(pino.translate((7.0, 0, 0)))
cq.exporters.export(two, os.path.join(AQUI, "impressao", "botao_pino_x2.stl"), tolerance=0.01, angularTolerance=0.05)
print("FIACAO", "OK" if rel["ok"] else "PROBLEMAS", json.dumps({k: rel[k] for k in ("colisoes_fio_peca", "fio_fio_min")}, ensure_ascii=False))
print("FIOS", {k: v["comprimento_mm"] for k, v in rel["fios"].items()})

# ---- verificação extra (variante T6,7): cabeça da flex x casca e x demais peças
for _n, _s in list(CASCA.items()) + [(k, v) for k, v in P.items() if k != "Mic_flex_cabeca" and not k.startswith("Mic_ICS")]:
    try: _v = P["Mic_flex_cabeca"].intersect(_s).val().Volume()
    except Exception: _v = 0.0
    if _v > 0.005: print("CABECA_FLEX x", _n, round(_v, 3), "mm3")
print("CABECA_FLEX verificada")

# ---- VERIFICAÇÃO GERAL (variante T6,7): sólido a sólido (os compostos da placa são explodidos; filtro por bbox antes da booleana)
_todas = dict(P); _todas.update(CASCA)
_sol = []
for _n, _w in _todas.items():
    for _s in _w.val().Solids(): _sol.append((_n, _s, _s.BoundingBox()))
_cont = {}
for _i in range(len(_sol)):
    for _j in range(_i + 1, len(_sol)):
        (a, SA, A), (b, SB, B) = _sol[_i], _sol[_j]
        if a == b or (a.startswith("Casca_") and b.startswith("Casca_")): continue
        if (a.startswith("Placa_") and b.startswith("Placa_")): continue              # peças do STEP entre si: modelo do fabricante
        if A.xmax < B.xmin or B.xmax < A.xmin or A.ymax < B.ymin or B.ymax < A.ymin or A.zmax < B.zmin or B.zmax < A.zmin: continue
        try: _v = SA.intersect(SB).Volume()
        except Exception: _v = -1.0
        if _v > 0.005 or _v < 0: _cont[(a, b)] = round(_cont.get((a, b), 0) + _v, 3)
print("VERIFICACAO_GERAL solidos:", len(_sol), "pares com interferencia:", len(_cont))
for k_, v_ in _cont.items(): print("INTERFERENCIA", k_, v_, "mm3")
