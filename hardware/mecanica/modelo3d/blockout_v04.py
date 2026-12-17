"""Blockout paramétrico do puck DeskMind (layout v0.4) para Blender.

Uso (a pedido do usuário, autorizado em 2026-12-14):
    blender -b --python blockout_v04.py -- [T] [A]
T = espessura da placa Waveshare com a tela (padrão 7.5, limite com H=22);
A = altura do anel espaçador (padrão 0). Se T > 7.5 + A o relatório reprova a pilha.

Unidades: mm (1 unidade do Blender = 1 mm). Eixos: X à direita de quem olha a tela, Y para cima,
Z da face traseira (z=0) para a tela. Cotas vêm de hardware/mecanica/PARAMETROS-CARCACA.md.
Saídas na pasta do script: deskmind_blockout.blend, deskmind_blockout.stl, relatorio-encaixe.md/.json,
render-topo.png (se o render funcionar).
"""
import bpy, bmesh, math, os, sys, json

AQUI = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
T = float(args[0]) if len(args) > 0 else 7.5
A = float(args[1]) if len(args) > 1 else 0.0

# ---------------- parâmetros ----------------
D, PAREDE, TAMPA, GAP = 60.0, 2.0, 1.5, 0.5
H = 22.0 + A
R_EXT, R_INT = D/2, D/2-PAREDE
HIN = H - 2*TAMPA
Z_IN0, Z_IN1 = TAMPA, H-TAMPA            # face interna traseira e frontal
JANELA = 33.4
PARAF_L = 4.0 + A          # M2 x4 (A=0); com anel, trocar por 6 ou 8 (comprimento comercial)

# camadas em Z (de trás para a frente)
Z_AMP0 = Z_IN0 + GAP;            Z_AMP1 = Z_AMP0 + 3.0
Z_BAT0 = Z_AMP1 + GAP;           Z_BAT1 = Z_BAT0 + 6.5
Z_PLC0 = Z_BAT1 + GAP;           Z_PLC1 = Z_PLC0 + T
FOLGA_FRENTE = Z_IN1 - Z_PLC1

# ---------------- utilitários ----------------
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = 'METRIC'
    bpy.context.scene.unit_settings.scale_length = 0.001

def cilindro(nome, r, z0, z1, x=0.0, y=0.0, vert=96):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vert, radius=r, depth=(z1-z0), location=(x, y, (z0+z1)/2))
    o = bpy.context.active_object; o.name = nome; return o

def caixa(nome, cx, cy, cz, sx, sy, sz, rz=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, cz))
    o = bpy.context.active_object; o.name = nome; o.scale = (sx, sy, sz); o.rotation_euler = (0, 0, math.radians(rz))
    bpy.ops.object.transform_apply(scale=True, rotation=True); return o

# v0.5: botões e mic nas paredes laterais altas (ângulo horário a partir do topo, raio do centro)
def polar(ang, rc): a = math.radians(ang); return rc*math.sin(a), rc*math.cos(a)
POS_PTT, POS_MUTE, POS_MIC = (55.0, 24.5), (-63.0, 24.5), (-120.0, 26.0)
SPK = (0.0, 23.75)

def boolean(alvo, cortador, op='DIFFERENCE', apaga=True):
    m = alvo.modifiers.new("b", 'BOOLEAN'); m.operation = op; m.object = cortador; m.solver = 'EXACT'
    bpy.context.view_layer.objects.active = alvo
    bpy.ops.object.modifier_apply(modifier=m.name)
    if apaga: bpy.data.objects.remove(cortador, do_unlink=True)

def orienta(o, rx=0, ry=0, rz=0):
    o.rotation_euler = (math.radians(rx), math.radians(ry), math.radians(rz))
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.transform_apply(rotation=True)

def furo_radial(alvo, ang_deg, r_ini, r_fim, diam, z):
    """Furo cilíndrico radial na parede; ang 0=topo, horário."""
    a = math.radians(ang_deg); L = r_fim-r_ini; rm = (r_ini+r_fim)/2
    c = cilindro("c", diam/2, -L/2, L/2, vert=32)
    # eixo do cilindro = Z local -> radial. Gira Z->radial
    orienta(c, rx=90)           # eixo vira Y
    c.rotation_euler = (0, 0, -a); bpy.context.view_layer.objects.active = c
    bpy.ops.object.transform_apply(rotation=True)
    c.location = (rm*math.sin(a), rm*math.cos(a), z)
    boolean(alvo, c)

# ---------------- cena ----------------
limpa()
col = bpy.data.collections.new("DeskMind"); bpy.context.scene.collection.children.link(col)

