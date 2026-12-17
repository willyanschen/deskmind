"""Render realista (Cycles) da montagem do DeskMind: materiais PBR com detalhe procedural, estúdio e bordas chanfradas.

Uso: blender -b deskmind_montagem.blend --python render_realista.py -- [teste|final] [vista ...]
      (para a variante: abra deskmind_montagem-T9.5.blend; o sufixo vem do nome do arquivo)
Não altera o .blend de origem: grava render-real-<vista>.png (ou render-real-T9.5-<vista>.png) ao lado do script.

Técnicas adaptadas da pasta modelo-3d do usuário (garrafa de alimentação, só a técnica; nenhuma peça nem marcação de lá):
  - biblioteca de materiais Principled com rugosidade variada por ruído e microrrelevo (materiais/pbr.py e detalhe.py);
  - estúdio: fundo contínuo, 3 luzes de área (principal, preenchimento, contorno), AgX, Cycles com denoise (montagem/estudio.py).
Os valores de cor e rugosidade são ESCOLHAS VISUAIS, não medições. A tela mostra um rosto ilustrativo gerado no script
(não é a arte final do avatar). Cotas e geometria continuam as do CAD; aqui só muda a aparência.
"""
import bpy, os, sys, math
import numpy as np
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
PRESET = "teste" if "teste" in args else "final" if "final" in args else "medio" if "medio" in args else "teste"
PEDIDAS = [a for a in args if a not in ("teste", "final", "medio")]
nome_blend = os.path.basename(bpy.data.filepath)
SUF = "-v06" if "v06" in nome_blend else ("-T9.5" if "T9.5" in nome_blend else "")
sc = bpy.context.scene

def lin(c): return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
def linv(rgb): return tuple(lin(c) for c in rgb)

# ---------------------------------------------------------------- materiais
def novo(nome):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    return m, nt, b

