# 第七批：标错 95-105 —— 体育馆转角墙、楼梯顶分缝、玻璃栏板、闸机、东南角铺地、南门伸缩门、东安路两侧路缘、科研楼南大铁门；顺手把歪在人行道上空的东侧压顶摆正
exec(open('work/patches/kit.py').read())
def hexa(B_,n,m,p,q,w,zp,zq):                       # 沿 p→q 的板，两头高度可不同：zp=(底,顶)
    dx,dy=q[0]-p[0],q[1]-p[1];l=hypot(dx,dy) or 1;nx,ny=-dy/l*w/2,dx/l*w/2;c=[(p,zp,1),(p,zp,-1),(q,zq,-1),(q,zq,1)];B_.pts(n,m,[(a[0]+nx*s,a[1]+ny*s,z[k]) for k in(0,1) for a,z,s in c])
def strip(n,mat,pts,w,z0,z1,bld='w-stadium'):       # 沿折线的连续墙 / 压顶；w=0 是单片
    L=LineString(pts)
    if w:return surf(n,mat,L.buffer(w/2,cap_style=2,join_style=2),z1,bld,z0)
    V=[xyz(*p,z) for p in pts for z in(z0,z1)];F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(pts)-1)];me=D.meshes.new(n);me.from_pydata(V,[],F);me.materials.append(MT(mat));me.update();o=D.objects.new(n,me);D.objects['V4 镂空砖墙'].users_collection[0].objects.link(o);o['bld']=bld;return o
def uvwall(n,u0=0):                                  # 镂空砖墙的贴图坐标：u 沿墙长、v 高度，都按米
    o=D.objects[n];w=wc(o);me=o.data;uv=me.uv_layers[0] if me.uv_layers else me.uv_layers.new(name='UVMap');k=[];
    pts=sorted({(round(float(p[0]),3),round(float(p[1]),3)) for p in w});pos={q:u0+sum(hypot(b2[0]-a2[0],b2[1]-a2[1]) for a2,b2 in zip(pts[:i],pts[1:i+1])) for i,q in enumerate(pts)}
    for l in me.loops:v=w[l.vertex_index];uv.data[l.index].uv=(pos[(round(float(v[0]),3),round(float(v[1]),3))],float(v[2])-5.85)
def cutfaces(n,test):                               # 删掉中心满足 test 的面
    o=D.objects[n];w=wc(o);bm=bmesh.new();bm.from_mesh(o.data);bm.faces.ensure_lookup_table();L=[f for f in bm.faces if test(w[[v.index for v in f.verts]].mean(0))];k=len(L);bmesh.ops.delete(bm,geom=L,context='FACES');bm.to_mesh(o.data);bm.free();print('PATCH 删面',n,k)
import bmesh;from math import degrees,atan2,hypot,sin,cos,radians,pi
RED='V4 Perforated brick screen';CP='V4 Roof coping aged concrete';DK='V4 Dark metal';GC='V4 Grey concrete'
# ---- 95 西北转角：直墙 → 外鼓圆角 → 斜着收回 → 接北段
rm(('体育馆 圆角 压顶','体育馆 圆角 深色腰带','体育馆 圆角 镂空砖墙'))
for n in('V4 镂空砖墙','V4 白色压顶','V4 深色腰带.001'):cutfaces(n,lambda c:c[0]<80 and c[1]>-95.0)
R_=3.0;h0=radians(4);h1=radians(66);A0=(74.24,-95.0);P95=[A0]
cx,cy=A0[0]+R_*cos(h0),A0[1]-R_*sin(h0)
for i in range(1,17):
    h=h0+(h1-h0)*i/16;P95.append((cx-R_*cos(h),cy+R_*sin(h)))
E_=(81.85,-89.62);P95.append(E_);print('PATCH 95 圆角末',[round(v,2) for v in P95[-2]],'收到',E_,'斜率',round(degrees(atan2(E_[1]-P95[-2][1],E_[0]-P95[-2][0])),1))
wl=strip('体育馆 圆角 镂空砖墙',RED,P95,0,5.85,12.6)
off=lambda d:[tuple(q) for q in LineString(P95).parallel_offset(abs(d),'right' if d>0 else 'left',join_style=2).coords]
strip('体育馆 圆角 压顶',CP,off(.21),.72,12.6,12.92);strip('体育馆 圆角 深色腰带',DK,off(.17),.42,4.2,5.85)
OUT=Polygon([(70,-95.0)]+P95+[(81.85,-88),(70,-88)])
n=cutpoly(D.objects['V4 跑道面层'],OUT,7)
# ---- 压顶摆正：东墙顶
o=D.objects['V4 白色压顶.016'];w=wc(o);ea=np.array([129.30,-52.3]);eb=np.array([145.55,-193.7]);eu=(eb-ea)/np.linalg.norm(eb-ea);nn=np.array([-eu[1],eu[0]])
for i in range(len(w)):
    e=ea if w[i,1]>-100 else eb;s=w[np.abs(w[:,1]-w[i,1])<1][:,0].mean();w[i,:2]=e-nn*(.36 if w[i,0]<s else -.36)*(1 if nn[0]>0 else -1)
