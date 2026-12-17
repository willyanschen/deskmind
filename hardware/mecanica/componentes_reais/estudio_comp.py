# -*- coding: utf-8 -*-
"""Estúdio Cycles para um componente. Uso: blender -b --python estudio_comp.py -- <comp.json> <pasta_stl> [lateral|frente|3q] [teste|medio|final]
Materiais PBR procedurais por nome (plastico_preto, plastico_marfim, inox_escovado, estanho, ...). Sem ferrugem: peças eletrônicas novas não a têm;
o desgaste é só micro-arranhão e variação de rugosidade."""
import bpy, sys, os, json, math
from mathutils import Vector
A = sys.argv[sys.argv.index("--") + 1:]; J, SD = A[0], A[1]; VIEW = A[2] if len(A) > 2 else "lateral"; PRE = A[3] if len(A) > 3 else "medio"
cfg = json.load(open(J, encoding="utf-8")); D = os.path.dirname(os.path.abspath(J))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
SAM = {"teste": (900, 600, 40), "medio": (1500, 1000, 128), "final": (2400, 1600, 320)}[PRE]
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAM[2]; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = SAM[0], SAM[1]
sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - Medium High Contrast"
except Exception: pass
def lin(c): return tuple((v/12.92 if v <= 0.04045 else ((v+0.055)/1.055)**2.4) for v in c)
def mat(nome, cor, metal=0.0, rug=0.5, bump=0.0, esc=40.0, aniso=0.0, coat=0.0, rug2=0.0, poros=0.0, poro_esc=18.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin(cor), 1); b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rug
    if coat: b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.1
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    if aniso: mp.inputs["Scale"].default_value = (esc, esc*aniso, esc)            # estria alongada = metal escovado
    else: mp.inputs["Scale"].default_value = (esc, esc, esc)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 8.0; nz.inputs["Roughness"].default_value = 0.65
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.01
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs["Vector"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    if poros:                                                                 # superfície porosa (plástico moldado fosco): poros finos (Voronoi) + grão
        vr = nt.nodes.new("ShaderNodeTexVoronoi"); vr.inputs["Scale"].default_value = poro_esc; vr.feature = "F1"
        v2 = nt.nodes.new("ShaderNodeTexVoronoi"); v2.inputs["Scale"].default_value = poro_esc*3.2; v2.feature = "F1"
        nt.links.new(tc.outputs["Object"], vr.inputs["Vector"]); nt.links.new(tc.outputs["Object"], v2.inputs["Vector"])
        m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; m1.inputs[1].default_value = poros
        m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; m2.inputs[1].default_value = poros*0.7
        a1 = nt.nodes.new("ShaderNodeMath"); a1.operation = "ADD"; a2 = nt.nodes.new("ShaderNodeMath"); a2.operation = "ADD"
        nt.links.new(vr.outputs["Distance"], m1.inputs[0]); nt.links.new(v2.outputs["Distance"], m2.inputs[0]); nt.links.new(m1.outputs[0], a1.inputs[0]); nt.links.new(m2.outputs[0], a1.inputs[1])
        nt.links.new(a1.outputs[0], a2.inputs[0]); nt.links.new(nz.outputs["Fac"], a2.inputs[1]); nt.links.new(a2.outputs[0], bp.inputs["Height"])
    else: nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    if rug2:                                                                  # variação de rugosidade (desgaste leve)
        mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = max(rug - rug2, 0.02); mr.inputs["To Max"].default_value = rug + rug2
        nt.links.new(nz.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], b.inputs["Roughness"])
    return m
