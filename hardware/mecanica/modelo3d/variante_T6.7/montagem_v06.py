"""Montagem do DeskMind v0.6 (opção B) no Blender: dock + puck nas poses aberta e fechada, a partir dos STL do CAD (stl/).

Uso: blender -b --python montagem_v05.py [-- T9.5]  (com variante lê stl_T9.5/)
Requer ter rodado antes: python cad_dock_v05.py (gera stl/). Não recalcula nada: só importa, posiciona, colore e renderiza.
Quadro: o do dock (X lateral, Y para trás, Z para cima, mesa em z=0). A pose fechada fica deslocada +95 mm em X.
Saídas na pasta do script: deskmind_montagem.blend, render-montagem-*.png.
"""
import bpy, os, sys, math, glob, json, bmesh
from mathutils import Vector, Matrix

AQUI = os.path.dirname(os.path.abspath(__file__))
VAR = ""
SUF = "-T6.7"
STL = os.path.join(AQUI, "stl_v06")
if not glob.glob(os.path.join(STL, "base.stl")):
    raise SystemExit("stl/ vazio: rode cad_dock_v06.py antes")

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 0.001

CORES = {"base": (0.55, 0.57, 0.6), "pinos": (0.85, 0.75, 0.2), "escora": (0.9, 0.45, 0.1), "pino_escora": (0.85, 0.75, 0.2),
         "corpo": (0.88, 0.88, 0.9), "cradle": (0.9, 0.9, 0.92), "bisel": (0.03, 0.03, 0.035), "tampa": (0.7, 0.72, 0.78), "anel": (0.8, 0.8, 0.85), "parafuso": (0.35, 0.35, 0.38)}

def cor_de(nome):
    for k in sorted(CORES, key=len, reverse=True):
        if nome.startswith(k): return CORES[k]
    return (0.2, 0.5, 0.9)

def importa(path, nome, col, dx=0.0, wire=False):
    before = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=path)
    novos = [o for o in bpy.data.objects if o not in before]
    for o in novos:
        o.name = nome; o.location.x += dx
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
        o.color = (*cor_de(nome), 1.0)
        o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons)); o.data.update()
        if wire: o.display_type = 'WIRE'
    return novos

col_ab = bpy.data.collections.new("Aberto"); sc.collection.children.link(col_ab)
col_fe = bpy.data.collections.new("Fechado"); sc.collection.children.link(col_fe)
col_env = bpy.data.collections.new("Componentes (envelopes)"); sc.collection.children.link(col_env)
DX_FE = 95.0
cont = {"objetos": 0}
for pose, col, dx in (("aberto", col_ab, 0.0), ("fechado", col_fe, DX_FE)):
    for nome in ("base", "pinos"):
        importa(os.path.join(STL, nome + ".stl"), f"{nome}_{pose}", col, dx)
    for f in sorted(glob.glob(os.path.join(STL, f"*_{pose}.stl"))):
        base = os.path.basename(f)[:-4]
        if base.startswith("env_"): importa(f, base, col_env, dx, wire=True)
        else: importa(f, base, col, dx)
for c in (col_ab, col_fe, col_env): cont["objetos"] += len(c.objects)


# ---------------- componentes detalhados + fiação (stl_comp/, fiacao-v05.json; gerados por componentes_v05.py; só T=7,5)
COMP = os.path.join(AQUI, "stl_comp_v06"); FIA = os.path.join(AQUI, "fiacao-v06.json")
COR_COMP = {"Placa_PCB": (0.08, 0.30, 0.55), "Placa_Tela_vidro": (0.02, 0.03, 0.08), "Placa_Tela_modulo": (0.1, 0.1, 0.12),
            "Placa_Tela_area_ativa": (0.0, 0.25, 0.45), "Placa_USB-C": (0.72, 0.72, 0.75), "Placa_MX1.25": (0.92, 0.92, 0.85),
            "Placa_pads": (0.9, 0.72, 0.2), "Placa_CI": (0.03, 0.03, 0.035), "Placa_passivos": (0.55, 0.4, 0.2), "Placa_botoes": (0.75, 0.75, 0.78), "Bateria_603040_celula": (0.25, 0.4, 0.75), "Bateria_603040_abas": (0.9, 0.72, 0.2),
            "Amp_PCB": (0.06, 0.06, 0.09), "Amp_CI": (0.01, 0.01, 0.01), "Amp_passivos": (0.55, 0.45, 0.3), "Amp_pads": (0.9, 0.72, 0.2),
            "Speaker_SP": (0.28, 0.28, 0.32), "Speaker_terminais": (0.9, 0.72, 0.2), "Botao_PTT_pino": (0.95, 0.5, 0.1),
            "Botao_Mute_pino": (0.95, 0.5, 0.1), "Botao_": (0.08, 0.08, 0.08), "Mic_flex": (0.85, 0.55, 0.1), "Mic_ICS": (0.78, 0.78, 0.8),
            "Casca_parafuso": (0.35, 0.35, 0.38), "Casca_corpo": (0.88, 0.88, 0.9), "Casca_tampa": (0.7, 0.72, 0.78), "Casca_bisel": (0.03, 0.03, 0.035), "Casca_anel": (0.8, 0.8, 0.85)}
