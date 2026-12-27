# 清掉新平房底下的旧草坪石边
exec(open('work/patches/lib_carve.py').read())
for n in('草坪 小石边 二','草坪 小石边','草坪 小石边 五'):
    o=D.objects.get(n)
    if o:
        if o.data.users>1:o.data=o.data.copy()
        r=cutisl(o,lambda t:-53.9<t[0] and t[1]<-14 and 124<t[2] and t[3]<133.5);print('PATCH 石边',n,len(r))
