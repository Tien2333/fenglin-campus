# 18 黄线摆正 21 后勤路乱停的车 22 悬空扶手 23/24 公卫学院大字 29 花架删除 30 汀步改石块路并接通 32 旗杆底座 34 树列靠路、黄路缘改细 36 铺地上的树加石围 38 活动中心东草坪
exec(open('work/patches/lib_carve.py').read())
import collections as CC
RAW=json.load(open('/tmp/raw_b3.json'));B=Bag2() if 'Bag2' in globals() else None
if B is None:exec(open('work/patches/lib67.py').read());B=Bag2()
def lab_(o):
    me=o.data;l=np.arange(len(me.vertices));e=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',e);e=e.reshape(-1,2)
    while 1:
        m=np.minimum(l[e[:,0]],l[e[:,1]]);a=l.copy();np.minimum.at(a,e[:,0],m);np.minimum.at(a,e[:,1],m);a=a[a]
        if (a==l).all():return l
        l=a
def setv(o,w):
    if o.data.users>1:o.data=o.data.copy()
    MI=o.matrix_world.inverted()
    for v,p in zip(o.data.vertices,w):v.co=MI@Vector(xyz(float(p[0]),float(p[1]),float(p[2])))
    o.data.update()
own_={}
def boxes(n,m,bld,*r):                     # 直接成物体并登记归属
    b_=Bag2();b_.box(n,m,*r);k={o.name for o in D.objects};b_.done()
    for o in D.objects:
        if o.name not in k:o['bld']=bld
# 18
L=[o for o in D.objects if o.name.startswith('科研楼路 中线 体育馆')];c={o:wc(o)[:,:2].mean(0) for o in L};L.sort(key=lambda o:c[o][1]);n=0
for i,o in enumerate(L):
    a,b_=c[L[max(0,i-1)]],c[L[min(len(L)-1,i+1)]];t=b_-a;t=t/np.hypot(*t)
    if np.hypot(*(b_-a))>14:continue
    w=wc(o);p=w[:,:2]-c[o];l_=(p[:,1].max()-p[:,1].min()) if np.ptp(p[:,1])>np.ptp(p[:,0]) else np.ptp(p[:,0]);u,s,v=np.linalg.svd(p-p.mean(0),full_matrices=False);d0=v[0]*(1 if v[0]@t>0 else -1);al=p@d0;ac=p@np.array([-d0[1],d0[0]])
    w[:,:2]=c[o]+al[:,None]*t+ac[:,None]*np.array([-t[1],t[0]]);setv(o,w);n+=1
print('PATCH 18 黄线',n)
# 21
n0=len(VEH);VEH[:]=[v for v in VEH if not(v[0] in('bike','bike2','scooter') and (lambda x,y:-12<x<50 and -106.5<y<-103)(v[1]*C+v[2]*S,-v[1]*S+v[2]*C))];print('PATCH 21 车',n0-len(VEH))
# 22
q22=[(o.name,[round(float(v),1) for v in bbl(o)]) for o in D.objects if o.name.startswith('连廊 无障碍坡道')];print('PATCH 22',q22)
for n_,q in q22:
    if q[3]<-91:D.objects.remove(D.objects[n_],do_unlink=True)
# 23 24
o=D.objects['题字 公共卫生学院'];print('PATCH 23',o.type,o.data.size if o.type=='FONT' else '')
if o.type=='FONT':
    q=bbl(o);k=.80/(q[5]-q[4]);o.data.size*=k;b.context.view_layer.update();q=bbl(o);w0=q[1]-q[0];o.data.space_character=1.0
    lo,hi=1.,4.
    for _ in range(18):
        o.data.space_character=(lo+hi)/2;b.context.view_layer.update();q=bbl(o)
        if q[1]-q[0]<9.7:lo=o.data.space_character
        else:hi=o.data.space_character
    q=bbl(o);o.matrix_world=Matrix.Translation(Vector(xyz(-121.85-(q[0]+q[1])/2,0,4.15-(q[4]+q[5])/2))-Vector(xyz(0,0,0)))@o.matrix_world;b.context.view_layer.update();print('PATCH 23 字',[round(float(v),2) for v in bbl(o)])
