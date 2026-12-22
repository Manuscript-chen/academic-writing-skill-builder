---
name: academic-writing-skill-builder
description: >-
  Observe reference exemplars of any format-constrained academic or technical
  writing genre (期刊论文、综述论文、学位论文、课题申报书、论证活页、开题报告、
  实验报告或技术白皮书) and build, refactor, or benchmark a modular,
  non-polluting writing and diagramming Agent Skill via block-by-block dissection
  and blind reconstruction testing. Use when creating a new writing skill from
  exemplar papers, reverse-engineering genre conventions and figures, auditing a
  writing skill for context pollution, or benchmarking a writing skill against
  exemplar documents.
---

# 学术与技术写作类 Skill 通用观察、构建与进化指南

本指南用来教 AI 代理**认真观察优秀范文、自己归纳写作和画图规律，并通过独立写稿测试和挑错持续改进**，从而为任意有格式要求的学术或技术文体构建专属的写作与制图 Skill。全套设计分为两部分：**所有子 Skill 必须继承的 17 条跨文体通用底线**（含 6 类写稿与配图思考方法），以及**必须靠现场观察范文自主判断的 4 类文体专属内容**。

## 两个时期与三处固定记录位置

整个工作严格分成**建 Skill 期**（本指南的五个阶段）和**写稿执行期**（写进子 Skill，供日后实际写论文或做盲测时执行）。全部书面记录只存放在下面三个固定位置——**两份留在子 Skill 目录里，一套留在每次写稿或盲测新建的论文工程目录里**：

| 所属时期 | 固定存放位置 | 放在哪个目录 | 记录什么内容 |
| :--- | :--- | :--- | :--- |
| 建 Skill 阶段一、二 | `references/observation-notes.md` | 子 Skill 目录 | 样本分组、逐页板块统计、三档规则判断、各板块与范图观察笔记 |
| 建 Skill 阶段三至五 | `references/validation-record.md` | 子 Skill 目录 | 17 条底线核对表、脚本例外审查表、测试脚本结果、独立审稿问题与重画记录 |
| 写稿执行期与盲测期 | `drafts/`（三份画前确认文档、`refs/` 外部图与确认单、`visual_audit_log.md`） | 论文或报告工程目录 | 结构参考选型文档、图像参考选型文档、每张图纯逻辑文本与文字转空间对照表、用户选型确认单、画后自查记录 |

## 文档索引（按阶段按需读取）

每条核心概念和标准只在对应的文档里完整说明一次，其余地方只做指引，不反复复制：
- **思考问题清单（两部共 37 问：分清哪些教给子 Skill、哪些只留母体）**：[00-metacognitive-questions.md](./references/00-metacognitive-questions.md)
- **阶段一与二：样本分组、无目录统计板块、三档规则判断与深层文本观察**：[01-sample-triage-and-block-dissection.md](./references/01-sample-triage-and-block-dissection.md)
- **阶段二（范图观察与表格六要点）以及写稿时的配图与可编辑文件标准**：[02-diagram-reverse-engineering.md](./references/02-diagram-reverse-engineering.md)
- **阶段三与四：子 Skill 目录结构、17 条通用底线、4 类文体项与防污染检查**：[03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md)
- **阶段五：故意造错测脚本、独立环境盲测、高、中、低缺陷标准与返工复核**：[04-blind-reconstruction-testing.md](./references/04-blind-reconstruction-testing.md)
- **自动检查工具（检查文档、模板、Python 脚本及子检查脚本是否完整）**：[audit_skill_purity.py](./scripts/audit_skill_purity.py)

## 必须停下来请用户确认的四个节点

到达以下四个节点时，必须立刻停下来，把指定材料交给用户看，收到明确同意后再往下做：

| 什么时候停 | 所属时期 | 交给用户看什么 | 什么情况可以继续 |
| :--- | :--- | :--- | :--- |
| 阶段一结束时 | 建 Skill 期 | 样本盘点与适用范围、逐页板块统计与三档规则表 | 用户确认主参考文体、覆盖范围和板块分工 |
| 阶段二每拆完一个板块 | 建 Skill 期 | 这一板块的文本和范图观察结论（用平白中文汇报） | 用户确认观察准确，没有把单篇习惯当成通则 |
| 阶段五审稿结束后 | 建 Skill 期 | 独立审稿找出的问题、代表性原句与核心配图对比、修改建议 | 用户抽看并确认通用改法、驳回只迎合单篇的微调 |
| 准备画自制图前（物理拆成两步） | 写稿执行期 | 三份画前文档：`01_structure_reference_gallery.md`（结构参考，每张图正下方附检索与选入理由）、`02_visual_reference_gallery.md`（图像参考，每张图正下方附选入理由）、`03_figure_logic_and_spatial_plan.md`（每张图纯逻辑文本 + 文字逻辑转空间逻辑对照表）及一行快速回复格式 | 本回合立刻结束、绝不擅自代选或先跑绘图脚本；收到用户回复记入 `drafts/refs/user_selection.md` 后，严格按用户选中原图的骨架与画法把对应板块做出来（仅本轮明确免选或无人盲测可跳过停顿，但三份文档仍须生成） |

## 构建 Skill 的五个阶段

