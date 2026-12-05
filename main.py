"""Rapid BTC Call Sprint — entry program (program/v1).

Writes one committed line calling where the Bitcoin price goes next
to /output/entry.txt. The call was chosen by the judge brief in
RULES.txt (single line, direction + level + timeframe, a real signal,
one clean sentence, believable after a 13% one-day drop) and a pairwise
gate against the live board: the generic "bounce to $48-50k" angle
saturates the field, so this entry takes the one angle nobody on the
board holds — the options-expiry pin.

The call: Bitcoin pins $44,000 into next Friday's options expiry —
dealers hedge the put wall below, then it grinds toward $47,000.
(121 characters, inside the 1-160 gate.)
"""

import os

CALL = (
    "Bitcoin pins $44,000 into next Friday's options expiry - "
    "dealers hedge the put wall below, then it grinds toward $47,000."
)


def main():
    # Gate self-check (RULES.txt: 1-160 UTF-8 chars, not only whitespace,
    # a single line): refuse to write an entry the scorer would reject.
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, gate is 1-160"
    assert "\n" not in CALL.strip(), "call must be a single line"
    assert CALL.strip(), "call must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {path} ({len(CALL)} chars)")


if __name__ == "__main__":
    main()