setv(o,w)
# ---- 96 楼梯顶：北墙东半段往外错 1.6 米，西半段一直接到错缝；从错缝朝西的口进操场
U=np.array([14.49,1.19]);U/=np.linalg.norm(U);N_=np.array([-U[1],U[0]]);DD=1.6
L0=np.array([114.62,-53.752]);R0=np.array([129.14,-52.56]);L1=L0+N_*DD;R1=np.array([129.0,-50.97])
o=D.objects['V4 镂空砖墙.001'];w=wc(o);w[:,:2]=[L1 if p[0]<120 else R1 for p in w];setv(o,w)
o=D.objects['V4 白色压顶.017'];w=wc(o);w[:,:2]+=N_*DD;setv(o,w)
sh=lambda x,xe,p:p+U*(xe-p[0])/U[0]
for n,lim,xe in(('V4 镂空砖墙.002',111,114.62),('V4 白色压顶.018',111,114.80)):
    o=D.objects[n];w=wc(o)
    for i in range(len(w)):
        if w[i,0]>lim:w[i,:2]=sh(0,xe,w[i,:2])
    setv(o,w)
B_=Bag2();mid=lambda p,q,t:tuple(np.asarray(p)+(np.asarray(q)-np.asarray(p))*t);T=lambda p,d:tuple(np.asarray(p)+N_*d)
for n in('V4 深色腰带','V4 内侧横梁','V4 内侧横梁.001'):
    o=D.objects[n];w=wc(o);z=(w[:,2].min(),w[:,2].max())
    c=np.array([w[w[:,0]>120][:,:2].mean(0)])[0];d=float(np.dot(c-R0,N_));th=float(np.ptp(w[w[:,0]>120][:,:2]@N_))
    for i in range(len(w)):
        if w[i,0]>120:w[i,:2]=sh(0,114.62,w[i,:2])
    setv(o,w);line_boxes(B_,n+' 东段',MT(GC if '梁' in n else DK),T(L1,d),T(R1,d),th,*z)
for a_,b_,s in((L0,L1,0),(R0,R1,0)):                 # 两头的短墙
    line_boxes(B_,'V4 深色腰带 折回',MT(DK),tuple(a_),tuple(b_),.3,4.2,5.85)
strip('V4 镂空砖墙 门楣',RED,[tuple(L0),tuple(L1)],0,8.7,12.6);strip('V4 镂空砖墙 东北角',RED,[tuple(R0),tuple(R1)],0,5.85,12.6)
line_boxes(B_,'V4 白色压顶 折回',MT(CP),T(L0,-.2),T(L1,.2),.6,12.6,12.92);line_boxes(B_,'V4 白色压顶 折回',MT(CP),T(R0,-.2),T(R1,.2),.6,12.6,12.92)
line_boxes(B_,'V4 门楣 过梁',MT(GC),tuple(L0),tuple(L1),.26,8.5,8.75)
SL=[tuple(L0-N_*.08),tuple(L1),tuple(R1),tuple(R0-N_*.75)];surf('V4 跑道面层 北墙内','V4 Tartan',Polygon([SL[0],SL[1],SL[2],tuple(R0-N_*.62)]).difference(poly_of('V4 跑道面层').buffer(.01)),6.235,'w-stadium',5.86)
line_boxes(B_,'体育馆北厅 檐底 东段',MT(DK),T(L0,DD/2),T(R0,DD/2),DD,4.16,4.2)
for k in('','.001','.002','.003'):
    o=D.objects['V4 内侧立柱'+k];w=wc(o);w[:,:2]+=N_*DD;setv(o,w)
