# 复星楼西面顶层靠柱子那扇窗恢复（241/243 误删）；西七重叠窗的残留窗框去掉
exec(open('work/patches/kit.py').read())
N=[o.name for o in D.objects if o.name.startswith('02 复星楼（一号医学科研楼） 顶层 ') and re.search('windows|窗框',o.name) and o.name not in HID]
with D.libraries.load(os.path.abspath('work/state/before_b6.blend'),link=False) as (src,dst):dst.objects=list(N)
for n,s in zip(N,dst.objects):
    o=D.objects[n];a=len(o.data.polygons)
    if len(s.data.polygons)==a:D.objects.remove(s,do_unlink=True);continue
    M_=list(o.data.materials);o.data=s.data;o.matrix_world=s.matrix_basis.copy()
    for i,m in enumerate(M_):o.data.materials[i]=m
    print('PATCH 恢复',n,a,'->',len(o.data.polygons));D.objects.remove(s,do_unlink=True)
for o in [o for o in D.objects if o.name.startswith('14 西7号楼 中部 窗框R')]:rmparts(o.name,lambda q:q[2]>88.78 and q[3]<89.15 and 8<q[0] and q[1]<22 and q[4]>14.4 and q[5]<16.8)
