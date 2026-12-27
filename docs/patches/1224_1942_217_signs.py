# 禁止驶入牌、广角镜跟到新路边；草地里那棵树的半截树池去掉
exec(open('work/patches/lib_carve.py').read())
n=0
for o in list(D.objects):
    if o.type not in('MESH','FONT') or o.name in HID:continue
    if o.name.startswith(('禁止驶入','广角镜')):
        q=bbl(o)
        if -69<q[0]<-66 and 69<q[2]<73:mv(o,4.8,0) if 'mv' in globals() else setattr(o,'location',o.location+Vector((4.8*C,4.8*S,0)));n+=1
    elif o.name in('树池 缘石 补','树池 土 补'):
        q=bbl(o)
        if q[1]-q[0]<3:D.objects.remove(o,do_unlink=True);n+=1
print('PATCH 牌子和树池',n)
