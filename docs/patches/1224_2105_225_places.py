# 14 门卫室挪到门南边、门朝路 20 游泳馆西垂直车位、围墙外移 26 西门人行道转弯接墙 25 西六路边花栏 30 小路接口理顺
exec(open('work/patches/lib_carve.py').read());exec(open('work/patches/lib67.py').read())
s_=open('work/b3/224_small.py').read();exec(s_[s_.index('def lab_('):s_.index('own_={}')]);exec(s_[s_.index('def ribbon('):s_.index("ribbon('同生广场 北段石块路',")])
s_=open('work/b1/214_ground.py').read();exec(s_[s_.index('def put('):s_.index('K=D.objects')])
P=json.load(open('work/b3/plan.json'))
def bag(bld,B):
    k={o.name for o in D.objects};B.done()
    for o in D.objects:
        if o.name not in k:o['bld']=bld
def surf(n,like,mat,bld,g,z,z0=-.05):
    o=new(n,D.objects[like],g['T'],z,g['R'],z0);o.data.materials.clear();o.data.materials.append(MT(mat));o['bld']=bld;return o
# 14
A=D.objects['校内道路 00'];A.data=put(A,P['asphalt']['T'],.05);K=D.objects['校内道路 路缘石'];print('PATCH 14 旧缘',carve(K,(294.0,295.05,110.6,126.27)))
surf('校内道路 路缘石 老校门南','校内道路 路缘石','V4 Kerb stone','site-ground',P['k14'],.155);surf('Green 草坪 老校门南','Green 草坪 新','Meadow','site-street-west',P['lawn'],.09)
for o in[o for o in D.objects if o.type=='MESH' and '老校门 门卫' in o.name]:
    w=wc(o);x,y=w[:,0].copy(),w[:,1].copy();w[:,0]=298.55+(123.5-y);w[:,1]=118.3+(x-289.4);setv(o,w)
for o in[o for o in D.objects if o.name.startswith('铁门 左侧连墙')]:D.objects.remove(o,do_unlink=True)
B=Bag2();B.box('老校门 门卫室 门前小路',MT('V4 Pavement slabs'),291.7,298.6,121.3,122.95,-.05,.12);bag('a-old-gate',B)
# 20
s=-2.2
o=D.objects['围栏 铁艺 后墙'];w=wc(o)
for n in[o.name for o in D.objects if o.type=='MESH' and o.name.startswith('围栏') and o.name not in HID]:
    o=D.objects[n];q=bbl(o)
    if q[0]>71.8 or q[1]<74 or q[2]>-129 or q[3]<-129:continue
    c=cutisl(o,lambda t:t[1]-t[0]<1 and 71.75<(t[0]+t[1])/2<73.35 and -130.4<(t[2]+t[3])/2<-129) if '铁艺' in n else []
    w=wc(o);k=(w[:,0]>73)&(w[:,0]<76.6)&(w[:,1]>-213.4)&(w[:,1]<-128.9);w[k,0]+=s
    if k.any():setv(o,w)
    print('PATCH 20',n,len(c) if hasattr(c,'__len__') else c,int(k.sum()))
for n,d in(('碰撞体 围栏.036',s),('碰撞体 围栏.035',s)):
    o=D.objects[n];w=wc(o);k=w[:,0]>73;w[k,0]+=d;setv(o,w)
o=D.objects['南侧邻楼'];mv(o,-2.8,0)
k={o.name for o in D.objects};cn('校内道路 游泳馆西车位',[xyz(*p,z) for z in(-.05,.049) for p in((71.7,-137.3),(71.7,-199),(77.5,-199),(77.5,-137.3))],[(0,1,2,3),(4,5,6,7)],MT('V4 Asphalt'))
for o in D.objects:
    if o.name not in k:
        o['bld']='site-ground';bm=bmesh.new();bm.from_mesh(o.data);bm.faces.ensure_lookup_table()
        for f in bm.faces:
            f.normal_update()
            if f.normal.z<0:f.normal_flip()
        bm.to_mesh(o.data);bm.free()