COR_FIO = {"vermelho": (0.85, 0.05, 0.05), "preto": (0.03, 0.03, 0.03), "verde": (0.1, 0.65, 0.1), "azul": (0.1, 0.25, 0.9),
           "amarelo": (0.95, 0.82, 0.1), "laranja": (0.95, 0.45, 0.05), "cinza": (0.55, 0.55, 0.55), "ambar": (0.85, 0.55, 0.1)}
def cor_comp(n):
    for k in sorted(COR_COMP, key=len, reverse=True):
        if n.startswith(k): return COR_COMP[k]
    return (0.5, 0.5, 0.5)

def liga(o, col, M):
    for c in list(o.users_collection): c.objects.unlink(o)
    col.objects.link(o); o.matrix_world = M

def fio_obj(nome, pts, d, cor):
    cu = bpy.data.curves.new(nome, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = d/2; cu.bevel_resolution = 2; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p_, q in zip(sp.points, pts): p_.co = (q[0], q[1], q[2], 1.0)
    o = bpy.data.objects.new(nome, cu); o.color = (*COR_FIO[cor], 1.0); return o

def fita_obj(nome, pts, largura, esp, tdir):
    bm = bmesh.new()
    for a, b in zip(pts[:-1], pts[1:]):
        a, b = Vector(a), Vector(b); u = (b - a); L = u.length; u.normalize()
        w = Vector((tdir[0], tdir[1], 0.0)); n = u.cross(w); n.normalize()
        M = Matrix(((u.x, w.x, n.x, (a.x + b.x)/2), (u.y, w.y, n.y, (a.y + b.y)/2), (u.z, w.z, n.z, (a.z + b.z)/2), (0, 0, 0, 1)))
        bmesh.ops.create_cube(bm, size=1.0, matrix=M @ Matrix.Diagonal((L, largura, esp, 1.0)))
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nome, me); o.color = (*COR_FIO["ambar"], 1.0); return o

interno = {}                                     # nome do grupo -> lista de objetos (para as vistas)
if os.path.isdir(COMP) and os.path.exists(FIA):
    fia = json.load(open(FIA, encoding="utf-8"))
    rd = json.load(open(os.path.join(AQUI, "relatorio-dock-v06.json"), encoding="utf-8"))
    Z_AX, TH_AB, LUG_Z = rd["eixo_z"], rd["theta"], 1.5
    def M_pose(theta, dx):
        return (Matrix.Translation((dx, 0, Z_AX)) @ Matrix.Rotation(math.radians(theta), 4, 'X') @
                Matrix.Translation((0, 0, -LUG_Z)) @ Matrix.Translation((0, 34, 3.0)))
    def monta(sufixo, col, M, casca):
        obs = []
        for f in sorted(glob.glob(os.path.join(COMP, "*.stl"))):
            n = os.path.basename(f)[:-4]
            if n.startswith("Casca_") and not casca: continue
            before = set(bpy.data.objects); bpy.ops.wm.stl_import(filepath=f)
            for o in [o for o in bpy.data.objects if o not in before]:
                o.name = f"{n}_{sufixo}"; liga(o, col, M); o.color = (*cor_comp(n), 1.0)
                o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons)); o.data.update(); obs.append(o)
        for w in fia["fios"]:
            o = fio_obj(f"fio_{w['nome']}_{sufixo}", w["pts"], w["d"], w["cor"]); liga(o, col, M); obs.append(o)
        fl = fia["flex"]; ang = math.radians(-120.0); t = (math.cos(ang), -math.sin(ang))
        o = fita_obj(f"Mic_flex_cauda_{sufixo}", fl["pts"], fl["largura"], fl["espessura"], t); liga(o, col, M); obs.append(o)
        return obs
    col_ci = bpy.data.collections.new("Interno_aberto"); sc.collection.children.link(col_ci); col_ci.hide_render = False
    monta("aberto", col_ab, M_pose(TH_AB, 0.0), False)
    monta("fechado", col_fe, M_pose(0.0, DX_FE), False)
    col_pk = bpy.data.collections.new("Puck_interno"); sc.collection.children.link(col_pk)
    interno["puck"] = monta("puck", col_pk, Matrix.Translation((-100.0, 0, 0)), True)
    bpy.data.collections.remove(col_ci)
    cont["objetos"] += len(interno["puck"])

