# 去掉重叠窗后留下的窗框
exec(open('work/patches/kit.py').read())
rmparts('14 西7号楼 中部 窗框R',lambda q:q[2]>88.8 and q[3]<89.06 and 8<q[0] and q[1]<22 and q[4]>14.4 and q[5]<16.7)
for o in [o for o in D.objects if o.name.startswith('02 复星楼（一号医学科研楼） 顶层 窗框')]:rmparts(o.name,lambda q:290.1<q[0] and q[1]<290.6 and 147.9<q[2] and q[3]<150.7 and q[4]>18.1 and q[5]<20.4)