print('PATCH 20 旧缘',carve(K,(73.6,76.6,-199,-137.3)))
D.batch_remove([o for o in D.objects if o.name.startswith('停车位线 空调') and o.type=='MESH' and (lambda q:q[0]>74 and q[1]<79 and q[2]<-139 and q[3]>-195)(bbl(o))])
X=lambda y:(-150-y)*.0268;B=Bag2();M=MT('V4 Road white') if 'V4 Road white' in D.materials else D.objects['停车位线 空调'].data.materials[0]
for i in range(23):
    y=-139.4-2.5*i;B.pts('停车位线 空调 游泳馆西',M,[(x+X(y),yy,z) for z in(.052,.062) for x,yy in((72.75,y-.05),(77.6,y-.05),(77.6,y+.05),(72.75,y+.05))])
a,e=-139.35,-194.45;B.pts('停车位线 空调 游泳馆西',M,[(77.55+X(y)+d,y,z) for z in(.052,.062) for y,d in((e,0),(e,.1),(a,.1),(a,0))]);bag('site-street-west',B)
ys=[-143.15,-148.15,-155.65,-165.65,-173.15];J=[i for i,v in enumerate(VEH) if v[0] in('model3','sylphy','bmw3','eclass') and 75<v[1]*C+v[2]*S<77 and -174<-v[1]*S+v[2]*C<-141];print('PATCH 20 车',len(J))
for i,y in zip(J,ys):
    x=75.15+X(y);v=list(VEH[i]);v[1],v[2],v[3]=x*C-y*S,x*S+y*C,atan2(S,C);VEH[i]=v
cb=[o for o in D.objects if o.name.startswith('碰撞体 车辆') and (lambda q:q[0]>74 and q[1]<82 and q[2]>-175 and q[3]<-139.5)(bbl(o))];print('PATCH 20 碰撞',len(cb))
for o,y in zip(cb,ys):
    x=75.15+X(y);w=wc(o);a=w.min(0);c=w.max(0);m=(a+c)/2;w[:,0]=np.where(w[:,0]>m[0],x+2.35,x-2.35);w[:,1]=np.where(w[:,1]>m[1],y+.92,y-.92);setv(o,w)
D.batch_remove(cb[len(ys):])
# 26
for n,r in(('东安路 西侧人行道 新铺',(124.2,128.2,68.4,72.6)),('东安路 新路缘',(127.4,128.2,68.4,72.6))):print('PATCH 26',n,carve(D.objects[n],r))
surf('东安路 西侧人行道 转角','东安路 西侧人行道 新铺','V4 Pavement slabs street','site-roads-outside',P['pv'],.18);surf('东安路 新路缘 转角','东安路 新路缘','V4 Kerb stone','site-roads-outside',P['k26'],.215)
# 25 花栏：花格柱、上下横杆、交叉弧、每格一个白花盆
kw=wc(D.objects['东安路 新路缘']);kp=sorted({(round(float(p[1]),1),round(float(p[0]),3)) for p in kw if p[2]>.1 and p[1]>72});kx={}
for y,x in kp:kx[y]=max(kx.get(y,0),x)
yy=sorted(kx);X_=lambda y:float(np.interp(y,yy,[kx[t] for t in yy]))-.17
B=Bag2();DM=MT('V4 Dark metal');WH=MT('V4 Planter white panel');GR=MT('V4 Shrub light');z0=.17;y=72.35;n=0
def bar(p,q,r,z=None):       # p,q=(y,z) 沿路立面里的一段杆
    dy,dz=q[0]-p[0],q[1]-p[1];l=hypot(dy,dz) or 1;ny,nz=-dz/l*r,dy/l*r
    c=[(p[0]+ny,p[1]+nz),(p[0]-ny,p[1]-nz),(q[0]-ny,q[1]-nz),(q[0]+ny,q[1]+nz)];B.pts('东安路 花栏 铁艺',DM,[(X_(a)+d,a,b_) for d in(-r,r) for a,b_ in c])