o=D.objects['V4 内侧立柱.008'];w=wc(o);w[:,:2]+=np.array([93.27,-56.03])-w[:,:2].mean(0);setv(o,w)
B_.box('V4 内侧立柱 错缝',MT(GC),114.32,114.64,-54.06,-53.78,6.2,12.6);B_.box('V4 内侧立柱 错缝',MT(GC),114.66,114.96,-52.5,-52.18,6.2,12.6)
for n in('体育馆 圆角 镂空砖墙','V4 镂空砖墙 门楣','V4 镂空砖墙 东北角','V4 镂空砖墙.001','V4 镂空砖墙.002'):uvwall(n)
# ---- 97 楼梯栏板：玻璃 + 细框 + 不锈钢扶手，底下一条梯梁
rm('体育馆外楼梯 深色侧板')
GL=MT('V4 Clear pane');SS=MT('V4 Stainless');dk=MT(DK)
def rail(p,q,z0,z1,k,ends=(1,1)):                   # z0/z1 是两头的踏面高
    lz=lambda t:z0+(z1-z0)*t
    hexa(B_,'体育馆外楼梯 梯梁',dk,p,q,.10,(max(0,z0-.34),z0+.10),(max(0,z1-.34),z1+.10))
    hexa(B_,'体育馆外楼梯 扶手 空调',SS,p,q,.06,(z0+1.13,z0+1.18),(z1+1.13,z1+1.18))
    for i in range(k):
        a,b_=mid(p,q,(i+.012)/k),mid(p,q,(i+.988)/k);za,zb=lz((i+.012)/k),lz((i+.988)/k);hexa(B_,'体育馆外楼梯 玻璃栏板',GL,a,b_,.02,(za+.10,za+1.10),(zb+.10,zb+1.10))
    for i in range(k+1):
        c=mid(p,q,i/k);z=lz(i/k);B_.box('体育馆外楼梯 栏板立框 空调',dk,c[0]-.02,c[0]+.02,c[1]-.02,c[1]+.02,z+.05,z+1.14)
    hexa(B_,'碰撞体 体育馆外楼梯 栏板',SS,p,q,.10,(max(0,z0-.1),z0+1.2),(z1-.1,z1+1.2))
oa,ob,oc=(100.07,-51.88),(111.68,-50.92),(114.5,-50.70)
rail(oa,ob,.12,6.2,10);rail((100.30,-54.58),(111.92,-53.63),.12,6.2,10);rail(ob,oc,6.22,6.22,3);rail(oc,(114.40,-52.12),6.22,6.22,1)
# ---- 98 楼梯口刷卡闸机（两条通道，样式同老校门）
D2=(98.35-294.6,-54.45-127.4,.03)
for o in list(D.objects):
    if o.name.startswith('铁门 刷卡闸机') and o.type=='MESH' and o.name not in HID:
        w=wc(o);c=o.copy();c.data=o.data.copy();c.name=o.name.replace('铁门 刷卡闸机','体育馆楼梯 刷卡闸机');o.users_collection[0].objects.link(c);c['bld']='w-stadium';w=w+np.array(D2);setv(c,w)
bag('w-stadium',B_)
# ---- 99 100 101 东南角：围栏以里合成一整片铺地
IN=Polygon([(143.4,-188.0),(150.12,-188.0),(151.34,-200.4),(151.75,-204.6),(143.4,-204.6)]);PT_='^体育馆.*(铺地|人行道)|^东安路 西侧人行道'
U9=unary_union([poly_of(o.name).intersection(IN) for o in D.objects if o.type=='MESH' and o.name not in HID and re.search(PT_,o.name)])
U9=U9.buffer(1.1,join_style=2).buffer(-1.1,join_style=2).intersection(IN)
U9=max(getattr(U9,'geoms',[U9]),key=lambda g:g.area);U9=Polygon(U9.exterior);RD=poly_of('校内道路 05').intersection(IN);print('PATCH 99 铺地',round(U9.area,1),'底下的路',round(RD.intersection(U9).area,1))
clear(U9.buffer(.004),PT_);dig(paving('体育馆 东南角 铺地',U9,'w-stadium'))
# ---- 102 南门：门口拓到街景的宽度（约 9 米），伸缩门在南北两根门柱之间
S_=lambda q:q[0]>130 and q[1]<135 and q[2]>-46 and q[3]<-35
rm(('围栏 粗石墙基 补段','围栏 墙基压顶 补段','碰撞体 围栏 补段'),S_)
for n in('围栏 砖柱 补段','围栏 柱脚花岗岩 补段','围栏 柱帽 补段','围栏 铁艺 补段','围栏 粗石墙基 补段','围栏 墙基压顶 补段'):
    if n in D.objects:rmparts(n,S_)