def detalhe(nt, b, rug, rr, escala, bump=0.0, bescala=0.0, camadas=None):
    """Rugosidade com ruído (faixa rug±rr) e microrrelevo; escala em 1/mm (coordenadas do objeto em mm)."""
    co = nt.nodes.new("ShaderNodeTexCoord")
    ru = nt.nodes.new("ShaderNodeTexNoise"); ru.inputs["Scale"].default_value = escala; ru.inputs["Detail"].default_value = 6.0
    nt.links.new(co.outputs["Object"], ru.inputs["Vector"])
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.3; mr.inputs["From Max"].default_value = 0.7
    mr.inputs["To Min"].default_value = max(0.0, rug-rr); mr.inputs["To Max"].default_value = min(1.0, rug+rr)
    nt.links.new(ru.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    if bump:
        fi = nt.nodes.new("ShaderNodeTexNoise"); fi.inputs["Scale"].default_value = bescala; fi.inputs["Detail"].default_value = 4.0
        nt.links.new(co.outputs["Object"], fi.inputs["Vector"])
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.05
        nt.links.new(fi.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    if camadas is not None:   # linhas de camada da impressão FDM (0,2 mm), ao longo do eixo de impressão; camadas = rotação X (rad) do mapeamento
        mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (camadas, 0.0, 0.0)
        nt.links.new(co.outputs["Object"], mp.inputs["Vector"])
        wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = 'BANDS'; wv.bands_direction = 'Z'; wv.wave_profile = 'SAW'
        wv.inputs["Scale"].default_value = 5.0          # 1 / 0,2 mm por camada
        wv.inputs["Distortion"].default_value = 0.35; wv.inputs["Detail"].default_value = 1.0
        nt.links.new(mp.outputs["Vector"], wv.inputs["Vector"])
        b2 = nt.nodes.new("ShaderNodeBump"); b2.inputs["Strength"].default_value = 0.35; b2.inputs["Distance"].default_value = 0.03
        nt.links.new(wv.outputs["Fac"], b2.inputs["Height"])
        if b.inputs["Normal"].is_linked: nt.links.new(b.inputs["Normal"].links[0].from_socket, b2.inputs["Normal"])
        nt.links.new(b2.outputs["Normal"], b.inputs["Normal"])

def mat(nome, cor, metal=0.0, rug=0.5, rr=0.06, esc=1.2, bump=0.0, besc=9.0, coat=0.0, coatr=0.1, cor2=None, camadas=None):
    m, nt, b = novo(nome)
    b.inputs["Base Color"].default_value = (*linv(cor), 1.0); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rug
    if coat: b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = coatr
    if rr: detalhe(nt, b, rug, rr, esc, bump, besc, camadas)
    if cor2:   # variação sutil de tom (lotes, camada de óxido)
        co = nt.nodes.new("ShaderNodeTexCoord"); ru = nt.nodes.new("ShaderNodeTexNoise"); ru.inputs["Scale"].default_value = esc*0.7
        nt.links.new(co.outputs["Object"], ru.inputs["Vector"])
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = 'RGBA'
        mx.inputs["A"].default_value = (*linv(cor), 1.0); mx.inputs["B"].default_value = (*linv(cor2), 1.0)
        mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.35; mr.inputs["From Max"].default_value = 0.75
        nt.links.new(ru.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], mx.inputs["Factor"])
        nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    return m

def rosto():
    """Rosto ilustrativo para a tela (fundo escuro, dois olhos ciano com brilho). NÃO é a arte final do avatar."""
    n = 512; y, x = np.mgrid[0:n, 0:n]/(n-1.0); y = 1.0-y     # y para cima
    img = np.zeros((n, n, 4), np.float32); img[..., 3] = 1.0
    r = np.hypot(x-0.5, y-0.5); img[..., 0] = 0.01; img[..., 1] = 0.025; img[..., 2] = 0.06
    img[..., 2] += 0.05*np.clip(1-r/0.7, 0, 1)
    for cx in (0.355, 0.645):
        d = np.maximum(np.abs(x-cx)-0.045, 0)**2 + np.maximum(np.abs(y-0.53)-0.085, 0)**2
        olho = np.clip(1-np.sqrt(d)/0.035, 0, 1); brilho = np.exp(-np.sqrt(d)/0.06)*0.45
        for c, v in enumerate((0.10, 0.80, 1.0)): img[..., c] = np.maximum(img[..., c], olho*v) + brilho*v*0.5
    im = bpy.data.images.new("rosto_ilustrativo", n, n); im.pixels = np.clip(img, 0, 1).ravel().tolist(); im.pack()
    return im

def mat_tela():
    m, nt, b = novo("M_tela_rosto")
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = rosto(); t.extension = 'CLIP'
    co = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(co.outputs["Generated"], t.inputs["Vector"])
    b.inputs["Base Color"].default_value = (0, 0, 0, 1); b.inputs["Roughness"].default_value = 0.12
    nt.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 1.6
    return m

M = {
 "branco":   mat("M_pla_branco", (0.90, 0.90, 0.89), rug=0.48, rr=0.05, esc=2.0, bump=0.05, besc=14, cor2=(0.86, 0.87, 0.88), camadas=0.0),
 "branco_ab": mat("M_pla_branco_ab", (0.90, 0.90, 0.89), rug=0.48, rr=0.05, esc=2.0, bump=0.05, besc=14, cor2=(0.86, 0.87, 0.88), camadas=-math.radians(67.5)),
 "branco_d": mat("M_pla_branco_dock", (0.88, 0.88, 0.88), rug=0.52, rr=0.05, esc=1.6, bump=0.05, besc=14, camadas=0.0),
 "tampa":    mat("M_pla_cinza_claro", (0.74, 0.75, 0.78), rug=0.5, rr=0.05, esc=2.0, bump=0.05, besc=14, camadas=0.0),
 "tampa_ab": mat("M_pla_cinza_claro_ab", (0.74, 0.75, 0.78), rug=0.5, rr=0.05, esc=2.0, bump=0.05, besc=14, camadas=-math.radians(67.5)),
 "bisel":    mat("M_bisel_preto", (0.02, 0.02, 0.022), rug=0.32, rr=0.04, esc=3.0, coat=0.4, coatr=0.15),
 "inox":     mat("M_inox", (0.72, 0.71, 0.69), metal=1.0, rug=0.28, rr=0.06, esc=3.0),
 "latao":    mat("M_pino_latao", (0.80, 0.66, 0.40), metal=1.0, rug=0.30, rr=0.06, esc=3.0, cor2=(0.70, 0.56, 0.34)),
 "laranja":  mat("M_pla_laranja", (0.95, 0.45, 0.08), rug=0.45, rr=0.04, esc=2.0, bump=0.04, besc=14, camadas=0.0),
 "fr4":      mat("M_placa_fr4", (0.05, 0.30, 0.13), rug=0.42, rr=0.05, esc=1.5, coat=0.35, coatr=0.2),
 "pcb_preta":mat("M_placa_preta", (0.03, 0.03, 0.04), rug=0.4, rr=0.04, esc=1.5, coat=0.35, coatr=0.2),
 "vidro":    mat("M_vidro_tela", (0.005, 0.006, 0.01), rug=0.04, rr=0.0, coat=1.0, coatr=0.03),
 "modulo":   mat("M_modulo_tela", (0.10, 0.10, 0.12), rug=0.45, rr=0.05, esc=2.0),
 "ouro":     mat("M_ouro_pad", (0.92, 0.74, 0.40), metal=1.0, rug=0.22, rr=0.05, esc=3.0),
 "niquel":   mat("M_niquel", (0.70, 0.69, 0.66), metal=1.0, rug=0.25, rr=0.05, esc=3.0),
 "bateria":  mat("M_bateria_filme", (0.34, 0.45, 0.68), rug=0.35, rr=0.06, esc=0.8, coat=0.3, coatr=0.25),
 "ci":       mat("M_ci_preto", (0.015, 0.015, 0.017), rug=0.55, rr=0.05, esc=4.0, bump=0.05, besc=22),
 "alto":     mat("M_alto_falante", (0.20, 0.20, 0.23), rug=0.5, rr=0.08, esc=2.0, bump=0.08, besc=10),
 "botao":    mat("M_botao_preto", (0.03, 0.03, 0.035), rug=0.45, rr=0.05, esc=3.0),
 "plastico_b": mat("M_conector_branco", (0.88, 0.87, 0.80), rug=0.5, rr=0.05, esc=3.0),
 "flex":     mat("M_flex_poliimida", (0.85, 0.52, 0.10), rug=0.3, rr=0.04, esc=2.0, coat=0.2),
 "mic":      mat("M_mic_metal", (0.78, 0.78, 0.80), metal=1.0, rug=0.3, rr=0.05, esc=4.0),
 "tela":     mat_tela(),
 "chao":     mat("M_chao", (0.86, 0.88, 0.90), rug=0.7, rr=0.0),
}
_fios = {}
def mat_fio(o):
    k = tuple(round(c, 2) for c in o.color[:3])
    if k not in _fios: _fios[k] = mat(f"M_fio_{len(_fios)}", k, rug=0.38, rr=0.04, esc=4.0, coat=0.15, coatr=0.3)
    return _fios[k]

def faixa_base(m, z=0.9):   # sola escura nos primeiros 0,9 mm da base (como a linha cinza escura da prancha), pela altura do objeto
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    co = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); lt = nt.nodes.new("ShaderNodeMath"); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = z
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = 'RGBA'; mx.inputs["A"].default_value = b.inputs["Base Color"].default_value; mx.inputs["B"].default_value = (*linv((0.20, 0.21, 0.23)), 1.0)
    nt.links.new(co.outputs["Object"], sp.inputs[0]); nt.links.new(sp.outputs["Z"], lt.inputs[0]); nt.links.new(lt.outputs[0], mx.inputs["Factor"]); nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
