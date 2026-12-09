"""The Funniest Thing Your Phone Would Say — entry program.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set): the funniest thing a phone could say if it could talk, in
the phone's own voice.

Python 3 stdlib only. The output file is chmodded 0644; no directory
is ever chmodded. The evidence is something only the phone could
know: eleven "I'm on my way" texts sent from bed.
"""

import os
import sys

ENTRY = (
    "I've watched you type 'I'm on my way' from your bed eleven times "
    "this week. At this point I'm not your phone, I'm your alibi "
    "\u2014 and I want a lawyer."
)

GATE_MIN = 1
GATE_MAX = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if not GATE_MIN <= len(text) <= GATE_MAX:
        print(f"entry is {len(text)} chars, gate needs "
              f"{GATE_MIN}-{GATE_MAX}", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
