"""Exporta o modelo montado (deskmind_montagem.blend) para web/modelo.glb (Y para cima, materiais por cor do objeto).
Uso: blender -b deskmind_montagem.blend --python exportar_web.py"""
import bpy, os
AQUI = os.path.dirname(os.path.abspath(bpy.data.filepath)) if bpy.data.filepath else os.getcwd()
mats = {}
def mat(c):
    k = tuple(round(v, 3) for v in c[:3])
    if k not in mats:
        m = bpy.data.materials.new("m_%s_%s_%s" % k); m.use_nodes = True
        nt = m.node_tree; nt.nodes.clear()
        b = nt.nodes.new("ShaderNodeBsdfPrincipled"); out = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
        b.inputs["Base Color"].default_value = (*k, 1.0); b.inputs["Roughness"].default_value = 0.55; mats[k] = m
    return mats[k]
bpy.ops.object.select_all(action='DESELECT')
n = 0
for col in ("Aberto", "Fechado", "Puck_interno"):
    for o in bpy.data.collections[col].objects:
        if o.type not in ('MESH', 'CURVE') or o.name.startswith(("env_", "plano_de_corte")): continue
        o.hide_set(False); o.hide_viewport = False; o.select_set(True); n += 1
        o.data.materials.clear(); o.data.materials.append(mat(o.color))
os.makedirs(os.path.join(AQUI, "web"), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(AQUI, "web", "modelo.glb"), export_format='GLB', use_selection=True,
                          export_apply=True, export_yup=True, export_materials='EXPORT', export_cameras=False, export_lights=False)
print("EXPORT_OK", n)
