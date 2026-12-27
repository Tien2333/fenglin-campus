# 西八东墙开门、绿篱让口；宣传栏让开东拱门的路；清车棚南端旧石边（标错 41 35）
exec(open('work/patches/lib_carve.py').read())
W8='w-08-public-health';yc=90.52;xw=-70.975
# 1 窗位改成门：清掉被门盖住的那扇窗和空调外机
for o in list(D.objects):
    if o.get('bld')!=W8 or o.type!='MESH' or o.name in HID or o.name.startswith('碰撞体') or not re.search('sill|window|窗|空调|外机|格栅',o.name) or '雨水' in o.name:continue
    if o.data.users>1:o.data=o.data.copy()
    r=cutisl(o,lambda a:-72<(a[0]+a[1])/2<-70 and 89.2<(a[2]+a[3])/2<91.9 and a[5]<3.0)
    if r:print('PATCH 清窗',o.name,len(r))
# 2 门：照后勤用房那套素混凝土门套（样式是推断）
src=[o for o in D.objects if o.name in('大门 台阶.038','大门 台阶.039','大门 门套.019','大门 门梃.057','大门 门梃.058','大门 门梃.059','大门 门楣.019','大门 门洞.019','大门 拉手 空调.038','大门 拉手 空调.039','后勤用房 大门 平雨棚 site-street-west')]
th_=radians(86.6);ca,sa=cos(th_),sin(th_);print('PATCH 门零件',len(src))
for o in src:
    q=o.copy();q.data=o.data.copy();q.name='大门 西八东门 '+re.sub(r'^后勤用房 |大门 |\.\d+$| site.*','',o.name);w=wc(o);MI=o.matrix_world.inverted()
    for v,p in zip(q.data.vertices,w):x,y=p[0]+41.75,p[1]-125.;v.co=MI@Vector(xyz(xw+x*ca-y*sa,yc+x*sa+y*ca,float(p[2])))
    q.data.update();q['bld']=W8
    for c in o.users_collection:c.objects.link(q)
# 3 绿篱留口
a,b_=88.5,92.5
o=D.objects['绿篱 叶面.002'];print('PATCH 绿篱',carve(o,(-71,-68,a,b_)))
bm=bmesh.new();bm.from_mesh(o.data);MI=o.matrix_world.inverted()
for y in(a,b_):
    f=bm.faces.new([bm.verts.new(MI@Vector(xyz(*p))) for p in((-70.14,y,0),(-69.06,y,0),(-69.06,y,.82),(-70.14,y,.82))])
bm.to_mesh(o.data);bm.free();o.data.update()
c=D.objects['碰撞体 绿篱.002'];d=c.copy();d.data=c.data.copy();d.name='碰撞体 绿篱 西八东北段'
for k in c.users_collection:k.objects.link(d)
for q,f in((c,lambda y:min(y,a)),(d,lambda y:max(y,b_))):
    w=wc(q);MI=q.matrix_world.inverted()
    for v,p in zip(q.data.vertices,w):v.co=MI@Vector(xyz(float(p[0]),f(float(p[1])),float(p[2])))
    q.data.update()
n=0
for o in list(D.objects):
    if o.name.startswith('灌木 修剪绿篱'):
        q=bbl(o)
        if q[0]>-71.5 and q[1]<-67.5 and q[3]>a and q[2]<b_:D.objects.remove(o,do_unlink=True);n+=1
print('PATCH 让口灌木',n)
# 4 宣传栏：西头缩到 49.5，让出东拱门的路
for o in list(D.objects):
    if not o.name.startswith('宣传栏') or o.type!='MESH':continue
    q=bbl(o)
    if o.name.startswith('宣传栏 红柱'):
        if 41<q[0]<48.5 and 66<q[2]<67.5:D.objects.remove(o,do_unlink=True)
        continue
    if o.name in('宣传栏 展板','宣传栏 红顶'):
        lo=49.4 if '展板' in o.name else 49.1;w=wc(o);MI=o.matrix_world.inverted()
        for v,p in zip(o.data.vertices,w):v.co=MI@Vector(xyz(max(float(p[0]),lo),float(p[1]),float(p[2])))
        o.data.update();continue
    if o.data.users>1:o.data=o.data.copy()
    r=cutisl(o,lambda t:41<t[0]<49.65 and 66<t[2] and t[3]<67.6)
    if r:print('PATCH 海报',o.name[-16:],len(r))
# 5 旧石边
o=D.objects['草坪 小石边 二'];print('PATCH 旧石边',len(cutisl(o,lambda t:-51.4<t[0] and t[1]<-50.4 and 64<t[2] and t[3]<76)))