def post(y):
    x=X_(y);B.box('东安路 花栏 铁艺',DM,x-.05,x+.05,y-.05,y+.05,z0-.05,z0+.98)
    for i in range(7):
        z=z0+.12+i*.125
        for sx in(-1,1):B.box('东安路 花栏 花格',WH,*sorted((x+sx*.05,x+sx*.053)),y-.03,y+.03,z-.03,z+.03)
import random as rr_
R_=rr_.Random(25);post(y);W_=2.3
while y+W_<112.2:
    a,e=y+.05,y+W_-.05
    lamp=any(abs((a+e)/2-t)<1.3 for t in())
    for z in(.10,.74,.92):bar((a,z0+z),((a+e)/2,z0+z),.016);bar(((a+e)/2,z0+z),(e,z0+z),.016)
    for i in range(4):
        c_=a+(e-a)*(i+.5)/4
        for rad in(.62,.36):
            pr=None
            for j in range(9):
                t=pi*j/8;q=(c_+rad*cos(t),z0+.10+min(rad,.62)*sin(t))
                q=(min(max(q[0],a),e),q[1])
                if pr and abs(pr[0]-q[0])+abs(pr[1]-q[1])>.01:bar(pr,q,.009)
                pr=q
    m=(a+e)/2;x=X_(m)
    B.pts('东安路 花栏 花盆',WH,[(x+dx,m+dy,z) for z,hx,hy in((z0+.62,.08,.22),(z0+.90,.13,.33)) for dx,dy in((-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy))])
    for j in range(26):
        gx,gy=x+R_.uniform(-.15,.15),m+R_.uniform(-.36,.36);gz=z0+.90+R_.uniform(-.28,.12)*(1 if abs(gx-x)>.11 else .3);r=R_.uniform(.025,.05);B.pts('东安路 花栏 花叶 空调',GR,[(gx+R_.uniform(-r,r)+sx*r,gy+sy*r*1.3,gz+dz*r) for dz in(-.5,.5) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))])
    y+=W_;post(y);n+=1
bag('site-roads-outside',B);print('PATCH 25 花栏',n,'格 到 y',round(y,1))
o=D.objects.get('碰撞体 围栏.036');c=o.copy();c.data=o.data.copy();c.name='碰撞体 东安路 花栏';o.users_collection[0].objects.link(c);c['bld']='site-roads-outside'
w=wc(c);a=w.min(0);e=w.max(0);m=(a+e)/2;N_=w[:,1]>m[1];w[:,1]=np.where(N_,y,72.35);w[:,0]=np.where(N_,X_(y),X_(72.35))+np.where(w[:,0]>(np.where(N_,w[N_,0].mean(),w[~N_,0].mean())),.07,-.07);w[:,2]=np.where(w[:,2]>m[2],1.1,0);setv(c,w)
# 30
D.batch_remove([o for o in D.objects if o.name.startswith('同生广场 北段石块路')])
ct=[(98.55,56.2),(98.5,55.05),(98.2,51.5),(97.6,47.5),(97.1,44),(96.4,41.2),(95.3,39),(93.9,37.2),(92.6,35.8)];line=[]
for i in range(1,len(ct)-2):
    p0,p1,p2,p3=ct[i-1:i+3]
    for j in range(5):
        t=j/5;line.append(tuple(.5*(2*p1[k]+(p2[k]-p0[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t+(3*p1[k]-p0[k]-3*p2[k]+p3[k])*t**3) for k in(0,1)))
line.append(ct[-2]);ribbon('同生广场 北段石块路',MT('V4 Stone setts'),'a-square',line,-.75,.75,-.05,.105)
for s_ in(-1,1):ribbon('同生广场 北段石块路 石边',MT('V4 Kerb stone'),'a-square',line[:-2 if s_>0 else -4],s_*.75,s_*.87,-.05,.13)
for n in('草坪 小石边 五',):
    if n in D.objects:print('PATCH 30 口子',carve(D.objects[n],(93.45,95.1,37.2,39.2)))
