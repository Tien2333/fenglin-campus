# 67 小门洞里的横档切断，门槛处铺平
exec(open('work/patches/kit.py').read())
for n in('铁门 铁艺','铁门 右侧弧形栏'):print('PATCH 67',n,holes(D.objects[n],[(297.2,297.8,140.55,142.65,.0,2.34)]))
g=rect(297.0,141.85,298.62,142.9);clear(g,'Green|路缘石');surf('老校门 小门 门槛铺地','V4 Pavement slabs street',g,.16,'a-old-gate',-.05)
