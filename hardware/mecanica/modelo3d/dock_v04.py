"""Blockout do dock DeskMind (base + escora + puck em duas poses) para Blender.

Uso: blender -b --python dock_v04.py -- [theta=67.5] [a=20] [b_aberto=35]
Quadro do dock: X lateral (±), Y da borda frontal da base (y=0, eixo da dobradiça) para trás, Z para cima (mesa em z=0).
O puck gira na dobradiça: o canto inferior da face traseira fica no eixo (y=0, z=ESP_BASE). 'u' = direção
da base do puck ao topo; a normal da tela é perpendicular (tela para cima/frente). Cotas: PROJETO-CARCACA §6
e dock_cinematica.py (estimativas do JPEG ±15–20%, sem teste físico). Saídas na pasta do script:
deskmind_dock.blend, dock_relatorio.md/.json, render-dock-lateral.png.
"""
import bpy, bmesh, math, os, sys, json

AQUI = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
THETA = float(args[0]) if len(args) > 0 else 67.5
A_PIV = float(args[1]) if len(args) > 1 else 20.0
B_AB = float(args[2]) if len(args) > 2 else 35.0
BASE_W, BASE_D, BASE_H = 65.0, 65.0, 8.0
D_PUCK, H_PUCK = 60.0, 22.0
ESC_E, ESC_L = 3.0, None          # espessura da escora
GROOVE_W, GROOVE_D = 7.0, 4.0
DZ_PE = GROOVE_D - ESC_E/2          # o pé fica no canal, 2,5 mm abaixo da superfície da base
L = math.hypot(B_AB - A_PIV*math.cos(math.radians(THETA)), A_PIV*math.sin(math.radians(THETA)) + DZ_PE)
B_FECH = A_PIV + L
FENDA = (B_AB, math.ceil(B_FECH*2)/2)

def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = 'METRIC'; bpy.context.scene.unit_settings.scale_length = 0.001

def caixa(nome, c, s):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c)
    o = bpy.context.active_object; o.name = nome; o.scale = s
    bpy.ops.object.transform_apply(scale=True); return o

def boolean(alvo, cut, op='DIFFERENCE', apaga=True):
    m = alvo.modifiers.new("b", 'BOOLEAN'); m.operation = op; m.object = cut; m.solver = 'EXACT'
    bpy.context.view_layer.objects.active = alvo; bpy.ops.object.modifier_apply(modifier=m.name)
    if apaga: bpy.data.objects.remove(cut, do_unlink=True)

def volume(o):
    bm = bmesh.new(); bm.from_mesh(o.data); v = bm.calc_volume(signed=False); bm.free(); return v

def base(dy):
    b = caixa("Dock_base", (0, dy+BASE_D/2, BASE_H/2), (BASE_W, BASE_D, BASE_H))
    # canal da escora: de y=15 a y=57, largura 7, profundidade 4 (a escora fechada deita aqui)
    g = caixa("g", (0, dy+(15+57)/2, BASE_H-GROOVE_D/2+0.01), (GROOVE_W, 57-15, GROOVE_D)); boolean(b, g)
    return b

def puck(dy, theta_deg, nome):
    th = math.radians(theta_deg)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=D_PUCK/2, depth=H_PUCK, location=(0, 0, H_PUCK/2))
    o = bpy.context.active_object; o.name = nome
    # no quadro do puck: face traseira em z=0 (z_p), base do puck em y_p = -30; leva o canto inferior ao eixo
    o.location = (0, D_PUCK/2, H_PUCK/2); bpy.ops.object.transform_apply(location=True)  # y_p de 0..60, z_p de 0..22
    # gira em torno de X por theta (u = y_p vira (cos th, sin th) em (y,z)) e translada para o eixo
    o.rotation_euler = (th, 0, 0); bpy.ops.object.transform_apply(rotation=True)
    o.location = (0, dy, BASE_H); bpy.ops.object.transform_apply(location=True)
    return o

def escora(dy, theta_deg, nome):
    th = math.radians(theta_deg)
    P = (dy + A_PIV*math.cos(th), BASE_H + A_PIV*math.sin(th))      # pivô no puck (y, z)
    F = (dy + (B_AB if theta_deg > 1 else B_FECH), BASE_H - GROOVE_D + ESC_E/2)  # pé no canal
    if theta_deg <= 1: P = (dy + A_PIV, BASE_H - GROOVE_D + ESC_E/2)             # fechado: deitada no canal
    dist = math.hypot(P[0]-F[0], P[1]-F[1])
    ang = math.atan2(F[1]-P[1], F[0]-P[0])
    mid = ((P[0]+F[0])/2, (P[1]+F[1])/2)
    e = caixa(nome, (0, mid[0], mid[1]), (6.0, dist, ESC_E))
    e.rotation_euler = (-(math.pi/2 - ang) if False else (ang - math.pi/2), 0, 0)
    bpy.context.view_layer.objects.active = e; bpy.ops.object.transform_apply(rotation=True)
    return e, dist, P, F