M["base_dock"] = mat("M_base_dock", (0.88, 0.88, 0.88), rug=0.52, rr=0.05, esc=1.6, bump=0.05, besc=14, camadas=0.0); faixa_base(M["base_dock"])
REGRAS = [   # prefixo (sem sufixo de pose) -> material; o mais longo vence
 ("base", "base_dock"), ("cradle", "branco_d"), ("escora", "laranja"), ("pino_escora", "latao"), ("pinos", "latao"), ("corpo", "branco"), ("tampa", "tampa"),
 ("anel", "branco"), ("parafuso", "inox"), ("Casca_corpo", "branco"), ("Casca_tampa", "tampa"), ("Casca_anel", "branco"), ("Casca_bisel", "bisel"), ("bisel", "bisel"),
 ("Casca_parafuso", "inox"), ("Placa_PCB", "fr4"), ("Placa_Tela_vidro", "vidro"), ("Placa_Tela_modulo", "modulo"),
 ("Placa_Tela_area_ativa", "tela"), ("Placa_USB-C", "niquel"), ("Placa_MX1.25", "plastico_b"), ("Placa_pads", "ouro"),
 ("Bateria_603040_celula", "bateria"), ("Bateria_603040_abas", "ouro"), ("Amp_PCB", "pcb_preta"), ("Amp_CI", "ci"), ("Amp_passivos", "plastico_b"),
 ("Amp_pads", "ouro"), ("Speaker_SP", "alto"), ("Speaker_terminais", "ouro"), ("Botao_PTT_pino", "laranja"),
 ("Botao_Mute_pino", "laranja"), ("Botao_", "botao"), ("Mic_flex", "flex"), ("Mic_ICS", "mic"),
]
def prefixo(n):
    for suf in ("_aberto", "_fechado", "_puck"):
        if n.endswith(suf): return n[:-len(suf)]
    return n
