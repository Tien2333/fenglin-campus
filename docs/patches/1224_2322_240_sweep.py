# 清扫疑点：体育馆转角底下的旧楼板和吊顶、治道楼东面两个空窗洞、悬空的牌子/栏杆/落水管、埋在墙里的窗框、叠层草皮、压在围栏底下的路面、东四东五东门的小路
exec(open('work/patches/kit.py').read())
import bmesh,json
from math import hypot
cen3=lambda q:((q[0]+q[1])/2,(q[2]+q[3])/2,(q[4]+q[5])/2)
at=lambda x,y,z=None,r=.08:(lambda q:abs((q[0]+q[1])/2-x)<r and abs((q[2]+q[3])/2-y)<r and (z is None or abs((q[4]+q[5])/2-z)<r))
# 95 转角墙以外的楼板和吊顶收掉
w=wc(D.objects['体育馆 圆角 镂空砖墙']);C95=sorted({(round(float(p[0]),3),round(float(p[1]),3)) for p in w},key=lambda p:p[1]);OUT=Polygon([(70,-95.0)]+C95+[(82.15,-88.6),(70,-88.6)])
for n in('23 综合体育馆及场地','体育馆长廊 弧形吊顶 空调','体育馆长廊 黑格栅吊顶','体育馆长廊 吊顶格 空调'):
    o=D.objects[n];k=cutpoly(o,OUT,7);w=wc(o);L=LineString(C95).buffer(.02);j=[i for i in range(len(w)) if w[i,2]<.2 and L.contains(Point(*w[i,:2]))]
    if j:w[j,2]=4.2;setv(o,w)
    print('PATCH 95 收',n,k,len(j))
# 治道楼东面二层两个窗洞
G1=[o for o in D.objects if o.name.startswith('03 治道楼 裙房 windows')][0];gm=G1.data.materials[0];dk=MT('V4 Dark metal')
Zb=lambda q:q[0]>196.8 and q[1]<197.5 and q[2]>153 and q[3]<157.2 and q[4]>4.4 and q[5]<7.2
for n in('03 治道楼 裙房东面 windows','03 治道楼 裙房东面 窗框','03 治道楼 裙房 窗框R'):rmparts(n,Zb)
B_=Bag2()
for y0,y1 in((153.2,154.62),(155.58,157.02)):
    B_.box('03 治道楼 裙房东面 补窗 windows',gm,197.335,197.35,y0,y1,4.58,6.52);N_='03 治道楼 裙房东面 补窗 窗框 空调';ym=(y0+y1)/2
    for a_,b_ in((y0,y0+.06),(ym-.03,ym+.03),(y1-.06,y1)):B_.box(N_,dk,197.35,197.40,a_,b_,4.58,6.52)
    for a_,b_ in((4.58,4.65),(5.9,5.95),(6.45,6.52)):B_.box(N_,dk,197.35,197.40,y0,y1,a_,b_)
bag('e-03-zhidao',B_)
rmparts('03 治道楼 裙房 窗框R',lambda q:165.5<q[0] and q[1]<165.8 and 150<q[2] and q[3]<152.7 and q[5]<3)
mv(D.objects['03 治道楼 门牌'],0,1.55);mv(D.objects['第二教学楼 蓝牌 空调'],.8,.63)
rm(('东楼 摄像头 空调.002',))
rmparts('14 西7号楼 空调格栅',at(42.56,81.96))
for n,x,y in(('雨水印 屋面 空调 @e-01',236.53,99.3),('雨水印 屋面 空调 @e-04',163.68,21.34)):rmparts(n,at(x,y))
E5='立面细部 落水管 空调 Culture downpipe cream @e-05';movepart(E5,lambda q:164<q[0] and q[1]<164.3 and 4<q[2] and q[3]<4.3,0,.54);movepart(E5,lambda q:164.2<q[0] and q[1]<164.5 and -10<q[2] and q[3]<-9.7,0,-.47)
B_=Bag2()
for y in(54.45,19.35):
    for x in(-71.35,-69.9,-68.5,-67.05):B_.box('17 活动中心 设备槽栏杆 立柱 空调',D.objects['17 活动中心 设备槽栏杆 空调'].data.materials[0],x-.02,x+.02,y-.02,y+.02,17.72,18.62)
bag('w-sac',B_)
# 明道楼：墙上没有窗的地方残留的窗框；成教转角黄墙后面的窗
SF=[d for d in json.load(open('work/state/check/sills.json')) if '明道楼 窗框' in d['a']];rmparts('07 明道楼 窗框R',lambda q:any(at(d['x'],d['y'],d['z'],.03)(q) for d in SF))
JX=lambda q:q[0]>-109.45 and q[1]<-108.95 and q[2]>-47.65 and q[3]<-43.8 and q[5]<3
for n in('24 继续教育学院 windows','24 继续教育学院 窗框R','24 继续教育学院 sills'):rmparts(n,JX)
# 叠着的草皮 / 路面：上面那层留，下面那层挖
def under(top,low,near=None):
    for o in [o for o in D.objects if re.fullmatch(top+r'(\.\d+)?',o.name) and o.type=='MESH' and o.name not in HID]:
        q=bbl(o)
        if near and not(q[0]-1<near[0]<q[1]+1 and q[2]-1<near[1]<q[3]+1):continue
        dig(o,'^'+low+r'(\.\d+)?$')
under('Green 草坪 新','Green 571607269',(-3.5,20));under('Green 草坪 动物楼东','Green 草坪 活动中心西');under('Green 草坪 东十一前','Green 草坪 新');under('校内道路 补缝','校内道路 05',(-70,-44.6));under('Green 草坪 地下口上方','Green 草坪 福庆东');under('Green 草坪 明道楼凹角','Green 草坪 新')
under('Green 草坪 游泳馆西','校内道路 05');under('草坪车库 坡道面','校内道路 00');under('Green 草坪 食堂东北角','校内道路 05')
# 围栏石基底下不铺路面
P_=[(-175.9,-16.1),(355.4,173.4),(338.4,-192.4),(286.4,188.4),(342.6,211.1),(68.4,134.9),(121.9,-232.6),(115.6,-232.6),(160.1,133.6)];BS=[]
for o in D.objects:
    if re.match('围栏 (粗石墙基|铁艺)',o.name) and o.name not in HID and o.type=='MESH':
        q=bbl(o)
        if any(q[0]-1<x<q[1]+1 and q[2]-1<y<q[3]+1 for x,y in P_) and '粗石' in o.name:BS.append(poly_of(o.name))
ZN=unary_union([Point(*p).buffer(48 if i==0 else 26) for i,p in enumerate(P_)]);BU=unary_union(BS).intersection(ZN).buffer(-.03);print('PATCH 石基',round(BU.area,1))
if not BU.is_empty:clear(BU,'^校内道路 0[05]')
# 东五、东四东门：台阶到路边铺通
for nm,R in(('东五东门',rect(205.1,-5.9,208.2,-3.26)),('东四东门 接',rect(207.72,25.75,208.6,28.25))):
    g=R.difference(poly_of('校内道路 00').buffer(.002));g=max(getattr(g,'geoms',[g]),key=lambda a:a.area);clear(R,'^Green|校内道路 路缘石');dig(paving('门前小路 '+nm,g,'site-street-west'));print('PATCH 小路',nm,round(g.area,2))
