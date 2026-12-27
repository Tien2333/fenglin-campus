# 第六批：老校门的路摆正、左侧学生小门常开加迷你保安亭；体育馆北面照航拍重排（楼梯偏东、西段整面砖墙）；垃圾站改成雨棚式；校名石放大字；治道楼西南角加高；几处小接头（标错 49 51 56 57 64 65 67 71 74 78 79 80 90 92）
exec(open('work/patches/kit.py').read())
cen=lambda q:((q[0]+q[1])/2,(q[2]+q[3])/2);SR=MT('V4 Stainless')
# --- 收尾小接头
veh(lambda k,x,y:4<x<5.2 and 26.5<y<28)
for o in list(D.objects):
    if o.name.startswith('碰撞体 车辆') and (lambda c:3.4<c[0]<6 and 26<c[1]<28.5)(cen(bbl(o))):D.objects.remove(o,do_unlink=True)
def pts(n,x0,x1,y0,y1):w=wc(D.objects[n]);k=(w[:,0]>x0)&(w[:,0]<x1)&(w[:,1]>y0)&(w[:,1]<y1);return sorted({(round(float(p[0]),2),round(float(p[1]),2)) for p in w[k]},key=lambda p:p[1])
print('PATCH 71 旧缘',pts('校内道路 路缘石',336,342.5,-188,-178));print('PATCH 64 旧缘',pts('校内道路 路缘石',164.5,167.5,142.5,148.5));print('PATCH 90 旧缘',pts('校内道路 路缘石',206.5,209.5,53,57.5))
clear(rect(155.4,60.9,161.35,62.6),'校内道路 (黄色路缘|路缘石)$')
P78=unary_union([rect(76.9,118.7,122.1,121.0),rect(76.9,111.9,119.9,112.8)]);clear(P78,'Green|路缘石 西区');kill(lambda o:o.name.startswith('灌木') and P78.contains(Point(cen(bbl(o)))));asphalt('校内道路 餐厅南巷 边',P78,z=.053)
kill(lambda o:o.name.startswith(('灌木','绿篱')) and rect(-42.4,51.4,-27.4,57.2).contains(Point(cen(bbl(o)))))
# --- 65 治道楼西南角高一些（推断：比屋顶格栅略高）
for n,dz in(('03 治道楼 西端尖墙',3.0),('03 治道楼 尖墙压顶 空调',3.0)):
    o=D.objects[n];w=wc(o);w[w[:,2]>36,2]+=dz;setv(o,w)
# --- 79 80 校名石的字：按 2025 视频，字占石头六成宽
rk=D.objects['校名石'];rm(('刻字 復旦大学','刻字 上海医学院.001','刻字 明其道','刻字 正其谊'));IR=MT('V4 Inscription paint');q=bbl(rk);print('PATCH 79 石',[round(v,1) for v in q])
def carve_text(L,d):
    A_=[]
    for s,y,z,sz,sp_ in L:
        o=text(s,(95.6 if d>0 else 91.2,y,z),sz,pi/2 if d>0 else -pi/2,IR,ex=0);o.data.space_character=sp_;o.data.offset=.016;A_.append(o)
    k=names();n=onto(A_,rk,(d,0),IR,.010)
    for o in D.objects:
        if o.name not in k:o['bld']='a-square'
    print('PATCH 刻字',n)
carve_text((('復旦大学',24.3,2.16,1.18,1.42),('上海医学院',24.0,1.03,1.08,1.30)),1);carve_text((('正其谊不谋其利',23.6,2.05,.92,1.10),('明其道不计其功',23.6,1.05,.92,1.10)),-1)
# --- 51 西楼门前垃圾站：深色雨棚、橙蓝立柱、贴墙告示、一排桶、蓝色回收袋（2025 视频 B 340-350 秒）
rm(('西楼 垃圾桶','碰撞体 西楼 垃圾'));B_=Bag2();x0,x1,y0,y1=-66.4,-61.0,-53.95,-52.35;OR=MT('V4 Orange panel') if 'V4 Orange panel' in D.materials else MT('V4 Rust trim');BL_=MT('V4 Sign royal blue');DK=MT('V4 Charcoal panel')
for x in(x0,(x0+x1)/2,x1):
    for y in(y0,y1):B_.box('西楼 垃圾站 立柱',OR,x-.05,x+.05,y-.05,y+.05,.1,2.25)
