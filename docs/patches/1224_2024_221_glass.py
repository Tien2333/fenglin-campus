# 科研楼 A：窗玻璃按“一扇八个点”重建（折角后点序乱了，室内会花）
exec(open('work/patches/lib_carve.py').read())
s_=open('work/b2/220_notch.py').read();exec(s_[s_.index('KX,KY='):s_.index("A=[o for o")])
for o in [o for o in D.objects if o.type=='MESH' and o.get('bld')=='e-research-a' and o.name.startswith('09 二号') and 'windows' in o.name]:
    w=wc(o);l=isl_all(o);VV=[];FF=[];bad=0
    for k in np.unique(l):
        p=w[l==k]
        if len(p)!=8:bad+=1
        c=np.array([uv(a[0],a[1]) for a in p]);u0,v0=c.min(0);u1,v1=c.max(0);z0,z1=p[:,2].min(),p[:,2].max();j=len(VV)
        for z in(z0,z1):
            for u,v in((u0,v0),(u1,v0),(u1,v1),(u0,v1)):VV.append((KX+u*U[0]+v*V[0],KY+u*U[1]+v*V[1],float(z)))
        FF+=[tuple(j+i for i in f) for f in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    MI=o.matrix_world.inverted();me=D.meshes.new(o.name);me.from_pydata([MI@Vector(xyz(*map(float,v))) for v in VV],[],FF)
    for m in o.data.materials:me.materials.append(m)
    me.update();o.data=me;print('PATCH 玻璃',o.name[-14:],len(VV)//8,'非8点',bad)
