# academic-writing-skill-builder

一套通用的写作规范构建指南（Agent Skill），用来教 AI 代理像人一样学习写一类文章：先认真观察多篇优秀范文，自己总结写作与画图规律，把经验整理成模块化且无污染的专属写作 Skill，再通过独立盲测和挑错持续进化。

适用于任意有明确格式要求的学术或技术文体，包括期刊论文、综述论文、学位论文、课题与基金申报书、论证活页、开题报告、实验报告和技术白皮书。

## 核心设计原则

1. **分清“建 Skill”和“写文章”两期，关键节点强制停顿**：把建 Skill 的五阶段与日后写稿执行流程清晰隔离；全部书面记录收敛到三处固定位置。写稿期画图前物理拆成两步，必须先交付三份画前文档并把完整设计思考写出来，停顿等用户确认后再动笔画图。
2. **既教独立思考、又守通用底线，不替不同文体定套路**：[00-metacognitive-questions.md](./references/00-metacognitive-questions.md) 将 37 个思考问题拆成“教给子 Skill 的 20 问”与“只留母体的 17 问”；[03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md) 明确 17 条跨文体通用底线与 4 类必须靠现场观察范文决定的文体专属项。
3. **学会做取舍、写清全部思考、远离两类机械拼凑感**：[02-diagram-reverse-engineering.md](./references/02-diagram-reverse-engineering.md) 强调画图前把底层物理与逻辑思考、主次取舍与主动牺牲项、空间融合方案与配色构思全部写出来，画后执行强制减法手术与双门审查——既避开柔光塑料厚板与奇怪符号堆砌，也避开干瘪扁平网页线框与廉价小图标表。
4. **自带零依赖纯度检查脚本**：运行 [audit_skill_purity.py](./scripts/audit_skill_purity.py) 即可一次性检查整个 Skill 目录的全部 Markdown 文档、排版模板（`.tex`、`.cls`、`.sty`、`.typ` 等）、Python 脚本以及子 Skill 同名检查脚本的完整度。

## 目录结构

```text
academic-writing-skill-builder/
├── SKILL.md                                         # 总入口：两时期、三固定记录、四停顿与五阶段流程
├── references/
│   ├── 00-metacognitive-questions.md                # 37 个思考问题（区分“教给子 Skill”与“母体独留”）
│   ├── 01-sample-triage-and-block-dissection.md     # 样本分组、无目录统计板块、三档规则判断与深层文本观察
│   ├── 02-diagram-reverse-engineering.md            # 范图与表格观察 + 写稿期配图思考、取舍减法与可编辑标准
│   ├── 03-skill-architecture-and-purity.md          # 子 Skill 目录、17 条通用底线、4 类文体项与防污染检查
│   └── 04-blind-reconstruction-testing.md           # 造错测脚本、隔离盲测、三级审稿标准、返工复核与诚实记录
└── scripts/
    └── audit_skill_purity.py                        # 零依赖纯度、模板、脚本与子检查脚本强度检查工具
```

## 使用方式

将本目录放入支持 Agent Skills 的技能目录中，把目标文体的优秀范文交给代理，让其按五阶段观察、构建、验证并交付专属写作与制图 Skill。运行纯度检查：

```bash
python scripts/audit_skill_purity.py <target-skill-dir>
```

## License

MIT
