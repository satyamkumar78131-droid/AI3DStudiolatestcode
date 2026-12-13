"""Blender headless GLB optimizer: decimate/LOD/UV-safe export.
Usage: blender -b --python optimize_glb.py -- input.glb output.glb ratio
"""
import bpy,sys
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
inp,out,ratio=argv[0],argv[1],float(argv[2]) if len(argv)>2 else 0.55
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=inp)
for obj in bpy.context.scene.objects:
    if obj.type=='MESH' and len(obj.data.polygons)>800:
        mod=obj.modifiers.new('LOD_Decimate','DECIMATE');mod.ratio=ratio
        bpy.context.view_layer.objects.active=obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',export_apply=True)
print('OPTIMIZED',out)
