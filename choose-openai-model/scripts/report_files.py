"""Create dated report files exclusively; never overwrite an existing report."""
from datetime import datetime
from pathlib import Path


def save_report(directory, content, now=None):
    now = now or datetime.now().astimezone()
    root = Path(directory)
    root.mkdir(parents=True, exist_ok=True)
    base = now.strftime("%Y-%m-%d")
    timestamp = now.strftime("%H%M%S")
    for index in range(10000):
        suffix = "" if index == 0 else f"_{timestamp}" if index == 1 else f"_{timestamp}_{index}"
        target = root / f"{base}{suffix}.md"
        try:
            with target.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(content)
            return target
        except FileExistsError:
            continue
    raise FileExistsError("Unable to create a unique report name")
