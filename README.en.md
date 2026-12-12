# Choose OpenAI Model

Choose OpenAI models and reasoning effort for your tasks, budget and account constraints.

[中文](README.md) · [Get started](#get-started) · [Decision example](#decision-example) · [Evidence and privacy](#evidence-and-privacy) · [Feedback](https://github.com/Leestars21/choose-openai-model/issues)

## Decision example

**Synthetic decision · Built 2026-12-13.** A/B are fictional candidates with given conditions; no online research or model calls were performed.

**Your request**

> Use `$choose-openai-model` for a located Python data-processing bug. My budget is limited; I need a timely fix and explanation. Give a recommendation without paid tests.

**Given candidate conditions**

| Candidate | Synthetic conditions, not real account or benchmark evidence |
| --- | --- |
| A | Assumed authorized; default effort meets this example's budget and response needs |
| B | Assumed authorized; higher effort available; budget and latency remain unverified |

**Example recommendation**

- **Start with A at default effort:** This is a located, small fix, and A's given conditions meet the constraints.
- **Do not choose B yet:** The example has no evidence that its budget and response conditions fit.
- **When to compare again:** For work spanning multiple files, verify B's cost and latency before comparing higher reasoning effort.
- **Not verified:** Real model IDs, sources, prices, account allowance and reset time; source verification dates are still pending here.

A real task replaces A/B with verified candidates and dated sources. This illustrates a conditional choice, not a permanent model ranking. [Read the evidence method](choose-openai-model/references/research-method.md).

## Get started

Use a Codex environment supporting Agent Skills to research choices for ChatGPT, Codex and the OpenAI API. Ask Codex to install it:

```text
Install the choose-openai-model/ skill from
https://github.com/Leestars21/choose-openai-model into my user-level skill directory.
Check for an existing installation first; preserve its contents and explain how to update it.
```

Alternatively, download or clone the repository and copy the entire `choose-openai-model/` directory into the user-level skill directory your environment supports. Environments supporting `~/.codex/skills` can use `~/.codex/skills/choose-openai-model/`; on Windows this is `%USERPROFILE%\.codex\skills\choose-openai-model\`.

Start a new chat to check that `$choose-openai-model` is available, then send the request above. Describe the product, task, budget and known account conditions; no keys or credentials are needed.

## More decisions

- **Research writing and everyday work:** Compare models and effort by quality, latency and usage frequency.
- **Multiple accounts or products:** Check access and allowances separately for each account.
- **API choices:** Compare authorized models, distinguishing API unit rates, benchmark task cost and realized personal cost.

```text
Use $choose-openai-model to compare API models I am authorized to use.
Consider response quality, latency and unit pricing, with sources and suitable tasks.
Answer in chat without creating a report or running paid tests.
```

Routine questions receive a chat response. For detailed reports, local usage statistics or recurring research, specify the destination, permitted records and execution scope separately.

## Evidence and privacy

Each research task verifies current official sources online, selects comparable independent evaluations and records sources and verification dates. README examples illustrate the decision process without fixing long-term model rankings, prices or account allowances. Public model names or benchmark entries do not establish account access. Benchmark performance does not establish your personal task success rate.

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
