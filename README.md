# academic-writing-skill-builder

一套通用的写作规范构建指南（Agent Skill），用来教 AI 代理像人一样学习写一类文章：先认真观察多篇优秀范文，自己总结写作和画图的规律，把这些经验整理成一套专属的写作 Skill，再通过独立写稿测试和严格挑错持续改进。

它适用于任意有明确格式要求的学术或技术文体，包括期刊论文、综述论文、学位论文、课题与基金申报书、论证活页、开题报告、实验报告和技术白皮书。

## 它能做到什么

1. **分清“建 Skill”和“写文章”两个阶段，关键节点强制停下来问人**：把工作分成“构建 Skill 的五个阶段”和“日后用 Skill 写稿的执行流程”。所有观察笔记和核查记录只放在三个固定位置；尤其在画图前，强制要求先生成三份可供直接查看的文档（结构参考选型文档、图像参考选型文档、每张图的纯逻辑文本及文字逻辑转空间逻辑对照表）并立刻结束本回合等待用户确认，绝不允许代理擅自替用户选图开画。
2. **既传授思考方法、又守住通用底线，不替不同文体定套路**：在 [00-metacognitive-questions.md](./references/00-metacognitive-questions.md) 里，清楚分开了哪些思考必须教给子 Skill（如写前校准理解、论证时该省略什么、怎么围绕研究对象构思配图、用常识核对逻辑），哪些只留在母体（如统计范文板块、拆分 Skill 目录、做隔离测试）；在 [03-skill-architecture-and-purity.md](./references/03-skill-architecture-and-purity.md) 里列出 17 条每条只管一件事的通用底线，同时规定章节名、字数限制、引用格式、配图比例这 4 类文体专属习惯必须靠现场观察范文决定。
3. **每条要求都说清具体做法，照着就能学会、没有歧义**：怎么判断一项规律是硬性要求还是常见参考范围、怎么把逻辑排成清晰的平面图、同一篇文稿如何兼顾画法统一与结构不重复、什么才算真正能拆开修改的配图源文件、怎么做好学术表格、怎么给审稿问题分高、中、低等级，以及怎么防止测试时代理偷看原范文，都写出了可以直接照做的标准。
4. **自带一键检查脚本，无需安装第三方库**：运行 [audit_skill_purity.py](./scripts/audit_skill_purity.py) 即可自动检查一个 Skill 目录里的全部 Markdown 文档、排版模板（如 `.tex`、`.cls`、`.sty`、`.typ`）和 Python 脚本，排查里面有没有不小心留下的具体年份、个人电脑路径、失效链接、不规范的中文标点与空洞套话、脚本语法错误，或者偷偷放宽检查标准的代码；如果子 Skill 也自带了同类检查脚本，还会顺带确认它没有删减检查项目。
5. **真刊美编级选样与“双门审图”配图心法**：在 [02-diagram-reverse-engineering.md](./references/02-diagram-reverse-engineering.md) 与 [04-blind-reconstruction-testing.md](./references/04-blind-reconstruction-testing.md) 中系统沉淀了六项跨文体配图底层公理（选样识货、媒介诚实、1:1 目标栏宽尺度、大造型配充裕留白、符号能指真值、黑白双编码与全源码字符串清查），并确立“第一门 25% 缩略图远观美感一票否决 + 第二门科学严谨硬审”的双门独立审图流程。

## 目录结构

```text
academic-writing-skill-builder/
├── SKILL.md                                         # 总入口：记录位置、停顿节点与五阶段工作流
├── references/
│   ├── 00-metacognitive-questions.md                # 37 个思考问题（区分“教给子 Skill”与“母体独留”）
│   ├── 01-sample-triage-and-block-dissection.md     # 样本分组、无目录统计板块、三档规则判断与文本观察
│   ├── 02-diagram-reverse-engineering.md            # 范图与表格观察方法 + 写稿时的配图和可编辑文件标准
│   ├── 03-skill-architecture-and-purity.md          # 子 Skill 目录、17 条通用底线、4 类文体项与防污染检查
│   └── 04-blind-reconstruction-testing.md           # 造错测脚本、隔离写稿、审稿分级、重画复核与诚实记录
└── scripts/
    └── audit_skill_purity.py                        # 一键检查文档、模板和脚本规范的工具
```

## 使用方式

将本目录放入支持 Agent Skills 的技能目录中，把目标文体的优秀范文交给代理，让它按照 `academic-writing-skill-builder` 的五个阶段逐板块观察、构建、验证并交付专属写作与制图 Skill。运行规范检查的命令如下：

```bash
python scripts/audit_skill_purity.py <target-skill-dir>
```

## License

MIT
