"""Compare an already verified release list to a baseline; does not fetch or publish."""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

MODEL_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{0,79}$")
OFFICIAL = {"openai.com", "developers.openai.com", "platform.openai.com", "learn.chatgpt.com", "help.openai.com"}


def validate_release(item):
    if not isinstance(item, dict):
        raise ValueError("release must be an object")
    identifier = item.get("id")
    if not isinstance(identifier, str) or not MODEL_ID.fullmatch(identifier):
        raise ValueError("invalid model identifier")
    released = date.fromisoformat(item["released"])
    parsed = urlparse(item["source"])
    if parsed.scheme != "https" or parsed.hostname not in OFFICIAL or parsed.username or parsed.password or parsed.port:
        raise ValueError("release source must be an official HTTPS URL")
    products = item.get("products")
    if not isinstance(products, list) or not products or any(p not in {"ChatGPT", "Codex", "API", "Work"} for p in products):
        raise ValueError("invalid products")
    return identifier, released


def find_candidates(baseline, observations):
    if not isinstance(baseline, dict) or not isinstance(observations, list):
        raise ValueError("invalid release data")
    since = date.fromisoformat(baseline["baseline_date"])
    known = set()
    for entry in baseline["models"]:
        identifier, _ = validate_release(entry)
        if identifier in known:
            raise ValueError("duplicate baseline identifier")
        known.add(identifier)
    result = []
    seen = set()
    for item in observations:
        identifier, released = validate_release(item)
        if identifier in seen:
            raise ValueError("duplicate observed identifier")
        seen.add(identifier)
        if identifier not in known and released > since:
            result.append(item)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", help="JSON baseline file")
    parser.add_argument("observations", help="JSON array of externally verified release records")
    args = parser.parse_args()
    try:
        baseline = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
        observations = json.loads(Path(args.observations).read_text(encoding="utf-8"))
        print(json.dumps(find_candidates(baseline, observations), ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError):
        print("Invalid or unreadable release data; no change made.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