B_.box('西楼 垃圾站 顶',DK,x0-.25,x1+.25,y0-.15,y1+.35,2.25,2.33);B_.box('西楼 垃圾站 檐条',BL_,x0-.25,x1+.25,y1+.35,y1+.39,2.13,2.36);B_.box('西楼 垃圾站 背板',BL_,x0,x1,y0-.03,y0,.95,2.2)
for a,b2 in((x0-.02,x0),(x1,x1+.02)):B_.box('西楼 垃圾站 侧板',BL_,a,b2,y0,y1-.35,.2,2.05);B_.box('西楼 垃圾站 告示 空调',MT('V4 White granite'),a-.01,b2+.01,y0+.25,y1-.6,1.2,1.85)
for i,m in enumerate(('Bin blue','Bin blue','Bin dark','Bin dark','Bin dark','Bin red')):
    a=x0+.25+i*.84;MM=MT('V4 '+m);B_.pts('西楼 垃圾站 桶',MM,[(cx,cy,z) for z,k in((.18,.86),(1.02,1.)) for cx,cy in((a+.33-.31*k,y0+.62-.30*k),(a+.33+.31*k,y0+.62-.30*k),(a+.33+.31*k,y0+.62+.30*k),(a+.33-.31*k,y0+.62+.30*k))]);B_.box('西楼 垃圾站 桶盖',MM,a,a+.66,y0+.30,y0+.95,1.02,1.09)
B_.box('碰撞体 西楼 垃圾站',SR,x0-.1,x1+.1,y0-.1,y1-.2,0,2);bag('w-dorm-canteen',B_)
rr_=random.Random(3);k=names()
for i in range(5):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.36);cx,cy=x1+.75+rr_.uniform(-.25,.55),y0+.55+rr_.uniform(-.25,.5)
    V=[]
    for v in bm.verts:s=1+.16*noise.noise(v.co*4+Vector((i,0,0)));V.append((cx+v.co.x*s,cy+v.co.y*s,max(.13,.42+v.co.z*s*.92)+(.25 if i==4 else 0)))
    F=[tuple(v.index for v in f.verts) for f in bm.faces];bm.free();cn('西楼 垃圾站 回收袋',V,F,BL_)
own(k,'w-dorm-canteen')
# --- 67 老校门
rm(('医学院路 人行道','医学院路 平石','医学院路 路缘','医学院路 接门','碰撞体 铁门 迷你保安亭'))
YS,YN=131.9,139.3                                      # 门中线 y=135.6
asphalt('医学院路 路面 门前',rect(297.6,YS,345,YN),'a-old-gate',mat='V4 Street asphalt',z=.05)
SWN=Polygon([(298.6,YN+.15),(345,YN+.15),(345,142.9),(298.6,142.9)]);SWS=Polygon([(298.6,128.25),(345,128.25),(345,YS-.15),(298.6,YS-.15)])
clear(unary_union([SWN,SWS,rect(298,YS,345.1,YN)]),'Green|小石边')
for n,g in(('北',SWN),('南',SWS)):surf('医学院路 人行道 '+n,'V4 Pavement slabs street',g,.16,'site-street-east',-.05)
for y in(YS-.075,YN+.075):kerb('医学院路 路缘 '+str(y),[(298.4,y),(345,y)],'site-street-east',z=.19)
# 校内一侧：路北沿退到小门边，小门前就是路
RN=Polygon([(289.6,137.9),(298.6,137.9),(298.6,141.85),(289.6,141.85)]);CO=Polygon([(285.0,137.9),(289.65,137.9),(289.65,141.85)]+bez((289.65,141.85),(285.9,141.85),(285.4,145.6),10)+[(285.0,145.6)]);AA=unary_union([RN,CO])
clear(AA,'Green|校内道路 路缘石|老校门.*铺地');asphalt('校内道路 老校门北',AA,z=.052);kerb('校内道路 路缘石 老校门北',bez((285.4,145.6),(285.9,141.85),(289.65,141.85),10)+[(297.2,141.85)])
# 小门：弧形栏里开出 2 米宽门洞，门扇朝里开着
o=D.objects['铁门 右侧弧形栏'];w=wc(o);l=lab_(o);ya,yb=140.55,142.65;cut=[]
for k_ in np.unique(l):
    p=w[l==k_]
    if ya<p[:,1].min() and p[:,1].max()<yb and np.ptp(p[:,1])<.12 and p[:,2].min()<1.5:cut.append((float(p[:,1].mean()),float(p[:,2].max())))
