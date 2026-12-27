# 第四批：路缘、草坪、围栏断头接好；多余的门、车、斑马线、垃圾桶去掉；明道楼前草坪按官方图重排；图书馆北门挪到正中（标错 49-55 58-60 62-64 66 68-71 74-78 82 87-93）
exec(open('work/patches/kit.py').read())
cen=lambda q:((q[0]+q[1])/2,(q[2]+q[3])/2)
inr=lambda a,b_,c,d:(lambda q:a<=cen(q)[0]<=b_ and c<=cen(q)[1]<=d)
KB='校内道路 路缘石|食堂东北角|小石边|路缘'
# 49 车留 5 辆，停回石块地
keep={10.7,13.45,16.2,18.95,21.7};near_=lambda y:min(abs(y-k) for k in keep)<.2
veh(lambda k,x,y:4<x<5.2 and 4<y<26 and not near_(y));veh(lambda k,x,y:4<x<5.2 and 4<y<26,lambda v,x,y:vset(v,1.9,y))
for o in list(D.objects):
    if o.name.startswith('碰撞体 车辆'):
        q=bbl(o);x,y=cen(q)
        if 3.4<x<6 and 4<y<26:
            if near_(y):mv(o,-2.7,0)
            else:D.objects.remove(o,do_unlink=True)