# 29
L=[o for o in D.objects if o.name.startswith('木花架')];print('PATCH 29',len(L));D.batch_remove(L)
# 30
ST=sorted((o for o in D.objects if o.name.startswith('汀步石')),key=lambda o:o.name);P_=[(float(wc(o)[:,0].mean()),float(wc(o)[:,1].mean())) for o in ST];mainL=[p for p in P_ if p[0]<101 and p[1]>38];print('PATCH 30 汀步',len(ST),mainL[0],mainL[-1],len(mainL))
pl=D.objects['同生广场 枫叶铺地'];wp=wc(pl);e=mainL[-1];i=int(np.argmin(np.hypot(wp[:,0]-e[0],wp[:,1]-e[1])));tgt=(float(wp[i,0]),float(wp[i,1]));print('PATCH 30 接到',tgt)
D.batch_remove([o for o in ST if (lambda p:p[0]<101 and p[1]>38 or p[0]>104 and p[1]>38)((float(wc(o)[:,0].mean()),float(wc(o)[:,1].mean())))])
ys=np.array([p[1] for p in mainL]);xs=np.array([p[0] for p in mainL]);cy=np.linspace(55.05,ys.min(),14);co=np.polyfit(ys,xs,3);line=[(float(np.polyval(co,y)),float(y)) for y in cy];d=(tgt[0]-line[-1][0],tgt[1]-line[-1][1]);ld=hypot(*d) or 1
line+=[(line[-1][0]+d[0]*t,line[-1][1]+d[1]*t) for t in(.5,1.,1+.8/ld)]
def ribbon(n,m,bld,L_,o0,o1,z0,z1):
    V=[];F=[]
    for i,p in enumerate(L_):
        a,b2=L_[max(0,i-1)],L_[min(len(L_)-1,i+1)];t=(b2[0]-a[0],b2[1]-a[1]);k=hypot(*t);nx,ny=-t[1]/k,t[0]/k
        V+=[(p[0]+nx*o0,p[1]+ny*o0,z0),(p[0]+nx*o1,p[1]+ny*o1,z0),(p[0]+nx*o1,p[1]+ny*o1,z1),(p[0]+nx*o0,p[1]+ny*o0,z1)]
    for i in range(len(L_)-1):
        j=4*i
        for a,c_ in((0,1),(1,2),(2,3),(3,0)):F.append((j+a,j+4+a,j+4+c_,j+c_))
    F+=[(3,2,1,0),tuple(4*(len(L_)-1)+k for k in(0,1,2,3))];k={o.name for o in D.objects};cn(n,V,F,m)
    for o in D.objects:
        if o.name not in k:
            o['bld']=bld;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free()
ribbon('同生广场 北段石块路',MT('V4 Stone setts'),'a-square',line,-.75,.75,-.05,.105)
for s_ in(-1,1):ribbon('同生广场 北段石块路 石边',MT('V4 Kerb stone'),'a-square',line,s_*.75,s_*.87,-.05,.13)
# 32
for o in list(D.objects):
    if o.name.startswith('草坪旗杆 石座'):D.objects.remove(o,do_unlink=True)
    elif o.name.startswith('草坪旗杆'):
        M_=o.matrix_world.copy();M_.translation.z-=.40;o.matrix_world=M_
boxes('草坪旗杆 石板',MT('V4 Grey concrete'),'a-square',71.7,74.7,21.1,24.1,-.05,.20)
# 38
for n_ in('人行石道 同生西路 南侧','人行石道 收边石'):print('PATCH 38',n_,carve(D.objects[n_],(-63.95,-60.95,20,52.3)))
# 36 铺地上的树
b.context.view_layer.update()
def on(x,y):
    best=None
    for q in RAW:
        bb=q['bb']
        if not(bb[0]<=x<=bb[1] and bb[2]<=y<=bb[3]):continue
        for t in q['T']:
            d1=(t[3]-t[0])*(y-t[1])-(t[4]-t[1])*(x-t[0]);d2=(t[6]-t[3])*(y-t[4])-(t[7]-t[4])*(x-t[3]);d3=(t[0]-t[6])*(y-t[7])-(t[1]-t[7])*(x-t[6])
            if (d1>=0 and d2>=0 and d3>=0) or (d1<=0 and d2<=0 and d3<=0):
                if best is None or t[2]>best[0]:best=(t[2],q['m'][t[9]] if t[9]<len(q['m']) else '',q['n'])
    return best
