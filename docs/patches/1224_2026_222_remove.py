# 删多余：正谊路福庆路上停的 7 辆车、游泳馆柱廊空树池、西门伸缩门白轨、下沉口旁木撑、同生广场白色折线石条、活动中心门口挡门的树（标错 5-11 19 27 31 33 37）
exec(open('work/patches/lib_carve.py').read())
CAR=('q7','sylphy','bmw3','model3');n0=len(VEH)
VEH[:]=[v for v in VEH if not(v[0] in CAR and (lambda x,y:204<x<240 and 131<y<135 or 198<x<202 and 98<y<111)(v[1]*C+v[2]*S,-v[1]*S+v[2]*C))];print('PATCH 车',n0-len(VEH))
dl=['碰撞体 车辆.%03d'%k for k in(55,58,59,62,83,84)]+['西门 伸缩门轨道','树木支架','Trunk.295']+['Canopy.%d'%k for k in range(1756,1761)]
k=0
for o in list(D.objects):
    q=None
    if o.name in dl or o.name.startswith('同生广场 白色折线缘石'):
        print('PATCH 删',o.name,[round(float(v),1) for v in bbl(o)][:4]);D.objects.remove(o,do_unlink=True);k+=1;continue
    if o.name.startswith('碰撞体 车辆'):
        q=bbl(o);x,y=(q[0]+q[1])/2,(q[2]+q[3])/2
        if 204<x<240 and 131<y<135 or 198<x<202 and 98<y<111:D.objects.remove(o,do_unlink=True);k+=1
for o in list(D.objects):
    if o.type=='MESH' and o.name.startswith(('树池','树根土堆')) and o.name not in HID and len(o.data.vertices):
        for x,y,r in((81.25,-134.14,1.6),(-69.,56.3,1.4)):
            q=bbl(o)
            if q[0]<x<q[1] and q[2]<y<q[3]:
                if o.data.users>1:o.data=o.data.copy()
                c=cutisl(o,lambda t:abs((t[0]+t[1])/2-x)<r and abs((t[2]+t[3])/2-y)<r and t[1]-t[0]<4)
                if c:print('PATCH 树池',o.name,len(c))
print('PATCH 共',k)