# 50 石凳加厚加宽
o=D.objects['弧形白石凳'];w=wc(o);A=np.c_[2*w[:,0],2*w[:,1],np.ones(len(w))];s=np.linalg.lstsq(A,w[:,0]**2+w[:,1]**2,rcond=None)[0];cx,cy=s[0],s[1];r=np.hypot(w[:,0]-cx,w[:,1]-cy);rm_=(r.min()+r.max())/2;k=1.05/(r.max()-r.min());nr=rm_+(r-rm_)*k;print('PATCH 50 圆心',round(cx,1),round(cy,1),'半径',round(rm_,1),'原宽',round(np.ptp(r),2),'高',round(np.ptp(w[:,2]),2));w[:,0]=cx+(w[:,0]-cx)*nr/r;w[:,1]=cy+(w[:,1]-cy)*nr/r;zm=(w[:,2].min()+w[:,2].max())/2;w[w[:,2]>zm,2]+=.09;setv(o,w)
# 51-55 东楼门前
rm(('东楼 垃圾桶','碰撞体 东楼 垃圾'))
OP=unary_union([rect(6.8,-53.95,23.6,-51.3),rect(31,-53.95,41.3,-51.3),rect(48.3,-53.95,52,-51.3)])
clear(OP,'Green 草坪|收边');paving('人行石道 宿舍门口 铺地',OP,mat='V4 Pavement slabs pavers',z=.15)
CR=rect(58.95,-66.4,70.3,-51.05);clear(CR.union(rect(55.5,-51.6,59,-51.05)),'Green 草坪|'+KB)
T_=[(55.5,-51.2),(63.2,-51.2)]+bez((63.2,-51.2),(69.9,-51.4),(69.95,-58.2),16)+[(69.95,-66.4)]
lawn('Green 草坪 食堂东北角',Polygon([(59.05,-51.25)]+T_[1:]+[(59.05,-66.4)]));lawn('Green 草坪 食堂东北角 接',rect(55.5,-53.8,59.06,-51.25))
kerb('校内道路 路缘石 食堂东北角',T_)
for ln,sd in(([(-5.5,-52.6),(6.3,-52.6)],1),([(24.2,-52.6),(30.5,-52.6)],2),([(41.9,-52.6),(47.8,-52.6)],3),([(52.5,-52.6),(58.6,-52.6)],4)):shrubs(ln,.8,'灌木 草坪花境',(.7,.95),sd)
shrubs([(60.6,-56.2),(62,-55),(65.2,-55.4),(66.6,-59),(66.8,-65)],.95,'灌木.197',(.95,1.3),5);shrubs([(61,-59),(64,-58.5),(64.6,-65)],1.1,'灌木.197',(1.1,1.5),6)
# 58 售货机留两台
rm(('售货机','碰撞体 售货机'),lambda q:q[0]>99.0 and q[2]<-50)
# 59 60 62 63 南门
cutpoly('东安路 斑马线',rect(126,-47,162,-36))
rm(('广场南路 门柱','南门（广场南路）','碰撞体 南门（广场南路）'))
fence('site-fence',[(132.55,-36.1),(133.45,-44.2)],[(133.0,-40.2),(133.5,-44.7)]);
SW=['东安路 西侧人行道','东安路 西侧人行道 让宽'];zz=max(float(wc(D.objects[n])[:,2].max()) for n in SW[1:]);U=unary_union([poly_of(n).intersection(rect(125,-60,142,-30)) for n in SW]);print('PATCH 60 人行道高',round(zz,3),[round(v,1) for v in U.bounds])
APR=Polygon([(132.6,-44.95),(138.6,-44.95),(139.3,-51.9),(132.9,-51.9)]);clear(APR,'东安路 (西侧|路缘|新路缘|平石)|人行道|体育馆.*铺地|体育馆北侧 人行道|路缘石')
asphalt('南门 门口柏油',Polygon([(132.3,-44.95),(138.0,-44.95),(138.7,-51.9),(132.3,-51.9)]),'site-roads-outside',z=.055)
G60=Polygon([(133.0,-36.2),(133.95,-44.95),(137.2,-44.95),(135.8,-36.2)]).difference(U.buffer(.01));surf('东安路 西侧人行道 南门补',"V4 Pavement slabs street",G60,zz,'site-roads-outside',-.05)
slidegate('site-street-west','南门（广场南路） 伸缩门',(133.55,-45.1),(133.75,-52.0),park=2.4)
PT=unary_union([poly_of(o.name).buffer(.06) for o in D.objects if o.type=='MESH' and o.name not in HID and re.search('石路|小径|石板',o.name) and (lambda q:q[1]>95 and q[0]<118 and q[3]>-46 and q[2]<-34 and q[5]<.4)(bbl(o))] or [Point(0,0).buffer(.01)])
LW=Polygon([(106,-44.35),(132.9,-44.35),(132.2,-36.3),(131.6,-33.5),(106,-33.5)]).difference(PT);LW=max(getattr(LW,'geoms',[LW]),key=lambda g:g.area);U2=unary_union([poly_of(o.name).intersection(rect(100,-46,135,-30)) for o in D.objects if o.name.startswith('Green') and o.type=='MESH' and (lambda q:q[1]>106 and q[0]<132 and q[3]>-44 and q[2]<-33)(bbl(o))]);lawn('Green 草坪 南门内',LW.difference(U2.buffer(.01)))
# 64 治道楼西南角
R=rect(160.0,137.9,166.75,143.2);clear(R,'Green 草坪|校内道路 路缘石|小石边 *$');L64=[(160.75,138.35),(165.55,138.35)]+bez((165.55,138.35),(166.35,138.35),(166.35,139.2),6)+[(166.35,143.2)]
PH=rect(163.72,138.3,165.42,143.3);lw=Polygon(L64+[(161.35,143.2)]).difference(PH);lawn('Green 草坪 治道楼西南角',lw,'e-03-zhidao');kerb('校内道路 路缘石 治道楼西南角',L64,clip=rect(160,137,167,143.3).difference(rect(163.75,137,165.4,143.3)));asphalt('校内道路 治道楼西南角',rect(160.4,137.6,167,143.2),z=.046)
# 66 东一拱门小路东侧路缘
clear(rect(293.9,101.6,295.6,111.6),'校内道路 路缘石');L66=[(294.9,101.7),(294.75,106),(294.36,111.7)];kerb('校内道路 路缘石 东一东拱门',L66);lawn('Green 草坪 东一东拱门',Polygon(L66+[(295.6,111.7),(295.6,101.7)]).difference(poly_of('Green 草坪 新').buffer(.005)).difference(poly_of('Green 草坪 老校门南').buffer(.005)))
# 68 东北围栏接到橙砖附楼
fence('site-fence',[(351.75,-22.25),(351.3,-20.6)],[(351.72,-22.3)])
# 69 保安亭屋顶
for k in('科研楼南门','体育馆南门'):
    o=D.objects[k+' 保安亭 檐口'];q=bbl(o);bl=o['bld'];D.objects.remove(o,do_unlink=True);x0,x1,y0,y1=q[0]+.45,q[1]-.45,q[2]+.45,q[3]-.45;B_=Bag2()
    B_.box(k+' 保安亭 檐口',MT('V4 Booth cornice render wall'),x0,x1,y0,y1,2.78,2.98);B_.box(k+' 保安亭 檐口线',MT('V4 Dark metal'),x0-.04,x1+.04,y0-.04,y1+.04,2.98,3.03);B_.box(k+' 保安亭 屋面',MT('V4 Black roof felt'),x0+.06,x1-.06,y0+.06,y1-.06,3.03,3.06)
    xm=(x0+x1)/2;B_.box(k+' 保安亭 门',MT('V4 Dark metal'),x1-.38,x1-.30,(y0+y1)/2-1.25,(y0+y1)/2-.35,.05,2.15);bag(bl,B_)