PIT=[]
for o in D.objects:
    if o.type=='MESH' and o.name.startswith('树池') and o.name not in HID and len(o.data.vertices):
        w=wc(o);l=lab_(o)
        for k in np.unique(l):q=w[l==k];PIT.append((float(q[:,0].min()+q[:,0].max())/2,float(q[:,1].min()+q[:,1].max())/2))
PIT=np.array(PIT);miss=[]
for o in D.objects:
    if o.name.startswith('Trunk') and o.type=='MESH' and o.get('bld')=='site-trees':
        w=wc(o);k=w[:,2]<w[:,2].min()+.35;x,y=float(w[k][:,0].mean()),float(w[k][:,1].mean());g=on(x,y)
        if g and not re.search('Meadow|Pebble|pebble',g[1]) and np.hypot(PIT[:,0]-x,PIT[:,1]-y).min()>.9:miss.append((o.name,round(x,1),round(y,1),round(g[0],2),g[1],g[2]))
print('PATCH 36 铺地上没石围的树',len(miss));[print('PATCH   ',m) for m in miss]
# 36 石围：一圈小石块，里面是土
def pit(x,y,z,h=.62):
    n=6;s_=2*h/n
    for i in range(n):
        a=-h+i*s_
        for r in((x+a+.008,x+a+s_-.008,y-h-.12,y-h),(x+a+.008,x+a+s_-.008,y+h,y+h+.12),(x-h-.12,x-h,y+a+.008,y+a+s_-.008),(x+h,x+h+.12,y+a+.008,y+a+s_-.008)):PB.box('树池 小石围',MT('V4 Kerb stone'),*r,z-.12,z+.055)
    PB.box('树池 小石围 土',MT('V4 Tree pit'),x-h,x+h,y-h,y+h,z-.12,z+.02)
PB=Bag2();k0={o.name for o in D.objects}
w=wc(D.objects['Trunk.300']);k=w[:,2]<w[:,2].min()+.35;LX,LY=float(w[k][:,0].mean()),float(w[k][:,1].mean());pit(LX,min(LY,56.35),.135)
for x,y,z in((-128.6,55.6,.15),(266.2,70.4,.15),(157.0,7.9,.14),(94.4,33.6,.14)):pit(x,y,z)
PB.done()
for o in D.objects:
    if o.name not in k0:o['bld']='site-ground'
for o in list(D.objects):
    if o.name.startswith('树根土堆 图书馆北'):D.objects.remove(o,do_unlink=True)
for o in D.objects:
    if o.name=='树根土堆 空调':print('PATCH 36 土堆',len(cutisl(o,lambda t:any(hypot((t[0]+t[1])/2-a,(t[2]+t[3])/2-c_)<1 for a,c_ in((-128.6,55.6),(266.2,70.4),(94.4,33.6))))))
# 34 南侧一排树往路边靠 0.3 米
b.context.view_layer.update();n=0;TB=[]
for o in D.objects:
    if o.name.startswith('树池') and o.type=='MESH' and o.name not in HID and len(o.data.vertices):
        q=bbl(o)
        if q[1]<40 or q[0]>118 or q[3]<55.6 or q[2]>57:continue
        w=wc(o);l=lab_(o);ch=False
        for k in np.unique(l):
            p=w[l==k];cx,cy=(p[:,0].min()+p[:,0].max())/2,(p[:,1].min()+p[:,1].max())/2
            if 40<cx<118 and 55.6<cy<56.9 and np.ptp(p[:,0])<2.5:w[l==k,1]+=.30;ch=True;n+=1
        if ch:setv(o,w)
for o in D.objects:
    if o.name.startswith('Trunk') and o.type=='MESH':
        w=wc(o);k=w[:,2]<w[:,2].min()+.35;x,y=float(w[k][:,0].mean()),float(w[k][:,1].mean())
        if 40<x<118 and 55.6<y<56.9:TB.append((o,x,y))