rm(('南门（广场南路）','碰撞体 南门（广场南路）','南门 门口柏油','东安路 西侧人行道 南门补'))
fence('site-fence',[(132.55,-36.1),(132.95,-39.8)],[(133.0,-40.2)])
CV=bez((125.5,-44.45),(131.6,-44.7),(132.45,-40.65),12);FL=Polygon(CV+[(137.3,-40.65),(139.0,-51.9),(132.3,-51.9),(132.3,-49.4),(132.62,-45.8),(125.5,-45.6)])
clear(FL.difference(rect(120,-52,133.1,-49.45)),'^Green|路缘|东安路 (西侧|平石)|石路|小径');G_=FL.difference(poly_of('校内道路 05').intersection(rect(120,-49.4,133.0,-40)).buffer(.004)).difference(poly_of('体育馆东侧 人行道').buffer(.004));G_=unary_union([g for g in getattr(G_,'geoms',[G_]) if g.geom_type=='Polygon' and g.area>.05]);dig(asphalt('南门 门口柏油',G_,'site-roads-outside',z=.055),'^(Green|东安路 西侧人行道)')
kerb('校内道路 路缘石 南门北角',CV)
G60=Polygon([(132.45,-36.1),(133.0,-40.65),(136.62,-40.65),(135.9,-35.4)]).difference(unary_union([poly_of(n).intersection(rect(125,-60,142,-30)) for n in('东安路 西侧人行道','东安路 西侧人行道 让宽')]).buffer(.01));G60=unary_union([g for g in getattr(G60,'geoms',[G60]) if g.geom_type=='Polygon' and g.area>.05])
if not G60.is_empty:surf('东安路 西侧人行道 南门补','V4 Pavement slabs street',G60,.14,'site-roads-outside',-.05)
slidegate('site-street-west','南门（广场南路） 伸缩门',(133.45,-48.55),(133.05,-40.62),park=3.2)
for n in('东安路 高杆灯 座.008','东安路 高杆灯 杆.008'):mv(D.objects[n],-1.45,5.3)
nl=lambda q:q[0]>136.5 and q[1]<142 and q[2]>-46 and q[3]<-44
for n in('东安路 高杆灯 臂','东安路 高杆灯 灯头','东安路 高杆灯 灯面 空调'):
    for o in [o for o in D.objects if o.name.startswith(n) and o.name not in HID]:movepart(o.name,nl,-1.45,5.3)
# ---- 103 104 东安路两侧路缘补齐
W_=[(135.38,-31.98),(136.60,-40.65)];kerb('东安路 路缘石 南门北',W_,'site-roads-outside',w=.2,z=.17);kerb('东安路 平石 南门北',[(p[0]+.27,p[1]) for p in W_],'site-roads-outside',w=.3,mat=GC,z=.05)
kerb('东安路 路缘石 东侧补',[(157.54,-31.98),(159.54,-47.98)],'site-roads-outside',w=.2,z=.17)
# ---- 105 科研楼南门：对开大铁门
rm(('科研楼南门 伸缩门','碰撞体 科研楼南门'))
B_=Bag2();M_='科研楼南门 大铁门'
def leaf(h,ang,L):                                   # h 门轴 ang 朝向 L 宽
    u=(cos(ang),sin(ang));P=lambda t:(h[0]+u[0]*t,h[1]+u[1]*t);top=lambda t:2.25+.45*sin(t/L*pi/2)
    for t in(0.04,L-.04):c=P(t);B_.box(M_,dk,c[0]-.045,c[0]+.045,c[1]-.045,c[1]+.045,.10,top(t)+.02)
    for z in(.16,.78,1.95):line_boxes(B_,M_,dk,P(0),P(L),.05,z-.03,z+.03)
    line_boxes(B_,M_+' 门板',dk,P(.05),P(L-.05),.02,.18,.76)
    for i in range(8):hexa(B_,M_,dk,P(L*i/8),P(L*(i+1)/8),.05,(top(L*i/8)-.03,top(L*i/8)+.03),(top(L*(i+1)/8)-.03,top(L*(i+1)/8)+.03))
    n=int(L/.14)
    for i in range(1,n):
        t=L*i/n;c=P(t);B_.box(M_,dk,c[0]-.011,c[0]+.011,c[1]-.011,c[1]+.011,.78,top(t)+.14)
    line_boxes(B_,'碰撞体 '+M_,SS,P(0),P(L),.12,0,2.4)
XA,XB=303.42,310.58;LL=(XB-XA)/2-.03
leaf((XA,-213.72),0,LL);leaf((XB,-213.72),radians(180-78),LL)
bag('site-street-east',B_)
