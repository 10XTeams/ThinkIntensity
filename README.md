# Think Intensity

**English** · [简体中文](README.zh-CN.md)

A Claude Code plugin that measures how much critical thinking **you** put into working with AI, based on your own local session history.

```
/plugin marketplace add 10XTeams/ThinkIntensity
/plugin install think-intensity@think-intensity
```

Then ask Claude Code: *"Evaluate my think intensity for the last 30 days."*

<p align="center"><img src="docs/images/report-summary.en.png" width="820" alt="Report cover and executive summary"></p>
<p align="center"><sub>Sample report: real scores, anonymized projects and quotes.</sub></p>

## Why

*"All tests pass ✅"* → `ok, commit` → ship. With agents it's easy to approve a summary without making a single decision.

Addy Osmani calls where this ends up **cognitive surrender**: the AI's answer quietly becomes yours ([*Critical thinking when agents do the work*](https://x.com/addyosmani/article/2117512471930167377), X). Research backs this up:

- **Shaw & Nave, Wharton 2026** ([SSRN](https://papers.ssrn.com/abstract=6097646)): with AI help, accuracy rose ~25 pts when the AI was right and fell ~15 pts when it was wrong. Confidence rose in both cases.
- **Lee et al., Microsoft Research, CHI 2025** ([paper](https://www.microsoft.com/en-us/research/?p=1135061)): the more knowledge workers trusted GenAI, the less critical thinking they reported.

Think Intensity shows where you stand, based on what you actually did rather than what you remember doing.

## What it measures

Your history is split into **problems** (one goal, from ask to done). Each problem is rated by how demanding it is, then scored on who did the thinking: **you**, **Claude** (and you accepted it), or **nobody**.

| Dimension | Question |
|---|---|
| Clear intent | Did you state goal, constraints and "done" before Claude started? |
| Own judgement | On key decisions, did you form your own view or just accept? |
| Verification | Did you check real evidence, or only the summary? |
| Understanding | Do you know which trade-offs Claude made, and why? |
| Ownership & standards | Did you review before irreversible or outward-facing actions? |

<img src="docs/images/report-habits.en.png" alt="Five habits per task type, as radar charts">

It also scores five **attitudes** (truth-seeking, open-mindedness, curiosity, independence, prudence) and places you on a **reliance spectrum** for each task type:

<img src="docs/images/report-spectrum.en.png" alt="Reliance spectrum: where each task type lands">

Handing off routine work completely counts as good. Surrendering a key decision doesn't.

Parallel rater agents score against a fixed [rubric](skills/think-intensity/references/rubric.md) (v4.5) with [calibration examples](skills/think-intensity/references/calibration.md), and a sample is re-rated to check agreement. The output is a local **HTML / PDF report** that quotes your own words as evidence and points to the exact tasks where something was missing:

<img src="docs/images/report-cases.en.png" alt="Case cards: key decisions in each task and what was missing">

## Usage

```
Evaluate my think intensity for the last 30 days
Quick re-test, only the Pose3D and Opera projects     # sampling mode, cheaper
Make a PDF
Merge the results from this machine and my laptop
```

You choose which projects and conversations are included, see an estimated token cost, and confirm before anything is scored.

<details>
<summary><b>Report language</b></summary>

- The language is detected from what you typed in the selected conversations (code, paths and links are ignored). Simplified and Traditional Chinese are told apart.
- You confirm the language once before scoring, or set it upfront (*"report in English"*). It must be fixed before scoring because raters write titles and reasons in it. Your quotes stay in the original language.
- English, 简体中文 and 繁體中文 are built in (`assets/i18n/`). Other languages are translated from English at render time.
</details>

<details>
<summary><b>Scope</b></summary>

Only **interactive Claude Code on this machine** (`~/.claude/projects`) is included.

| | |
|---|---|
| ✅ Included | Terminal; VS Code extension and forks (Cursor, Windsurf…); JetBrains; Neovim / Emacs via IDE protocol; Claude Desktop Code tab |
| ❌ Programmatic | `sdk-*` sessions (`claude -p`, Agent SDK) are excluded by default. This also excludes Agent-SDK front-ends such as Zed (ACP) |
| ❌ Not local | claude.ai/code and cloud sessions; GitHub Actions; Claude in Slack; regular claude.ai / Desktop chats |
| ❌ Other tools | Codex, GitHub Copilot, etc. |

Context your editor attaches (open file, selection) doesn't count as your words. Use `--skip-entrypoints ''` to keep every source, or `--entrypoints cli,claude-vscode` to choose which ones to keep.
</details>

<details>
<summary><b>Multiple machines</b></summary>

Run the plugin on each machine, then copy each `~/.think-intensity/runs/<run>/` (only `results/` and `data/manifest.json` are needed) into one place and ask it to merge. Results from a different rubric version or rater model are flagged as not directly comparable.
</details>

## Privacy

- It reads local transcripts only. Scoring runs as subagents under your own Claude account.
- All output goes to `~/.think-intensity/runs/<timestamp>/`. Nothing is uploaded.
- The report quotes you, so read it before you share it.

## Cost

About 1.2 tokens per character. A full 30-day run (~1,300 turns) with re-rating uses **~1.8M tokens**. Sampling mode (latest 40 turns per project) usually stays **under 500K**.

## Sources

| Source | Used for |
|---|---|
| Addy Osmani, [*Critical thinking when agents do the work*](https://x.com/addyosmani/article/2117512471930167377) ([post](https://x.com/addyosmani/status/2117512471930167377)), X, 2026 | Offloading → deferral → surrender spectrum; intent debt; surrendering verification |
| Shaw & Nave, [*Thinking—Fast, Slow, and Artificial*](https://papers.ssrn.com/abstract=6097646), Wharton, 2026 ([summary](https://executiveeducation.wharton.upenn.edu/thought-leadership/wharton-at-work/2026/05/thinking-fast-slow-and-artificially/)) | Cognitive surrender: concept and evidence |
| Lee et al., [*The Impact of Generative AI on Critical Thinking*](https://www.microsoft.com/en-us/research/?p=1135061), CHI 2025 | Shift toward verification and task stewardship |
| Facione, [*The Delphi Report*](https://philarchive.org/rec/FACCTA), APA, 1990 | Consensus definition of critical-thinking skills and dispositions |
| CCTST / CCTDI, W-GCTA, HCTA ([overview](https://plato.stanford.edu/entries/critical-thinking/assessment.html)) | Skill dimensions and the five attitudes |

A 16-item self-assessment scorecard (Chinese) that maps to these instruments is in [`docs/`](docs/AI时代批判性思维打分表.md) ([interactive](docs/scorecard.html)).

## Limitations

- It only sees the local transcripts listed under Scope. Claude's replies are partly truncated, and screenshots aren't visible.
- The rubric is **not externally validated**. Use it to track your own change over time, not to compare yourself with others.

## Layout

```
agents/ti-rater.md          rater (fixed model)
skills/think-intensity/
  SKILL.md                  extract → select → batch → rate → re-rate → aggregate → report
  references/               rubric.md, calibration.md
  scripts/                  Python 3, no dependencies
  assets/                   report.html, i18n/
docs/                       self-assessment scorecard
```

## License

[MIT](LICENSE)