for o in [o for o in D.objects if o.name.startswith('Canopy')]:
    p=o.matrix_world.translation;x,y=p.x*C+p.y*S,-p.x*S+p.y*C
    if 34<x<124 and 48<y<64:
        t=min(((hypot(x-a,y-c_),1) for _,a,c_ in TB),default=(99,1))
        alt=[1 for a in D.objects if 0]
        if t[0]<4.6:mv(o,0,.30)
for o,_,_ in TB:mv(o,0,.30)
print('PATCH 34 树',len(TB),'池',n)
# 34 黄路缘 33 厘米改成 18 厘米：露在路边的一面不动，里侧收进来，空出来的补上原来的铺地或草
def base(x,y):
    r=on(x,y);return r[1] if r else 'Meadow'
for nm in('同生西路 黄色路缘','同生西路 黄色路缘 西七西八口'):
    o=D.objects[nm];w=wc(o);w0=w.copy();T_=np.round(w[:,:2],2);U_,inv=np.unique(T_,axis=0,return_inverse=True);inv=inv.reshape(-1);part=np.full(len(U_),-1)
    for i,p in enumerate(U_):
        d=np.hypot(U_[:,0]-p[0],U_[:,1]-p[1]);j=np.flatnonzero((d>.26)&(d<.42))
        if len(j):part[i]=j[np.argmin(d[j])]
    fr={};back=0
    for i,p in enumerate(U_):
        if part[i]<0:continue
        q=U_[part[i]];u=(p-q);u=u/np.hypot(*u);fr[i]='sphalt' in base(float(p[0]+u[0]*.25),float(p[1]+u[1]*.25))
    new_=U_.copy();mats={}
    for i in range(len(U_)):
        if part[i]>=0 and not fr[i] and fr.get(part[i]):
            f=U_[part[i]];u=U_[i]-f;new_[i]=f+u*.55;mats[i]=base(float(U_[i][0]+u[0]*.6),float(U_[i][1]+u[1]*.6));back+=1
    w[:,:2]=w[:,:2]+(new_-U_)[inv];fil=o.copy();fil.data=o.data.copy();fil.name=nm+' 里侧补地'
    for c_ in o.users_collection:c_.objects.link(fil)
    fil['bld']=o['bld'];wf=w0.copy();wf[:,2]=np.minimum(wf[:,2],.135);setv(fil,wf);fil.data.materials.clear();fil.data.materials.append(MT('V4 Pavement slabs pavers'));fil.data.materials.append(MT('Meadow'))
    pv={i for i,m in mats.items() if 'avement' in m or 'setts' in m}
    for f in fil.data.polygons:
        s_=[inv[v] for v in f.vertices];f.material_index=0 if any(i in pv for i in s_) else 1
    setv(o,w);print('PATCH 34 路缘',nm,'里侧点',back,'共',len(U_),'铺地侧',len(pv))
# 4 同生东路西端横着的黄路缘
print('PATCH 4',carve(D.objects['校内道路 黄色路缘'],(155.9,157.4,61.45,67.8)))
# 12 13 福庆路人行道端头：铺地铺到路缘，端条拉直收齐
K=wc(D.objects['校内道路 路缘石']);k=K[(K[:,0]>248)&(K[:,0]<279)&(K[:,1]>130.2)&(K[:,1]<131.6)];yk=float(k[:,1].min()) if len(k) else 130.65;print('PATCH 12 路缘内边',round(yk,2),round(float(k[:,1].max()),2) if len(k) else '')
if 130.3<yk<131:
    o=D.objects['福庆路 南侧人行道'];w=wc(o);w[w[:,1]>130.2,1]=yk;setv(o,w)
    o=D.objects['福庆路 人行道 内缘'];w=wc(o);k=(w[:,0]<247.3)
    w[k&(w[:,1]>130.3),1]=yk;w[(w[:,0]>247.1)&(w[:,0]<247.18)&(w[:,1]<127.06)&(w[:,1]>126.9),0]=247.08;setv(o,w)
