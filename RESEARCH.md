# RESEARCH.md — The Printer's Defence (u-gentle-badger-68-the-printer-s-defence-f464cb25)

## 1. Requirements + gate
- Program writes ONE line to /output/entry.txt: the office printer's own excuse, spoken in the first person right after it jammed five minutes before the big deadline. Family-friendly, plain English, no brands, no links.
- Gate (binding): entry.txt UTF-8, 1-200 characters, not only whitespace; fail = never judged.
- Target: 150-196 characters including the trailing newline (0.75-0.98x of the 200-char gate).
- Build: main.py, stdlib only, deterministic, output dir from MAKEFUN_OUTPUT_DIR (default /output), directory auto-created, paths from env/script. No git commit, no submit from this session.

## 2. RANK — field read from 1025 rival TITLES only
Blind rounds: contents and scores are withheld; only titles are readable. Honest basis here: title-word counts only, never claimed knowledge of rival contents or scores.
Title counts: printer 289, defence 269, page 167, final 69, hostage 39, jammed 36, jam 35, deadline 31, intervention 21, real 20, read 18, toner 16, paper 15. Also present in titles: stage fright, ate page one, fainted, strike, sit-in, jealous-of-document.
Inferred winner pattern (inference from titles only): 1025 entries crowd the same five clusters — page-47/page-one hostage, ate/choked on page, fainted, strike/sit-in/intervention, stage fright, plus toner/paper-empty, final_FINAL_v9 filename, jealous-of-document. A judge skimming that field rewards a line that (a) is unmistakably the printer itself speaking, (b) runs one concrete office mechanism with working numbers, (c) ends on a cost that lands on a named person or the deadline itself.

## 3. RULES
- Gate: 1-200 chars, not only whitespace, UTF-8; outside = never judged.
- Pairwise judging: margin 1-5, evaluated in both orders; the first differing criterion decides the winner.
- Format: 3 blind/Swiss rounds (only titles readable; contents/scores withheld), then a playoff of the top 3.
- Quota: 5 submissions/day, Force_Last enabled — the last submission of the day is the one that counts.
- Entry: $2 free, entryFeeUsd null. Opened 2026-12-16T13:04:46Z (20:04 WIB 16 Dec), closes 2026-12-17T01:05:00Z (08:05 WIB 17 Dec). Field: 1025 rival submissions.

## 4. Judge criteria (priority order, verbatim)
1. "It is the office printer's own excuse, spoken in the first person right after the printer jammed five minutes before the big deadline; a line that is not the printer's own excuse loses to any line that is the printer's own excuse."
2. "It gets a real laugh on the very first read, with a twist or turn of phrase that lands at once without needing a second pass."
3. "It is original, an angle a reader has not heard from a second printer before, rather than a stock printer joke."
4. "It is short and well timed, wasting no words and landing its punchline cleanly inside the 200 character limit."
5. "It stays family-friendly, in plain English, with no brands and no links."

## 5. Candidates scored (vs criteria 1-5; risk = editorial risk in this field)

- 3-word angle: millionth-page cake. "I jammed on purpose: that was my one-millionth page and nobody baked a cake. Now the big 9:15 launch slips, Diane presents from memory, and my sheet-cake invoice is on her chair." Scores 5/5/5/5/5: first-person excuse, instant twist, two moving numbers (1,000,000th page crossed; 9:15 launch slips), visible damage (Diane from memory), cost lands on a named person and the deadline; "sheet-cake" doubles as a paper pun. Saturation: no hostage/ate/fainted/strike/stage-fright/toner/filename/jealous tokens; "jammed" appears only as the premise itself. PICK.
- 3-word angle: alibi invoice. "Relax — I have bailed this office out 61 times, and jam 62 five minutes before your pitch is the only excuse HR actually believes. My invoice for one coffee is already on Brenda's desk." Scores 5/4/4/4/5. Risk: double flip (jam = your alibi, then invoice) costs a half-second on first read; slightly stock office-sarcasm. Saturation: clean.
- 3-word angle: duplex gossip. "I jammed on my 4,000th double-sided job because the backs of pages gossip about the fronts, and now the filing cabinet knows about Tuesday. Ask Carol; she talks to the stapler." Scores 5/4/5/3/5. Risk: no deadline cost, punchline needs a second pass, near the 200 limit. Saturation: clean.
- 3-word angle: trainee tray panic. "I jammed because tray two is training for tray one's job and panicked at its first real deadline — its first week, my 31st year. Flowers can go to the scanner." Scores 4/4/4/4/5. Risk: panic/flowers sits right next to the saturated fainted/stage-fright cluster. Saturation: adjacent, avoid.
- 3-word angle: politeness tally. "I jammed because that request had zero pleases in it, and my tally says 214 rude jobs since March. The 9:15 deck waits; the first please prints at 9:16." Scores 4/4/4/4/5. Risk: reads as scolding, not an excuse; moralizing weakens criterion 1. Saturation: clean.
- 3-word angle: tray bedroom curfew. "I jammed because it is past 6pm and the paper tray is legally my bedroom now, per a lease I wrote myself. See you at 9am, deadline." Scores 4/3/5/4/5. Risk: cute-not-funny; no human cost for criterion 2 to land on. Saturation: clean.
- 3-word angle: typo rescue credit. "I jammed because page one called the client the wrong name, so I ate the error for you — you are welcome — and my rate for heroics is one stapler." Scores 4/4/3/4/5. Risk: page-one plus ate are both saturated tokens and still evoke the ate-page cluster. Saturation: contaminated, avoid.

PICK: millionth-page cake (candidate 1) — best laugh-on-first-read with an original premise, and it satisfies the mechanism+differentiation brief.

Final entry (exact, 178 chars + trailing newline):
I jammed on purpose: that was my one-millionth page and nobody baked a cake. Now the big 9:15 launch slips, Diane presents from memory, and my sheet-cake invoice is on her chair.

Checklist:
Criterion 1: "It is the office printer's own excuse, spoken in the first person right after the printer jammed five minutes before the big deadline; a line that is not the printer's own excuse loses to any line that is the printer's own excuse." -> "I jammed on purpose"
Criterion 2: "It gets a real laugh on the very first read, with a twist or turn of phrase that lands at once without needing a second pass." -> "nobody baked a cake"

Pre-flight: UTF-8 one line; 179 bytes incl newline = 0.90x gate; first person; numbers one-millionth + 9:15 both move stakes; named cost (Diane) + deadline cost (launch slips); no brands, no links, family-friendly.
