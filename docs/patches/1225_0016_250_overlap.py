# 清全校重叠；商铺楼、旧红砖楼按官方图南退 3 米（标错 125 126）；宿舍门前银杏挪到绿化带里（117 118 119）
src=open('work/check/overlap.py').read().split("os.makedirs('work/state/check'")[0];exec(src);CTR=collections.Counter() if 'collections' in globals() else {}
import collections
bn=lambda s:re.sub(r'\.\d+$','',s)
# 灌木：在墙里的去掉
K1={d['a'] for d in RP if d['kind']=='灌木进墙'};K2=[D.objects[n] for n in K1];D.batch_remove(K2);print('PATCH 灌木去掉',len(K1))
# 树冠穿墙的那几团去掉
BD={m:g for m,_,g in BL};dl=[]
for n,x,y,r_,z0,z1 in CR:
    dk=Point(x,y).buffer(r_)
    if any((z0+z1)/2<ZT[BL[i][0]] and BL[i][2].intersection(dk).area>.4*dk.area for i in BC.query(dk)):dl.append(D.objects[n])
print('PATCH 树冠去掉',len(dl));D.batch_remove(dl)
# 车：挪到旁边不碰墙的地方，挪不开就去掉
def hits(g):
    for i in bx.query(g):
        m,bl,s,_=SO[i]
        if re.search('车棚|车架|锁车|棚|车辆',m):continue
        ne=s[(np.minimum(s[:,0],s[:,2])<g.bounds[2])&(np.maximum(s[:,0],s[:,2])>g.bounds[0])&(np.minimum(s[:,1],s[:,3])<g.bounds[3])&(np.maximum(s[:,1],s[:,3])>g.bounds[1])];gi=g.buffer(-.08)
        if any(gi.intersects(LineString([a[:2],a[2:]])) for a in ne[:4000]):return True
    return False
NV=[];mvn=dn=0
for v in VEH:
    if v[0]=='fence' or v[0].startswith('p_'):NV.append(v);continue
    g,x,y=carbox(v)
    if not hits(g):NV.append(v);continue
    for d in(.2,.35,.5,.7,.9,1.2):
        c=[(x+d*cos(a_*pi/4),y+d*sin(a_*pi/4)) for a_ in range(8)];ok=[p for p in c if not hits(carbox(vset(v,*p))[0])]
        if ok:NV.append(vset(v,*ok[0]));mvn+=1;break
    else:dn+=1
VEH[:]=NV;print('PATCH 车挪',mvn,'去掉',dn)
# 单棵树
for n,dx,dy in(('Trunk.109',-.6,0),('棕榈 干.003',-.5,-.5)):
    o=D.objects.get(n)
    if o:mv(o,dx,dy)
rm('Trunk.751',lambda q:q[2]<-120)
# 银杏挪进绿化带
G2=[o for o in D.objects if o.name.startswith('银杏') and o.type=='MESH' and (lambda q:q[2]>-58 and q[3]<-51 and q[0]>-90 and q[1]<56)(bbl(o))];print('PATCH 银杏',len(G2),collections.Counter(bn(o.name) for o in G2))
TX=[base_xy(o) for o in G2]
G3=[o for o in D.objects if o.name.startswith('Canopy') and o.type=='MESH' and o.name not in HID and (lambda q:-58.5<(q[2]+q[3])/2<-51.5 and any(abs((q[0]+q[1])/2-x)<2.6 for x,_ in TX))(bbl(o))];print('PATCH 银杏树冠',len(G3))
for o in G2+G3:mv(o,0,1.85)
# 围栏外的示意楼让位
o=D.objects['南侧邻楼'];w=wc(o);w[:,1]=-160+(w[:,1]+160)*(27.5/34.5)-.0;w[:,1]=np.where(w[:,1]>-131.8,-131.8,w[:,1]);lo=w[:,1].min();w[:,1]=-151.5+(w[:,1]-lo)*((151.5-131.8)/(-131.8-lo));setv(o,w)
rm('Context 298771512')
o=D.objects['Context 298771513'];w=wc(o);w[:,0]=np.maximum(w[:,0],143.0);setv(o,w)
# 商铺楼、旧红砖楼整组南退
DY=-3.0;L3=[]
for o in list(D.objects):
    if o.name in HID or o.type not in('MESH','FONT','CURVE') or o.name.startswith(('Canopy','Trunk','灌木','围栏','校内道路','Green','垃圾房','碰撞体 围栏','停车位','雨水井','树')):continue
    q=bbl(o)
    if o.name.startswith(('后勤路 商铺','后勤路 旧红砖楼','碰撞体 立面 后勤路','碰撞体 后勤路')) or (11.5<q[0] and q[1]<67.5 and -128<q[2] and q[3]<-107.4 and q[1]-q[0]<40):L3.append(o)
print('PATCH 南退',len(L3),collections.Counter(re.split(r'[ .]',o.name)[0]+' '+(re.split(r'[ .]',o.name)+[''])[1] for o in L3).most_common(20))
for o in L3:mv(o,0,DY)
o=D.objects['停车位线 后勤路 空调'];w=wc(o);w[:,1]-=1.0;setv(o,w)
XS=sorted(v[1]*C+v[2]*S for v in VEH if v[0] in('model3','sylphy','bmw3','eclass','q7') and 12<v[1]*C+v[2]*S<42 and -113<-v[1]*S+v[2]*C<-104);KP={min(XS,key=lambda x:abs(x-c)) for c in(20,33)};print('PATCH 停车',[round(x,1) for x in XS],KP)
veh(lambda k,x,y:12<x<42 and -113<y<-104 and k in('model3','sylphy','bmw3','eclass','q7') and not any(abs(x-c)<.05 for c in KP));veh(lambda k,x,y:12<x<42 and -113<y<-104 and k in('model3','sylphy','bmw3','eclass','q7'),lambda v,x,y:vset(v,x,y-1.0));veh(lambda k,x,y:45<x<69 and -114<y<-107.5,lambda v,x,y:vset(v,x,y+DY))
rm('碰撞体 车辆',lambda q:12<q[0] and q[1]<43 and -114<q[2] and q[3]<-104)
for v in VEH:
    if v[0] in('model3','sylphy','bmw3','eclass','q7'):
        x,y=v[1]*C+v[2]*S,-v[1]*S+v[2]*C
        if 12<x<42 and -114<y<-104:
            B_=Bag2();B_.box('碰撞体 车辆 后勤路',MT('V4 Stainless'),x-.95,x+.95,y-2.4,y+2.4,0,1.5);bag('site-vehicles',B_)
g=rect(8.4,-114.3,47.2,-110.9).difference(poly_of('校内道路 05').buffer(.003));clear(g,'^Green|路缘');asphalt('校内道路 商铺前',g,z=.05)
cutpoly('校内道路 05',rect(-136.8,-50.0,-132.4,-45.8))
# 旧红砖楼后面的树跟着往南让
BT2=[o for o in D.objects if o.name.startswith('Trunk') and o.type=='MESH' and o.name not in HID and (lambda p:45<p[0]<70 and -124.5<p[1]<-115)(base_xy(o))];TP=[base_xy(o) for o in BT2]
CT2=[o for o in D.objects if o.name.startswith('Canopy') and o.type=='MESH' and o.name not in HID and (lambda q:any(hypot((q[0]+q[1])/2-x,(q[2]+q[3])/2-y)<3.4 for x,y in TP))(bbl(o))];print('PATCH 楼后树',[(round(x,1),round(y,1)) for x,y in TP],len(CT2))
for o in BT2+CT2:mv(o,0,-4.5)
