# Choose an OpenAI Model

[中文](README.md) | English

Project: [Leestars21/choose-openai-model](https://github.com/Leestars21/choose-openai-model)

This Codex skill helps users select suitable models and reasoning efforts for ChatGPT, Codex, and the OpenAI API. It first learns the user's needs and account constraints, then considers current official information and traceable independent evaluations.

## Features

- Consider subscription or billing, usage, tasks, budgets, latency, and quality separately for each account.
- Present three recommendations in chat and a detailed report with seven candidates when supported, comparisons, sources, and uncertainty.
- Compare benchmark quality with API cost per benchmark task while distinguishing API rates, actual costs, and subscription limits.
- Optionally aggregate authorized local structured usage records without exporting conversation text or requesting credentials.
- Support recurring research when requested; report generation alone does not create a schedule.

## Requirements

A Codex client with skill support and internet access. The optional aggregation utility needs Python 3.9 or later and uses only the standard library. Recurring research requires a Codex environment with native automation support. Independent evaluations, account availability and usage data can be incomplete.

## Installation

### Ask Codex to install

```text
Install the choose-openai-model skill from https://github.com/Leestars21/choose-openai-model.
```

### Manual installation

Clone this repository and copy its `choose-openai-model` directory to `~/.codex/skills/choose-openai-model`; on Windows use `%USERPROFILE%\.codex\skills\choose-openai-model`. Restart or reload your skill-capable client.

## Example

```text
Help me choose OpenAI models for research writing, code debugging, and daily questions. Ask about my subscription and usage, then provide the top three and a detailed report.
```

Specify whether a recurring report is wanted.

## Validation and limitations

Use Codex `skill-creator`'s `quick_validate.py` on the skill directory, or run `python -m unittest discover -s tests` from the repository root. The optional tool supports only some structured log formats and does not represent all account activity. Personal success rates or quota risks cannot be calculated without adequate evidence. Public benchmark performance does not guarantee individual outcomes.

## Feedback

Report issues or suggestions through Issues or Pull Requests. Never submit credentials, account information, private logs, or conversations.

## License

MIT; see [LICENSE](LICENSE).
