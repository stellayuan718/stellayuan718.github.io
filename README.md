# AI 辅助天线机理分析与生成

[启动或恢复私人图谱环境](https://codespaces.new/stellayuan718/stellayuan718.github.io/tree/atlas-source?quickstart=1) · [重新打开已有环境](https://github.com/codespaces) · [下载项目 JSON](antenna_atlas.json)

仅供 stellayuan718 本人使用。保持仓库私有，关闭 Pages。启动后在 Ports 面板确认 8765 的可见性为 Private，点击地球图标打开图谱。请勿公开端口或共享环境。闲置后环境会停止，重新启动即可。

网页编辑保存在当前浏览器。更新前请导出自己的修改，再从项目菜单载入线上版本。发布时请同步更新 index.html 内嵌的项目数据和 antenna_atlas.json。

交互界面基于 Zoey 的 [Research Atlas 源码](https://github.com/Zoey-lovereading/research-atlas)，研究数据按 review-chronology 格式整理。

## 已有环境无法打开时

在 Codespaces 终端执行以下命令。脚本会检测图谱首页，按需启动服务并输出私人访问链接。更新仓库不会自动更新已经打开的环境。

```bash
git pull --ff-only && bash .devcontainer/start.sh
```

若网页编辑器拦截弹窗，请直接点击终端输出的链接。使用创建该环境的 GitHub 账号登录。
