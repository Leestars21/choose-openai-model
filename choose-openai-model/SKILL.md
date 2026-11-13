---
name: choose-openai-model
description: Help a user select OpenAI models for ChatGPT, Codex, or API work by combining current official information, independent benchmarks, personal constraints, and an evidence-bounded report. Use for model or reasoning-effort selection and optional recurring model research.
---

# Choose an OpenAI model

Help the user decide which models fit their own work. Before recommending, identify their products (ChatGPT, Codex, API, or a combination), account count and relevant plan or billing type, each account's known model availability, usage frequency and volume, task types, quality and latency needs, and budget or quota limits. Use already authorized context; ask concise questions for missing facts that would change the recommendation, such as an unknown subscription. Do not request account credentials, tokens, or API keys. If the user declines or cannot provide information, proceed with explicitly provisional choices and unknowns rather than inventing facts. Do not combine accounts as one allowance.

Search and open current official information for the relevant product's models, availability, pricing, plan limits, speed modes and retirements. Check comparable independent benchmarks, their task definitions and versions. Account availability cannot be inferred from API availability or benchmark listings. Use [the research method](references/research-method.md); for optional explicitly authorized local usage analysis read [local usage](references/local-usage.md).

Answer in chat at the level of detail the user needs, with the best-supported recommendation, relevant alternatives, citations and important uncertainty. Include benchmark metrics and independently measured API cost per benchmark task only when relevant and comparable. Identify the benchmark, effort and date. Do not conflate benchmark cost, API unit rates, personal cost, or subscription usage.

Create a detailed report and source snapshot only when the user requests a report or file. Use their requested location; otherwise use a new `model-research/` directory in the current workspace. Keep dated reports non-overwriting and follow the requested language. See [research method](references/research-method.md); include only defensible comparisons and clearly identify missing account-specific data.

Only create or change an automation when requested and authorized. For recurring work read [recurring research](references/recurring-research.md); distinguish saved settings from an actually verified future run. Stop model calls on quota exhaustion and do not retry. Never purchase credits, change billing, run expensive tests, use an API key, or publish personal data without explicit authorization.
