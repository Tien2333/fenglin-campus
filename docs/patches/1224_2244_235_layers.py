# 新铺的地面底下的旧地面挖掉；东三西头、食堂东北角补齐边
exec(open('work/patches/kit.py').read())
for n in('Green 草坪 明道楼前 西','Green 草坪 明道楼前 东','Green 草坪 食堂东北角','Green 草坪 食堂东北角 接','Green 草坪 治道楼西南角','Green 草坪 科研楼B东','Green 草坪 科研楼B东 接'):dig(D.objects[n])
for n in('校内道路 明道楼前','校内道路 餐厅南巷','校内道路 餐厅南巷 边','校内道路 治道楼西南角','校内道路 东三西头','校内道路 老校门北'):dig(D.objects[n],'^校内道路 0')
g=rect(158.15,46.2,159.15,59.75);clear(g,'^Green');asphalt('校内道路 东三西头 墙边',g,z=.056)
kerb('校内道路 路缘石 食堂东北角 南',[(59.05,-66.42),(70.0,-66.42)])
rmparts('围栏 铁艺 补段.001',lambda t:t[1]-t[0]<.05 and t[2]>-20.75) if '围栏 铁艺 补段.001' in D.objects else 0