# 70 科研楼南门：门和门外车道
rm(('科研楼南门 伸缩门','碰撞体 科研楼南门'),lambda q:q[5]<2.2 and q[2]<-212)
CUT=Polygon([(303.45,-213.3),(309.95,-213.3),(311.2,-223),(302.4,-223)]);clear(CUT,'斜土路.*(人行道|路缘|平石|草)|校内道路 路缘石')
asphalt('科研楼南门 门外车道',Polygon([(303.45,-213.2),(309.95,-213.2),(310.75,-220.05),(302.85,-220.75)]),'site-roads-outside',z=.062);slidegate('site-street-east','科研楼南门 伸缩门',(303.75,-213.75),(309.75,-213.75),park=2.2)
# 71 科研楼 B 东墙外路缘
L71=[(340.2,-182.7),(341.3,-181.2),(341.86,-179.4),(341.95,-176),(341.95,-114)];clear(rect(339.6,-183.2,342.3,-179.0),'校内道路 路缘石|Green 草坪');lawn('Green 草坪 科研楼B东',Polygon([(338.6,-183.2)]+L71+[(341.0,-114),(338.4,-180.2)]));kerb('校内道路 路缘石 科研楼B东',L71)
# 74 东三西头：楼角和字墙之间是硬地
P74=Polygon([(155.42,46.2),(158.2,46.2),(158.2,60.35),(161.45,60.35),(161.45,61.75),(156.3,61.75),(156.2,57.5),(155.42,57.5)]);clear(P74,'Green 草坪|路缘|土堆');asphalt('校内道路 东三西头',P74,z=.056);kerb('校内道路 黄色路缘 东三西头',[(161.5,60.4),(161.5,61.45)],mat='V4 Kerb yellow paint',w=.18);kill(lambda o:o.name.startswith('灌木') and P74.buffer(.25).contains(Point(cen(bbl(o)))))
# 75 西六山墙和围栏直接相接
for n in('西六 山墙 墙裙','西六 山墙 墙裙线'):
    o=D.objects[n];w=wc(o);w[:,1]=np.minimum(w[:,1],84.3);setv(o,w)
