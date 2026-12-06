# think-intensity

评估你在 Claude Code 协作中投入的批判性思维（思考强度）。读取本机的会话记录，按"一个问题的完整解决过程"切分，由并行的评分子代理按细则打分，再抽样复评，最后生成本地 HTML / PDF 报告。

- **五个维度**：意图清晰、独立判断、验证、理解、担当与标准
- **五项态度**：求真、开放、好奇、独立、审慎
- **状态光谱**：按任务分组（低探索性 / 中探索性 / 高探索性·决策型 / 高探索性·产出型）定位到回避使用、过度把控、协作增强、合理放手、被动依从、放弃判断

## 安装

```
/plugin marketplace add 10XTeams/ThinkIntensity      # 或本地目录路径
/plugin install think-intensity@think-intensity
```

## 使用

在 Claude Code 里直接说，例如：

- "评测我最近 30 天的思考强度"
- "快速复测一下，只看 Pose3D 和 Opera"（抽样模式，更省）
- "生成 PDF"（也可以在打开的报告右上角点「导出 PDF」，导出的 PDF 与网页版式一致）
- "把这台和另一台机器的结果合并"

技能会先列出带编号的项目（轮次、字数、对话数、最近日期），由你选择哪些项目、以及项目里的哪些对话进来评；选定后显示预估 token，确认后才开始评分。

## 报告语言

- **自动检测**：按你选中的对话里你自己输入的内容（不算代码、路径、链接）统计各语言占比，占比最高的作为默认报告语言。中文区分简体和繁体（按只在其中一种字体里出现的字判断，"好的"这类分不出的句子归入更常用的那种）。
- **评分前确认**：开始评分前会问一次报告语言，默认选项是检测到的语言，也可以选别的或直接输入任意语言。也可以一开始就指定，例如"用英文出报告"。
- 语言要在评分前定下来，因为问题标题、评分理由是评分员按这个语言写的；你的原话引用始终保留原文。
- 内置简体中文、繁體中文（台湾用语）、英文三套界面文字（`assets/i18n/`）；其他语言由 Claude 在生成报告时从英文版翻译一份。
- 已有的报告可以换语言重新生成，但只有界面文字会变，标题和理由仍是评分时的语言；要整体换语言需要重新评分。

## 评测范围

只评**在本机交互使用 Claude Code** 留下的记录（`~/.claude/projects`）。

| | 方式 |
|---|---|
| ✅ 包含 | 终端（`claude`）；VS Code 扩展及 Cursor、Windsurf 等 VS Code 衍生编辑器；JetBrains 插件；Neovim / Emacs 等通过 IDE 协议接入的插件；Claude Desktop 的 Code 标签页 |
| ❌ 不包含：程序化调用 | 来源为 `sdk-*` 的会话（`claude -p`、Agent SDK 等由脚本发起的调用），默认排除。**Zed（通过 ACP 接入）等基于 Agent SDK 的交互式前端也会因此被排除**，即使是你亲手打的对话 |
| ❌ 不包含：不在本机 | 网页版 Claude Code（claude.ai/code）和云端会话；GitHub Actions（claude-code-action）；Slack 里的 Claude；claude.ai 网页与 Claude Desktop 的普通聊天 |
| ❌ 不包含：其他工具 | Codex、GitHub Copilot 等非 Claude Code 的 AI 编程工具 |

编辑器自动附带的打开文件 / 选中代码不当作你写的话，只保留为 `[IDE 打开: 文件]` / `[IDE 选中: 文件]` 标记。提取时会显示各来源的轮次和被排除的会话数。需要时可用 `--skip-entrypoints ''` 保留全部来源，或 `--entrypoints cli,claude-vscode` 只收指定来源。

## 数据与隐私

- 只读本机记录，范围见上。
- 评分在你自己的账号下由子代理完成。
- 所有中间文件和报告都写在 `~/.think-intensity/runs/<时间>/`，不上传、不发布。
- 报告里有你的原话，分享前请先自己看一遍。
- 已经做过评测的会话会被自动排除，不会把评测过程本身评进去。

## 成本参考

约 1.2 token / 字符。30 天、约 1300 轮、140 万字符的全量评测，加上复评，大约 180 万 token。抽样模式（每个项目最近 40 轮）通常在 50 万 token 以内。

## 多台机器

每台机器分别运行，把各自的 `~/.think-intensity/runs/<run>/`（只需要 `results/` 和 `data/manifest.json`）拷到一处，然后让技能做 merge。细则版本或评分模型不同的结果会被标为"不可直接比较"。

## 结构

```
.claude-plugin/          plugin.json、marketplace.json
agents/ti-rater.md       评分员（固定模型，保证口径一致）
skills/think-intensity/
  SKILL.md               流程：提取 → 选择对话 → 分批 → 评分 → 复评 → 汇总 → 报告
  references/            rubric.md（细则 v4.5）、calibration.md（校准样例）
  scripts/               extract / select / batch / verify / sample / aggregate / render（纯 Python 3，无依赖）
  assets/report.html     报告模板
  assets/i18n/           报告界面文字：zh.json（简体）、zh-Hant.json（繁體）、en.json（其他语言从 en.json 翻译）
```

## 局限

只覆盖上面「评测范围」里的本机记录；在其他网页或工具里做的选择看不到；Claude 回复只保留开头、末尾和关键段落；截图不可见；细则未经外部效度验证，适合追踪自己的变化，不适合与他人比较。
