# Candidates — Late Line, Big Laugh (Engine 15)

Judge (z-ai/glm-5.3-flash, pairwise, no ties), criteria in order:
(1) on-subject late-for-work excuse, (2) sharper/funnier twist landing in
the line, (3) fresh/surprising, not stock, (4) short punchy tight wording,
(5) straight-faced believable. Target 60–90 chars, no "Sorry I'm late"
prefix, twist at the end. Forbidden: smart lock / smart home, alarm
union/strike/quit, lift stuck with a stranger, GPS/bus parade, badge/
security doesn't recognise me. Do not copy anything resembling the
3 house anchor texts (not published in the dev kit).

## CHOSEN — candidate A1 (built, Engine 18 revision of Engine 16 verdict)

- **A1 (76 chars, 76 bytes): "My leave request for being late was approved, so I had to be late to use it."**
  Adopted per ENGINE16-CRITIC.md (verdict: A3 FAIL as built; PASS only on
  replacement by A1). Genuine paradox landing in the final clause
  (approval compels the lateness); mechanism internally coherent; 8 chars
  shorter than A3 (wins the fewer-bytes tie-break); leave-request
  bureaucracy domain thin in the sample, no crowded trope dragged in.
  Honest caveat from the critic: still likely loses narrowly to the
  bus-driver and phone/coffee lines, but trades wins with the train, Wi-Fi,
  and lift lines — credibly competitive for a $2 lottery ticket.

## SUPERSEDED — candidate A3 (was chosen by builder, rejected by E16)

- **A3 (84 chars, 84 bytes): "My out-of-office reply answered my own alarm, so I slept in with written permission."**
  Rejected by the independent critic: central mechanism does not parse
  ("answered my own alarm" is a category error — an auto-reply cannot
  answer an alarm); punch "with written permission" is abstract/tautological;
  drags in the crowded alarm cluster and reads as the weaker cousin of the
  sampled Wi-Fi/email line; loses 0–5 to the five strongest sampled lines.
  A word-swap patch ("overruled", 81 chars) was considered and rejected —
  it does not fix the concept. Do NOT submit A3.

## Kept as alternates (not built)

- A1 (76 chars): "My leave request for being late was approved, so I had to be late to use it."
  PROMOTED to CHOSEN by the Engine 16 verdict — see "CHOSEN — candidate A1" above.
- A2 (87 chars): "Payroll docked me for lateness before I arrived, so I stayed out to earn the deduction."
  Strong inversion ("earn the deduction"), fresh payroll domain. Passed over:
  slightly longer, twist slightly less surprising than A3's.
- A7 (82 chars): "My timesheet auto-filled yesterday, so I spent the morning proving today happened."
  Solid HR-paperwork line (thin domain per Engine 14). Passed over: "proving
  today happened" is a touch abstract; A3's final clause lands harder.

## Rejected

- A4 (91 chars): "The attendance system marked me present at 8, so I took the morning off to stay consistent."
  Rejected: near-duplicate of A7's mechanism (system record vs reality),
  longer, weaker final clause ("stay consistent" explains the joke).
- A5 (74 chars): "I arrived before the office opened and got locked out for being too early."
  Rejected: shortest, clean inversion — but "locked out" sits adjacent to the
  crowded smart-lock / badge clusters; too close to the punished tropes even
  though the mechanism (earliness) is new.
- A6 (86 chars): "I filed a complaint about my own lateness and HR scheduled a hearing for this morning."
  Rejected: good bureaucracy loop, but the joke is second-order (a complaint
  about lateness, not an excuse for it) and the final clause is flat.
- A8 (82 chars): "I clocked in from home at 8, then spent an hour proving to IT that I wasn't a bot."
  Rejected: decent, but IT-verification is adjacent to the tech-gadget
  cluster, and the twist ("wasn't a bot") lands mid-line, not at the end.

## HELD — candidate B (do NOT build now)

- B-meta (100 chars): "I spent the morning writing this excuse, which is why it is the only honest one you will read today."
  Held for a possible evidence-based resubmission after the round-1 rank is
  known (round-1 cutoff 05:44 WIB 3 Des; round-2 cutoff 12:24 WIB).
  Risk noted in Engine 14: the judge may read it as a gimmick rather than
  an excuse and punish it under criteria #1/#5. Only resubmit on evidence
  (candidate A ranks poorly in round 1), never on hope.

## Local verification (build run, 3 Des 2026 ~01:40 WIB; E18 revision re-run ~01:47 WIB)

- Run 1 hash (A3, superseded): `efba5b6c90373a175ad798f3ce865b52b1d460ad061a35872f4b8d8868a50602`
- Run 2 hash (A3, superseded): `efba5b6c90373a175ad798f3ce865b52b1d460ad061a35872f4b8d8868a50602`
- Byte-identical across runs: YES (cmp clean; also matches a third run to an alternate out-dir)
- entry.txt (A3): 84 chars / 84 bytes for the line; 85 bytes total incl. trailing newline; 1 line; valid UTF-8; not only whitespace
- Gate check (1–140 chars, not only whitespace): PASS
- E18 revision (A1, parent-applied per ENGINE16-CRITIC.md §6): run 1 + run 2
  hash `49cfbb508dac5908a5d2f1568f00a58a250f4db69bc07a23c57d4f44cffe6664`,
  byte-identical YES; entry.txt 76 chars / 76 bytes, 1 line, valid UTF-8;
  gate PASS.
- Kit local check: none applicable — fresh kit RULES.txt states "There is no local grade of this competition: the server grades every entry." `makefun check` needs a repo + transcripts bundle, which belong to the separate repo/commit/submit step.