fence('site-fence',[(124.75,86.7),(124.1,84.35)])
# 76 77 78 餐厅南巷全铺平
rm(('常闭铁门','碰撞体 常闭铁门'));P78=Polygon([(76.9,112.75),(119.95,112.75),(119.95,108),(124.45,108),(124.7,117.6),(126.4,118.0),(126.4,122.2),(122.0,122.2),(122.0,118.75),(76.9,118.75)])
clear(P78,'校内道路 路缘石|Green|山墙.*草');kill(lambda o:o.name.startswith(('灌木','绿篱','树根土堆')) and P78.buffer(.3).contains(Point(cen(bbl(o)))));asphalt('校内道路 餐厅南巷',P78,z=.054)
# 82 红屋面压到灰瓦檐口下面，两侧加深色天沟
o=D.objects['13 西6号楼 连接体 红屋面'];w=wc(o);z0,z1=w[:,2].min(),w[:,2].max();w[:,2]=10.55+(w[:,2]-z0)*(11.72-10.55)/(z1-z0);setv(o,w);q=bbl(o);B_=Bag2()
for x in(q[0],q[1]):B_.box('13 西6号楼 连接体 天沟',MT('V4 Dark metal'),x-.12,x+.12,q[2],q[3],10.45,10.66)
xm=(q[0]+q[1])/2;B_.box('13 西6号楼 连接体 屋脊',MT('V4 Culture red sheet'),xm-.12,xm+.12,q[2]+.2,q[3]-3.2,11.68,11.77);bag('w-06-culture',B_)
# 87 石狮移到喷泉那侧草坪边
for o in D.objects:
    if o.name.startswith(('东一 石狮','碰撞体 东一 石狮','碰撞体 石狮')):mv(o,0,8.05)
# 88 89 明道楼前两块半月草坪和环形车道（官方图；为让开雨棚柱整体偏东 3.6 米）
def half(cx,a,b_,cy,sg,n=2.5):return Polygon([(cx,cy+b_)]+[(cx+sg*a*abs(cos(t))**(2/n),cy+b_*(1 if sin(t)>=0 else -1)*abs(sin(t))**(2/n)) for t in[pi/2-pi*i/36 for i in range(37)]]+[(cx,cy-b_)]).buffer(0)
IW,IE=half(227.0,11.4,4.5,56.15,-1),half(234.0,6.7,4.5,56.15,1)
R88=Polygon([(212.6,46.4),(222.2,46.4),(222.3,43.0),(238.2,43.0),(239.6,44.7),(242.6,48.6),(244.9,53),(245.6,57),(246.4,59.8),(248.4,61.45),(212.6,61.45)])
rm(('明道楼 坡道矮墙','明道楼 矮墙','明道楼 修剪绿篱','碰撞体 明道楼 坡道绿篱'));clear(R88,'Green 草坪|路缘|土堆');asphalt('校内道路 明道楼前',R88,z=.051)
kill(lambda o:o.name.startswith('灌木') and R88.contains(Point(cen(bbl(o)))) and not IW.buffer(-.4).contains(Point(cen(bbl(o)))) and not IE.buffer(-.4).contains(Point(cen(bbl(o)))))
for n,g in(('西',IW),('东',IE)):lawn('Green 草坪 明道楼前 '+n,g);kerb('校内道路 黄色路缘 明道楼前 '+n,LineString(g.exterior.coords),mat='V4 Kerb yellow paint',w=.2)
E88=[(238.2,43.0),(239.6,44.7),(242.6,48.6),(244.9,53),(245.6,57),(246.4,59.8),(248.4,61.45)];kerb('校内道路 路缘石 明道楼东',E88)
B_=Bag2();WL=[(225.2,44.2),(222.6,44.7),(219.0,45.6),(215.6,46.6)]
for a,e in zip(WL,WL[1:]):line_boxes(B_,'明道楼 坡道矮墙',MT('V4 Bare concrete coping'),a,e,.3,0,.7);line_boxes(B_,'明道楼 坡道矮墙 压顶',MT('V4 Light grey fin'),a,e,.38,.7,.78)
bag('e-07-mingdao',B_);shrubs([(224.6,43.4),(219,44.7),(215.4,45.7)],.6,'灌木 草坪花境',(.6,.75),7);shrubs([(217.6,53.6),(220.5,52.7),(226,52.4)],.62,'灌木 草坪花境',(.55,.7),8);shrubs([(236,55),(238.6,56.5),(236.4,58)],1.0,'灌木.42',(.8,1.0),9)
# 90 东三东侧路缘
rm('东三 楼梯 路缘');clear(rect(207.6,46.8,210.2,54.2),'校内道路 路缘石');kerb('校内道路 路缘石 东三东',[(208.35,46.8),(208.35,54.2)]);lawn('Green 草坪 东三东 补',rect(206.8,46.8,208.4,54.2).difference(poly_of('Green 草坪 新').buffer(.004)))
# 91 东四南门小路接到台阶
paving('门前小路 东四号楼 接台阶',rect(180.9,18.15,183.6,20.75),'e-04',z=float(wc(D.objects['门前小路 东四号楼 12'])[:,2].max()))
for x in(180.85,183.65):kerb('门前小路 小石边 东四 接',[(x,18.15),(x,20.8)],'e-04',w=.1,z=.15)
# 92 93 图书馆北门挪到正中
DX=-8.79
for n in('16 康泉图书馆 玻璃','16 康泉图书馆 窗框','16 康泉图书馆 砖墙格构'):
    o=D.objects[n];w=wc(o);l=lab_(o);na=nb=0
    for k in np.unique(l):
        i=l==k;p=w[i];x=(p[:,0].min()+p[:,0].max())/2
        if p[:,2].max()>4.95 or np.ptp(p[:,0])>4.5 or p[:,1].min()<50.5:continue
        if -30.6<x<-24.0:w[i,0]+=DX;na+=1
        elif -30.6+DX<x<-24.0+DX:w[i,0]-=DX;nb+=1
    setv(o,w);print('PATCH 92 换位',n[8:],na,nb)