严格按顺序推进，当前阶段没有达到要求前，不进入下一阶段。

### 阶段一：整理样本、逐页统计板块与判断规则松紧
阅读 [01-sample-triage-and-block-dissection.md](./references/01-sample-triage-and-block-dissection.md) 第一节：
1. 核对全部范文的文体、来源和真实页码顺序，与用户确认主参考文体与适用范围（缺少真实范文的子类目直接说明不在覆盖范围内），先把不参与观察的独立测试样本单独划出来（含同类主题回归样本和跨领域新主题样本）。
2. 不靠目录，逐页按内容功能统计每个板块的出现篇数、独立成章还是并入相邻章节以及篇幅分布；按“官方明文规定优先、范文集中程度次之”的原则，把各项规律分成硬性要求、常见参考范围和自由发挥空间三档。
- **本阶段完成标准**：在子 Skill 目录保存 `references/observation-notes.md` 第一、二节，经用户确认后进入阶段二。

### 阶段二：逐板块深入观察文章与范图（一次只拆一个板块）
阅读 [00-metacognitive-questions.md](./references/00-metacognitive-questions.md)、[01-sample-triage-and-block-dissection.md](./references/01-sample-triage-and-block-dissection.md) 第二节与 [02-diagram-reverse-engineering.md](./references/02-diagram-reverse-engineering.md) 第一部分：
1. **深入观察文字**：先看这一板块想让评审相信什么、每句话怎么推进、优秀范文刻意省掉了什么不写、不同写法怎么按条件选择；再看语体、标点、上下标和图文衔接等细节，并去掉年份和具体研究对象名词，检验换到陌生主题后是否依然成立。
2. **逐页看图与归纳表格规律**：把全部观察范文的含图页面转成图片逐张查看，绝不只抽纯文字跳过看图；统计各类图源占比，观察优秀范图如何围绕研究对象自然统一画面或保持干净克制，并按六个要点总结该文体的表格习惯。
3. **逐块确认并记笔记**：每拆完一个板块，用平白中文向用户汇报并确认，然后记进 `references/observation-notes.md`（这一阶段只沉淀观察笔记，不提前创建子 Skill 的正式规则文件）。
- **本阶段完成标准**：全部目标板块与范图观察都已写入 `references/observation-notes.md` 并获用户确认。

### 阶段三：拆分目录、落实 17 条通用底线与编写脚本
阅读 [03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md) 第一至三节与 [02-diagram-reverse-engineering.md](./references/02-diagram-reverse-engineering.md) 第二部分：
1. 依据确认后的 `references/observation-notes.md`，把“全篇通用规则”和“单板块专属规则”分开存放，搭建子 Skill 目录，把观察得出的 4 类文体专属规律按三档写入对应文档。
2. 把 [03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md) 第二节全部 **17 条跨文体通用底线**（含 6 类写稿期思考方法的继承，并把母体 5 类建构评测思考留在母体）落实到子 Skill 的主流程、参考文档和检查脚本里，确保文档里说由脚本检查的每一项都在 `scripts/` 里真实实现。
3. 子 Skill 自带的规范检查脚本直接复用或增强 [audit_skill_purity.py](./scripts/audit_skill_purity.py)，不能删减母体已有的检查项目。
- **本阶段完成标准**：在子 Skill 目录填好 `references/validation-record.md` 第一节，17 条底线逐项落实。

### 阶段四：逐行检查防污染与审查脚本例外
阅读 [03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md) 第四节：
1. 对照目标文体的语言习惯，逐行通读全部子 Skill 文档，直接正面说明该怎么做，清除生造词、空洞套话、生硬缩写、大段反面禁用词表以及单篇残留。
2. 运行 `python scripts/audit_skill_purity.py <target_skill_dir>`，把全部 Markdown 文档、排版模板、Python 脚本以及子 Skill 自带检查脚本的完整度检查一遍；再按明确边界逐条核查全部检查脚本里放宽或跳过门槛的代码。
- **本阶段完成标准**：检查脚本零报错，在 `references/validation-record.md` 第二节填好脚本例外审查表（保留的每一条都能举出不加就会误判的真实合法样本）。

### 阶段五：造错测脚本、隔离盲测、独立审稿返工与诚实记录
阅读 [04-blind-reconstruction-testing.md](./references/04-blind-reconstruction-testing.md)：
1. 先故意构造违规和试图绕过检查的最小测试样例，验证全部检查脚本都能直接报错拦住；有任何一项没拦住，先修脚本重测。
2. 按“提炼角色整理事实包 → 写作角色在完全独立的新会话或新子代理里无暗示重写 → 独立审稿角色（条件允许时换不同模型）按高、中、低三级标准找错并执行双门审图 → 人工抽检”完成检验。
3. 只要查出高级别问题，就必须先改规则和脚本，再切实重画问题配图或重写问题章节，重新交由独立审稿复核，直到高级别问题清零；在 `references/validation-record.md` 第三节分两栏如实记下自动脚本结果与独立审稿找出的全部问题，直到跨领域新样本稳定达标。
- **本阶段完成标准**：造错测试全拦住、高级别问题经返工复核清零、跨领域新样本独立复核达标，三处固定记录文件完整真实。
