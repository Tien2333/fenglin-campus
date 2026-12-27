# 科研楼东北角：橙砖附楼和车棚转到斜边界上，路沿边界绕通到变配电站东侧，围栏接通，校外楼退出去（标错 15 16 17；视频 A 144-165 秒＋官方图）
exec(open('work/patches/lib_carve.py').read())
s_=open('work/b1/214_ground.py').read();exec(s_[s_.index('def put('):s_.index("K=D.objects['校内道路 路缘石 西区']")]);P=json.load(open('work/b2/plan.json'))
S1=P['S1'];x0,x1,y0,y1=P['R']
# 地面
A=D.objects['校内道路 00'];A.data=put(A,P['asphalt']['T'],.05)
K=D.objects['校内道路 路缘石'];G=D.objects['Green 草坪 新']
for r in((319.95,358,y0,-9),(316.75,358,-9,y1)):print('PATCH 旧缘草',carve(K,r),carve(G,r))
new('校内道路 路缘石 科研楼东北',K,P['kerb']['T'],.155,P['kerb']['R'],-.05);new('Green 草坪 科研楼东北',G,P['lawn']['T'],.09,None,None)
def vmap(o,f):                       # 逐点搬：f(x,y,z)->x,y,z
    w=wc(o);MI=o.matrix_world.inverted()
    for v,p in zip(o.data.vertices,w):v.co=MI@Vector(xyz(*f(float(p[0]),float(p[1]),float(p[2]))))
    o.data.update()
# 附楼＋车棚：先缩掉 18 米（50->32，按窗距），再整体转 50 度贴到斜边界
a_,b_=-29.55,-11.55;ca,sa=cos(radians(50.15)),sin(radians(50.15));T=lambda x,y:(S1[0]+(x-320.6)*ca-(y-14.)*sa,S1[1]+(x-320.6)*sa+(y-14.)*ca)
L=[o for o in D.objects if o.type=='MESH' and o.name.startswith(('东侧橙砖附楼','东侧车棚','碰撞体 立面 东侧橙砖附楼'))];print('PATCH 附楼零件',len(L));dead=[]
for o in L:
    q=bbl(o)
    if a_<=q[2] and q[3]<=b_:dead.append(o);continue
    if o.data.users>1:o.data=o.data.copy()
    if q[2]<b_ and q[3]>a_:
        bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world);ay=Vector((-S,C,0));Yc=lambda c:-c.x*S+c.y*C
        for v in(a_,b_):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=ay*v,plane_no=ay,dist=1e-4)
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if a_<Yc(f.calc_center_median())<b_],context='FACES');bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
        mv_=[v for v in bm.verts if Yc(v.co)<a_+1e-3]
        for v in mv_:v.co+=ay*(b_-a_)
        bmesh.ops.remove_doubles(bm,verts=[v for v in bm.verts if abs(Yc(v.co)-b_)<2e-3],dist=1e-3);bm.transform(o.matrix_world.inverted());bm.to_mesh(o.data);bm.free();sh=0
        if not len(o.data.vertices):dead.append(o);continue
    else:sh=(b_-a_) if q[3]<=a_+1e-3 else 0
    fl='地坪' in o.name
    vmap(o,lambda x,y,z:(*T(max(x,320.6) if fl else x,y+sh),z))
D.batch_remove(dead)
# 车棚里的车
N=[];n=m=0
for v in VEH:
    x,y=v[1]*C+v[2]*S,-v[1]*S+v[2]*C
    if 321<x<325.5 and -36.5<y<14.5 and v[0]!='fence':
        if a_<y<b_:n+=1;continue
        x,y=T(x,y+(18 if y<=a_ else 0));p=xyz(x,y,0);v=[v[0],round(float(p[0]),3),round(float(p[1]),3),v[3]+radians(50.15),*v[4:]];m+=1
    N.append(v)