cutisl(o,lambda t:ya<t[2] and t[3]<yb and t[4]<1.5 and t[3]-t[2]<.12);B_=Bag2();DM_=MT('V4 Dark metal')
cutisl(D.objects['铁门 右侧弧形栏'],lambda t:t[3]-t[2]>1 and t[5]<2.35)
for y,z in cut:
    if z>2.5:B_.box('铁门 小门 上栏',DM_,297.485,297.515,y-.012,y+.012,2.42,z)
for y in(ya-.05,yb+.05):B_.box('铁门 小门 门框',DM_,297.44,297.56,y-.05,y+.05,0,2.5)
B_.box('铁门 小门 门楣',DM_,297.44,297.56,ya,yb,2.36,2.46)
for sd,yy in((1,ya),(-1,yb)):
    for z in(.18,1.2,2.2):B_.box('铁门 小门 门扇 空调',DM_,296.46,297.44,yy-.02,yy+.02,z-.025,z+.025)
    for i in range(9):x=296.47+i*.12;B_.box('铁门 小门 门扇 空调',DM_,x-.01,x+.01,yy-.01,yy+.01,.18,2.2)
for c in[(139.9,ya),(yb,143.7)]:B_.box('碰撞体 铁门 小门边',SR,297.38,297.62,c[0],c[1],0,2.2)
# 迷你保安亭：小门外侧、贴复星楼
X0,X1,Y0,Y1=300.6,302.1,141.55,142.95;WH=MT('V4 Booth grey')
B_.box('铁门 迷你保安亭 底',BL_,X0,X1,Y0,Y1,.12,1.05);B_.box('铁门 迷你保安亭 玻璃',MT('V4 Glass'),X0+.04,X1-.04,Y0+.04,Y1-.04,1.05,2.2);B_.box('铁门 迷你保安亭 顶',BL_,X0-.12,X1+.12,Y0-.12,Y1+.06,2.2,2.42);B_.box('铁门 迷你保安亭 顶盖',WH,X0-.16,X1+.16,Y0-.16,Y1+.06,2.42,2.47)
for x in(X0,X1-.07):
    for y in(Y0,Y1-.07):B_.box('铁门 迷你保安亭 角柱',WH,x,x+.07,y,y+.07,1.05,2.2)
B_.box('碰撞体 铁门 迷你保安亭 新',SR,X0,X1,Y0,Y1,0,2.4);bag('a-old-gate',B_);rm('碰撞体 铁门 右侧弧形栏')
kill(lambda o:o.name.startswith(('灌木','绿篱')) and rect(286,138,298.4,141.7).contains(Point(cen(bbl(o)))))
# --- 56 57 体育馆北面
SX,SY=18.8,1.54
for o in D.objects:
    if o.name.startswith(('体育馆外楼梯','碰撞体 体育馆外楼梯')):mv(o,SX,SY)
