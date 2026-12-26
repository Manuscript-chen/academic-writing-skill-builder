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

本指南用于教 AI 代理**观察优秀范文、归纳写作与制图规律，并通过独立盲测和审稿持续改进**，为任意有格式要求的学术或技术文体构建模块化、低冗余的写作与制图 Skill。全套设计分为两部分：**子 Skill 必须继承的 17 条跨文体通用底线**（含 6 类写稿思考、正向视觉文法与 SciFigureStudio 四步协同协议），以及**靠现场观察范文自主归纳的 4 类文体专属内容**。

## 两个时期与三处固定记录位置

工作严格分成**建 Skill 期**（本指南五个阶段）与**写稿执行期**（写入子 Skill 供实际写稿或盲测执行），书面记录存放在三处固定位置：

| 所属时期 | 固定存放位置 | 放在哪个目录 | 记录什么内容 |
| :--- | :--- | :--- | :--- |
| 建 Skill 阶段一、二 | `references/observation-notes.md` | 子 Skill 目录 | 样本分组、逐页板块统计、三档规则判断、各板块与范图观察笔记 |
| 建 Skill 阶段三至五 | `references/validation-record.md` | 子 Skill 目录 | 17 条底线核对表、脚本例外审查表、测试脚本结果、独立审稿与返工记录 |
| 写稿执行期与盲测期 | `drafts/`（三份画前文档、`refs/` 与确认单、`visual_audit_log.md`） | 论文或报告工程目录 | 候选框架与结构参考、按框架检索的素材清单、显性层级计划与空间转化表、统一素材 JSON 确认单、画后删减与自查记录 |

## 文档索引（按阶段按需读取）

每条核心标准只在主文档讲透一次，子 Skill 常驻核心文件严格控长（`SKILL.md ≤ 6,000` 字符，配图常驻核心 `≤ 4,000` 字符），细节按需拆分子参考文档：
- **思考问题清单（两部共 37 问：分清教给子 Skill 与留于母体）**：[00-metacognitive-questions.md](./references/00-metacognitive-questions.md)
- **阶段一与二：样本分组、无目录统计板块、三档规则与深层文本观察**：[01-sample-triage-and-block-dissection.md](./references/01-sample-triage-and-block-dissection.md)
- **阶段二（范图观察与表格六要点）与写稿期正向视觉文法、SciFigureStudio 四步协同及可编辑标准**：[02-diagram-reverse-engineering.md](./references/02-diagram-reverse-engineering.md)
- **阶段三与四：子 Skill 目录结构、17 条通用底线、4 类文体项与防污染检查**：[03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md)
- **阶段五：造错测脚本、独立环境盲测、三级缺陷标准与返工复核**：[04-blind-reconstruction-testing.md](./references/04-blind-reconstruction-testing.md)
- **自动检查工具（检查文档、模板、Python 脚本与子审计脚本强度）**：[audit_skill_purity.py](./scripts/audit_skill_purity.py)

## 必须停下来请用户确认的四个节点

| 什么时候停 | 所属时期 | 交给用户看什么 | 什么情况可以继续 |
| :--- | :--- | :--- | :--- |
| 阶段一结束时 | 建 Skill 期 | 样本盘点与适用范围、逐页板块统计与三档规则表 | 用户确认主参考文体、覆盖范围与板块分工 |
| 阶段二每拆完一个板块 | 建 Skill 期 | 本板块文本与范图观察结论（平白中文汇报） | 用户确认观察准确，未把单篇习惯当通则 |
| 阶段五审稿结束后 | 建 Skill 期 | 独立审稿问题、原句与配图对比、通用修改建议 | 用户确认通用改法、驳回单篇特例微调 |
| 准备画自制图前（物理拆成两步） | 写稿执行期 | SciFigureStudio 第一二步产物：`01_structure_reference_gallery.md`（1 至 3 套候选视觉框架与结构参考）、`02_visual_reference_gallery.md`（按框架检索的分类素材清单，每张新建核心图至少 4 张）、`03_figure_logic_and_spatial_plan.md`（纯逻辑、空间转化表与主次辅层级计划），配合工作台选型 | 本回合立刻结束、绝不代选或先跑绘图脚本；将用户确认项按统一素材 JSON 写入 `drafts/refs/user_selection.md` 后导入对应单风格包绘制（仅明确免选或无人盲测可跳过停顿，文档与确认单仍须完整生成） |

