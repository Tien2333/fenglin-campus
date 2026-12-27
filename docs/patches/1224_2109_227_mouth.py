# 4 东门里横在路上的路缘全去掉，门口柏油顺坡接到校内路 25 花盆改成垂下来的藤叶
exec(open('work/patches/lib_carve.py').read())
s_=open('work/b3/225_places.py').read();exec(s_[s_.index('def bag('):s_.index('def surf(')])
for n in('校内道路 路缘石','校内道路 黄色路缘','校内道路 路缘石 老校门南'):print('PATCH 4',n,carve(D.objects[n],(155.8,158.0,61.46,67.75)))
B=Bag2();B.add('东校门 门口柏油 接校内路',MT('V4 Asphalt'),[(156.25,61.1,.154),(158.6,61.3,.053),(158.6,68.0,.053),(156.55,68.0,.154)],[(0,1,2,3)]);bag('site-roads-outside',B)
D.batch_remove([o for o in D.objects if o.name.startswith('东安路 花栏 花叶')])
import random as rr_
R_=rr_.Random(25);p=[o for o in D.objects if o.name.startswith('东安路 花栏 花盆')][0];w=wc(p);V=[];F=[]
for i in range(0,len(w),8):
    c=w[i:i+8];x,y=float(c[:,0].mean()),float(c[:,1].mean());zt=float(c[:,2].max())
    for j in range(90):
        t=R_.random();sd=R_.choice((-1,1))
        if t<.55:gx,gy,gz=x+R_.uniform(-.13,.13),y+R_.uniform(-.34,.34),zt+R_.uniform(-.01,.10)
        else:gx,gy,gz=x+sd*R_.uniform(.12,.17),y+R_.choice((-1,1))*R_.uniform(.12,.36),zt-R_.uniform(0,.42)
        r=R_.uniform(.02,.036);a=R_.uniform(0,pi);ux,uy=cos(a)*r,sin(a)*r;k=len(V);dz=R_.uniform(-.02,.02);V+=[(gx-ux,gy-uy,gz-r),(gx+ux,gy+uy,gz-r+dz),(gx+ux,gy+uy,gz+r+dz),(gx-ux,gy-uy,gz+r)];F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+1,k)]
B=Bag2();B.add('东安路 花栏 花叶 空调',MT('V4 Shrub ophiopogon'),V,F);bag('site-roads-outside',B)
