# 61 石板小径：从同生广场东南角沿围栏内侧接到南门（走向按用户口述，推断）；67 小门洞里剩下的旧栏杆去掉
exec(open('work/patches/kit.py').read())
cen=lambda q:((q[0]+q[1])/2,(q[2]+q[3])/2)
print('PATCH 67',len(rmparts('铁门 铁艺',lambda t:140.5<t[2] and t[3]<142.7 and t[4]<2.3 and 297<t[0]<298)))
PL=poly_of('同生广场 枫叶铺地');s=shapely.ops.nearest_points(PL,Point(123.5,3))[0];ct=[(s.x-.6,s.y+1.6),(s.x+.2,s.y+.2),(124.3,3),(125.2,-6),(124.7,-15),(125.9,-24),(126.4,-33),(128.2,-39.5),(129.4,-44.35),(129.9,-46.5)];line=[]
for i in range(1,len(ct)-2):
    p0,p1,p2,p3=ct[i-1:i+3]
    for j in range(8):
        t=j/8;line.append(tuple(.5*(2*p1[k]+(p2[k]-p0[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t+(3*p1[k]-p0[k]-3*p2[k]+p3[k])*t**3) for k in(0,1)))
line.append(ct[-2]);L=LineString(line);BAND=L.buffer(.68,cap_style=2).difference(PL);print('PATCH 61 长',round(L.length,1),'起点',[round(v,1) for v in line[0]])
kill(lambda o:o.name.startswith('灌木') and L.distance(Point(cen(bbl(o))))<1.15);R_=random.Random(61);S_L=[];d=0
while d<L.length-.3:                                  # 一块块条石，缝 5 厘米，长短略有不同
    w=R_.uniform(.52,.72);a,b2=L.interpolate(d+.025),L.interpolate(min(L.length,d+w-.025));seg=LineString([a,b2])
    if seg.length>.1:S_L.append(seg.buffer(.62+R_.uniform(-.04,.04),cap_style=2).difference(PL))
    d+=w
surf('草坪石板小径 围栏内侧','V4 Pavement slabs pale',unary_union([g for g in S_L if g.area>.05]),.125,'a-square',-.05);clear(L.buffer(.12,cap_style=2).intersection(rect(120,-45.5,135,-43.6)),'路缘石')