## 构建 Skill 的五个阶段

严格按顺序推进，当前阶段验收未达成前不进入下一阶段。

### 阶段一：整理样本、逐页统计板块与判断规则松紧
阅读 [01-sample-triage-and-block-dissection.md](./references/01-sample-triage-and-block-dissection.md) 第一节：
1. 核对范文文体、来源与页码顺序，确认适用范围并划出独立测试样本（同类回归与跨领域新主题）。
2. 不靠目录，逐页统计各板块出现率、合并方式与篇幅分布，按“官方规定优先、范文集中度次之”划分硬性要求、常见参考范围与自由发挥空间三档。
- **完成标准**：在子 Skill 目录保存 `references/observation-notes.md` 第一、二节并获用户确认。

### 阶段二：逐板块深入观察文章与范图（一次只拆一个板块）
阅读 [00-metacognitive-questions.md](./references/00-metacognitive-questions.md)、[01-sample-triage-and-block-dissection.md](./references/01-sample-triage-and-block-dissection.md) 第二节与 [02-diagram-reverse-engineering.md](./references/02-diagram-reverse-engineering.md) 第一部分：
1. **深入观察文字**：分析论证目的、逐句信息推进、刻意省略项、多写法选用条件与排版细节，擦去专有名词验证通用性。
2. **逐页看图与表格归纳**：先做无损图转纯逻辑翻译，再分析作者如何运用五种非嵌套包含方式、微尺度清晰度、色彩语义绑定与留白分组，并按六要点归纳表格习惯。
3. **逐块确认并记笔记**：每拆完一个板块汇报确认后记入 `references/observation-notes.md`。
- **完成标准**：全部目标板块与范图观察写入 `references/observation-notes.md` 并获确认。

### 阶段三：拆分目录、落实正向文法与 17 条底线及编写脚本
阅读 [03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md) 第一至三节与 [02-diagram-reverse-engineering.md](./references/02-diagram-reverse-engineering.md) 第二部分：
1. 严格拆分常驻核心与按需子文档（子 Skill `SKILL.md ≤ 6,000` 字符、`global-figure-rules.md` 核心部分 `≤ 4,000` 字符、工艺与交付细则拆入 `figure-craft-and-delivery.md`），用正向设计文法替代负向禁令墙，并打通 SciFigureStudio 四步协同协议与对应单风格包（`mcm`、`cumcm`、`nsfc`、`nature_science`）。
2. 将 17 条通用底线与 4 类文体规律落实到文档和 `scripts/`，保证宣称检查项全部代码化。
3. 子 Skill 复用或增强 [audit_skill_purity.py](./scripts/audit_skill_purity.py)，不削弱母体检查项。
- **完成标准**：填好 `references/validation-record.md` 第一节，17 条底线逐项落实。

### 阶段四：逐行检查防污染、加一删一控长与审查脚本例外
阅读 [03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md) 第四节：
1. 对照目标文体书面语逐行通读，采用“加一删一”原则清理单篇补丁、重复段落与禁用词墙，确保正面平白表述。
2. 运行 `python scripts/audit_skill_purity.py <target_skill_dir>` 检查全部 Markdown、模板与脚本，并审查四类放宽或跳过代码。
- **完成标准**：检查脚本零报错，填好 `references/validation-record.md` 第二节。

### 阶段五：造错测脚本、隔离盲测、独立审稿返工与诚实记录
阅读 [04-blind-reconstruction-testing.md](./references/04-blind-reconstruction-testing.md)：
1. 先用故意违规样例验证全部脚本均能直接报错拦截；有漏检先修脚本重测。
2. 按“提炼事实包 → 隔离子代理零暗示重建 → 独立审稿角色三级挑错与双门审图 → 人工抽检”完成验证，核查正向视觉文法与四步协同文档是否完整。
3. 查出高级别问题先修规则和脚本，重画或重写并再次独立复核至清零，在 `references/validation-record.md` 第三节如实记录脚本与审稿两栏结果。
- **完成标准**：造错测试全拦截、高级别问题返工清零、跨领域新样本独立复核达标。
