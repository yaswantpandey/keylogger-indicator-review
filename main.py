"""Correlate input-monitoring indicators in exported process telemetry."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

INPUT = {"keyboard_hook", "raw_keyboard", "key_polling"}
CONTEXT = {"startup_entry", "hidden_window", "outbound_connection", "unsigned_binary"}


def detect(rows):
    events = defaultdict(set)
    for row in rows:
        if not all(row.get(k) for k in ("process_id", "name", "event")):
            raise ValueError("Expected process_id,name,event columns with nonempty values.")
        events[row["process_id"], row["name"]].add(row["event"].strip().lower())
    findings = []
    for (pid, name), values in events.items():
        if values & INPUT:
            findings.append(dict(process_id=pid, name=name,
                                 priority="high" if values & CONTEXT else "review",
                                 indicators=sorted(values & (INPUT | CONTEXT))))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="?", default=Path(__file__).with_name("events.csv"))
    with parser.parse_args().csv.open(encoding="utf-8-sig", newline="") as stream:
        print(json.dumps(detect(csv.DictReader(stream)), indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(f"Error: {error}") from None
    except (EOFError, KeyboardInterrupt):
        raise SystemExit("Cancelled.") from None
