# 清扫疑点第二轮：体育馆北段外侧的旧楼板/吊顶/场地线；(-67,-40) 草坪岛和北边草坪并成一块，去掉夹在草里的路缘；重叠的窗去一层
exec(open('work/patches/kit.py').read())
from math import cos,sin,pi
w=wc(D.objects['体育馆 圆角 镂空砖墙']);C95=sorted({(round(float(p[0]),3),round(float(p[1]),3)) for p in w},key=lambda p:p[1])
OUT=Polygon([(70,-95.0)]+C95+[(81.95,-89.3),(79.12,-56.7),(70,-56.7)])
for n in('23 综合体育馆及场地','体育馆长廊 弧形吊顶 空调','体育馆长廊 黑格栅吊顶','体育馆长廊 吊顶格 空调','V4 场地线','V4 跑道面层'):
    o=D.objects[n];k=cutpoly(o,OUT,7);w=wc(o);L=OUT.boundary.buffer(.02);j=[i for i in range(len(w)) if w[i,2]<.2 and L.contains(Point(*w[i,:2]))] if n[0]=='2' else []
    if j:w[j,2]=4.2;setv(o,w)
    print('PATCH 北段外侧 收',n,k,len(j))
# 草坪岛
arc=lambda cx,cy,a0,a1:[(cx+2*cos(pi*(a0+(a1-a0)*i/8)/180),cy+2*sin(pi*(a0+(a1-a0)*i/8)/180)) for i in range(9)]
E_=[(-74.9,-36.02),(-74.9,-42.4)]+arc(-72.9,-42.4,180,270)+arc(-62.78,-42.4,270,360)+[(-60.78,-40.0)]
rm(('校内道路 路缘石 补角','Green 草坪 补角'),lambda q:q[0]<-73 and q[1]>-63 and q[2]<-43 and q[3]>-37)
GP=Polygon(E_+[(-60.78,-35.7),(-74.9,-35.7)]);NEW=GP.difference(poly_of('Green 草坪 新').buffer(.003));NEW=unary_union([g for g in getattr(NEW,'geoms',[NEW]) if g.geom_type=='Polygon' and g.area>.02])
clear(GP.buffer(-.01),'^校内道路 (05|补缝|路缘石)$');lawn('Green 草坪 补角',NEW);kerb('校内道路 路缘石 补角',[(-75.35,-35.94),(-74.9,-35.94)]+E_[1:]+[(-60.78,-39.8)],w=.16)
# 重叠的窗
rmparts('14 西7号楼 中部 windows.001',lambda q:q[2]>88.8 and q[3]<89.0)
rmparts('02 复星楼（一号医学科研楼） 顶层 windows',lambda q:abs((q[0]+q[1])/2-290.34)<.1 and abs((q[2]+q[3])/2-149.31)<.1 and q[4]>18)
