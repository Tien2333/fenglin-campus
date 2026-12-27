# 科研楼 A 东北角按官方图收进去一块：北墙东段、东墙北段整段平移到凹口里，窗和砖槽原样保留；拐角补大树和绿篱
exec(open('work/patches/lib_carve.py').read())
KX,KY=343.6,-20.88;U=Vector((.99944,-.0334));V=Vector((.0338,.99943))      # 楼自己的两条边：u 沿北墙向东，v 沿东墙向北；角点是 0,0
uv=lambda x,y:((x-KX)*U[0]+(y-KY)*U[1],(x-KX)*V[0]+(y-KY)*V[1])
def isl_all(o):
    me=o.data;l=np.arange(len(me.vertices));e=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',e);e=e.reshape(-1,2)
    while 1:
        m=np.minimum(l[e[:,0]],l[e[:,1]]);a=l.copy();np.minimum.at(a,e[:,0],m);np.minimum.at(a,e[:,1],m);a=a[a]
        if (a==l).all():return l
        l=a
A=[o for o in D.objects if o.type=='MESH' and o.get('bld')=='e-research-a' and o.name not in HID and o.name.startswith(('09 二号','雨水印','屋顶设备','立面细部','碰撞体 立面 09'))]
# 切口位置：避开窗。北墙固定 u=-13.15；东墙在 -11.5 附近找窗缝
iv=[]
for o in A:
    if 'window' in o.name and '长窗' not in o.name:
        w=wc(o);l=isl_all(o);c=np.array([uv(p[0],p[1]) for p in w])
        for k in np.unique(l):
            q=c[l==k]
            if q[:,0].min()>-1.6 and -17<q[:,1].min() and q[:,1].max()<-6:iv.append((q[:,1].min()-.15,q[:,1].max()+.15))
ok=[v for v in np.arange(-14.5,-9,.05) if not any(a<v<b_ for a,b_ in iv)];b0=min(ok,key=lambda v:abs(v+11.5));a0=-13.15;print('PATCH 切口',a0,round(float(b0),2),'窗段',len(iv));b0=float(b0)
ax=lambda u,v:Vector((KX+u*U[0]+v*V[0],KY+u*U[1]+v*V[1]))
def wv(p):x,y=p;return Vector((x*C-y*S,x*S+y*C,0))
Un=(wv(ax(1,0))-wv(ax(0,0))).normalized();Vn=(wv(ax(0,1))-wv(ax(0,0))).normalized();O=wv(ax(0,0))
cn_={'移北':0,'移东':0,'删':0}
for o in A:
    if not len(o.data.vertices):continue
    w=wc(o);c=np.array([uv(p[0],p[1]) for p in w])
    if not((c[:,0]>a0).any() and (c[:,1]>b0).any()):continue
    if o.data.users>1:o.data=o.data.copy()
    flat=bool(re.search('屋面|屋顶绿化|屋顶设备|压顶$|felt',o.name)) and '压顶 新' not in o.name;main=o.name in('09 二号医学科研楼（A栋）',) or o.name.startswith('碰撞体')
    bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
    cu=lambda q:(q-O).dot(Un);cv_=lambda q:(q-O).dot(Vn)
    # 岛的朝向先定下来，再切
    bm.faces.ensure_lookup_table();lab=bm.faces.layers.int.new('side');seen=set()
    for f0 in bm.faces:
        if f0 in seen:continue
        st=[f0];seen.add(f0);I=[]
        while st:
            f=st.pop();I.append(f)
            for e in f.edges:
                for g in e.link_faces:
                    if g not in seen:seen.add(g);st.append(g)
        us=[cu(v.co) for f in I for v in f.verts];vs=[cv_(v.co) for f in I for v in f.verts];mu,Mu,mv0,Mv=min(us),max(us),min(vs),max(vs)
        if main:
            for f in I:
                n=f.normal;m=f.calc_center_median();f[lab]=1 if abs(n.dot(Vn))>.8 and cv_(m)>-2.6 else 2 if abs(n.dot(Un))>.8 and cu(m)>-2.6 else 9
        elif flat:
            for f in I:f[lab]=9
        else:
            north=mv0>-2.6;east=mu>-2.6;s=1 if north and not east else 2 if east and not north else (1 if Mu-mu>=Mv-mv0 else 2) if north and east else 0
            for f in I:f[lab]=s
    def cut(sel,co,no):
        F=[f for f in bm.faces if f[lab]==sel]
        if F:bmesh.ops.bisect_plane(bm,geom=F+list({e for f in F for e in f.edges})+list({v for f in F for v in f.verts}),plane_co=co,plane_no=no,dist=1e-4)
    m_=2.6 if '绿化' in o.name else 0
    cut(1,O+Un*a0,Un);cut(2,O+Vn*b0,Vn)
    if any(f[lab]==9 for f in bm.faces):cut(9,O+Un*(a0-m_),Un);cut(9,O+Vn*(b0-m_),Vn)
    N_=[f for f in bm.faces if f[lab]==1 and cu(f.calc_center_median())>a0];E_=[f for f in bm.faces if f[lab]==2 and cv_(f.calc_center_median())>b0];X_=[f for f in bm.faces if f[lab]==9 and cu(f.calc_center_median())>a0-m_ and cv_(f.calc_center_median())>b0-m_]
    if N_ or E_:
        r=bmesh.ops.split(bm,geom=N_)['geom'] if N_ else [];Nv={v for g in r if isinstance(g,bmesh.types.BMFace) for v in g.verts}
        E_=[f for f in bm.faces if f[lab]==2 and cv_(f.calc_center_median())>b0]
        r=bmesh.ops.split(bm,geom=E_)['geom'] if E_ else [];Ev={v for g in r if isinstance(g,bmesh.types.BMFace) for v in g.verts}
        for v in Nv:v.co+=Vn*b0
        for v in Ev:v.co+=Un*a0
        cn_['移北']+=len(Nv);cn_['移东']+=len(Ev)
        X_=[f for f in bm.faces if f[lab]==9 and cu(f.calc_center_median())>a0-m_ and cv_(f.calc_center_median())>b0-m_]
    if X_:bmesh.ops.delete(bm,geom=X_,context='FACES');cn_['删']+=len(X_)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    if main:bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=2e-3)
    bm.faces.layers.int.remove(lab);bm.transform(o.matrix_world.inverted());bm.to_mesh(o.data);bm.free();o.data.update()