rm(('图书馆北门 草坪','Green 图书馆北 补'))
for o in D.objects:
    if o.name.startswith(('图书馆北门','碰撞体 图书馆北门')):mv(o,DX,0)
PV=rect(-42.25,51.4,-27.55,57.12);YL=D.objects['同生西路 黄色路缘'];G92=rect(-53.6,51.55,-18.9,57.15).difference(PV);G92=G92.difference(unary_union([poly_of(o.name) for o in D.objects if o.type=='MESH' and o.name.startswith('Green') and (lambda q:q[1]>-54 and q[0]<-18 and q[3]>51 and q[2]<57 and q[1]-q[0]<60)(bbl(o))] or [Point(0,0).buffer(.01)]).buffer(.005));lawn('Green 草坪 图书馆北',G92,'w-library')
for o in D.objects:
    if o.name.startswith('灌木'):
        x,y=cen(bbl(o))
        if 51.8<y<57.1 and -42.6<x<-33.2:mv(o,14.9,0)
rmparts('树池 小石围 土',lambda q:-25.5<cen(q)[0]<-22.5 and 55<cen(q)[1]<57.5);rmparts('树根土堆 空调',lambda q:-36.5<cen(q)[0]<-33 and 54.5<cen(q)[1]<57);surf('树池 土 图书馆北','V4 Tree pit',rect(-35.5,55.0,-34.2,56.3),.115,'site-ground')
for nm in('同生西路 黄色路缘','同生西路 平石','同生西路 黄色路缘 里侧补地'):
    o=D.objects[nm];w=wc(o);k=(w[:,0]>-52)&(w[:,0]<-18)&(w[:,1]>57)&(w[:,1]<58);p=w[k];y0,y1,z=float(p[:,1].min()),float(p[:,1].max()),float(p[:,2].max());X=np.sort(p[:,0]);j=int(np.argmax(np.where((X[1:]>-38)&(X[1:]<-34.5),np.diff(X),0)));print('PATCH 93',nm,round(X[j],2),round(X[j+1],2));surf(nm+' 补',o.data.materials[0],rect(float(X[j])-.01,y0,float(X[j+1])+.01,y1),z,'site-street-west',-.05)