M = {"plastico_preto": mat("pp", (0.045, 0.045, 0.05), 0.0, 0.42, 0.25, 90, rug2=0.1),
     "plastico_marfim": mat("pm", (0.86, 0.84, 0.76), 0.0, 0.22, 0.04, 120, coat=0.25, rug2=0.03),   # êmbolo liso e brilhante
     "inox_escovado": mat("ix", (0.72, 0.73, 0.75), 1.0, 0.30, 0.35, 200, aniso=0.02, rug2=0.1),
     "estanho": mat("sn", (0.78, 0.78, 0.76), 1.0, 0.24, 0.12, 160, rug2=0.1),
     "ouro": mat("au", (0.95, 0.72, 0.30), 1.0, 0.22, 0.05, 80),
     "cobre": mat("cu", (0.85, 0.48, 0.32), 1.0, 0.28, 0.1, 80, rug2=0.1),
     "pcb_verde": mat("pcb", (0.02, 0.18, 0.10), 0.0, 0.38, 0.1, 60, coat=0.5),
     "pcb_azul": mat("pcba", (0.02, 0.10, 0.34), 0.0, 0.36, 0.1, 60, coat=0.5),
     "pcb_preto": mat("pcbn", (0.02, 0.02, 0.025), 0.0, 0.40, 0.1, 60, coat=0.4),
     "epoxi_preto": mat("ep", (0.015, 0.015, 0.018), 0.0, 0.55, 0.15, 150),
     "alumínio": mat("al", (0.82, 0.83, 0.85), 1.0, 0.35, 0.2, 150, aniso=0.02, rug2=0.1),
     "laminado": mat("lam", (0.70, 0.72, 0.74), 1.0, 0.32, 0.1, 90, rug2=0.1),
     "polimero_branco": mat("pw", (0.9, 0.9, 0.88), 0.0, 0.5, 0.08, 120),
     "fita_ambar": mat("fa", (0.80, 0.45, 0.06), 0.0, 0.4, 0.05, 80, coat=0.3),
     "preto_fosco": mat("pf", (0.03, 0.03, 0.03), 0.0, 0.6, 0.1, 100),
     "pouch_aluminio": mat("po", (0.74, 0.75, 0.77), 1.0, 0.36, 0.25, 70, rug2=0.12),
     "etiqueta_papel": mat("et", (0.82, 0.84, 0.88), 0.0, 0.55, 0.15, 40, coat=0.2),
     "fio_vermelho": mat("fv", (0.55, 0.03, 0.03), 0.0, 0.45, 0.05, 80),
     "ceramica": mat("cer", (0.42, 0.30, 0.18), 0.0, 0.5, 0.12, 200, rug2=0.1),
     "tela_ativa": mat("ta", (0.01, 0.03, 0.05), 0.0, 0.05, 0.0, 10, coat=1.0),
     "vermelho_mascara": mat("vm", (0.65, 0.03, 0.03), 0.0, 0.4, 0.05, 60),
     "plastico_preto_b3f": mat("pb3", (0.020, 0.021, 0.030), 0.0, 0.62, 0.9, 150, rug2=0.12, poros=0.6, poro_esc=22.0),   # lateral porosa e fosca (foto/observação do usuário)
     "inox_polido": mat("ixp", (0.78, 0.79, 0.82), 1.0, 0.10, 0.04, 250, rug2=0.04),
     "inox_marca": mat("ixm", (0.55, 0.56, 0.6), 1.0, 0.35, 0.05, 250),
     "tinta_cinza": mat("tc", (0.45, 0.45, 0.46), 0.0, 0.6, 0.0, 60),
     "pad_prata": mat("pdp", (0.80, 0.81, 0.83), 0.0, 0.28, 0.06, 90, coat=0.35, rug2=0.04),                       # anel de adesivo PE prateado-claro (fotos Soberton)
     "peek_membrana": mat("pk", (0.030, 0.024, 0.018), 0.0, 0.20, 0.05, 60, coat=0.35, rug2=0.05),                # diafragma PEEK escuro bronzeado
     "niquel_ouro": mat("nio", (0.62, 0.56, 0.44), 1.0, 0.30, 0.10, 120, rug2=0.1),                                # placa traseira níquel/aço amarelado
     "mola_prata": mat("mps", (0.80, 0.78, 0.72), 1.0, 0.20, 0.04, 120, rug2=0.06),
     "tela_vidro": mat("tv", (0.01, 0.012, 0.02), 0.0, 0.03, 0.0, 10, coat=1.0)}