# corpo: tubo + placa frontal + janela
Z_B0 = Z_IN0 + A
corpo = cilindro("Carcaca_corpo", R_EXT, Z_B0, H)
corte = cilindro("c", R_INT, Z_B0-0.01, Z_IN1)
boolean(corpo, corte)
janela = cilindro("c", JANELA/2, Z_IN1-0.1, H+0.1)
boolean(corpo, janela)
# bossas M2: r=27, Ø5,5, ângulos livres; furo de inserto Ø3,2
for ang in (40, 130, 195, 335):
    a = math.radians(ang); x, y = 27*math.sin(a), 27*math.cos(a)
    b = cilindro("boss", 2.75, Z_B0, Z_IN1, x, y, 32); boolean(corpo, b, 'UNION')
    f = cilindro("c", 1.6, Z_B0-0.01, Z_B0+4.5, x, y, 24); boolean(corpo, f)
# aberturas: USB-C (esquerda, 13,8 x 4,5; z TBD no centro da placa), alça, botões, mic, grelha do speaker
usb = caixa("c", -R_EXT+PAREDE/2, 0, (Z_PLC0+Z_PLC1)/2, PAREDE+2, 13.8, 4.5); boolean(corpo, usb)
furo_radial(corpo, 160, R_INT-1, R_EXT+1, 3.5, (Z_IN0+Z_IN1)/2)                 # alça
bot_z = (Z_BAT0+Z_PLC0)/2
for (pos, nome) in ((POS_PTT, "PTT"), (POS_MUTE, "Mute")):
    furo_radial(corpo, pos[0], R_INT-1, R_EXT+1, 3.5, bot_z)                    # botão
furo_radial(corpo, POS_MIC[0], R_INT-1, R_EXT+1, 1.0, bot_z)                    # mic
for dx in (-4, -2, 0, 2, 4):                                                    # grelha do speaker (topo)
    ang = math.degrees(math.atan2(SPK[0]+dx, SPK[1]))
    furo_radial(corpo, ang, R_INT-1, R_EXT+1, 1.2, (Z_IN0+Z_IN1)/2+0)
col.objects.link(corpo); bpy.context.scene.collection.objects.unlink(corpo)

# tampa traseira e anel
tampa = cilindro("Carcaca_tampa_traseira", R_EXT, 0, TAMPA)
for ang in (40, 130, 195, 335):
    a = math.radians(ang); f = cilindro("c", 1.6, -0.1, TAMPA+0.1, 27*math.sin(a), 27*math.cos(a), 24); boolean(tampa, f)
for ang in (40, 130, 195, 335):                       # rebaixo da cabeça do parafuso Ø3,8 x 1,2
    a = math.radians(ang); r = cilindro("c", 1.9, -0.1, 1.2, 27*math.sin(a), 27*math.cos(a), 24); boolean(tampa, r)
# lábio de encaixe (1,0 de altura) com entalhes nas bossas; fica dentro do tubo
lab = cilindro("lab", R_INT-0.15, TAMPA-0.01, TAMPA+1.0); lab_in = cilindro("c", R_INT-1.0, TAMPA-0.1, TAMPA+1.1); boolean(lab, lab_in)
for ang in (40, 130, 195, 335):
    a = math.radians(ang); n = cilindro("c", 3.1, TAMPA-0.1, TAMPA+1.1, 27*math.sin(a), 27*math.cos(a), 24); boolean(lab, n)
boolean(tampa, lab, 'UNION')
col.objects.link(tampa); bpy.context.scene.collection.objects.unlink(tampa)

# anel espaçador (só se A > 0): mesma seção da parede, com bossas e furos passantes
if A > 0:
    anel = cilindro("Anel_espacador", R_EXT, Z_IN0, Z_B0); boolean(anel, cilindro("c", R_INT, Z_IN0-0.01, Z_B0+0.01))
    for ang in (40, 130, 195, 335):
        a = math.radians(ang); x, y = 27*math.sin(a), 27*math.cos(a)
        boolean(anel, cilindro("boss", 2.75, Z_IN0, Z_B0, x, y, 32), 'UNION'); boolean(anel, cilindro("c", 1.6, Z_IN0-0.01, Z_B0+0.01, x, y, 24))
    col.objects.link(anel); bpy.context.scene.collection.objects.unlink(anel)

# parafusos M2 (cabeça Ø3,8 x 1,2 rebaixada na tampa; haste Ø2)
parafusos = []
for k, ang in enumerate((40, 130, 195, 335), 1):
    a = math.radians(ang); x, y = 27*math.sin(a), 27*math.cos(a)
    p = cilindro(f"Parafuso_M2x{PARAF_L:g}_{k}", 1.0, 1.2, 1.2+PARAF_L, x, y, 24)
    boolean(p, cilindro("h", 1.9, 0.0, 1.2, x, y, 24), 'UNION')
    col.objects.link(p); bpy.context.scene.collection.objects.unlink(p); parafusos.append(p)