VEH[:]=N;print('PATCH 棚里的车 转',m,'删',n)
# 围栏：删旧斜段；北段 25.6 米、东段 18 米从现成的段复制过来
def seg(src,f,tag):
    k=0
    for o in list(D.objects):
        if o.type!='MESH' or not re.match('围栏 |围墙 ',o.name) or o.name in HID or tag in o.name:continue
        w=wc(o);i=(w[:,0]>src[0])&(w[:,0]<src[1])&(w[:,1]>src[2])&(w[:,1]<src[3])
        t=(w[:,0].min()<src[1])&(w[:,0].max()>src[0])&(w[:,1].min()<src[3])&(w[:,1].max()>src[2])
        if not t:continue
        q=o.copy();q.data=o.data.copy();bm=bmesh.new();bm.from_mesh(q.data);bm.transform(q.matrix_world);X=lambda c:c.x*C+c.y*S;Y=lambda c:-c.x*S+c.y*C
        far_=[f for f in bm.faces if not(min(X(v.co) for v in f.verts)<src[1] and max(X(v.co) for v in f.verts)>src[0] and min(Y(v.co) for v in f.verts)<src[3] and max(Y(v.co) for v in f.verts)>src[2])]
        bmesh.ops.delete(bm,geom=far_,context='FACES')
        for v in(src[2],src[3]):
            if bm.faces:bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=Vector((-S,C,0))*v,plane_no=Vector((-S,C,0)),dist=1e-4)
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if not src[2]<Y(f.calc_center_median())<src[3]],context='FACES')
        if not bm.faces:bm.free();D.objects.remove(q,do_unlink=True);continue
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bm.transform(q.matrix_world.inverted());bm.to_mesh(q.data);bm.free()
        q.name=re.sub(r'\.\d+$','',o.name)+' '+tag
        for c in o.users_collection:c.objects.link(q)
        vmap(q,f);k+=1
    print('PATCH 围栏',tag,k)
def line(a,b,c,d):                    # 线段 a->b 变到 c->d
    ua=((b[0]-a[0]),(b[1]-a[1]));la=hypot(*ua);ua=(ua[0]/la,ua[1]/la);uc=((d[0]-c[0]),(d[1]-c[1]));lc=hypot(*uc);uc=(uc[0]/lc,uc[1]/lc);k=lc/la
    def f(x,y,z):s=(x-a[0])*ua[0]+(y-a[1])*ua[1];t=-(x-a[0])*ua[1]+(y-a[1])*ua[0];return c[0]+uc[0]*s*k-uc[1]*t,c[1]+uc[1]*s*k+uc[0]*t,z
    return f
xa=lambda y:322.1+(y-22)*.5/52
seg((320.5,324.2,22.35,47.75),line((xa(22.35),22.35),(xa(47.75),47.75),(323.55,-3.3),(322.1,22.0)),'东北 北段')
r=(343.2,353.3,-39.9,-19.5)
for o in list(D.objects):
    if o.type=='MESH' and re.match('围栏 ',o.name) and '东北' not in o.name and o.name not in HID:
        q=bbl(o)
        if q[0]<r[1] and q[1]>r[0] and q[2]<r[3] and q[3]>r[2]:
            if o.data.users>1:o.data=o.data.copy()
            cutisl(o,lambda t:r[0]<(t[0]+t[1])/2<r[1] and r[2]<(t[2]+t[3])/2<r[3])
seg((351,355.5,-58.2,-40.6),line((353.59,-58.2),(352.91,-40.6),(352.9,-40.3),(351.75,-22.2)),'东北 东段')
c60=D.objects['碰撞体 围栏.060'];src=D.objects['碰撞体 围栏.061'];q=src.copy();q.data=src.data.copy();q.name='碰撞体 围栏 东北 东段'
for c in src.users_collection:c.objects.link(q)
vmap(q,line((353.6,-58.8),(352.9,-40.3),(352.9,-40.3),(351.75,-22.2)));D.objects.remove(c60,do_unlink=True)
src=D.objects['碰撞体 围栏.057'];q=src.copy();q.data=src.data.copy();q.name='碰撞体 围栏 东北 北段'
for c in src.users_collection:c.objects.link(q)
vmap(q,line((322.1,22.0),(322.6,74.0),(323.55,-3.3),(322.1,22.0)))
n0=len(VEH);VEH[:]=[v for v in VEH if not(v[0]=='fence' and r[0]<v[1]*C+v[2]*S<r[1] and r[2]<-v[1]*S+v[2]*C<r[3])];print('PATCH veh 围栏',n0-len(VEH))
# 校外两栋灰楼退出校界
for n,dx,dy in(('周边 298235023',6.5,0),('周边 298235026',8.5,0)):mv(D.objects[n],dx,dy) if 'mv' in globals() else setattr(D.objects[n],'location',D.objects[n].location+Vector((dx*C-dy*S,dx*S+dy*C,0)))
for o in list(D.objects):
    if o.name.startswith(('灌木','Trunk','Canopy')) and 320.3<bbl(o)[0] and bbl(o)[1]<353 and -46<bbl(o)[2] and bbl(o)[3]<14:print('PATCH 区内植物',o.name,[round(float(v),1) for v in bbl(o)][:4])
