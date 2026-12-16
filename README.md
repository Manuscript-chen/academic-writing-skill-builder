# academic-writing-skill-builder

一套跨体裁、跨学科的通用 Agent Skill，用于指导 AI 代理从任意一批格式约束型优秀学术范文（期刊论文、综述论文、学位论文、基金与大创申报书、课题论证活页、开题报告、实验报告或技术白皮书）出发，通过逐板块细致观察、作用域分离设计、防上下文污染自检及隔离重建对比测试，构建稳定可用的写作、配图与表格规范类 Agent Skill。

## 核心特性

1. **五阶段端到端构建闭环**：样本整理与独立测试集预留 → 单板块四维文本与图表逆向细拆 → 全局与板块作用域分离及宽严分层设计 → Skill 自身语言防污染自检 → 逆向原始事实包提取、单次隔离重建与防同模型自我偏爱的直接对比迭代。
2. **严谨的配图与文图互译观察框架**：
   - 无方位词纯逻辑文本反向校验、单框字数硬边界与“长文拆链”策略；
   - 五个非颜色视觉区分维度与黑白去色并排检验，杜绝以换色冒充风格差异；
   - “两类加深、两类变浅”箭头深浅分级、粗直箭头找中心与四周禁粗黑边；
   - “结构参考 + 图像参考”双轨前置检索、分类呈送用户选定后再动笔、成品图与参考模板全 WPS 可拆卸交付，以及每次生图同步产出配套文字。
3. **学术表格六维逆向观察清单**：系统覆盖用表边界、行列结构与列宽重心、表内压缩与小数位统一、三线表版式、表后只提炼规律不逐格念数及自动化脚本审计。
4. **防 Skill 越改越臃肿与防同模型偏见**：提供不同模型交叉评审、隐去来源与顺序对调、客观脚本核对优先、严苛挑刺与人类三点抽检，并按“删减冲突 → 合并精简 → 改写旧条款 → 仅必要时新增”精简迭代。

## 目录结构

```text
academic-writing-skill-builder/
├── SKILL.md                                         # 技能主入口与五阶段总流程
└── references/
    ├── 01-sample-triage-and-block-dissection.md     # 样本整理、主次确认与单板块四维细拆
    ├── 02-diagram-reverse-engineering.md            # 配图逆向观察、双轨参考、可拆卸交付与表格六维清单
    ├── 03-skill-architecture-and-purity.md          # 作用域分离、宽严分层约束与防上下文污染规范
    └── 04-blind-reconstruction-testing.md           # 逆向事实提取、隔离重建与对比归因调试闭环
```

## 安装与使用

将本仓库克隆或复制到支持 Agent Skills 的工作区或全局技能目录中：

```bash
git clone https://github.com/Manuscript-chen/academic-writing-skill-builder.git .agents/skills/academic-writing-skill-builder
```

随后在对话中提供目标体裁的优秀参考范文，指示代理按照 `academic-writing-skill-builder` 流程逐板块拆解并构建专属写作与制图 Skill。

## 配套实例 Skill

- [dachuang-proposal-writer](https://github.com/Manuscript-chen/dachuang-proposal-writer)：基于本方法论构建的中文大创、科研基金申报书与课题论证活页写作、制图及自动审计实例 Skill。

## License

MIT