mv(D.objects['V4 内侧立柱.008'],SX,SY)
for n in('V4 镂空砖墙.001','V4 镂空砖墙.002','V4 白色压顶.017','V4 白色压顶.018'):
    o=D.objects[n];w=wc(o);k_=(w[:,0]>92)&(w[:,0]<97);w[k_,0]+=SX;w[k_,1]+=SY;setv(o,w);print('PATCH 56',n,int(k_.sum()),[round(v,1) for v in bbl(o)])
XW=98.9;ln=lambda x:-57.42+(x-79.7)*(-53.33+57.42)/(126.5-79.7)      # 幕墙线
for o in list(D.objects):
    if o.name.startswith(('体育馆北侧 幕墙竖梃','体育馆北侧 门')) and bbl(o)[1]<XW+(5 if '门' in o.name else 0):D.objects.remove(o,do_unlink=True)
for n in('体育馆北侧 玻璃幕墙 clear',*[o.name for o in D.objects if o.name.startswith('体育馆北侧 幕墙横梃')]):
    o=D.objects[n];w=wc(o);k_=w[:,0]<XW;w[k_,1]+=ln(XW)-ln(79.7);w[k_,0]+=XW-79.7;setv(o,w)
for n in('体育馆北侧 台阶','体育馆北侧 台阶.001'):
    o=D.objects[n];w=wc(o);k_=w[:,0]<98;w[k_,0]+=12.3;w[k_,1]+=12.3*.0874;setv(o,w)
B_=Bag2();line_boxes(B_,'体育馆北侧 西段砖墙',MT('V4 Fenglin brick'),(79.55,ln(79.55)+.10),(XW,ln(XW)+.10),.30,0,4.22);line_boxes(B_,'体育馆北侧 西段墙脚',MT('V4 Split granite base'),(79.55,ln(79.55)+.12),(XW,ln(XW)+.12),.36,0,.30)
def on(n,m,x0,x1,z0,z1,d0,d1):p,q_=(x0,ln(x0)+.25+(d0+d1)/2),(x1,ln(x1)+.25+(d0+d1)/2);line_boxes(B_,n,m,p,q_,abs(d1-d0),z0,z1)
on('体育馆北侧 设备门',MT('V4 Dark metal'),87.0,89.2,.1,2.45,0,.06);on('体育馆北侧 设备门雨篷',DK,86.6,89.6,2.75,2.87,0,.95);on('体育馆北侧 蓝牌 空调',BL_,84.6,85.8,1.35,2.25,0,.05);on('体育馆北侧 配电箱',WH,81.5,82.3,.35,1.6,0,.28);bag('w-stadium',B_)
for o in list(D.objects):                               # 剩下两台售货机挪到楼梯东边的玻璃门旁
    if o.name.startswith(('售货机','自动售货机','碰撞体 售货机','碰撞体 自动售货机')):
        q=bbl(o)
        if 96<q[0]<99.4 and q[2]<-50:mv(o,16.6,1.42)
        elif 99.4<=q[0]<104 and q[2]<-50:D.objects.remove(o,do_unlink=True)
# --- 接头对齐
kerb('校内道路 路缘石 科研楼B东 接',[(339.42,-183.22),(340.24,-182.66)]);lawn('Green 草坪 科研楼B东 接',Polygon([(338.6,-183.25),(339.4,-183.25),(340.2,-182.7),(338.6,-182.7)]).difference(poly_of('Green 草坪 科研楼B东').buffer(.004)))
rm(('校内道路 路缘石 治道楼西南角','Green 草坪 治道楼西南角'));L64=[(160.75,138.35),(165.2,138.35)]+bez((165.2,138.35),(165.94,138.35),(165.94,139.1),6)+[(165.94,143.25)];NP=rect(163.72,138.3,165.42,143.3)
lawn('Green 草坪 治道楼西南角',Polygon(L64+[(161.35,143.2)]).difference(NP),'e-03-zhidao');kerb('校内道路 路缘石 治道楼西南角',L64,clip=rect(160,137,167,143.3).difference(rect(163.75,137,165.4,143.3)))
kerb('校内道路 路缘石 东三东 接',[(208.42,54.15),(208.42,55.25)])
