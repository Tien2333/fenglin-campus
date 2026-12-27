"""Rebuilds the web pack of one module after you edited its Blender file.
blender -b modules/buildings/e-03/source.blend -P tools/export_module.py"""
import bpy,sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from campus_export import export
sc=next((s for s in bpy.data.scenes if 'module' in s),bpy.context.scene);bpy.context.window.scene=sc if bpy.context.window else sc
d=os.path.dirname(bpy.data.filepath);objs=[o for c in sc.collection.children_recursive if not c.name.startswith('cutters') for o in c.objects]+list(sc.collection.objects)
print('MODULE',sc.get('module'),'objects',len(objs),export(objs,d+'/shell.bin.gz',json.loads(sc.get('veh','[]')),json.loads(sc.get('pits','[]'))))
