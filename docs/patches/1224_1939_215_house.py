# 北面平房按官方图和卫星图归位：40 米红瓦平房移到 x -54..-14、y 125..133，北面补两栋小仓库（标错 45 46）
exec(open('work/patches/lib_carve.py').read())
s_=open('work/b1/214_ground.py').read();exec(s_[s_.index('P=json'):s_.index("K=D.objects['校内道路 路缘石 西区']")])
A=D.objects['校内道路 05'];A.data=put(A,P['asphalt']['T'],.05)
o=D.objects['Green 西七西八 绿带'];w=wc(o);MI=o.matrix_world.inverted()
for v,p in zip(o.data.vertices,w):v.co=MI@Vector(xyz(float(p[0]),float(p[1]),min(float(p[2]),0.)))
o.data.update()
# 平房的全部零件：主体、屋顶、窗、雨水管、门、窗台、百叶、雨痕等；全校合并的零件先把属于平房的那几块分出来
def isl_lab(o):
    me=o.data;l=np.arange(len(me.vertices));e=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',e);e=e.reshape(-1,2)
    while 1:
        m=np.minimum(l[e[:,0]],l[e[:,1]]);a=l.copy();np.minimum.at(a,e[:,0],m);np.minimum.at(a,e[:,1],m);a=a[a]
        if (a==l).all():return l
        l=a
def keepv(me,k):
    bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[v for v in bm.verts if not k[v.index]],context='VERTS');bm.to_mesh(me);bm.free();me.update()
PART=[]
for o in list(D.objects):
    if o.type!='MESH' or o.name in HID or not len(o.data.vertices):continue
    n=o.name
    if n.startswith('后勤用房') or n=='碰撞体 立面 后勤用房':PART.append(o);continue
    if not(n.startswith(('大门','立面细部','雨水印','屋顶设备')) and o['bld']=='site-street-west'):continue
    w=wc(o);l=isl_lab(o);mk=np.zeros(len(w),bool)
    for k in np.unique(l):
        q=w[l==k];c=(q.min(0)+q.max(0))/2
        if -73.5<c[0]<-16.5 and 133.6<c[1]<145.5 and c[2]<9:mk[l==k]=True
    if not mk.any():continue
    if mk.all():PART.append(o);continue
    p=o.copy();p.data=o.data.copy();keepv(p.data,mk);p.name='后勤用房 '+re.sub(r'\.\d+$| @.*','',n)
    for c in o.users_collection:c.objects.link(p)
    o.data=o.data.copy();keepv(o.data,~mk);PART.append(p)
print('PATCH 平房零件',len(PART),[p.name for p in PART][:40])
def shorten(o,a,b_):                       # 去掉 a..b 这一段，左半边往右靠
    bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world);ax=Vector((C,S,0));X=lambda c:c.x*C+c.y*S
    solid=[v for v in bm.verts]
    for v in(a,b_):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=ax*v,plane_no=ax,dist=1e-4)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if a<X(f.calc_center_median())<b_],context='FACES')
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    mvv=[v for v in bm.verts if X(v.co)<a+1e-3]
    for v in mvv:v.co+=ax*(b_-a)
    bmesh.ops.remove_doubles(bm,verts=[v for v in bm.verts if abs(X(v.co)-b_)<2e-3],dist=1e-3)
    bm.transform(o.matrix_world.inverted());bm.to_mesh(o.data);bm.free();o.data.update()
def place(o,cx0,cy0,cx1,cy1,a):            # 绕旧中心转 a 度，放到新中心
    w=wc(o);MI=o.matrix_world.inverted();ca,sa=cos(radians(a)),sin(radians(a))
    for v,p in zip(o.data.vertices,w):x,y=p[0]-cx0,p[1]-cy0;v.co=MI@Vector(xyz(cx1+x*ca-y*sa,cy1+x*sa+y*ca,float(p[2])))
    o.data.update()
for o in PART:
    if o.data.users>1:o.data=o.data.copy()
def copyset(tag):
    r=[]
    for o in PART:
        q=o.copy();q.data=o.data.copy();q.name=o.name.replace('后勤用房',tag) if '后勤用房' in o.name else tag+' '+o.name
        for c in o.users_collection:c.objects.link(q)
        r.append(q)
    return r
S1,S2=copyset('北仓库东'),copyset('北仓库西')
for o in PART:shorten(o,-56.6,-42.1);place(o,-37.75,140,-34,129,0)
for L,cx,cy,a in((S1,-50.5,141.3,-6.2),(S2,-72.,142.3,0)):
    for o in L:shorten(o,-56.6,-21.8);place(o,-27.6,140,cx,cy,a)
red=D.materials['V4 Orange clay tile']
for o in PART+S1+S2:
    o['bld']='site-street-west'
    for i,m in enumerate(o.data.materials):
        if m and m.name=='V4 Grey roof tile':o.data.materials[i]=red
b.context.view_layer.update();print('PATCH 位置',[(o.name,[round(float(v),1) for v in bbl(o)]) for o in D.objects if o.name in('后勤用房','北仓库东','北仓库西')])
