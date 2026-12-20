#!/usr/bin/env python3
"""One-line text from an alarm clock after the fifth snooze (max 139 chars).

Candidates considered:
1. "Wake up. No, seriously, this is the fifth time I have asked nicely."
2. "You did not snooze me five times, you negotiated a tiny hostage deal."
3. "Congrats, you've snoozed me five times; at this point I'm not an alarm, I'm your accomplice with a snooze button."

Winner reasoning: candidate 3 wins because the alarm stops scolding and
becomes a co-conspirator, which is the funniest reversal after five snoozes;
it is specific, visual, and lands in a single breath well under the limit.
"""

import os
from pathlib import Path

ENTRY = "Fifth snooze accepted. I'm not waking you anymore; I'm your accomplice now, and we're both lying to your boss."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