# ---------------- envelopes de componentes ----------------
comp = {}   # nome -> (objeto, camada, fonte)
def env(nome, obj, camada, fonte):
    obj.name = nome; col.objects.link(obj); bpy.context.scene.collection.objects.unlink(obj)
    obj.display_type = 'WIRE'; comp[nome] = (obj, camada, fonte)

env("Placa_Waveshare_Ø36,5", cilindro("p", 36.5/2, Z_PLC0, Z_PLC1), "FRENTE", "wiki Waveshare")
env("Tela_GC9A01_Ø32,4", cilindro("tl", 32.4/2, Z_PLC1-1.8, Z_PLC1), "FRENTE", "wiki Waveshare (Ø); espessura 1,8 ESTIMADA")
env("Placa_USB-C", caixa("u", -(18.25+3.0/2), 0, (Z_PLC0+Z_PLC1)/2, 3.0, 12.81, T), "FRENTE", "wiki Waveshare (saliência ≈3,0)")
env("Bateria_603040", caixa("b", -2.0, 0, (Z_BAT0+Z_BAT1)/2, 31.0, 41.0, 6.5), "MEIO", "varejo; inchaço 0,5")
env("Amp_MAX98357A", caixa("a", 0, 0, (Z_AMP0+Z_AMP1)/2, 19.4, 17.8, 3.0), "TRAS", "Adafruit")
zc = (Z_IN0+Z_IN1)/2
env("Speaker_SP-1511S-2", caixa("s", SPK[0], SPK[1], zc, 15.0, 2.85, 11.0), "TODAS", "DigiKey")
env("Botao_PTT_B3F", caixa("t", *polar(*POS_PTT), bot_z, 6.0, 4.3, 6.0, rz=-POS_PTT[0]), "TODAS", "Omron")
env("Botao_Mute_B3F", caixa("m", *polar(*POS_MUTE), bot_z, 6.0, 4.3, 6.0, rz=-POS_MUTE[0]), "TODAS", "Omron")
env("Mic_flex_ICS-43434", caixa("i", *polar(*POS_MIC), bot_z, 6.2, 1.3, 3.5, rz=-POS_MIC[0]), "TODAS", "TDK AN-000088")

# régua de 50 mm (conferência 1:1)
reg = caixa("Regua_50mm", 0, -36, 0.5, 50, 1.0, 1.0); col.objects.link(reg); bpy.context.scene.collection.objects.unlink(reg)

# ---------------- verificação ----------------
def aabb(o):
    pts = [o.matrix_world @ v.co for v in o.data.vertices]
    xs, ys, zs = [p.x for p in pts], [p.y for p in pts], [p.z for p in pts]
    return (min(xs), max(xs)), (min(ys), max(ys)), (min(zs), max(zs))

def folga_raio(o):
    pts = [o.matrix_world @ v.co for v in o.data.vertices]
    return R_INT - max(math.hypot(p.x, p.y) for p in pts)

rel, ok = [], True
nomes = list(comp)
for n in nomes:
    f = folga_raio(comp[n][0]); passa = f >= 0.5; ok &= passa
    rel.append((f"folga à parede: {n}", round(f, 2), passa))
GRUPO_PLACA = {n for n in nomes if n.startswith(('Placa_', 'Tela_'))}
for i in range(len(nomes)):
    for j in range(i+1, len(nomes)):
        if nomes[i] in GRUPO_PLACA and nomes[j] in GRUPO_PLACA: continue
        a, b = aabb(comp[nomes[i]][0]), aabb(comp[nomes[j]][0])
        inter = all(min(a[k][1], b[k][1]) - max(a[k][0], b[k][0]) > 1e-6 for k in range(3))
        if inter: ok = False; rel.append((f"interseção: {nomes[i]} x {nomes[j]}", "SIM", False))
for p in parafusos:
    for n in nomes:
        a, b = aabb(p), aabb(comp[n][0])
        if all(min(a[k][1], b[k][1]) - max(a[k][0], b[k][0]) > 1e-6 for k in range(3)): ok = False; rel.append((f"interseção: {p.name} x {n}", "SIM", False))
sobra = FOLGA_FRENTE
rel.append((f"folga tela→face frontal interna (T={T}, anel={A})", round(sobra, 2), sobra >= 0.5)); ok &= sobra >= 0.5
# critério do briefing: folga >= 1 mm quando a cota é estimada
estim = {n: folga_raio(comp[n][0]) for n in nomes}
alerta1mm = [n for n, f in estim.items() if f < 1.0]

