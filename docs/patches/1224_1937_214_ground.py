# 西七西八片区地面重定：路、草坪、路缘按一张图一次生成；拱廊小路对准拱门；去掉平房位置的草坪岛（标错 39 40 42-48，东侧拱廊同改）
exec(open('work/patches/lib_carve.py').read())
P=json.load(open('work/b1/plan.json'))
def put(o,T,z,R=None,z0=None):
    Vx={};V=[];F_=[]
    def vi(x,y,z):
        k=(round(x,3),round(y,3),round(z,3))
        if k not in Vx:Vx[k]=len(V);V.append(xyz(x,y,z))
        return Vx[k]
    for t in T:
        f=tuple(vi(p[0],p[1],z) for p in t)
        if len(set(f))==3:F_.append(f)
    for r in R or[]:
        for a,e in zip(r,r[1:]):
            f=(vi(a[0],a[1],z0),vi(e[0],e[1],z0),vi(e[0],e[1],z),vi(a[0],a[1],z))
            if len(set(f))==4:F_.append(f)
    me=D.meshes.new(o.name if hasattr(o,'name') else o);MI=o.matrix_world.inverted();me.from_pydata([MI@v for v in V],[],F_)
    for m in o.data.materials:me.materials.append(m)
    me.update();return me
def new(n,like,T,z,R,z0):
    o=like.copy();o.name=n;o.data=put(like,T,z,R,z0)
    for c in like.users_collection:c.objects.link(o)
    return o
K=D.objects['校内道路 路缘石 西区'];A=D.objects['校内道路 05'];Y=D.objects['同生西路 黄色路缘']
A.data=put(A,P['asphalt']['T'],.05)
for x0,x1,y0,y1 in((-82.4,-39.98,126.2,152),(-88,-82.3,133.9,152),(-52,-16.3,124.7,132.4),(-56.2,-50,99,118),(-24,-8,93.4,118),(32,47.3,92.2,118),(-76,-46.9,63.6,127.6)):print('PATCH 旧路缘',carve(K,(x0,x1,y0,y1)))
for x0,x1 in((-70.2,-61),(-55,-46.99)):print('PATCH 旧黄缘',carve(Y,(x0,x1,63.5,72)))
print('PATCH 删',kill(lambda o:o.name in('校内道路 西八东 路缘石','校内道路 西八东角','校内道路 西七西八南口 路缘石','Green 草坪 西八东','Green 草坪 西七西八南口','西七西八 绿带 路缘')) if 'kill' in globals() else 0)
for n in('校内道路 西八东 路缘石','校内道路 西八东角','校内道路 西七西八南口 路缘石','Green 草坪 西八东','Green 草坪 西七西八南口','西七西八 绿带 路缘'):
    if n in D.objects:D.objects.remove(D.objects[n],do_unlink=True)
new('校内道路 路缘石 西七西八',K,P['kerb']['T'],.155,P['kerb']['R'],-.05)
new('同生西路 黄色路缘 西七西八口',Y,P['yellow']['T'],.17,P['yellow']['R'],-.05)
# 拱廊小路：两边贴路缘，北端到柏油为止
for n,x0,x1,y0,y1 in(('西七拱廊 小路.001',-18.6,-15.4,93.78,105.4),('西七拱廊 小路.003',43.6,46.8,92.04,117.7)):
    o=D.objects[n];w=wc(o);me=o.data;a,b_=w.min(0),w.max(0);MI=o.matrix_world.inverted()
    for v,p in zip(me.vertices,w):v.co=MI@Vector(xyz(x0 if p[0]<(a[0]+b_[0])/2 else x1,y0 if p[1]<(a[1]+b_[1])/2 else y1,float(p[2])))
    me.update()
# 压在平房位置上的植草砖车位和那辆车
o=D.objects['植草砖车位 西'];print('PATCH 车位',carve(o,(-24,-16,128,134)))
D.objects.remove(D.objects['碰撞体 车辆.008'],do_unlink=True)
n0=len(VEH);VEH[:]=[v for v in VEH if not(v[0]=='bmw3' and abs(v[1]*C+v[2]*S+19.5)<.5 and abs(-v[1]*S+v[2]*C-130.8)<.8)];print('PATCH 车',n0,len(VEH))
