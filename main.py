#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan -- writes the plan text to /output/entry.txt.

One gentle routine per day, five minutes or less, no equipment.
Every move is desk-safe for an ordinary office worker; move slowly,
stay comfortable, and stop if anything hurts.
"""

import os
import sys

PLAN = """Seven-Day Desk-Break Plan — 5 min a day, no equipment. Move gently; stop if anything hurts.

Mon 10:00 - Neck & shoulders: slow neck tilts, ear to shoulder, x5 each side; shoulder rolls back x10; chin tucks, hold 5 sec x5.
Tue 11:00 - Eye rest: look 20 ft away 20 sec x3; blink slowly x10; cup hands over closed eyes 30 sec.
Wed 2:00 pm - Posture reset: sit tall, squeeze shoulder blades 5 sec x8; clasp hands behind back, chest opener, hold 15 sec x2.
Thu 10:30 - Back & spine: seated twist, feet flat, hold 15 sec x2 each side; side bends x5 each side; stand, reach arms up 10 sec.
Fri 3:00 - Hands & wrists: wrist circles x10 each way; spread fingers wide, hold 5 sec x5; shake hands loose 20 sec.
Sat 9:00 - Breathing reset: inhale 4 sec, hold 4, exhale 6, x6; shoulder rolls x5; stand tall, arms overhead, hold 15 sec.
Sun 4:00 - Full-body stretch: repeat your favourite move from each day for 30 sec each; finish with 3 slow, deep breaths."""

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = PLAN.strip() + "\n"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
