# family-insurance-advisor

面向**中国大陆家庭**的开源保险顾问与保单审计 Agent Skill（适用于 **Claude Code / Codex / Antigravity (AGY)** 等支持 Agent Skills 规范的 AI 工具）。

> 本 Skill 不是用来推销保险产品的，而是给大模型装上一套**“飞行员起飞前检查清单” + 确定性精算脚本**，帮助普通家庭在买保险、续保、退保、减保和非标体核保时少踩坑。

## 核心能力

- **五条不可突破的风控红线**：
  - 保障归保障，储蓄归储蓄（识别返还型捆绑低效保单）
  - 先核保承保、过等待期并复核健康无新增变化，再动旧保单（严禁拿 60 天宽限期覆盖 90–180 天等待期）
  - 非标体旧主险严禁冲动裸退
  - 口头承诺一律以白纸黑字合同原文为准（区分“20 年保证续保”与“1 年期不保证续保”）
  - 隐私最小化与脱敏跨模型复查
- **确定性 IRR 精算脚本**（`scripts/irr_calc.py`）：自动计算储蓄险/教育金/返还型两全险的全周期 IRR 与扣除沉没成本后的**边际 IRR**，杜绝大模型心算出错。
- **全险种核查清单**（`references/audit-checklist.md`）：覆盖百万医疗（外购药/DRG/续保/变相免赔）、综合意外（1–10 级伤残/未成年人身故与伤残监管边界）、重疾（共用保额/投保人豁免）、定期寿险（子女经济独立 15–20 年压力测试 + 风险资产折算）及历史健康告知审计。
- **隐私脱敏复查规范**：内置跨模型只读交叉复查脱敏自查表，确保不外泄个人身份信息（PII）。

## 目录结构

```text
family-insurance-advisor/
├── SKILL.md                      # 技能主入口（触发规则、风控红线、标准工作流）
├── references/
│   └── audit-checklist.md        # 分险种核查红线、核保审计与脱敏清单
├── scripts/
│   └── irr_calc.py               # 全周期 IRR / 边际 IRR 确定性计算脚本
└── README.md
```

## 快速安装

克隆或下载本仓库到你所用 AI 工具的 `skills/` 目录即可自动生效：

```bash
# 1. Claude Code
git clone https://github.com/ztcsnail/family-insurance-advisor.git ~/.claude/skills/family-insurance-advisor

# 2. Codex
git clone https://github.com/ztcsnail/family-insurance-advisor.git ~/.codex/skills/family-insurance-advisor

# 3. Antigravity (AGY)
git clone https://github.com/ztcsnail/family-insurance-advisor.git ~/.gemini/antigravity-cli/skills/family-insurance-advisor
```

## 使用示例

安装完成后，在对话中直接自然语言提问即可触发：

- “帮我盘点一下这个文件夹里的全家保单 PDF 和体检报告，做一份全面诊断和优化建议。”
- “我这份 5 年交教育金已经交了 3 年，现价表在附件里，帮我算一下继续交完的边际 IRR。”
- “刚体检查出甲状腺结节/肠息肉，想把旧百万医疗换掉，这样操作有没有风险？”
- “帮我核对一下这份 20 年保证续保百万医疗的条款，看看外购药和免赔额有没有坑。”

也可以直接运行内置的精算脚本：

```bash
python3 scripts/irr_calc.py --annual-premium 2470 --years 16 --horizon 43 --payout 49400 --surrender-now 2230
```

## 免责声明

本 Skill 仅提供基于公开条款、通用保险风控原则和数学精算的辅助分析，**不构成具体保险产品推销、临床医疗诊断或正式法律意见**。所有退保现价、续保规则、理赔与核保结论，请以保险公司官方合同原文及书面答复为准。

## License

MIT
