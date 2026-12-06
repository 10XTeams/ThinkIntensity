# Think Intensity

**English** · [简体中文](README.zh-CN.md)

> How much of the thinking is still yours?
> A Claude Code plugin that reads your own sessions and shows you where you think hard, and where you've quietly stopped.

---

## 11:40 p.m.

You've been pairing with Claude Code all evening. It's going well. Claude refactored the payment module, wrote the tests, and reports back:

> ✅ All 42 tests pass. I also simplified the retry logic and removed an unused config flag.

You type `ok, commit and push`. You go to bed.

Three days later, a customer is charged twice. The "unused" flag was used by another service. The tests passed because they only covered the cases Claude chose to write. When you scroll back through the session, the truth is uncomfortable: **you never made a single decision in that conversation.** Claude decided the scope, changed the retry policy, deleted the flag and wrote the checks for itself. You approved a summary.

You weren't lazy. You were *fluent*. The answers looked right, the formatting was clean, and the green check mark felt like evidence.

That moment has a name.

## Cognitive surrender

In November 2026, Addy Osmani published an essay on X, [**Critical thinking when agents do the work**](https://x.com/addyosmani/article/2117512471930167377) ([post](https://x.com/addyosmani/status/2117512471930167377)). His argument: agents remove the friction that used to *force* us to think, so now thinking has to be put back on purpose. He describes a slope with three stages:

| Stage | What it looks like |
|---|---|
| **Cognitive offloading** | You hand over the work but keep the judgement and the ownership. Healthy. |
| **Deferral** | The AI's output becomes an input you no longer check. |
| **Cognitive surrender** | The AI's answer quietly becomes *your* answer, and it doesn't feel like you need to check. |

He also makes two points that stuck with us. **Polish is no longer a useful signal**: fluent, confident output tells you nothing about whether it's right. And you can **surrender verification itself**: when an agent writes both the code and the tests, a green test run can stand in for evidence it doesn't contain.

This isn't just one engineer's hunch. The research is catching up:

- **Wharton, 2026: "cognitive surrender" measured.** Steven Shaw and Gideon Nave, who coined the term, ran three preregistered experiments (N = 1,372, 9,593 trials) where people could consult an AI on reasoning problems. They did, on most trials. When the AI was right, accuracy rose about 25 points. When it was wrong, accuracy *fell* about 15 points below people with no AI at all, and confidence went **up** either way. People with higher trust in AI and lower need for cognition surrendered more. → [Thinking—Fast, Slow, and Artificial (SSRN)](https://papers.ssrn.com/abstract=6097646) · [Wharton summary](https://executiveeducation.wharton.upenn.edu/thought-leadership/wharton-at-work/2026/05/thinking-fast-slow-and-artificially/)
- **Microsoft Research, CHI 2025: confidence crowds out checking.** A survey of 319 knowledge workers across 936 real AI tasks found that the more people trusted GenAI, the less critical thinking they reported; the more they trusted *themselves*, the more they thought. Critical thinking didn't disappear. It moved toward verifying, integrating and stewarding AI output. → [Lee et al., The Impact of Generative AI on Critical Thinking](https://www.microsoft.com/en-us/research/?p=1135061)

So the question isn't "do you use AI too much?" Using AI is fine, and often makes you better. The real question is:

**When you work with Claude, which of those decisions are actually yours?**

You probably *think* you know. Most of us rate ourselves by our best sessions. Think Intensity rates you by all of them.

## What Think Intensity does

It reads your local Claude Code transcripts and grades **you**, not Claude.

1. **Splits your history into problems.** Not messages, not sessions: one problem from "here's what I want" to done (or abandoned), even across days.
2. **Asks how much each problem demanded.** A one-line rename and a database migration that touches production shouldn't be judged the same way. Each problem is rated on uncertainty, number of key decisions, consequence (reversible? outward-facing?), novelty and conflict.
3. **Scores five things you did or didn't do** — and *who* did it: **you**, **Claude** (and you accepted), or **nobody**.

| Dimension | The question |
|---|---|
| **Clear intent** | Did you state the goal, constraints and "done" *before* Claude started, or did Claude have to guess? |
| **Own judgement** | On key decisions, did you give your own view, compare or push back, or just accept? |
| **Verification** | Did you look at real evidence before approving, or only at the summary? |
| **Understanding** | Do you know which trade-offs Claude made, and why? |
| **Ownership & standards** | Did you review before anything irreversible or outward-facing, and keep what you learned? |

Plus five attitudes drawn from the classic disposition research: **truth-seeking, open-mindedness, curiosity, independence, prudence**.

4. **Places you on a reliance spectrum, per task type.** Delegating a routine task completely is *good*. Surrendering a key decision is not. So you get a position for each kind of work:

| | |
|---|---|
| **Avoidance** | Not using AI where it would clearly help |
| **Over-control** | Won't let go of small things |
| **Augmented** | Using AI to think more deeply |
| **Sensible delegation** | Hands the work over, keeps the judgement |
| **Passive acceptance** | Claude's output is adopted without checking |
| **Surrendered judgement** | Claude's answer quietly becomes your conclusion |

5. **Double-checks itself.** Parallel rater agents score against a fixed rubric with calibration examples; a sample is re-scored independently to measure agreement.
6. **Writes you a report**, local HTML with one-click PDF, in a consulting-style layout: a plain-language summary, where you're strong, what to fix first, and **your own words quoted as evidence**, so every judgement can be traced back to a real moment.

## Try it

```
/plugin marketplace add 10XTeams/ThinkIntensity
/plugin install think-intensity@think-intensity
```

Then just ask Claude Code:

- *"Evaluate my think intensity for the last 30 days"*
- *"Quick re-test, only the Pose3D and Opera projects"* (sampling mode, much cheaper)
- *"Make a PDF"* (or click **Export PDF** in the report)
- *"Merge the results from this machine and my laptop"*

You stay in control the whole way: it lists your projects (turns, characters, conversations, last date), you pick which projects and conversations go in, it shows an estimated token cost, and nothing is scored until you confirm.

### Report language

- **Auto-detected** from what *you* typed in the selected conversations (code, paths and links ignored). Chinese is split into Simplified and Traditional.
- **Confirmed before scoring**: you'll be asked once, with the detected language as default. Or say it upfront: *"report in English"*.
- It has to be fixed before scoring, because problem titles and reasons are written by the raters in that language. Your quotes always stay in the original.
- Built-in UI text for English, Simplified Chinese and Traditional Chinese (`assets/i18n/`); any other language is translated from English at render time.

## Where the rubric comes from

Think Intensity takes the long-established structure of critical-thinking research and moves it from the exam room into your AI work:

| Source | What we took |
|---|---|
| Addy Osmani, [*Critical thinking when agents do the work*](https://x.com/addyosmani/article/2117512471930167377) (X, 2026) | The offloading → deferral → surrender spectrum; intent debt; "polish isn't a signal"; surrendering verification |
| Shaw & Nave, [*Thinking—Fast, Slow, and Artificial*](https://papers.ssrn.com/abstract=6097646) (Wharton, 2026) | The concept and evidence for cognitive surrender; trust and need for cognition as drivers |
| Lee et al., [*The Impact of Generative AI on Critical Thinking*](https://www.microsoft.com/en-us/research/?p=1135061) (CHI 2025) | Critical thinking shifting toward verification, integration and task stewardship |
| Facione, [*The Delphi Report*](https://philarchive.org/rec/FACCTA) (APA, 1990) | Expert consensus definition: interpretation, analysis, evaluation, inference, explanation, self-regulation, plus dispositions |
| **CCTST** / **CCTDI** (California Critical Thinking Skills Test / Disposition Inventory) | Skill dimensions; the five attitudes (truth-seeking, open-mindedness, curiosity…) |
| **W-GCTA** (Watson-Glaser Critical Thinking Appraisal) | Recognizing assumptions, evaluating arguments, drawing inferences |
| **HCTA** (Halpern Critical Thinking Assessment) | Hypothesis testing, likelihood and uncertainty, decision making |

An overview of these standardized instruments: [Stanford Encyclopedia of Philosophy — Critical Thinking: Assessment](https://plato.stanford.edu/entries/critical-thinking/assessment.html).

Standardized tests answer *"can I think?"*. Think Intensity answers *"did I actually think, in my real work with AI?"*. You can be strong at the first and still be surrendering in the second.

The full scoring rules are in [`references/rubric.md`](skills/think-intensity/references/rubric.md) (v4.5) with [calibration examples](skills/think-intensity/references/calibration.md). Prefer to rate yourself by hand first? There's a 16-item self-assessment scorecard (Chinese) in [`docs/`](docs/AI时代批判性思维打分表.md), also as an [interactive page](docs/scorecard.html).

## Your data stays yours

- Reads only local transcripts in `~/.claude/projects`.
- Scoring runs as subagents under your own Claude account.
- Every intermediate file and the report go to `~/.think-intensity/runs/<timestamp>/`. Nothing is uploaded or published.
- The report quotes your own words, so read it before you share it.
- Sessions that ran the evaluation itself are excluded automatically.

## What's in scope

Only **interactive Claude Code on this machine**:

| | |
|---|---|
| ✅ Included | Terminal (`claude`); the VS Code extension and forks (Cursor, Windsurf…); JetBrains plugin; Neovim / Emacs via the IDE protocol; the Code tab in Claude Desktop |
| ❌ Programmatic | `sdk-*` sessions (`claude -p`, Agent SDK, scripts) are excluded by default. **This also excludes Agent-SDK-based front-ends such as Zed (via ACP)**, even if you typed every message |
| ❌ Not on this machine | Claude Code on the web (claude.ai/code) and cloud sessions; GitHub Actions; Claude in Slack; regular claude.ai / Desktop chats |
| ❌ Other tools | Codex, GitHub Copilot and other non-Claude-Code assistants |

Files your editor attaches automatically (open file, selection) don't count as your words; they are kept only as `[IDE 打开: file]` / `[IDE 选中: file]` markers. Extraction prints turns per source and how many sessions were excluded. Use `--skip-entrypoints ''` to keep every source, or `--entrypoints cli,claude-vscode` to keep only some.

## Cost

About 1.2 tokens per character of transcript. A full 30-day run (~1,300 turns, ~1.4M characters) including the double-rating check is roughly **1.8M tokens**. Sampling mode (latest 40 turns per project) usually stays **under 500K**.

## Multiple machines

Run it on each machine, copy each `~/.think-intensity/runs/<run>/` (only `results/` and `data/manifest.json` are needed) into one place, and ask the skill to merge. Results from a different rubric version or rater model are flagged as not directly comparable.

## Honest limits

- It only sees the local transcripts above. Decisions you made in other tools, in meetings or in your head are invisible.
- Claude's replies are kept only in part (opening, ending, key paragraphs). Screenshots aren't visible.
- The rubric has **not** been externally validated. Use it to track **your own change over time**, not to compare yourself with others.

## Project layout

```
.claude-plugin/          plugin.json, marketplace.json
agents/ti-rater.md       the rater (fixed model so scores stay comparable)
skills/think-intensity/
  SKILL.md               extract → select → batch → rate → re-rate → aggregate → report
  references/            rubric.md (v4.5), calibration.md
  scripts/               extract / select / batch / verify / sample / aggregate / render (Python 3, no deps)
  assets/report.html     report template
  assets/i18n/           zh.json, zh-Hant.json, en.json
docs/                    self-assessment scorecard (Markdown + interactive HTML)
```

## License

[MIT](LICENSE)

---

*Hand off the work. Keep the judgement.* Run it once, pick the lowest dimension, and run it again in a month.
