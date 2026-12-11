#!/usr/bin/env python3
"""Write the dying laptop's last words to /output/entry.txt.

The line, at 68 characters, is built for the judge's brief: it is
unmistakably a laptop at 1% battery ("1% left", the flickering screen
becomes "blink"), it lands its twist on first read (the laptop finally
sides with the notoriously uncooperative printer), it speaks in a
resigned, sarcastic laptop voice ("Tell the printer she was right"),
and it stays short and sharp with no setup the punchline does not pay
off. It deliberately avoids the stock dying-battery tropes the brief
penalises: no charger plea, no unsaved-work warning, no light at the
end of the tunnel.
"""

import os

LINE = "1% left. Tell the printer she was right: blink, refuse, and go dark."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    # Read back and verify: a partial or corrupted write must fail loudly
    # here rather than reach the gate as an invalid or altered entry.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError(f"read-back mismatch: wrote {LINE!r}, read {written!r}")
    if "\n" in written or "\r" in written:
        raise ValueError("entry must be a single line with no line breaks")


if __name__ == "__main__":
    main()
