# 241 把同名合并件里别处的草坪角、路缘一起删了，从改前备份取回（只留 x<-76 的部分）
exec(open('work/patches/kit.py').read())
coll=D.objects['校内道路 00'].users_collection[0]
with D.libraries.load(os.path.abspath('work/state/before_b6.blend'),link=False) as (src,dst):dst.objects=['Green 草坪 补角','校内道路 路缘石 补角']
for o,nm in zip(dst.objects,('Green 草坪 补角 西','校内道路 路缘石 补角 西')):
    coll.objects.link(o);o.name=nm;o['bld']='site-ground'
    for i,m in enumerate(o.data.materials):
        k=re.sub(r'\.\d{3}$','',m.name);o.data.materials[i]=D.materials.get(k) or m
SC.view_layers[0].update() if 'SC' in globals() else (globals().get('bpy') or b).context.view_layer.update()
for nm in('Green 草坪 补角 西','校内道路 路缘石 补角 西'):rmparts(nm,lambda q:q[1]>-76);print('PATCH 取回',nm,[round(float(v),1) for v in bbl(D.objects[nm])],[m.name for m in D.objects[nm].data.materials])
