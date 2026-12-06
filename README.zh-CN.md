# Think Intensity 思考强度

[English](README.md) · **简体中文**

一个 Claude Code 插件：根据你本机的会话记录，评估**你**在和 AI 协作时投入了多少批判性思维。

```
/plugin marketplace add 10XTeams/ThinkIntensity
/plugin install think-intensity@think-intensity
```

然后对 Claude Code 说："评测我最近 30 天的思考强度"。

<p align="center"><img src="docs/images/report-summary.zh.png" width="820" alt="报告封面与执行摘要"></p>
<p align="center"><sub>示例报告：分数为真实数据，项目名和原话已匿名化。</sub></p>

## 为什么

"测试全部通过 ✅" → `ok，提交` → 上线。有了 agent，你很容易批准了一段总结，却一个决定都没做。

Addy Osmani 把这种状态的终点叫作**认知投降**（cognitive surrender）：AI 的答案悄悄成了你的答案（[*Critical thinking when agents do the work*](https://x.com/addyosmani/article/2117512471930167377)，X）。研究也印证了这一点：

- **Shaw & Nave，沃顿 2026**（[SSRN](https://papers.ssrn.com/abstract=6097646)）：借助 AI 时，AI 答对正确率提高约 25 个百分点，AI 答错则下降约 15 个百分点；两种情况下信心都上升了。
- **Lee 等，微软研究院，CHI 2025**（[论文](https://www.microsoft.com/en-us/research/?p=1135061)）：知识工作者越信任生成式 AI，自报的批判性思考越少。

Think Intensity 按你实际做了什么来告诉你处在哪个位置，而不是按你记得自己做了什么。

## 评什么

会话历史会被切成一个个**问题**（一个目标从提出到完成）。每个问题先按难度定级，再看思考是谁做的：**你**、**Claude**（你接受了），还是**没人**。

| 维度 | 问的是 |
|---|---|
| 意图清晰 | Claude 动手前，你讲清目标、约束和完成标准了吗？ |
| 独立判断 | 关键决定上，你有自己的看法，还是直接接受？ |
| 验证 | 你看的是真实证据，还是只看了总结？ |
| 理解 | 你知道 Claude 做了哪些取舍、为什么吗？ |
| 担当与标准 | 不可撤销或对外的操作前，你把关了吗？ |

<img src="docs/images/report-habits.zh.png" alt="各类任务的五项习惯雷达图">

另外还评五项**态度**（求真、开放、好奇、独立、审慎），并按任务类型给出你在**依赖光谱**上的位置：

<img src="docs/images/report-spectrum.zh.png" alt="依赖光谱：每类任务的位置">

例行任务完全放手算好事，把关键决定交出去就不算了。

多个评分子代理并行，按固定[细则](skills/think-intensity/references/rubric.md)（v4.5）和[校准样例](skills/think-intensity/references/calibration.md)打分，再抽样复评、检查一致性。最后输出本地 **HTML / PDF 报告**，用你的原话作为证据，并指出具体是哪些任务缺了哪一步：

<img src="docs/images/report-cases.zh.png" alt="案例卡片：每个任务的关键决定与缺失项">

## 使用

```
评测我最近 30 天的思考强度
快速复测一下，只看 Pose3D 和 Opera        # 抽样模式，更省
生成 PDF
把这台和另一台机器的结果合并
```

参与评测的项目和对话由你来选，选完会显示预估 token，你确认后才开始评分。

<details>
<summary><b>报告语言</b></summary>

- 根据你在选中对话里自己输入的内容（不算代码、路径、链接）自动检测语言，能区分简体和繁体。
- 评分前会让你确认一次，也可以一开始就指定（"用英文出报告"）。语言必须在评分前定下来，因为评分员会用这个语言写标题和理由；你的原话保留原文。
- 内置简体中文、繁體中文、英文三套界面文字（`assets/i18n/`），其他语言在生成报告时从英文翻译。
</details>

<details>
<summary><b>评测范围</b></summary>

只评**在本机交互使用的 Claude Code**（`~/.claude/projects`）。

| | |
|---|---|
| ✅ 包含 | 终端；VS Code 扩展及 Cursor、Windsurf 等；JetBrains；通过 IDE 协议接入的 Neovim / Emacs；Claude Desktop 的 Code 标签页 |
| ❌ 程序化调用 | `sdk-*` 会话（`claude -p`、Agent SDK）默认排除，Zed（ACP）等基于 Agent SDK 的前端也因此被排除 |
| ❌ 不在本机 | claude.ai/code 与云端会话；GitHub Actions；Slack 里的 Claude；claude.ai / Desktop 普通聊天 |
| ❌ 其他工具 | Codex、GitHub Copilot 等 |

编辑器自动附带的打开文件和选中代码不算你写的话。`--skip-entrypoints ''` 保留全部来源，`--entrypoints cli,claude-vscode` 只收你指定的来源。
</details>

<details>
<summary><b>多台机器</b></summary>

在每台机器上分别运行，把各自的 `~/.think-intensity/runs/<run>/`（只需要 `results/` 和 `data/manifest.json`）拷到一处，再让它合并。细则版本或评分模型不同的结果会被标为"不可直接比较"。
</details>

## 隐私

- 只读本机记录，评分在你自己的 Claude 账号下由子代理完成。
- 所有输出都写在 `~/.think-intensity/runs/<时间>/`，不上传。
- 报告里有你的原话，分享前请先看一遍。

## 成本

约 1.2 token / 字符。30 天全量（约 1300 轮）加复评约 **180 万 token**；抽样模式（每个项目最近 40 轮）通常在 **50 万以内**。

## 引用来源

| 来源 | 用于 |
|---|---|
| Addy Osmani，[*Critical thinking when agents do the work*](https://x.com/addyosmani/article/2117512471930167377)（[原帖](https://x.com/addyosmani/status/2117512471930167377)），X，2026 | 卸载 → 依从 → 投降光谱；意图债务；验证本身也被交出去 |
| Shaw & Nave，[*Thinking—Fast, Slow, and Artificial*](https://papers.ssrn.com/abstract=6097646)，沃顿，2026（[解读](https://executiveeducation.wharton.upenn.edu/thought-leadership/wharton-at-work/2026/05/thinking-fast-slow-and-artificially/)） | 认知投降的概念与实验证据 |
| Lee 等，[*The Impact of Generative AI on Critical Thinking*](https://www.microsoft.com/en-us/research/?p=1135061)，CHI 2025 | 批判性思维转向核实与任务把关 |
| Facione，[*Delphi 报告*](https://philarchive.org/rec/FACCTA)，美国哲学学会，1990 | 批判性思维技能与倾向的专家共识定义 |
| CCTST / CCTDI、W-GCTA、HCTA（[综述](https://plato.stanford.edu/entries/critical-thinking/assessment.html)） | 技能维度与五项态度 |

[`docs/`](docs/AI时代批判性思维打分表.md) 里有一份 16 项自评打分表，逐项对照上面这些测评（另有[交互版](docs/scorecard.html)）。

## 局限

- 只看得到「评测范围」里的本机记录。Claude 的回复会被截断，截图看不到。
- 细则**未经外部效度验证**，适合追踪自己的变化，不适合和别人比较。

## 目录

```
agents/ti-rater.md          评分员（固定模型）
skills/think-intensity/
  SKILL.md                  提取 → 选择 → 分批 → 评分 → 复评 → 汇总 → 报告
  references/               rubric.md、calibration.md
  scripts/                  纯 Python 3，无依赖
  assets/                   report.html、i18n/
docs/                       自评打分表
```

## 许可

[MIT](LICENSE)
