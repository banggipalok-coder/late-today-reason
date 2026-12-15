#!/usr/bin/env python3
"""One-line late excuse entry: validate, write, read back, compare."""
import os
import re
import stat
import sys
from pathlib import Path

LINE = (
    "Sorry, my cat held my only clean shirt hostage this morning: "
    "4 minutes of staring, 7 minutes of tuna diplomacy, 11 minutes late."
)
MAX_CHARS = 200


def validate(line):
    errors = []
    if not line:
        errors.append("line is empty")
    if "\n" in line or "\r" in line:
        errors.append("line is not a single line")
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        errors.append("line is not ASCII")
    if len(line) > MAX_CHARS:
        errors.append(f"line is {len(line)} chars, cap is {MAX_CHARS}")
    if line != line.strip():
        errors.append("line has leading/trailing whitespace")
    if "  " in line:
        errors.append("line contains a double space")
    if not line.endswith("."):
        errors.append("line does not end with a period")
    if line.count(".") != 1:
        errors.append("line is not exactly one sentence")
    if not line.startswith("Sorry,"):
        errors.append("line does not open as a sendable apology")
    lowered = line.lower()
    for detail in (
        "cat",
        "hostage",
        "only clean shirt",
        "this morning",
        "staring",
        "tuna diplomacy",
    ):
        if detail not in lowered:
            errors.append(f"missing specific detail: {detail}")
    for exhausted in ("snooze", "traffic", "alarm clock", "overslept"):
        if exhausted in lowered:
            errors.append(f"line uses exhausted field angle: {exhausted}")
    figures = [int(n) for n in re.findall(r"(\d+) minutes", lowered)]
    if len(figures) != 3:
        errors.append(f"expected 3 minute figures, found {len(figures)}")
    elif figures[0] + figures[1] != figures[2]:
        errors.append(
            f"minute arithmetic does not add up: "
            f"{figures[0]} + {figures[1]} != {figures[2]}"
        )
    if not lowered.endswith("minutes late."):
        errors.append("line does not land on the minutes-late total")
    return errors


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env:
        return Path(env)
    if len(sys.argv) > 1 and sys.argv[1].strip():
        return Path(sys.argv[1])
    if Path("/output").is_dir():
        return Path("/output")
    return (Path.cwd() / "output").resolve()


def main():
    errors = validate(LINE)
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        print("RESULT: FAIL")
        return 1

    expected = (LINE + "\n").encode("ascii")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_bytes(expected)
    os.chmod(target, 0o644)

    read_back = target.read_bytes()
    if read_back != expected:
        print("FAIL: read-back does not match expected entry bytes")
        print("RESULT: FAIL")
        return 1

    committed = Path(__file__).resolve().parent / "entry.txt"
    if committed.is_file():
        if committed.read_bytes() != expected:
            print("FAIL: committed entry.txt does not match LINE + newline")
            print("RESULT: FAIL")
            return 1
    else:
        print("FAIL: committed entry.txt is missing")
        print("RESULT: FAIL")
        return 1

    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != 0o644:
        print(f"FAIL: output mode is {oct(mode)}, expected 0o644")
        print("RESULT: FAIL")
        return 1

    print(f"line_chars={len(LINE)}")
    print(f"output={target}")
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
