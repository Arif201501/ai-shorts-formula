#!/usr/bin/env python3
"""Best AI Shorts Formula entry.

Writes one compact, repeatable formula (258 chars) to /output/entry.txt.
The formula locks hook, caption and retention for AI Shorts <=60s and
applies it beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".
"""
import os
import sys

ENTRY = (
    "0-2s 06:00 alarm+wallet moved: 'My AI farmed while I slept?' "
    "loop 'one fail'. "
    "CAP word-by-word 3-5, bold white center; $/times=proof. "
    "RET 0-2 hook,2-5 02:00,5-15 03:30/05:00,15-25 fail,"
    "25-30 balance+Q tomorrow\u219206:00. "
    "TOOL GPT-4o,ElevenLabs,CapCut,9:16 30fps."
)

# The five required elements, each as a set of markers that must appear.
REQUIRED = {
    "hook 2s (frame + first line + open loop)": [
        "06:00 alarm", "'My AI farmed while I slept?'", "loop 'one fail'",
    ],
    "caption system (word-by-word, font+placement, highlight+why)": [
        "CAP word-by-word", "bold white center", "$/times=proof",
    ],
    "retention map (second-by-second, named re-hooks, loop-back ending)": [
        "RET 0-2", "2-5 02:00", "03:30/05:00", "15-25 fail",
        "balance+Q tomorrow", "\u219206:00",
    ],
    "toolchain + exact settings": [
        "GPT-4o", "ElevenLabs", "CapCut", "9:16", "30fps",
    ],
    "example Short beats (alarm, agent hours, one fail, balance+Q)": [
        "06:00", "02:00", "03:30", "05:00", "fail", "balance",
    ],
}


def validate(text):
    errors = []
    if not (1 <= len(text) <= 280):
        errors.append(f"length {len(text)} not in 1..280")
    if not text.strip():
        errors.append("entry is only whitespace")
    if text != text.strip():
        errors.append("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as e:
        errors.append(f"entry is not UTF-8 encodable: {e}")
    for element, markers in REQUIRED.items():
        missing = [m for m in markers if m not in text]
        if missing:
            errors.append(f"{element}: missing {missing}")
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        for e in errors:
            print(f"VALIDATION FAILED: {e}", file=sys.stderr)
        sys.exit(1)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip: the file on disk must be byte-identical to ENTRY.
    with open(out, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != ENTRY:
        print("VALIDATION FAILED: written file differs from ENTRY",
              file=sys.stderr)
        sys.exit(1)
    for element in REQUIRED:
        print(f"  element OK: {element}")
    print(f"wrote {len(ENTRY)} chars / {len(ENTRY.encode('utf-8'))} bytes "
          f"to {out} (tie-break favours fewer bytes)")


if __name__ == "__main__":
    main()
