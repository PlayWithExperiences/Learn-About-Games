#!/usr/bin/env python3
"""Persist the repeated-stage failure streak across batch driver invocations.

run-notebooklm-batch.sh can exit before claiming when Studio is unreadable (rc=3) and
is then started again by the supervisor. An in-memory fail_streak reset on every start,
so three export failures separated by pre-claim Studio blocks never tripped the guard
(2026-12-24: 8 export failures, 0 stop signals). This small state file keeps only the
Beijing date, stage name and count under the state dir; it contains no source text,
candidate titles or credentials. A different day or an unreadable/corrupt file is a
clean reset.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import tempfile
from pathlib import Path

BJ = dt.timezone(dt.timedelta(hours=8))


def today() -> str:
    return dt.datetime.now(BJ).date().isoformat()


def read_state(path: Path, day: str) -> tuple[str, int]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, OSError, ValueError):
        return "", 0
    if not isinstance(data, dict) or data.get("date") != day:
        return "", 0
    stage = data.get("stage")
    count = data.get("count")
    if not isinstance(stage, str) or not isinstance(count, int) or isinstance(count, bool) or count < 0:
        return "", 0
    if count == 0:
        stage = ""
    return stage, count


def write_state(path: Path, day: str, stage: str, count: int) -> None:
    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
        raise ValueError("count must be a non-negative integer")
    if count and not stage:
        raise ValueError("a non-zero count requires a stage")
    payload = {"date": day, "stage": stage if count else "", "count": count}
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="command", required=True)
    for name in ("state", "write"):
        p = sub.add_parser(name)
        p.add_argument("--file", required=True)
        p.add_argument("--day", default=None)
        if name == "write":
            p.add_argument("--stage", default="")
            p.add_argument("--count", type=int, required=True)
    args = ap.parse_args(argv)
    day = args.day or today()
    path = Path(args.file)
    if args.command == "state":
        stage, count = read_state(path, day)
        # Single-line machine-readable form; "-" is the empty stage sentinel.
        print(f"{stage or '-'} {count}")
        return 0
    write_state(path, day, args.stage.strip(), args.count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