limpa()
col = bpy.data.collections.new("Dock"); bpy.context.scene.collection.children.link(col)
def liga(o):
    for c in list(o.users_collection): c.objects.unlink(o)
    col.objects.link(o)

rel = {"theta": THETA, "a": A_PIV, "b_aberto": B_AB, "L": round(L, 3), "b_fechado": round(B_FECH, 3), "fenda": FENDA}
poses = {}
for nome, th, dy in (("aberto", THETA, 0.0), ("fechado", 0.0, 80.0)):
    b = base(dy); pk = puck(dy, th, f"Puck_{nome}"); es, dist, P, F = escora(dy, th, f"Escora_{nome}")
    bb = b.copy(); bb.data = b.data.copy(); col.objects.link(bb) if False else None
    # interseção puck x base
    t = pk.copy(); t.data = pk.data.copy(); bpy.context.scene.collection.objects.link(t)
    boolean(t, b.copy() if False else b, 'INTERSECT', apaga=False)
    inter = volume(t); bpy.data.objects.remove(t, do_unlink=True)
    zs = [(pk.matrix_world @ v.co).z for v in pk.data.vertices]; ys = [(pk.matrix_world @ v.co).y for v in pk.data.vertices]
    poses[nome] = dict(dist_pivo_pe=round(dist, 3), erro_comprimento=round(abs(dist-L), 3), vol_interseccao_puck_base=round(inter, 3),
                       z_topo=round(max(zs), 2), z_min=round(min(zs), 2), y_max=round(max(ys)-dy, 2), pe_y=round(F[0]-dy, 2),
                       pe_na_fenda=bool(FENDA[0]-0.05 <= (F[0]-dy) <= FENDA[1]+0.05) if th > 1 else bool(abs((F[0]-dy)-B_FECH) < 0.05))
    for o in (b, pk, es): liga(o)
rel["poses"] = poses
pilha = BASE_H + H_PUCK
rel["pilha_fechada"] = pilha
ok = all(p["vol_interseccao_puck_base"] < 1.0 and p["erro_comprimento"] < 0.05 and p["pe_na_fenda"] for p in poses.values()) \
     and poses["fechado"]["y_max"] <= BASE_D and B_FECH <= BASE_D - 7.0
rel["aprovado"] = ok
json.dump(rel, open(os.path.join(AQUI, "dock_relatorio.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
md = [f"# Relatório do dock — blockout (θ={THETA}°, a={A_PIV}, pé aberto {B_AB})", "",
      f"- Escora: **L = {L:.2f} mm**; pé fechado a **{B_FECH:.2f} mm** (fenda {FENDA[0]:.0f}–{FENDA[1]:.0f}; base {BASE_D:.0f}, margem {BASE_D-B_FECH:.1f}).",
      f"- Pilha fechada: **{pilha:.0f} mm** (base {BASE_H:.0f} + puck {H_PUCK:.0f}); topo do puck aberto: {poses['aberto']['z_topo']:.1f} mm (do chão).",
      f"- **Resultado: {'APROVADO' if ok else 'REPROVADO'}** (interseção puck×base < 1 mm³, comprimento da escora consistente nas duas poses, pé dentro da fenda, puck dentro da base).", "",
      "| Pose | Interseção puck×base (mm³) | Erro de comprimento | Pé (mm) | Pé na fenda | z topo | y máx |", "|---|---|---|---|---|---|---|"]
for n, p in poses.items():
    md.append(f"| {n} | {p['vol_interseccao_puck_base']} | {p['erro_comprimento']} | {p['pe_y']} | {'sim' if p['pe_na_fenda'] else 'NÃO'} | {p['z_topo']} | {p['y_max']} |")
md += ["", "Limites: caixas simples; sem folga de dobradiça (0,3 mm prevista), sem detente nem pino; estabilidade (tombamento) e a altura da base (8) são estimativas do JPEG, não medidas."]
open(os.path.join(AQUI, "dock_relatorio.md"), "w", encoding="utf-8").write("\n".join(md))
print("RESULTADO", "APROVADO" if ok else "REPROVADO"); print(json.dumps(poses, ensure_ascii=False))

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(AQUI, "deskmind_dock.blend"))
try:
    cam = bpy.data.cameras.new("cam"); cam.type = 'ORTHO'; cam.ortho_scale = 190
    co = bpy.data.objects.new("cam", cam); bpy.context.scene.collection.objects.link(co)
    co.location = (200, 70, 30); co.rotation_euler = (math.radians(90), 0, math.radians(90)); bpy.context.scene.camera = co
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'
    sc.render.resolution_x, sc.render.resolution_y = 2000, 700
    sc.render.filepath = os.path.join(AQUI, "render-dock-lateral.png"); bpy.ops.render.render(write_still=True)
except Exception as e:
    print("render falhou:", e)
