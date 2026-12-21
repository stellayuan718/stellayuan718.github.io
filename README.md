# 天线研究图谱 · 固定入口与维护说明

**[论文研究总纲](THESIS.md)** · [论文主线](https://stellayuan718.github.io/#thesis) · [帕累托专题](https://stellayuan718.github.io/#pareto) · [原有五篇对读](https://stellayuan718.github.io/#surveys)

**[打开五篇综述导读](https://stellayuan718.github.io/#surveys)** · [图谱首页](https://stellayuan718.github.io/) · [全部文献](https://stellayuan718.github.io/#reviews) · [综述分期](https://stellayuan718.github.io/#periods) · [进展时间线](https://stellayuan718.github.io/#timeline) · [研究计划](https://stellayuan718.github.io/#plans)

**[跨综述关联](https://stellayuan718.github.io/#connections)** · [分类图](https://stellayuan718.github.io/#overview)

## 阅读与保存

首页按论文阶段展示。选择「综述导读」，点击 A–E 切换主读综述。每页包括全文入口、章节、代表论文、局限与拟验证实验。「跨综述关联」区分两处共同引用的原始成果与本项目建议建立的方法联系。早期五篇保留在导读页底部的补充阅读中。无需登录。

| 方向 | 主读综述与出版页 | 重点章节 |
|---|---|---|
| [A · AI 天线设计](https://stellayuan718.github.io/#surveys-A) | [A review on machine learning and deep learning for various antenna design applications](https://doi.org/10.1016/j.heliyon.2022.e09317) | §2 卫星及织物、§3 |
| [B · AI 计算电磁学](https://stellayuan718.github.io/#surveys-B) | [Advancements in Physics-Informed Neural Networks for Solving Maxwell’s Equations: A Systematic Literature Review](https://doi.org/10.3390/electronics15112424) | §3–5，图 7–11、表 5 |
| [C · 特征模与谐振机理](https://stellayuan718.github.io/#surveys-C) | [A Review of Antenna Analysis Using Characteristic Modes](https://doi.org/10.1109/ACCESS.2021.3095422) | §III–V，图 25、61、81 |
| [D · 电磁可解释性与知识发现](https://stellayuan718.github.io/#surveys-D) | [Inverse Design in Nanophotonics via Representation Learning](https://doi.org/10.1002/adom.202502062) | 作者稿 v2 §2–5，图 2–4 |
| [E · 生成式电磁逆向设计](https://stellayuan718.github.io/#surveys-E) | [Recent advances in the inverse design of silicon photonic devices and related platforms using deep generative models](https://doi.org/10.7717/peerj-cs.2895) | AE、GAN、RL、实验验证与讨论 |

旧版本地草稿继续保留，可通过「项目」菜单分别导出。合并修改前请先备份，避免直接覆盖。新版本的网页编辑只保存到当前浏览器。换设备或载入新版前，先用「项目」菜单导出 JSON 备份。若仍看到旧内容，刷新网页后选择「项目 → 载入线上版本」，该操作会替换浏览器中的项目。可随时[下载公开数据](https://stellayuan718.github.io/antenna_atlas.json)。

## 维护与发布

保留 A–E 的所有 ID。F1–F5 是专题分类，pf0–pf3 对应专题综述，phase1–phase5 通过 reviewIds 关联已有文献。新增研究同时更新 THESIS.md。初版见 [Git 标签 atlas-five-reviews-v1](https://github.com/stellayuan718/stellayuan718.github.io/tree/atlas-five-reviews-v1)。

[站点源码](https://github.com/stellayuan718/stellayuan718.github.io) 使用 GitHub Pages，发布源为 atlas-source 分支根目录。只提交可公开的资料。日常阅读无需执行以下命令。

1. 在维护仓库运行 `git pull --ff-only`。以 `antenna_atlas.json` 为数据源。若用网页编辑，先比对导出的 JSON，合并最新线上数据，保留已有 ID。
2. 新增综述时在文献摘要开头写「综述 · 」，以便补充阅读自动收录。主读使用 readA 至 readE，配套同字母分类，全文映射的 observation 存放开放全文 URL。代表性成果的 reviewIds 先列原始论文，再列实际引用它的主读综述，sourceLocator 记录各篇位置。所有 link 开头的计划用于跨综述关联。补充 authors、year、url，在 mappings 关联分类和章节。原始研究单独记录，里程碑按原始成果年份去重，研究设想放入 plans。
3. 运行 `python3 sync_atlas.py` 同步内嵌数据，再用浏览器打开 index.html#surveys 检查导读、证据和各视图。检查 `git diff`，避免发布个人笔记或凭据。
4. 运行 `git add index.html antenna_atlas.json`、`git commit -m "Update research atlas"`、`git push origin atlas-source`。若修改了说明或脚本也需单独加入提交。
5. 等待 [Pages 构建](https://github.com/stellayuan718/stellayuan718.github.io/actions) 完成，再用无痕窗口检查固定入口和下载数据。浏览器中曾保存的修改不会自动合并进公开版本。

界面基于 Zoey 的 [Research Atlas 源码](https://github.com/Zoey-lovereading/research-atlas)，数据采用 review-chronology 格式。

## 研究对象与专题研读

[研究对象](https://stellayuan718.github.io/#objects) · [前沿追踪](https://stellayuan718.github.io/#front-1) · [仿真预算](https://stellayuan718.github.io/#front-2) · [超体积](https://stellayuan718.github.io/#front-3) · [等性能多解](https://stellayuan718.github.io/#front-4)

在网站仓库修改 PARETO.md，保留研究对象和四篇综述共五个二级标题，运行 `python3 sync_atlas.py` 后连同 index.html 一起发布。专题研读独立于浏览器内的个人编辑和项目导出。同步更新本地固定文档。
