"""Aggregate explicitly supplied Codex JSONL usage records without exporting content."""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

FIELDS = ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")
SAFE_LABEL = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


def parse_time(value):
    timestamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if timestamp.tzinfo is None:
        raise ValueError("timestamp must have timezone")
    return timestamp.astimezone(timezone.utc)


def safe_label(value):
    return value if isinstance(value, str) and SAFE_LABEL.fullmatch(value) else "unknown"


def aggregate(sources, now, days):
    start = now - timedelta(days=days)
    counts = Counter()
    rows = defaultdict(Counter)
    seen_responses = set()
    seen_files = set()

    for source in sources:
        source = Path(source)
        if not source.exists():
            counts["missing_sources"] += 1
            continue
        paths = [source] if source.is_file() else source.rglob("*.jsonl")
        for path in paths:
            if path.is_symlink() or not path.is_file():
                continue
            try:
                identity = path.resolve()
                if identity in seen_files:
                    continue
                seen_files.add(identity)
                counts["files_seen"] += 1
                with path.open(encoding="utf-8") as stream:
                    contexts = {}
                    active = None
                    for line in stream:
                        try:
                            event = json.loads(line)
                            timestamp = parse_time(event["timestamp"])
                            payload = event.get("payload") or {}
                            if not isinstance(payload, dict):
                                raise ValueError("payload")
                        except (ValueError, TypeError, KeyError, AttributeError):
                            counts["invalid_lines"] += 1
                            continue
                        kind = event.get("type")
                        if kind == "turn_context":
                            active = payload.get("turn_id")
                            if not isinstance(active, str) or not active:
                                active = None
                            model = safe_label(payload.get("model"))
                            effort = safe_label(payload.get("effort"))
                            if active:
                                contexts[active] = (model, effort)
                            if start <= timestamp <= now:
                                rows[(timestamp.date().isoformat(), model, effort)]["turns"] += 1
                            continue
                        if not start <= timestamp <= now:
                            continue
                        turn_id = payload.get("turn_id")
                        context_id = turn_id if isinstance(turn_id, str) and turn_id else active
                        model, effort = contexts.get(context_id, ("unknown", "unknown"))
                        key = (timestamp.date().isoformat(), model, effort)
                        if kind == "token_usage_record":
                            response_id = payload.get("response_id")
                            if not isinstance(response_id, str) or not response_id:
                                counts["usage_without_response_id"] += 1
                                continue
                            if response_id in seen_responses:
                                counts["duplicate_response_records"] += 1
                                continue
                            usage = payload.get("usage")
                            if not isinstance(usage, dict):
                                counts["invalid_usage_records"] += 1
                                continue
                            values = {field: usage.get(field) for field in FIELDS}
                            required = (values["input_tokens"], values["output_tokens"])
                            if any(type(v) is not int or v < 0 for v in required):
                                counts["invalid_usage_records"] += 1
                                continue
                            invalid_optional = any(v is not None and (type(v) is not int or v < 0) for v in (values["cached_input_tokens"], values["reasoning_output_tokens"]))
                            if invalid_optional:
                                counts["invalid_usage_records"] += 1
                                continue
                            invalid_subset = (values["cached_input_tokens"] is not None and values["cached_input_tokens"] > values["input_tokens"]) or (values["reasoning_output_tokens"] is not None and values["reasoning_output_tokens"] > values["output_tokens"])
                            if invalid_subset:
                                counts["invalid_usage_records"] += 1
                                continue
                            seen_responses.add(response_id)
                            rows[key]["usage_records"] += 1
                            for field, value in values.items():
                                if value is None:
                                    counts["missing_" + field] += 1
                                else:
                                    rows[key][field] += value
                        elif kind == "response_item" and payload.get("type") in ("function_call", "custom_tool_call"):
                            rows[key]["tool_calls"] += 1
                        elif kind == "event_msg" and payload.get("type") == "token_count":
                            counts["cumulative_snapshots_ignored"] += 1
            except (OSError, UnicodeError):
                counts["unreadable_files"] += 1

    keys = ("turns", "usage_records", *FIELDS, "tool_calls")
    output_rows = [{"date_utc": d, "model": m, "effort": e, **{k: values[k] for k in keys}} for (d, m, e), values in sorted(rows.items())]
    return {
        "window_start_utc": start.isoformat(),
        "window_end_utc": now.isoformat(),
        "counts": dict(sorted(counts.items())),
        "totals": {k: sum(row[k] for row in output_rows) for k in keys},
        "rows": output_rows,
        "limitations": ["Only explicit sources and supported structured events are counted.", "Turns and responses are not completed tasks or subscription allowance.", "Cached input and reasoning output are subsets; ignored cumulative snapshots are not summed."],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Aggregate selected usage records without exporting conversation content.")
    parser.add_argument("--source", action="append", required=True, help="JSONL file or directory; may be supplied multiple times")
    parser.add_argument("--output", required=True, help="New JSON output file; existing files are never overwritten")
    parser.add_argument("--days", type=int, default=30)
    parser.add_argument("--as-of", help="UTC-aware ISO 8601 window end; default is current UTC")
    args = parser.parse_args(argv)
    if args.days < 1:
        parser.error("--days must be positive")
    try:
        now = parse_time(args.as_of) if args.as_of else datetime.now(timezone.utc)
        result = aggregate(args.source, now, args.days)
        with Path(args.output).open("x", encoding="utf-8") as stream:
            json.dump(result, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    except (OSError, ValueError):
        print("Cannot read a source or create the output; check permissions, timestamp, and whether output already exists.", file=sys.stderr)
        return 1
    print("Aggregate saved; inspect coverage and limitations before using it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
