# 1 东门字墙照街景重做 2/3 东门口柏油和圆角路缘 20 围栏转角补栅条 25 花叶改深绿
exec(open('work/patches/lib_carve.py').read())
s_=open('work/b3/224_small.py').read();exec(s_[s_.index('def lab_('):s_.index('own_={}')])
s_=open('work/b1/214_ground.py').read();exec(s_[s_.index('def put('):s_.index('K=D.objects')])
s_=open('work/b3/225_places.py').read();exec(s_[s_.index('P=json.load'):s_.index('# 14\n')])
# 20
o=D.objects['围栏 铁艺 后墙'];print('PATCH 20 坏条',len(cutisl(o,lambda t:2<t[1]-t[0]<2.4 and t[2]<-212 and t[3]<-212)));w=wc(o);l=lab_(o);X=[]
for k in np.unique(l[(w[:,1]<-211)&(w[:,1]>-213)&(w[:,0]>73)&(w[:,0]<113)]):
    p=w[l==k]
    if np.ptp(p[:,0])<.3 and p[:,2].max()>2.2:X.append(float(p[:,0].mean()))
X=np.array(sorted(X));B=Bag2();n=0;x=74.4
while x<112.2:
    if np.abs(X-x).min()>.13:
        y=-212.57+(x-73.8)/38.59*1.2+.0;B.box('围栏 铁艺 后墙 补条',MT('V4 Dark metal'),x-.013,x+.013,y-.013,y+.013,.65,2.43 if n%2 else 2.23);n+=1
    x+=.17
bag('site-fence',B);print('PATCH 20 补条',n)
# 25
for o in D.objects:
    if o.name.startswith('东安路 花栏 花叶'):o.data.materials.clear();o.data.materials.append(MT('V4 Shrub dark'))
# 1
for o in[o for o in D.objects if o.name.startswith(('东校门 字墙压顶','东校门 红砖字墙'))]:D.objects.remove(o,do_unlink=True)
B=Bag2();BR=MT('V4 Fenglin brick orange red');RK=MT('V4 Granite rock')
B.box('东校门 红砖字墙',BR,154.55,155.3,49.75,56.05,.45,2.75);B.box('东校门 红砖字墙 侧段',BR,154.85,155.3,56.05,57.45,.45,2.45)
B.box('东校门 字墙 毛石脚',RK,154.45,155.35,49.68,56.12,0,.47);B.box('东校门 字墙 毛石脚',RK,154.76,155.35,56.12,57.45,0,.47);bag('a-east-gate',B)
BZ=mt2('V4 Bronze letters dark',(.085,.062,.042),'V4 Gold letters')
for n_,k,zc in(('题字 复旦大学.001',2.1,2.12),('题字 上海医学院.002',2.15,1.12)):
    o=D.objects[n_];o.data=o.data.copy();o.data.size*=k;o.data.materials.clear();o.data.materials.append(BZ);b.context.view_layer.update();q=bbl(o);mv(o,154.51-(q[0]+q[1])/2,52.9-(q[2]+q[3])/2,zc-(q[4]+q[5])/2);b.context.view_layer.update();print('PATCH 1 字',[round(float(v),2) for v in bbl(o)])
# 2 3
R='site-roads-outside';surf('东校门 门口柏油','东安路 车行道','V4 Street asphalt',R,P['mouth'],.155);surf('东校门 门口路缘','东安路 路缘石','V4 Kerb stone',R,P['kE'],.20)
B=Bag2();B.add('东校门 门口柏油 坡',MT('V4 Street asphalt'),[xyz(*p) if 0 else p for p in((147.75,49.95,.042),(148.21,49.95,.155),(148.21,66.4,.155),(147.75,66.4,.042))],[(0,1,2,3)]);bag(R,B)
