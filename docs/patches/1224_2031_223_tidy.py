# 折角和围栏接头的零碎：一根窗梃放回自己的窗；围栏端头切剩的半截柱子去掉
exec(open('work/patches/lib_carve.py').read())
s_=open('work/b2/220_notch.py').read();exec(s_[s_.index('KX,KY='):s_.index("A=[o for o")]);a0,b0=-13.15,-12.2
o=D.objects['09 二号医学科研楼（A栋） 砖槽 窗框'];w=wc(o);l=isl_all(o);MI=o.matrix_world.inverted();n=0
for k in np.unique(l):
    p=w[l==k];c=(p.min(0)+p.max(0))/2
    if abs(c[0]-327.93)<.06 and abs(c[1]+20.3)<.1:
        for i in np.flatnonzero(l==k):q=w[i];o.data.vertices[int(i)].co=MI@Vector(xyz(float(q[0]-a0*U[0]+b0*V[0]),float(q[1]-a0*U[1]+b0*V[1]),float(q[2])));n+=1
o.data.update();print('PATCH 窗梃',n)
for o in D.objects:
    if o.type=='MESH' and '东北 东段' in o.name and not o.name.startswith('碰撞体'):
        r=cutisl(o,lambda t:t[3]>-22.45 and t[3]-t[2]<1.2)
        if r:print('PATCH 端头',o.name,len(r))
