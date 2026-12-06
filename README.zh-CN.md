# Think Intensity 思考强度

[English](README.md) · **简体中文**

> 和 AI 一起干活时，还有多少思考是你自己的？
> 一个 Claude Code 插件：读你自己的会话记录，告诉你哪些地方你认真想了，哪些地方你已经悄悄不想了。

---

## 晚上 11:40

你和 Claude Code 配合了一整晚，进展顺利。Claude 重构了支付模块，写好了测试，然后汇报：

> ✅ 42 个测试全部通过。另外我顺手简化了重试逻辑，删掉了一个没用到的配置项。

你回了一句 `ok，提交并推送`，然后去睡觉。

三天后，一个客户被扣了两次款。那个"没用到"的配置项其实被另一个服务在用；测试之所以全过，是因为它只覆盖了 Claude 自己选择去写的情况。你翻回那段对话，看到一个不太舒服的事实：**整段对话里，你一个决定都没做。** 改动范围是 Claude 定的，重试策略是 Claude 改的，配置项是 Claude 删的，检查也是 Claude 给自己出的题。你批准的，只是一段总结。

你并没有偷懒。你只是太*顺*了：答案看起来对，格式很整齐，那个绿色的勾感觉就像证据。

这种时刻，有一个名字。

## 认知投降（Cognitive Surrender）

