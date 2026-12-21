# 天线研究图谱 · 固定入口与维护说明

**[打开五篇综述导读](https://stellayuan718.github.io/#surveys)** · [图谱首页](https://stellayuan718.github.io/) · [全部文献](https://stellayuan718.github.io/#reviews) · [综述分期](https://stellayuan718.github.io/#periods) · [进展时间线](https://stellayuan718.github.io/#timeline) · [研究计划](https://stellayuan718.github.io/#plans)

## 阅读与保存

手机或电脑浏览器直接打开上面的链接，建议收藏「综述导读」。无需登录或启动开发环境。点击「打开综述原文」前往出版社，全文权限取决于出版社。展开「章节笔记与研究建议」可查看证据、原文章节和拟开展的实验。

| 综述 | 建议先读 |
|---|---|
| [Lau 等，特征模理论与馈电](https://doi.org/10.1109/MAP.2022.3145719) | 第 III 节，馈电对模式的影响 |
| [Čapek 与 Schab，模态计算与跟踪](https://doi.org/10.1109/MAP.2021.3127527) | 第 IV、V 节，收敛和跨频配对 |
| [Sheriff 等，共享辐射体 MIMO](https://doi.org/10.3390/s23020747) | 第 2、4.1 节，隔离与双端口实例 |
| [Gajbhiye 等，AI 天线设计](https://doi.org/10.1007/s44291-025-00084-9) | 第 2、3 节，预测与优化方法 |
| [Wiecha 等，光子学逆向设计与知识发现](https://doi.org/10.1364/PRJ.415960) | 图 6，跨领域方法借鉴 |

网页编辑只保存到当前浏览器。换设备或载入新版前，先用「项目」菜单导出 JSON 备份。若仍看到旧内容，刷新网页后选择「项目 → 载入线上版本」，该操作会替换浏览器中的项目。可随时[下载公开数据](https://stellayuan718.github.io/antenna_atlas.json)。

## 维护与发布

[站点源码](https://github.com/stellayuan718/stellayuan718.github.io) 使用 GitHub Pages，发布源为 atlas-source 分支根目录。只提交可公开的资料。日常阅读无需执行以下命令。

1. 在维护仓库运行 `git pull --ff-only`。以 `antenna_atlas.json` 为数据源。若用网页编辑，先比对导出的 JSON，合并最新线上数据，保留已有 ID。
2. 新增综述时在文献摘要开头写「综述 · 」，以便导读页自动收录。补充 authors、year、url，在 mappings 关联分类和章节。原始研究单独记录，里程碑按原始成果年份去重，研究设想放入 plans。
3. 运行 `python3 sync_atlas.py` 同步内嵌数据，再用浏览器打开 index.html#surveys 检查导读、证据和各视图。检查 `git diff`，避免发布个人笔记或凭据。
4. 运行 `git add index.html antenna_atlas.json`、`git commit -m "Update research atlas"`、`git push origin atlas-source`。若修改了说明或脚本也需单独加入提交。
5. 等待 [Pages 构建](https://github.com/stellayuan718/stellayuan718.github.io/actions) 完成，再用无痕窗口检查固定入口和下载数据。浏览器中曾保存的修改不会自动合并进公开版本。

界面基于 Zoey 的 [Research Atlas 源码](https://github.com/Zoey-lovereading/research-atlas)，数据采用 review-chronology 格式。