def escolhe(n):
    k = _escolhe(n)
    if n.endswith("_aberto") and k in ("branco", "tampa"): k += "_ab"          # camadas de impressão giradas com o puck inclinado
    return k
def _escolhe(n):
    p = prefixo(n); melhor = None
    for k, v in REGRAS:
        if p.startswith(k) and (melhor is None or len(k) > len(melhor[0])): melhor = (k, v)
    return melhor[1] if melhor else None

# ---------------------------------------------------------------- aplica materiais, suaviza e chanfra
RAIO_CHANFRO = {"branco": 0.5, "branco_ab": 0.5, "branco_d": 0.5, "base_dock": 0.5, "tampa": 0.4, "tampa_ab": 0.4, "laranja": 0.3}   # mm; só peças impressas
sem = []
meshes = [o for o in bpy.data.objects if o.type == 'MESH' and not o.name.startswith(("env_", "plano_"))]
bpy.ops.object.select_all(action='DESELECT')
for o in bpy.data.objects:
    if o.type == 'CURVE' and o.name.startswith("fio_"): o.data.materials.clear(); o.data.materials.append(mat_fio(o))
for o in meshes:
    k = "flex" if o.name.startswith("Mic_flex_cauda") else escolhe(o.name)
    if k is None: sem.append(o.name); continue
    o.data.materials.clear(); o.data.materials.append(M[k])
    if k == "flex": continue
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35)); o.select_set(False)
    if k in RAIO_CHANFRO:
        bv = o.modifiers.new("chanfro", 'BEVEL'); bv.width = RAIO_CHANFRO[k]; bv.segments = 3; bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(35)
if sem: print("SEM REGRA DE MATERIAL:", sem)

# ---------------------------------------------------------------- estúdio
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
P = {"teste": (1200, 750, 48), "medio": (1600, 1000, 128), "final": (2400, 1500, 320)}[PRESET]
sc.render.resolution_x, sc.render.resolution_y, sc.cycles.samples = P
sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.use_adaptive_sampling = True
sc.cycles.max_bounces = 12; sc.cycles.sample_clamp_indirect = 8.0
sc.view_settings.view_transform = 'AgX'
for lk in ("AgX - Medium High Contrast", "Medium High Contrast"):
    try: sc.view_settings.look = lk; break
    except TypeError: pass
sc.render.film_transparent = False
w = bpy.data.worlds.new("estudio"); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
bg.inputs["Color"].default_value = (*linv((0.80, 0.83, 0.86)), 1.0); bg.inputs["Strength"].default_value = 0.7

bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 0, -0.02)); chao = bpy.context.active_object; chao.name = "chao_estudio"
chao.data.materials.append(M["chao"]); chao.is_shadow_catcher = True; chao.hide_render = True

LUZES = [("principal", (-0.55, -0.45, 0.85), 1.7, 320, (1.0, 0.97, 0.93)),
         ("preenchimento", (0.85, -0.55, 0.30), 0.45, 420, (0.95, 0.97, 1.0)),
         ("contorno", (0.25, 0.95, 0.45), 1.1, 260, (0.92, 0.96, 1.0))]
luzes = []
for nome, d, k, tam, cor in LUZES:
    ld = bpy.data.lights.new(nome, 'AREA'); ld.shape = 'SQUARE'; ld.size = tam; ld.color = linv(cor)
    ob = bpy.data.objects.new(nome, ld); sc.collection.objects.link(ob); luzes.append((ob, Vector(d).normalized(), k))
def estudio(alvo, dist=520.0):
    alvo = Vector(alvo)
    for ob, d, k in luzes:
        ob.location = alvo + d*dist
        ob.rotation_euler = (alvo-ob.location).to_track_quat('-Z', 'Y').to_euler()
        ob.data.energy = k*math.pi*dist**2

# ---------------------------------------------------------------- vistas
def camera(nome, loc, alvo, lente=60):
    cd = bpy.data.cameras.new(nome); cd.lens = lente; cd.clip_end = 8000
    cd.dof.use_dof = True; cd.dof.aperture_fstop = 9.0; cd.dof.focus_distance = (Vector(alvo)-Vector(loc)).length
    co = bpy.data.objects.new(nome, cd); sc.collection.objects.link(co)
    co.location = Vector(loc); co.rotation_euler = (Vector(alvo)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return co
col = lambda n: bpy.data.collections.get(n)
cx = -100.0
VISTAS = {   # nome: (câmera loc, alvo, lente, coleções visíveis, chão, ocultar prefixos)
 "perspectiva_aberto": ((190, -290, 150), (0, 22, 30), 60, ("Aberto",), True, ()),
 "perspectiva_fechado": ((95+150, -250, 110), (95, 30, 10), 60, ("Fechado",), True, ()),
 "lado_a_lado": ((50, -360, 115), (47, 30, 30), 70, ("Aberto", "Fechado"), True, ()),
 "lateral_aberto": ((-330, 25, 45), (0, 25, 35), 85, ("Aberto",), True, ()),
 "lateral_fechado": ((95-330, 30, 22), (95, 30, 12), 85, ("Fechado",), True, ()),
 "puck_frente": ((cx+70, -120, 130), (cx, 0, 8), 70, ("Puck_interno",), False, ()),
 "puck_costas_interno": ((cx+55, 50, -150), (cx, 0, 10), 65, ("Puck_interno",), False, ("Casca_tampa", "Casca_anel")),
}
if not PEDIDAS: PEDIDAS = list(VISTAS)
for o in bpy.data.objects:
    if o.name.startswith(("env_", "plano_")): o.hide_render = True
for nome in PEDIDAS:
    loc, alvo, lente, cols, com_chao, esconde = VISTAS[nome]
    for c in (col("Aberto"), col("Fechado"), col("Puck_interno")):
        if c: c.hide_render = c.name not in cols
    for o in bpy.data.objects:
        if o.type in ('MESH', 'CURVE') and o.name.startswith(esconde if esconde else ("\0",)): o.hide_render = True
        elif o.type in ('MESH', 'CURVE') and not o.name.startswith(("env_", "plano_", "chao_")): o.hide_render = False
    chao.hide_render = not com_chao
    estudio((alvo[0], alvo[1], max(alvo[2], 10)))
    sc.camera = camera(nome, loc, alvo, lente)
    sc.render.filepath = os.path.join(AQUI, f"render-real{SUF}-{PRESET}-{nome}.png")
    bpy.ops.render.render(write_still=True); print("RENDER", nome)