print('PATCH',cn_)
# 拐角的树和绿篱（视频 150、156 秒：密的大树加下面一圈灌木）
t=D.objects['Trunk.760'];q=bbl(t);tx,ty=(q[0]+q[1])/2,(q[2]+q[3])/2
CP=[o for o in D.objects if o.name.startswith('Canopy') and abs((bbl(o)[0]+bbl(o)[1])/2-tx)<5 and abs((bbl(o)[2]+bbl(o)[3])/2-ty)<5];print('PATCH 样树',t.name,round(float(tx),1),round(float(ty),1),len(CP))
k=0
for x,y,rz,sc_ in((334.2,-23.9,40,1.0),(341.4,-29.2,160,.92)):
    R4=Matrix.Translation(Vector(xyz(x,y,.05)))@Matrix.Rotation(radians(rz),4,'Z')@Matrix.Scale(sc_,4)@Matrix.Translation(-Vector(xyz(float(tx),float(ty),0)))
    for o in [t]+CP:
        p=o.copy();p.name=('Trunk' if o is t else 'Canopy')+' 科研楼东北';p.matrix_world=R4@o.matrix_world
        for c in o.users_collection:c.objects.link(p)
        k+=1
H=[o for o in D.objects if o.name.startswith('灌木') and 296<bbl(o)[0]<319 and -18.8<bbl(o)[2] and bbl(o)[3]<-14.5];print('PATCH 北侧灌木',len(H),{re.sub(r'\.\d+$','',o.name) for o in H})
W_=[o for o in D.objects if re.search('绿篱|灌木带',o.name) and not o.name.startswith('灌木 ') and o.type=='MESH' and 285<bbl(o)[0]<319 and -19<bbl(o)[2]<-14];print('PATCH 篱体',[(o.name,[round(float(v),1) for v in bbl(o)]) for o in W_][:6])
