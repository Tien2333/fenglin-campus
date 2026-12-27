# 第七批收口：转角墙两头接严、砖纹连续；北墙错出部分的地面补到跑道底下
exec(open('work/patches/kit.py').read())
import bmesh
from math import hypot,cos,sin,radians
v4=D.objects['V4 镂空砖墙'];w=wc(v4);uv=v4.data.uv_layers[0].data
P={}
for l in v4.data.loops:
    p=w[l.vertex_index]
    if p[0]<80 and p[1]>-98.6:P[(round(float(p[0]),4),round(float(p[1]),4))]=uv[l.index].uv[0]
K=sorted(P,key=lambda p:-p[1]);print('PATCH 原墙头',[(k,round(P[k],2)) for k in K[:3]]);J=K[0];sg=1 if P[K[0]]>P[K[1]] else -1
def snap(n,far,ext,near=None):
    o=D.objects[n];w=wc(o)
    d=np.array([81.85-76.01,-89.62+92.47]);d/=np.linalg.norm(d)
    i=w[:,0]>80;w[i,:2]+=d*ext
    if near is not None:
        j=(w[:,1]<-94.9)&(np.abs(w[:,0]-74.24)<.2);w[j,:2]=near
    setv(o,w)
snap('体育馆 圆角 镂空砖墙',0,.33,J);snap('体育馆 圆角 压顶',0,.42);snap('体育馆 圆角 深色腰带',0,.30)
o=D.objects['体育馆 圆角 镂空砖墙'];w=wc(o);pts=sorted({(round(float(p[0]),3),round(float(p[1]),3)) for p in w},key=lambda p:p[1]);s=0;pos={}
for i,q in enumerate(pts):
    if i:s+=hypot(q[0]-pts[i-1][0],q[1]-pts[i-1][1])
    pos[q]=P[J]+sg*s
for l in o.data.loops:v=w[l.vertex_index];o.data.uv_layers[0].data[l.index].uv=(pos[(round(float(v[0]),3),round(float(v[1]),3))],float(v[2])-5.85)
C95=[p for p in pts];cutpoly(D.objects['V4 跑道面层'],Polygon([(70,-95.0)]+C95+[(C95[-1][0],-88),(70,-88)]),7)
rm('V4 跑道面层 北墙内')
surf('V4 跑道面层 北墙内','V4 Tartan',Polygon([(114.72,-55.2),(114.49,-52.157),(129.0,-50.97),(129.4,-54.4)]),6.222,'w-stadium',5.86)
