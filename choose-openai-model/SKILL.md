---
name: choose-openai-model
description: Help a user select OpenAI models for ChatGPT, Codex, or API work by combining current official information, independent benchmarks, personal constraints, and an evidence-bounded report. Use for model or reasoning-effort selection and optional recurring model research.
---

# Choose an OpenAI model

Help the user decide which models fit their own work. Before recommending, identify their products (ChatGPT, Codex, API, or a combination), account count and relevant plan or billing type, each account's known model availability, usage frequency and volume, task types, quality and latency needs, and budget or quota limits. Use already authorized context; ask concise questions for missing facts that would change the recommendation, such as an unknown subscription. Do not request account credentials, tokens, or API keys. If the user declines or cannot provide information, proceed with explicitly provisional choices and unknowns rather than inventing facts. Do not combine accounts as one allowance.

Search and open current official information for the relevant product's models, availability, pricing, plan limits, speed modes and retirements. Check comparable independent benchmarks, their task definitions and versions. Account availability cannot be inferred from API availability or benchmark listings. Use [the research method](references/research-method.md); for optional explicitly authorized local usage analysis read [local usage](references/local-usage.md).

Return two deliverables:

1. **Brief answer in the chat:** up to three ranked recommendations with scenario fit, important third-party quality metrics and, when available, independently measured API cost per benchmark task. Cite sources and identify benchmark, effort and date. Missing or incomparable metrics remain unknown. Do not conflate cost per benchmark task, API unit rates, personal cost, or subscription usage.
2. **Detailed Chinese report:** save a dated, non-overwriting report and public source snapshot in the user's requested location, or in a new `model-research/` directory in the current workspace. Include methodology, scope and user constraints, seven scenario-ranked options when defensible, model and effort comparisons, non-priority models with data, source links, actual usage limitations, relevant 5-hour/weekly quota risk and uncertainty. See [research method](references/research-method.md). If a user requests a different report language, follow that request.

Only create or change an automation when requested and authorized. For recurring work read [recurring research](references/recurring-research.md); distinguish saved settings from an actually verified future run. Stop model calls on quota exhaustion and do not retry. Never purchase credits, change billing, run expensive tests, use an API key, or publish personal data without explicit authorization.