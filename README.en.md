# Choose an OpenAI Model

[中文](README.md) | English · [Project](https://github.com/Leestars21/choose-openai-model)

This Codex skill helps you choose models and reasoning effort for ChatGPT, Codex or the OpenAI API based on your tasks, budget and account constraints. Recommendations use current official sources and disclose availability and evidence gaps.

## What it does

- Compare models for research, coding and everyday work, keeping accounts separate.
- Distinguish API pricing, subscription allowances, benchmark cost and personal usage without assuming account access.
- Compare relevant public evaluations and optionally summarize authorized local structured usage records.
- Answer at the appropriate depth; produce a detailed file only when requested. Recurring research requires an explicit request.

## Install and use

Ask Codex:

```text
Install the choose-openai-model skill from https://github.com/Leestars21/choose-openai-model.
```

Or clone the repository and copy `choose-openai-model/` to `~/.codex/skills/choose-openai-model` (Windows: `%USERPROFILE%\.codex\skills\choose-openai-model`). Start a new session after installation.

```text
I mainly write research and debug code on a limited budget. Help me choose a Codex model and reasoning effort.
```

## Requirements and limits

Requires a skill-capable Codex client and internet access. Optional usage aggregation uses Python 3.9+ and its standard library. Local records may be incomplete and do not prove account-wide quota or task success; public benchmarks do not guarantee personal outcomes. Run `python -m unittest discover -s tests` or validate the skill with `skill-creator`'s `quick_validate.py`. Issues and pull requests are welcome; do not share keys, private logs or conversations. MIT license; see [LICENSE](LICENSE).