# luz e câmeras
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'OBJECT'; sh.show_cavity = True
sh.show_shadows = True; sh.shadow_intensity = 0.4
sc.render.resolution_x, sc.render.resolution_y = 1800, 1100
sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.92, 0.93, 0.95)

def camera(nome, loc, alvo, ortho=None, escala=150):
    cam = bpy.data.cameras.new(nome)
    if ortho: cam.type = 'ORTHO'; cam.ortho_scale = escala
    else: cam.lens = 50
    cam.clip_end = 5000
    co = bpy.data.objects.new(nome, cam); sc.collection.objects.link(co)
    co.location = Vector(loc)
    co.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return co

vistas = {
    "lateral": camera("lateral", (-400, 40, 40), (0, 40, 40), ortho=True, escala=170),
    "perspectiva_aberto": camera("persp_aberto", (150, -170, 130), (0, 18, 32)),
    "perspectiva_fechado": camera("persp_fechado", (DX_FE+120, -150, 110), (DX_FE, 30, 14)),
    "lado_a_lado": camera("lado_a_lado", (50, -330, 110), (47, 30, 30)),
}
vistas["lateral_fechado"] = camera("lateral_fechado", (DX_FE-400, 40, 25), (DX_FE, 40, 25), ortho=True, escala=170)
# em render, só o que importa: envelopes ficam visíveis no arquivo .blend mas fora das imagens
for o in col_env.objects: o.hide_render = True
mostra = {"lateral": ("Aberto",), "lateral_fechado": ("Fechado",), "perspectiva_aberto": ("Aberto",),
          "perspectiva_fechado": ("Fechado",), "lado_a_lado": ("Aberto", "Fechado")}
for k, co in vistas.items():
    for c in (col_ab, col_fe): c.hide_render = c.name not in mostra[k]
    sc.camera = co; sc.render.filepath = os.path.join(AQUI, f"render-montagem{SUF}-{k}.png"); bpy.ops.render.render(write_still=True)
for c in (col_ab, col_fe): c.hide_render = False

# vistas internas do puck (quadro do puck: costas para -Z; tampa retirada)
if interno:
    for c in (col_ab, col_fe, col_env): c.hide_render = True
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1600
    obs = interno["puck"]
    cx = -100.0
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx + 60.0, 0.0, 11.0)); cutter = bpy.context.active_object
    cutter.scale = (120.0, 120.0, 80.0); cutter.name = "plano_de_corte"; cutter.hide_render = True; cutter.display_type = 'WIRE'
    def mostra_int(esconde=(), corte=False):
        for o in obs:
            n = o.name; o.hide_render = any(n.startswith(p) for p in esconde) or (corte and (n.startswith("fio_") or n.startswith("Mic_flex_cauda")))
            if corte and o.type == 'MESH' and not o.hide_render:
                m = o.modifiers.new("corte", 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.operand_type = 'OBJECT'; m.object = cutter; m.solver = 'EXACT'
    def limpa_corte():
        for o in obs:
            for m in [m for m in o.modifiers if m.name == "corte"]: o.modifiers.remove(m)
    def cam_int(nome, loc, alvo, escala=None):
        return camera(nome, loc, alvo, ortho=bool(escala), escala=escala or 100)
    vi = [("interno_costas", (cx, 0, -400), (cx, 0, 10), 78, ("Casca_tampa", "Casca_anel"), False),
          ("interno_corredor", (cx, 0, -400), (cx, 0, 13), 78, ("Casca_tampa", "Casca_anel", "Bateria_", "Amp_"), False),
          ("interno_corte_pilha", (cx + 400, 0, 11), (cx, 0, 11), 70, ("Botao_",), True),
          ("interno_corte_3q", (cx + 75, -75, 62), (cx, 0, 8), None, (), True)]
    for nome, loc, alvo, esc, esconde, corte in vi:
        limpa_corte(); mostra_int(esconde=esconde, corte=corte); co = cam_int(nome, loc, alvo, esc)
        sc.camera = co; sc.render.filepath = os.path.join(AQUI, f"render-montagem{SUF}-{nome}.png"); bpy.ops.render.render(write_still=True)
    limpa_corte()
    for o in obs: o.hide_render = False; o.display_type = 'TEXTURED'
    for c in (col_ab, col_fe): c.hide_render = False
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(AQUI, f"deskmind_montagem{SUF}.blend"))
print("MONTAGEM OK objetos:", cont["objetos"])
