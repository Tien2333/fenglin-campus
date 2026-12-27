# 橙砖附楼的隐形挡墙归到附楼所在模块
for o in D.objects:
    if o.name.startswith('碰撞体 立面 东侧橙砖附楼'):o['bld']='e-research-a';print('PATCH',o.name)
