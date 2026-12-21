# 天线电磁机理与性能边界 · 论文研究总纲

2026-12-21 · 候选题目和研究设计，尚无实验结论

[按论文阶段阅读](https://stellayuan718.github.io/#thesis) · [按综述证据阅读](https://stellayuan718.github.io/#surveys) · [前沿专题](https://stellayuan718.github.io/#pareto) · [原始版本存档](https://github.com/stellayuan718/stellayuan718.github.io/tree/atlas-five-reviews-v1)

## 两个候选题目

### 一　人工智能驱动的天线电磁机理发现与多目标性能边界拓展研究

*AI-Driven Discovery of Antenna Electromagnetic Mechanisms and Expansion of Multi-Objective Performance Frontiers*

作为研究总纲。使用“发现”需要超出已有模式识别，提出可证伪的结构与电磁响应关系，证明它在未见结构上预测了新的干预结果，并与已有理论或已知经验对照。

### 二　人工智能辅助的天线电磁机理解析与帕累托前沿拓展研究

*AI-Assisted Analysis of Antenna Electromagnetic Mechanisms and Pareto Front Expansion*

作为偏重工程验证的备选。若主要贡献是自动解析已知模式、建立结构与谐振的可验证联系，并获得新的非支配设计，采用这一表述。若只节省仿真预算而没有改善已知前沿，定稿时将“拓展”调整为“高效逼近”。

## 核心问题与研究闭环

在相同材料、馈电、安装区域和计算预算下，电流与模态信息能否帮助模型提出比单纯频谱条件更好的性能权衡？前沿上出现的新结构能否反过来揭示此前未识别的工作机理？

**仿真与物理增强学习 → 机理解析与发现 → 机理引导生成 → 已知前沿拓展 → 极端结构反演 → 返回机理验证。**

| 阶段 | 对照设计与评估 | 进入下一阶段的证据 |
|---|---|---|
| [一　电磁响应学习](https://stellayuan718.github.io/#thesis-1) | 按母拓扑划分，比较纯几何、复电流辅助监督、打乱电流标签。统一参考面、相位、基板和网格。 | 在留出结构上检验场与辐射响应误差，记录标签和推理成本。 |
| [二　机理解析与发现](https://stellayuan718.github.io/#thesis-2) | 同一贴片换探针，固定馈电改槽长。先预测模态权重、主电流路径和频移，再独立全波求解。 | 区分输入匹配谷、输入电抗过零与特征值过零。对近简并模式使用子空间比较。 |
| [三　机理引导生成](https://stellayuan718.github.io/#thesis-3) | 固定采样数，比较频谱、复场、显式模态条件。检查最小线宽、连通性和馈电约束。 | 新几何需通过全波验证和相同局部干预。记录机理保持率与去重后的合格拓扑数。 |
| [四　前沿拓展](https://stellayuan718.github.io/#thesis-4) | 统一初始样本、评价预算与可行域，对比 NSGA-II、MOEA/D、代理优化、无机理生成和机理引导生成。 | 保留新解、最近基线解、复算误差、逐次累积成本与多次独立试验结果。 |
| [五　极端结构反演](https://stellayuan718.github.io/#thesis-5) | 取前沿两端、不同归一化下稳定的拐点、性能相近的异构对，做局部交换和正负扰动。 | 排查采样稀疏、模态换序和网格误差。将新假设交给阶段二，在未见拓扑上盲测。 |

## 第一轮前沿实验的建议口径

建议以受限空间内的多模辐射结构为对象。先以 U 槽贴片验证机理，再用寄生耦合贴片做跨结构盲测，印刷单极子或 PIFA 用于检验地板回流。现有 12×12 像素天线作为编码对照。详见[研究对象与实验路线](https://stellayuan718.github.io/#objects)。以下为建议协议，目标对、频段、种子数、预算和误差容限均需在运行前冻结。

1. **目标示例**　最大化目标频点所在的连续 −10 dB 分数带宽和固定目标频带内的最低辐射效率。带宽分母取预定目标频率。预先约定目标频点不匹配时的可行性规则。固定频带评价效率，避免各方案自行挑选频点。若缺少效率数据，先补充全波导出。仅有 S₁₁ 无法计算辐射效率。固定外框时金属填充率也不等于安装尺寸。
2. **基线档案**　冻结同约束下所有可复算的历史设计。等预算方法从同一初始集起跑，另报离线数据、失败求解、细网格校验和训练成本。代理预测只用于提案。所有用于宣称前沿拓展的解均需一致的高保真复核。
3. **两种增益**　令 B 为基线档案，N 为新方法得到的可行集。单独比较每种方法的 HV 随预算的变化，再算 ΔHV = HV(B ∪ N) − HV(B)。联合增益始终非负，不能凭它推断算法整体优越。先固定目标方向、共享归一化区间与同一较差参考点，另做参考点敏感性分析。报告重复试验中位数和离散范围。若使用 IGD+，注明参考集构造及覆盖偏差。
4. **逐点检查**　保存新增解对基线的支配关系、最近邻、几何和复场。加密网格和扫频，检查差异是否超过数值与制造误差。若改进仅来自放宽尺寸、材料或端口约束，单列设计域扩展实验。
5. **结论边界**　更少全波调用达到相同质量支持效率提升。等性能新拓扑支持多样性提升。固定条件下可重复的非支配新权衡支持已知前沿拓展。电流优化给出的理论界限必须匹配电尺寸、损耗和调谐假设，不能用多谐振匹配带宽直接替代 Q。

## 帕累托专题文献

按期刊卷期年或会议年排列。[专题研读](PARETO.md)已按四篇全文整理章节与引文。Koziel 等指出解集不连通可能导致逐点搜索失效。Shang 等在 §VII-C 引用 Tanabe 与 Ishibuchi 的多解综述 [140]。建议保留独立的性能档案与机理对照组，用 Chugh 等讨论的代理更新策略安排全波复算。表中“书目匹配”表示在专题综述的参考文献中核对到该 DOI；“独立补查”不推断引文关系。四篇综述的侧重点为天线工程、昂贵评估、指标和等性能多解。最后一项的 multimodal 描述决策空间中的不同解族，与电磁特征模含义不同。

| 专题 | 综述 | 读完要解决的问题 |
|---|---|---|
| 1 | [Recent advances in rapid multiobjective optimization of expensive simulation models in microwave and antenna engineering by Pareto front exploration](https://doi.org/10.1002/mmce.21190) · Koziel、Bekasiewicz，2018 | 全波昂贵，怎样沿着已有前沿继续找解？ 沿前沿逐点推进，用不同保真度的电磁模型、响应修正与空间映射压低搜索成本。 |
| 2 | [A survey on handling computationally expensive multiobjective optimization problems with evolutionary algorithms](https://doi.org/10.1007/s00500-017-2965-0) · Chugh、Sindhya、Hakanen、Miettinen，2019 | 怎样把有限仿真预算用在最有信息的结构上？ 先固定真实评估预算，再比较近似模型怎样参与进化搜索。算法数量不能说明某类方法更优。 |
| 3 | [A Survey on the Hypervolume Indicator in Evolutionary Multiobjective Optimization](https://doi.org/10.1109/tevc.2020.3013290) · Shang、Ishibuchi、He、Pang，2021 | 一个更大的超体积能说明什么？ HV 衡量有限非支配集相对参考点支配的体积，既能评分，也可用于选择下一个候选。 |
| 4 | [A Review of Evolutionary Multimodal Multiobjective Optimization](https://doi.org/10.1109/tevc.2019.2909744) · Tanabe、Ishibuchi，2020 | 性能几乎相同的两个设计是否都值得保留？ 保留决策空间的多个等效解族，为约束变更或二次选择留下余地。 |

### 十篇原始研究

| 年份 | 论文与研究价值 | 归属 |
|---|---|---|
| 2002 | [A fast and elitist multiobjective genetic algorithm: NSGA-II](https://doi.org/10.1109/4235.996017) · Deb、Pratap、Agarwal、Meyarivan。利用非支配分层、拥挤距离和精英保留维持权衡解集。 | 书目匹配专题 2、3、4 |
| 2007 | [MOEA/D: A Multiobjective Evolutionary Algorithm Based on Decomposition](https://doi.org/10.1109/tevc.2007.892759) · Qingfu Zhang、Hui Li。将多目标任务分成邻域协作的标量子问题。 | 书目匹配专题 2、3、4 |
| 2016 | [Rapid Multiobjective Antenna Design Using Point-By-Point Pareto Set Identification and Local Surrogate Models](https://doi.org/10.1109/tap.2016.2550034) · Koziel、Bekasiewicz。结合逐点帕累托集识别和局部代理探索折中解。 | 书目匹配专题 1 |
| 2018 | [Domain segmentation for low‐cost surrogate‐assisted multi‐objective design optimisation of antennas](https://doi.org/10.1049/iet-map.2017.0635) · Koziel、Bekasiewicz。先通过单目标解收缩范围，再将邻接子域分别建模。原文以两种天线展示，并报告实验验证。 | 独立补查 |
| 2018 | [Multi‐fidelity EM simulations and constrained surrogate modelling for low‐cost multi‐objective design optimisation of antennas](https://doi.org/10.1049/iet-map.2018.5184) · Koziel、Sigurðsson。用极端设计和反映前沿曲率的附加设计限定建模范围，以三目标超宽带单极子为例。 | 独立补查 |
| 2018 | [How to Specify a Reference Point in Hypervolume Calculation for Fair Performance Comparison](https://doi.org/10.1162/evco_a_00226) · Ishibuchi、Imada、Setoguchi、Nojima。研究参考点选取如何影响不同近似集的比较。 | 书目匹配专题 3 |
| 2019 | [Tradeoff Between Antenna Efficiency and Q-Factor](https://doi.org/10.1109/tap.2019.2891448) · Gustafsson、Capek、Schab。在指定小天线问题中，以电流优化研究辐射效率与 Q 的权衡。 | 独立补查 |
| 2021 | [Parallel Bayesian Optimization of Multiple Noisy Objectives with Expected Hypervolume Improvement](https://proceedings.neurips.cc/paper/2021/hash/11704817e347269b7254e744b5e22dac-Abstract.html) · S. Daulton、M. Balandat、E. Bakshy。考虑当前前沿的不确定性，按期望超体积改进选择并行评估点。 | 独立补查 |
| 2022 | [Pareto Set Learning for Expensive Multi-Objective Optimization](https://proceedings.neurips.cc/paper_files/paper/2022/hash/7a583691ccfcf8945ab714b677ccbf0b-Abstract.html) · X. Lin、Z. Yang、X. Zhang、Q. Zhang。在昂贵多目标优化中学习从偏好到近似帕累托解的模型。 | 独立补查 |
| 2024 | [Performance-constrained multi-objective optimization of antennas for miniaturization design](https://doi.org/10.1038/s41598-024-72710-7) · Yang、Wang、Peng。以多端口网络构建低成本物理模型，把尺寸与回波损耗纳入受约束天线设计。 | 独立补查 |

## 图谱维护约定

A–E 保存原有综述分类，F 是新增专题。五个阶段只引用文献 ID，允许同一篇论文支持多个阶段。新增资料时区分原始论文、综述转述和课题设想；只将已经核验的结果放入进展时间线。保留旧记录和固定入口。
