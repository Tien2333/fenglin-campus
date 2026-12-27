# 归属理顺：同一个东西只归一家；路灯、道旗、垃圾桶、道路划线归马路，不跟楼走；看不见的挡墙跟着楼走
exec(open('work/patches/lib67.py').read())
import collections as CC
exec(open('work/patches/lib_tag.py').read())
IDS={m['id'] for m in _tb};BA=[m for m in _AB if m['id'][:2] in('e-','w-')]
ST=lambda x:'site-street-west' if x<140 else 'site-street-east'
ONE=[('老校门 门卫室','a-old-gate'),('东侧橙砖附楼','e-research-a'),('东侧车棚','e-research-a'),('蓝色篷布','w-07'),('V4 内侧立柱','w-stadium'),('V4 内侧横梁','w-stadium'),('V4 白色压顶','w-stadium'),('V4 深色腰带','w-stadium'),('V4 镂空砖墙','w-stadium'),('后勤路 商铺楼','w-shops'),('后勤路 旧红砖楼','w-shops'),('炸鸡店','w-dorm-canteen'),('西楼','w-dorm-canteen'),('B1 自修室','w-library'),('科研楼 北段','e-research-a'),('垃圾房','site-street-west'),('常闭铁门','site-street-west'),('岗亭','site-street-west'),('西门','site-street-west')]
ROAD=re.compile('路灯|道旗|路边分类桶|反光锥|停车牌|禁止驶入|指路牌|题字 [←→↑]|停车位线|消火栓|水杉|.*路 中线')
mv_=CC.Counter();un=[]
def to(o,g):
    if o['bld']!=g:mv_[(re.sub(r'\.\d+$','',o.name)[:14],o['bld'],g)]+=1;o['bld']=g
for o in D.objects:
    if 'bld' not in o or o.type not in('MESH','CURVE','FONT') or o.name in HID:continue
    n=o.name;c=n[4:] if n.startswith('碰撞体 ') else n;q=bbl(o);x,y=(q[0]+q[1])/2,(q[2]+q[3])/2
    if o['bld'] in('site-trees','site-shrubs','site-ground','site-vehicles','site-city','site-surroundings','site-roads-outside'):continue
    m=re.match(r'(\d\d[ab]?) ',c)
    if m and m[1] in _NUM and '草坪' not in n:to(o,_NUM[m[1]]);continue
    t=next((g for a,g in ONE if c.startswith(a)),None)
    if t:to(o,t);continue
    if ROAD.match(c):to(o,ST(x));continue
    if n.startswith(('碰撞体 围栏','碰撞体 围墙')):to(o,'site-fence');continue
    if n.startswith('碰撞体 立面') and o['bld'].startswith('site-'):
        d,g=min((max(a['area'][0]-x,x-a['area'][1],a['area'][2]-y,y-a['area'][3]),a['id']) for a in BA)
        if d<5:to(o,g)
        else:un.append((n,round(x),round(y),round(d,1),g))
print('PATCH 理顺',sum(mv_.values()));print('PATCH 明细',[(*k,v) for k,v in mv_.most_common(70)]);print('PATCH 没动的挡墙',un)