res = {"T": T, "anel": A, "H": H, "Hin": HIN, "z": {"amp": [Z_AMP0, Z_AMP1], "bateria": [Z_BAT0, Z_BAT1], "placa": [Z_PLC0, Z_PLC1]},
       "folga_frente": FOLGA_FRENTE, "aprovado_blockout": ok, "folgas_menores_que_1mm": alerta1mm,
       "itens": [{"item": a, "valor": b, "ok": c} for a, b, c in rel]}
json.dump(res, open(os.path.join(AQUI, "relatorio-encaixe.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
md = [f"# Relatório de encaixe — blockout v0.4 (T={T}, anel={A})", "",
      f"- H = {H} mm; altura interna {HIN} mm. Camadas em Z: amp {Z_AMP0:.1f}–{Z_AMP1:.1f}, bateria {Z_BAT0:.1f}–{Z_BAT1:.1f}, placa+tela {Z_PLC0:.1f}–{Z_PLC1:.1f}; folga até a face frontal {FOLGA_FRENTE:.2f}.",
      f"- **Resultado do blockout (folgas ≥ 0,5 e sem interseção): {'APROVADO' if ok else 'REPROVADO'}**",
      f"- Critério final do briefing (folga ≥ 1 mm em cota estimada): **NÃO atendido** em: {', '.join(alerta1mm) or 'nenhum'}.", "",
      "| Verificação | Valor (mm) | OK |", "|---|---|---|"] + [f"| {a} | {b} | {'sim' if c else 'NÃO'} |" for a, b, c in rel]
md += ["", "## Fonte e estado de cada sólido", "", "| Sólido | Camada | Fonte | Estado |", "|---|---|---|---|"]
for n, (o, cam, fonte) in comp.items():
    est = "ESTIMADO" if ("ESTIMADA" in fonte or n.startswith(("Bateria", "Mic", "Speaker", "Botao"))) else "oficial/varejo"
    md.append(f"| {n} | {cam} | {fonte} | {est} |")
md += [f"| Parafusos M2x{PARAF_L:g} (4) | tampa/bossas | projeto (insertos Ø3,6x3,0; furo Ø3,2) | projeto |",
       "| Carcaca_corpo / tampa / anel | — | PARAMETROS-CARCACA | projeto |", "",
       "## Verificação de imprimibilidade (regras simples, sem fatiador)", "",
       f"- Parede lateral {PAREDE} mm e tampas {TAMPA} mm ≥ 1,2 mm: ok para bico 0,4.",
       "- Furo do mic Ø1,0 e grelha Ø1,2: abaixo do que o FDM faz com confiança; usar Ø1,2+ ou furar depois.",
       "- Bossas Ø5,5 com furo Ø3,2: parede de 1,15 mm, no limite.",
       "- Orientação sugerida: corpo com a face frontal na mesa; tampa e anel com a face plana na mesa. **Não fatiado.**",
       "- Guias da bateria: **não modeladas**; os cantos (r > 26) não cabem; usar calços de espuma de 1 mm.", ""]
md += ["Limites: caixas alinhadas aos eixos (a placa circular é tratada pelo raio); o furo USB-C usa 4,5 mm de altura e posição em Z **estimados (TBD)**; STEP não é gerado pelo Blender.",
       "Cotas: `PARAMETROS-CARCACA.md`. Estimadas: T, espessura do mic em flex, posição da antena cerâmica."]
open(os.path.join(AQUI, "relatorio-encaixe.md"), "w", encoding="utf-8").write("\n".join(md))
print("RESULTADO", "APROVADO" if ok else "REPROVADO", "folga frente", round(FOLGA_FRENTE, 2))
for a, b, c in rel: print(("OK   " if c else "FALHA"), a, b)

# ---------------- exportação ----------------
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(AQUI, "deskmind_blockout.blend"))
bpy.ops.object.select_all(action='DESELECT')
for o in col.objects: o.select_set(True)
try:
    bpy.ops.wm.stl_export(filepath=os.path.join(AQUI, "deskmind_blockout.stl"), export_selected_objects=True)
except Exception as e:
    print("STL falhou:", e)
try:
    cam = bpy.data.cameras.new("cam"); cam.type = 'ORTHO'; cam.ortho_scale = 90
    co = bpy.data.objects.new("cam", cam); bpy.context.scene.collection.objects.link(co)
    co.location = (0, 0, 100); bpy.context.scene.camera = co
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'
    sc.render.resolution_x = sc.render.resolution_y = 1800
    sc.render.filepath = os.path.join(AQUI, "render-topo.png"); bpy.ops.render.render(write_still=True)
except Exception as e:
    print("render falhou:", e)
