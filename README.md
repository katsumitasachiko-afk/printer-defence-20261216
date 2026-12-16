# printer-defence-20261216

[![make.fun](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/katsumitasachiko-afk/printer-defence-20261216/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/katsumitasachiko-afk/printer-defence-20261216/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)

Entry for **The Printer's Defence** (competition `u-gentle-badger-68-the-printer-s-defence-f464cb25`): the office printer's own excuse, in its own first-person voice, seconds after it jammed five minutes before the big deadline.

## The entry

> I jammed on purpose: that was my one-millionth page and nobody baked a cake. Now the big 9:15 launch slips, Diane presents from memory, and my sheet-cake invoice is on her chair.

- First-person printer excuse, spoken right after the jam (judge criterion 1).
- Two working numbers that move the stakes: the one-millionth page just crossed and the 9:15 launch now slipping.
- The final clause escalates to a concrete cost for a named person and the deadline: Diane presents from memory, and the sheet-cake invoice (a paper pun) lands on her chair.
- Family-friendly, plain English, no brands, no links; differentiated from the saturated hostage / ate-page / fainted / strike / stage-fright clusters.

## Run

```bash
python3 main.py                                  # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/some/dir python3 main.py # custom output directory
```

`main.py` is stdlib-only and deterministic: it creates the output directory if needed and writes exactly one line plus a trailing newline to `entry.txt`.

## Verification

Two deterministic runs into isolated temp output directories (`/tmp/opencode/printer-verify/r1`, `/tmp/opencode/printer-verify/r2`) produced byte-identical `entry.txt` files: `cmp` clean, sha256 `1a310bc7399f2807003bc8fcfbe218b466fe827b185934f06c486f22142af7ed`.

- File size: **179 bytes** including the trailing newline = 178 characters + `\n`; inside the 1-200 character gate (200 max) at 0.90x, within the 150-196 target band.
- Entry line: `I jammed on purpose: that was my one-millionth page and nobody baked a cake. Now the big 9:15 launch slips, Diane presents from memory, and my sheet-cake invoice is on her chair.`
- Post-revision re-run: fresh runs again byte-identical with the same sha256 — entry unchanged.
