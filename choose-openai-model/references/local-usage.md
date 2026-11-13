# Optional local usage aggregation

Use only after the user authorizes reading local usage logs. The script processes explicit paths supplied by the operator; it does not discover logs, access the network, read credentials, or export text. Example:

```text
python scripts/aggregate_usage.py --source /path/to/jsonl-directory --output /path/to/new-aggregate.json --days 30
```

The output must be a new file. Results use UTC dates and a rolling UTC window. The utility supports JSONL `turn_context` and per-response `token_usage_record` events with a unique `response_id`; it deduplicates response IDs and requires nonnegative integer input/output token counts. It ignores cumulative `token_count` snapshots, records without unique IDs and unsupported schemas. Other surfaces may not emit these records: zero supported records is not zero usage. Counts, malformed lines and ignored events quantify coverage only within the provided readable files, not the whole account. Context attribution follows explicit turn ID or the most recent context in the same file and may be incomplete. Inspect aggregate output and its limitations before using it.

Never present turn or response counts as task success or quota consumption. Cached input is part of input; reasoning output is part of output. Do not sum those subsets twice. Reset times and remaining allowances are not inferred by this script.
