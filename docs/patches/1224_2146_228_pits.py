# 校内树池去掉石边：直接在铺地里留一块正方形土（用户 12-24 确认）；校外街边的不动
exec(open('work/patches/lib_carve.py').read())
s_=open('work/b3/224_small.py').read();exec(s_[s_.index('def lab_('):s_.index('own_={}')]);exec(s_[s_.index('def on('):s_.index('PIT=[]')])
RAW=json.load(open('/tmp/raw_b4.json'));STREET=lambda x,y:hypot(x-157.0,y-7.9)<2
ED=[o for o in D.objects if o.type=='MESH' and o.name not in HID and (o.name.startswith(('树池 小石围','树池 方石边','树池 缘石','树池 边框 福庆路','树池 边框 西七西八')) and '土' not in o.name)]
SO=[o for o in D.objects if o.type=='MESH' and o.name not in HID and o.name.startswith(('树池 小石围 土','树池 土 喷泉路','树池 土 方','树池 土 福庆路','树池 土 补','树池 土 西七西八','树池 土 正谊路'))]
E=[]
for o in ED:
    w=wc(o);l=lab_(o);E+=[w[l==k] for k in np.unique(l)]
n=0
for o in SO:
    w=wc(o);l=lab_(o)
    for k in np.unique(l):
        i=l==k;p=w[i];a=p.min(0);c=p.max(0);m=(a+c)/2
        if STREET(m[0],m[1]):continue
        q=[e for e in E if e[:,0].min()>a[0]-.25 and e[:,0].max()<c[0]+.25 and e[:,1].min()>a[1]-.25 and e[:,1].max()<c[1]+.25]
        A=np.min([a]+[e.min(0) for e in q],0);C_=np.max([c]+[e.max(0) for e in q],0)
        h=[g for g in(on(m[0]+dx*(C_[0]-m[0]+.12),m[1]+dy*(C_[1]-m[1]+.12)) for dx,dy in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1))) if g and 'sphalt' not in g[1]]
        pv=[g[0] for g in h if 'Meadow' not in g[1]] or [g[0] for g in h] or [float(c[2])-.012];z=max(pv)+.008
        for d in(0,1):w[i,d]=A[d]+(p[:,d]-a[d])/(c[d]-a[d])*(C_[d]-A[d])
        w[i,2]=np.where(p[:,2]>m[2],z,z-.12);n+=1
        print('PATCH 池',o.name,round(float(m[0]),1),round(float(m[1]),1),'边',len(q),'宽',round(float(C_[0]-A[0]),2),round(float(C_[1]-A[1]),2),'高',round(float(c[2]),3),'->',round(z,3),sorted({g[1] for g in h}))
    setv(o,w)
for o in ED:
    if '小石围' in o.name:cutisl(o,lambda t:not STREET((t[0]+t[1])/2,(t[2]+t[3])/2))
    else:D.objects.remove(o,do_unlink=True)
print('PATCH 改了',n)
