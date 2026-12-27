# 文件导航 · 找到你要改的地方

只想逛校园？去[下载页](https://github.com/Tien2333/fenglin-campus/releases/latest)，在 Assets 下点 `fenglin-manyou.html`，下载后双击打开。Source code 是给修改工程的人用的。

## 想改一栋楼

先在[模块目录](MODULES.md)里查中文楼名。以[东一号楼](../modules/buildings/e-01/)为例，点进去会看到以下文件。

| 文件 | 用途 | 什么时候动它 |
|---|---|---|
| source.blend | 用 Blender 打开的原模型 | 改门窗、外墙或楼体 |
| module.json | 模块编号、范围和资源清单 | 核对归属，改资源引用时更新 |
| shell.bin.gz | 给浏览器加载的模型包 | 改完原模型后按[共建指南](../CONTRIBUTING.md)重新导出 |
| 修改记录.md | 这栋楼过去改过什么 | 开工前查重，完工后记录依据 |

## 想找其他文件

| 中文用途 | 位置 | 里面有什么 |
|---|---|---|
| 校园模型 | [modules](../modules/) | buildings 是建筑，areas 是片区，site 是道路、绿化等公共场地，interiors 是室内，_shared 是共用材质 |
| 地图与贴图 | [assets](../assets/) | 校园地图、地点标签、路面和墙面纹理 |
| 漫游程序 | [src](../src/) | main.js 控制场景，marks.js 管标记，sound.js 管声音，page.html 是页面模板 |
| 导出和打包 | [tools](../tools/) | export_module.py 导出模型，pack.py 打包漫游文件 |
| 浏览器运行文件 | [dist](../dist/) 和 [index.html](../index.html) | 网页版依赖其他目录，单独下载 index.html 无法漫游 |
| 共建资料 | [docs](./) | [规则](RULES.md)、[取证方法](REALITY.md)、[历史脚本](patches/)。旧脚本已合入模型，无需重跑 |
| 素材来源 | [CREDITS.md](../CREDITS.md) | 模型、贴图与地图的出处及使用许可 |
| 反馈表单 | [.github](../.github/) | 报错、认领、扩区和提交修改时使用的模板 |
