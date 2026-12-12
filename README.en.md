# Choose an OpenAI Model

[中文](README.md) · English · [Project](https://github.com/Leestars21/choose-openai-model)

Choose models and reasoning effort for ChatGPT, Codex or the OpenAI API based on your tasks, budget and account constraints. Each recommendation checks relevant current official sources and distinguishes public evidence from account-specific unknowns.

[Installation](#installation) · [Examples](#examples) · [Evidence and privacy](#evidence-and-privacy) · [Feedback](https://github.com/Leestars21/choose-openai-model/issues)

## When to use it

- Compare models and reasoning effort for research writing, debugging or everyday work.
- Choose across accounts, products and budgets, keeping availability and allowances separate.
- Compare relevant public evaluations while distinguishing API unit rates, benchmark task cost, subscription allowances and personal records.
- Optionally summarize authorized local structured usage or arrange explicitly requested recurring research.

Routine questions receive a chat response. Detailed reports, file outputs and recurring tasks are created when you request them.

## Installation

Use a Codex environment supporting Agent Skills. You can ask Codex:

```text
Install the choose-openai-model/ skill from
https://github.com/Leestars21/choose-openai-model into my user-level skill directory.
Check for an existing installation first; preserve its contents and explain how to update it.
```

Alternatively, download or clone the repository and copy the entire `choose-openai-model/` directory into the user-level skill directory your environment supports. Environments supporting `~/.codex/skills` can use `~/.codex/skills/choose-openai-model/`; on Windows this is `%USERPROFILE%\.codex\skills\choose-openai-model\`.

Start a new chat to check that `$choose-openai-model` is available.

## Examples

Describe the product, tasks, budget and known account constraints. You do not need to provide keys or credentials.

```text
Use $choose-openai-model to choose a Codex model and reasoning effort.
I mainly write research and debug code on a limited budget.
Compare suitable choices and identify account allowances that still need confirmation.
```

```text
Use $choose-openai-model to compare API models I am authorized to use.
Consider response quality, latency and unit pricing, with sources and suitable tasks.
Answer in chat without creating a report or running paid tests.
```

For detailed reports, local statistics or recurring research, specify the destination, permitted records and execution scope separately.

## Evidence and privacy

Recommendations need internet access to verify official sources and select comparable independent evaluations. Public model names or benchmark entries do not establish account access. Benchmark performance does not establish your personal task success rate.

Optional local aggregation processes explicitly authorized structured records without exporting conversation text. Records may be incomplete and cannot establish account-wide allowances, subscription deductions or task success. The skill does not require an API key and does not independently buy credits, run paid tests or publish personal data.

Read more:

- [Evidence and reporting method](choose-openai-model/references/research-method.md)
- [Optional local usage aggregation](choose-openai-model/references/local-usage.md)
- [Recurring research authorization and verification](choose-openai-model/references/recurring-research.md)

## Development and validation

Optional aggregation and maintenance scripts use Python 3.9+ and the standard library. Installing the skill requires no Python packages. After changes, run:

```text
python -m unittest discover -s tests
```

Environments with Skill Creator can also run its `quick_validate.py` against `choose-openai-model/`. See [AGENTS.md](AGENTS.md) for maintenance rules and [release-data maintenance](choose-openai-model/references/release-maintenance.md) for updating model information.

## Feedback and license

Report errors, evidence gaps or suggestions through [Issues](https://github.com/Leestars21/choose-openai-model/issues). Pull requests are welcome. Include task type, redacted input, observed results and expected behavior without sharing keys, private logs or conversations.

This project uses the [MIT License](LICENSE).