2026 年 11 月，Addy Osmani 在 X 上发表了长文 [**Critical thinking when agents do the work**](https://x.com/addyosmani/article/2117512471930167377)（[原帖](https://x.com/addyosmani/status/2117512471930167377)）。他的观点是：agent 拿走了过去*逼着*我们思考的那些摩擦，所以现在思考必须被有意识地放回来。他把这个过程描述成一段下坡：

| 阶段 | 表现 |
|---|---|
| **认知卸载** | 把活交出去，但判断和责任留在自己手里。健康。 |
| **依从** | AI 的输出变成了你不再检验的输入。 |
| **认知投降** | AI 的答案悄悄变成了*你的*答案，而且你不觉得需要检查。 |

文中还有两点让我们印象很深。**精致不再是有用的信号**：写得流畅、自信，并不说明它是对的。以及你可能**连验证本身也交出去了**：当 agent 同时写代码和测试时，一次全绿的测试可以冒充它其实并不包含的证据。

这不只是一位工程师的直觉，研究也在印证：

- **沃顿商学院，2026：认知投降被测量出来了。** 提出这个概念的 Steven Shaw 和 Gideon Nave 做了三项预注册实验（N = 1,372，共 9,593 次作答），受试者在推理题上可以随时询问 AI，而他们多数时候都问了。AI 答对时，正确率提高约 25 个百分点；AI 答错时，正确率比完全不用 AI 的人还**低**约 15 个百分点，而且无论对错，信心都**上升**了。越信任 AI、越不喜欢动脑的人，投降得越多。→ [Thinking—Fast, Slow, and Artificial（SSRN）](https://papers.ssrn.com/abstract=6097646) · [沃顿解读](https://executiveeducation.wharton.upenn.edu/thought-leadership/wharton-at-work/2026/05/thinking-fast-slow-and-artificially/)
- **微软研究院，CHI 2025：信心挤掉了检查。** 对 319 名知识工作者、936 个真实 AI 使用场景的调查发现：越信任生成式 AI，自报的批判性思考越少；越相信*自己*，思考越多。批判性思维并没有消失，而是转移到了核实、整合和把关 AI 产出上。→ [Lee 等，The Impact of Generative AI on Critical Thinking](https://www.microsoft.com/en-us/research/?p=1135061)

所以问题不是"你是不是用 AI 太多了"。用 AI 没问题，很多时候还能让你想得更好。真正的问题是：

**和 Claude 协作时，那些关键决定，有几个真的是你做的？**

你大概*觉得*自己知道。但我们评价自己时，记住的往往是表现最好的那几次。Think Intensity 看的是全部。

## 它做什么

它读取你本机的 Claude Code 会话记录，评的是**你**，不是 Claude。

1. **把历史切成一个个"问题"。** 不是按消息，也不是按会话，而是一个目标从"我想要……"到解决（或放弃）的完整过程，跨天也算同一个。
2. **先看这个问题要求多高。** 改个变量名和一次会动到生产环境的数据库迁移，不该用同一把尺子量。每个问题按不确定性、主干决定数、后果（能否撤销？是否对外？）、新颖度、需求冲突打分。
3. **在五个维度上看你做了什么**，以及*是谁*做到的：**你**、**Claude**（你接受了），还是**没人**。

| 维度 | 问的是 |
|---|---|
| **意图清晰** | Claude 动手前，你有没有讲清目标、约束和"做到什么算完成"？还是让它去猜？ |
| **独立判断** | 在关键决定上，你有没有先给出自己的看法、做比较、提出质疑？还是直接接受？ |
| **验证** | 批准之前，你看的是真实的证据，还是只看了总结？ |
| **理解** | 你知道 Claude 做了哪些取舍、为什么吗？ |
| **担当与标准** | 不可撤销或对外的操作前你有没有把关？结论和教训有没有留下来？ |

另有五项来自经典思维倾向研究的态度：**求真、开放、好奇、独立、审慎**。

4. **按任务类型定位你在依赖光谱上的位置。** 把例行任务完全交出去是*好事*，把关键决定交出去则不是。所以每一类工作都会单独给出位置：

| | |
|---|---|
| **回避使用** | 明明 AI 能帮上忙却不用 |
| **过度把控** | 小事也放不下 |
| **协作增强** | 借 AI 想得更深 |
| **合理放手** | 交出了活，留住了判断 |
| **被动依从** | Claude 的产出没经检查就被采用 |
| **放弃判断** | Claude 的答案悄悄成了你的结论 |

5. **自己复核自己。** 多个评分子代理并行，按固定细则和校准样例打分；再抽样由独立评分复评，计算一致性。
6. **生成一份报告**：本地 HTML，一键导出 PDF，咨询报告式排版。包括一段大白话总结、你的强项、最该先改的地方，以及**引用你自己的原话作为证据**，每一个判断都能追溯到真实的一刻。

## 试一下

```
/plugin marketplace add 10XTeams/ThinkIntensity
/plugin install think-intensity@think-intensity
```

然后直接对 Claude Code 说：

- "评测我最近 30 天的思考强度"
- "快速复测一下，只看 Pose3D 和 Opera"（抽样模式，更省）
- "生成 PDF"（也可以在报告右上角点「导出 PDF」，版式与网页一致）
- "把这台和另一台机器的结果合并"

全程由你掌控：先列出带编号的项目（轮次、字数、对话数、最近日期），由你选哪些项目、项目里哪些对话进来评；选定后显示预估 token，你确认后才开始评分。

### 报告语言

- **自动检测**：按你选中的对话里*你自己*输入的内容（不算代码、路径、链接）统计各语言占比，占比最高的作为默认语言。中文区分简体和繁体（按只在其中一种字体里出现的字判断，"好的"这类分不出的句子归入更常用的那种）。
- **评分前确认**：开始评分前会问一次，默认选项是检测到的语言，也可以选别的或输入任意语言；也可以一开始就说"用英文出报告"。
- 语言要在评分前定下来，因为问题标题和评分理由是评分员按这个语言写的；你的原话引用始终保留原文。
- 内置简体中文、繁體中文（台湾用语）、英文三套界面文字（`assets/i18n/`）；其他语言由 Claude 在生成报告时从英文版翻译。
- 已有报告可以换语言重新生成，但只有界面文字会变；要整体换语言需要重新评分。

## 细则从哪里来

Think Intensity 把批判性思维研究里成熟的框架，从考场搬到了你和 AI 的真实工作中：

| 来源 | 我们借用了什么 |
|---|---|
| Addy Osmani，[*Critical thinking when agents do the work*](https://x.com/addyosmani/article/2117512471930167377)（X，2026） | 卸载 → 依从 → 投降的光谱；意图债务（intent debt）；"精致不再是信号"；验证本身也会被交出去 |
| Shaw & Nave，[*Thinking—Fast, Slow, and Artificial*](https://papers.ssrn.com/abstract=6097646)（沃顿，2026） | 认知投降的概念和实验证据；对 AI 的信任与认知需求是关键因素 |
| Lee 等，[*The Impact of Generative AI on Critical Thinking*](https://www.microsoft.com/en-us/research/?p=1135061)（CHI 2025） | 批判性思维正在转向核实、整合与任务把关 |
| Facione，[*Delphi 报告*](https://philarchive.org/rec/FACCTA)（美国哲学学会，1990） | 专家共识定义：解释、分析、评估、推论、说明、自我调节，以及思维倾向 |
| **CCTST** / **CCTDI**（加州批判性思维技能测验 / 倾向量表） | 技能维度；五项态度（求真、开放、好奇……） |
| **W-GCTA**（Watson-Glaser 批判性思维评估） | 识别假设、论证评估、推论 |
| **HCTA**（Halpern 批判性思维评估） | 假设检验、可能性与不确定性、决策 |

这些标准化测评的综述：[斯坦福哲学百科 — Critical Thinking: Assessment](https://plato.stanford.edu/entries/critical-thinking/assessment.html)。

标准化测评回答的是"我**会不会**想"；Think Intensity 回答的是"在和 AI 的真实工作里，我**有没有**想"。前者很强，后者照样可能正在投降。

完整评分规则见 [`references/rubric.md`](skills/think-intensity/references/rubric.md)（v4.5）和[校准样例](skills/think-intensity/references/calibration.md)。想先手动给自己打个分？[`docs/`](docs/AI时代批判性思维打分表.md) 里有一份 16 项的自评打分表，也有[交互版页面](docs/scorecard.html)，附与 CCTST、W-GCTA、HCTA、CCTDI 的逐项对照。

## 数据只属于你

- 只读本机 `~/.claude/projects` 里的记录。
- 评分在你自己的 Claude 账号下由子代理完成。
- 所有中间文件和报告都写在 `~/.think-intensity/runs/<时间>/`，不上传、不发布。
- 报告里有你的原话，分享前请先自己看一遍。
- 做评测本身的会话会被自动排除，不会把评测过程评进去。

## 评测范围

只评**在本机交互使用 Claude Code** 留下的记录：

| | 方式 |
|---|---|
| ✅ 包含 | 终端（`claude`）；VS Code 扩展及 Cursor、Windsurf 等衍生编辑器；JetBrains 插件；Neovim / Emacs 等通过 IDE 协议接入的插件；Claude Desktop 的 Code 标签页 |
| ❌ 程序化调用 | 来源为 `sdk-*` 的会话（`claude -p`、Agent SDK 等脚本调用），默认排除。**Zed（通过 ACP 接入）等基于 Agent SDK 的交互式前端也会因此被排除**，即使是你亲手打的对话 |
| ❌ 不在本机 | 网页版 Claude Code（claude.ai/code）和云端会话；GitHub Actions（claude-code-action）；Slack 里的 Claude；claude.ai 网页与 Claude Desktop 的普通聊天 |
| ❌ 其他工具 | Codex、GitHub Copilot 等非 Claude Code 的 AI 编程工具 |

编辑器自动附带的打开文件 / 选中代码不算你写的话，只保留为 `[IDE 打开: 文件]` / `[IDE 选中: 文件]` 标记。提取时会显示各来源的轮次和被排除的会话数。需要时可用 `--skip-entrypoints ''` 保留全部来源，或 `--entrypoints cli,claude-vscode` 只收指定来源。

## 成本参考

约 1.2 token / 字符。30 天、约 1300 轮、140 万字符的全量评测，加上复评，大约 **180 万 token**。抽样模式（每个项目最近 40 轮）通常在 **50 万 token 以内**。

## 多台机器

每台机器分别运行，把各自的 `~/.think-intensity/runs/<run>/`（只需要 `results/` 和 `data/manifest.json`）拷到一处，然后让技能做 merge。细则版本或评分模型不同的结果会被标为"不可直接比较"。

## 坦白说，它的局限

- 只看得到上面范围内的本机记录；你在其他工具里、会议上、脑子里做的决定，它看不到。
- Claude 的回复只保留开头、末尾和关键段落；截图不可见。
- 细则**未经**外部效度验证。适合追踪**自己随时间的变化**，不适合和他人比较。

## 目录结构

```
.claude-plugin/          plugin.json、marketplace.json
agents/ti-rater.md       评分员（固定模型，保证口径一致）
skills/think-intensity/
  SKILL.md               流程：提取 → 选择对话 → 分批 → 评分 → 复评 → 汇总 → 报告
  references/            rubric.md（细则 v4.5）、calibration.md（校准样例）
  scripts/               extract / select / batch / verify / sample / aggregate / render（纯 Python 3，无依赖）
  assets/report.html     报告模板
  assets/i18n/           zh.json（简体）、zh-Hant.json（繁體）、en.json
docs/                    自评打分表（Markdown + 交互页面）
```

## 许可

[MIT](LICENSE)

---

*把活交出去，把判断留下来。* 先跑一次，挑出最低的那个维度，一个月后再跑一次。
