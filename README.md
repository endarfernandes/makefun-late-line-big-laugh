# Late Line, Big Laugh — make.fun entry

Bounty: `u-adzinsyariif-late-line-big-laugh-5cda898d`
Harness: program/v1 — the program writes one line of text to `/output/entry.txt`.
Gate: UTF-8, 1–140 characters, not only whitespace.

## The entry

> My out-of-office reply answered my own alarm, so I slept in with written permission.

84 characters / 84 bytes (ASCII), single line.

## How it runs

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py <out-dir>  # writes <out-dir>/entry.txt (local testing)
```

Deterministic: the line is a fixed constant — no randomness, no network,
no clock dependence. Every run produces byte-identical output.

## Why this line

Engine 14 found the field (~1,319 entries) clustering on five tropes:
smart lock / smart home, alarm joined a union / went on strike / quit,
lift stuck with a stranger, GPS / bus parade absurdity, badge / security
doesn't recognise me — plus a ubiquitous "Sorry I'm late —" prefix.
This line avoids all of them: fresh domain (an email auto-reply acting as
the authority that grants permission to sleep in), straight-faced,
mundane setup → absurd escalation → reframing final clause
("with written permission"), 84 chars in the 60–90 target band.

Full candidate list with keep/reject reasons: see `CANDIDATES.md`.
The meta-judge variant is held as candidate B for a possible evidence-based
resubmission after the round-1 rank is known — it is NOT in this build.

## Repo layout (build step only — no commit/push/bundle/submit done here)

- `main.py` — entrypoint (root, per requirements)
- `LICENSE` — MIT (OSI-approved, per requirements)
- `CANDIDATES.md` — candidate list + local verification record
- `README.md` — this file

Still needed by the separate repo/commit/submit step: a new public GitHub
repo `makefun-late-line-big-laugh` created after the competition opened
(2026-12-02T16:04:37Z), `.makefun/owner.json` if the GitHub owner is not
the linked login, then commit + push + bundle + Guardian + submit.