def mat_foto(nome, arq, base, rug, coat, mapa="mapa.json", metal=0.0):
    """Foto mapeada de cima (x,y do STEP -> uv) só nas faces voltadas para +-z (topo); as laterais ficam na cor base (evita a foto esticada nas paredes)."""
    mp_ = json.load(open(os.path.join(D, "texturas", mapa))); X0, X1, Y0, Y1 = mp_["X0"], mp_["X1"], mp_["Y0"], mp_["Y1"]
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rug; b.inputs["Metallic"].default_value = metal
    if coat: b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.08
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1/(X1-X0), 1/(Y1-Y0), 1); mp.inputs["Location"].default_value = (-X0/(X1-X0), -Y0/(Y1-Y0), 0)
    im = nt.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(D, "texturas", arq)); im.extension = "EXTEND"; im.interpolation = "Cubic"
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], im.inputs[0])
    gn = nt.nodes.new("ShaderNodeNewGeometry"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); ab = nt.nodes.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"
    gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.85
    nt.links.new(gn.outputs["Normal"], sp.inputs[0]); nt.links.new(sp.outputs["Z"], ab.inputs[0]); nt.links.new(ab.outputs[0], gt.inputs[0])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (*lin(base), 1)
    nt.links.new(gt.outputs[0], mx.inputs[0]); nt.links.new(im.outputs["Color"], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    return m
M["pcb_foto"] = mat_foto("pcbf", "pcb_dorso.png", (0.08, 0.30, 0.55), 0.34, 0.5)
M["comp_foto"] = mat_foto("cmpf", "comp_dorso.png", (0.02, 0.02, 0.025), 0.45, 0.15)
M["bat_foto"] = mat_foto("batf", "bat_dorso.png", (0.62, 0.64, 0.66), 0.38, 0.2, "mapa_bat.json", 0.55)          # face da bolsa (foto OpenELAB)
M["bat_kapton"] = mat_foto("batk", "bat_dorso.png", (0.85, 0.55, 0.12), 0.35, 0.3, "mapa_bat.json", 0.0)
M["conn_foto"] = mat_foto("cnf", "comp_dorso.png", (0.80, 0.80, 0.76), 0.45, 0.1)          # conector branco (MX1.25)
bb_min = Vector((1e9,)*3); bb_max = Vector((-1e9,)*3)
for nome, chave in cfg["parts"].items():
    p = os.path.join(SD, nome + ".stl")
    if not os.path.exists(p): continue
    bpy.ops.wm.stl_import(filepath=p); o = bpy.context.object; o.name = nome
    o.data.materials.append(M[chave])
    pose = cfg.get("pose", {}).get(nome)                                          # {"rz": graus, "t": [x,y,z]}: posiciona a peça (o mapeamento da foto usa coords locais, não muda)
    if pose or os.environ.get('DESK_FLIP') == '1':
        from mathutils import Matrix
        Mw = Matrix.Identity(4)
        if pose: Mw = Matrix.Translation(pose.get("t", [0, 0, 0])) @ Matrix.Rotation(math.radians(pose.get("rz", 0)), 4, "Z")
        if os.environ.get('DESK_FLIP') == '1': Mw = Matrix.Rotation(math.pi, 4, "X") @ Mw
        o.matrix_world = Mw
    for f in o.data.polygons: f.use_smooth = True
    if not o.data.has_custom_normals:
        m = o.modifiers.new("ang", "WEIGHTED_NORMAL") if False else None
    bv = o.modifiers.new("bv", "BEVEL"); bv.width = 0.04; bv.segments = 2; bv.angle_limit = math.radians(35)
    bpy.context.view_layer.update()
    for v in o.bound_box:
        w = o.matrix_world @ Vector(v); bb_min = Vector(map(min, bb_min, w)); bb_max = Vector(map(max, bb_max, w))
ctr = (bb_min + bb_max)/2; size = (bb_max - bb_min).length; zf = bb_min.z
if os.environ.get("DESK_FOCUS"):                                          # x,y,z,tamanho: enquadra um detalhe
    fx, fy, fz, fs = map(float, os.environ["DESK_FOCUS"].split(",")); ctr = Vector((fx, fy, fz)); size = fs
SUF = os.environ.get("DESK_SUF", "")
bpy.ops.mesh.primitive_plane_add(size=size*400, location=(ctr.x, ctr.y, zf - 0.001)); fl = bpy.context.object
fl.data.materials.append(mat("floor", (0.55, 0.56, 0.58), 0.0, 0.55, 0.0)); fl.is_shadow_catcher = False
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; _nt = w.node_tree; _bg = _nt.nodes["Background"]; _bg.inputs["Strength"].default_value = 0.75
_tc = _nt.nodes.new("ShaderNodeTexCoord"); _sp = _nt.nodes.new("ShaderNodeSeparateXYZ"); _cr = _nt.nodes.new("ShaderNodeValToRGB")
_cr.color_ramp.elements[0].position = 0.35; _cr.color_ramp.elements[0].color = (0.05, 0.055, 0.065, 1); _cr.color_ramp.elements[1].position = 0.62; _cr.color_ramp.elements[1].color = (0.85, 0.88, 0.95, 1)
_nt.links.new(_tc.outputs["Generated"], _sp.inputs[0]); _nt.links.new(_sp.outputs["Z"], _cr.inputs["Fac"]); _nt.links.new(_cr.outputs["Color"], _bg.inputs["Color"])
def luz(nome, loc, pot, tam):
    l = bpy.data.lights.new(nome, "AREA"); l.energy = pot; l.size = tam; o = bpy.data.objects.new(nome, l); sc.collection.objects.link(o); o.location = loc
    d = (ctr - Vector(loc)); o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
k = size*2.2; area = lambda t: math.pi*t*t
luz("key", ctr + Vector((-k, -k*1.2, k*1.1)), 1.7*area(k*1.7)*1.0, size*1.4); luz("fill", ctr + Vector((k*1.4, -k, k*0.5)), 0.45*area(k*1.7), size*2.0); luz("rim", ctr + Vector((k*0.3, k*1.6, k*0.9)), 1.1*area(k*1.7), size*1.2)
cam = bpy.data.cameras.new("c"); cam.lens = 85; co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
dist = size*(2.2 if VIEW == "3q" else 3.2)*(85/50)
dirs = {"lateral": Vector((0, -1, 0.08)), "frente": Vector((0, -0.15, 1)), "3q": Vector((-0.8, -1, 0.7))}
co.location = ctr + dirs[VIEW].normalized()*dist; co.rotation_euler = (ctr - co.location).to_track_quat("-Z", "Y").to_euler()
cam.dof.use_dof = True; cam.dof.focus_distance = dist; cam.dof.aperture_fstop = 11
out = os.path.join(D, f"render-{cfg['id']}{SUF}-{VIEW}-{PRE}.png"); sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("RENDER", out)
