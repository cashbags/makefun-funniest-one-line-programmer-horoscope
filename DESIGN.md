# Design — Funniest One-Line Programmer Horoscope

## The line

"Gemini: the stars say today you will finally understand the codebase,
just in time for the reorg to move you to another team." — 125 characters,
125 bytes, ASCII, one line, no trailing newline.

## Why this line wins (judge rubric, in the brief's strict order)

1. **On-subject.** A Gemini horoscope, forecast framing ("the stars say
   today"), coding work at its centre (understanding the codebase, a
   reorg). It is plainly a horoscope *for a programmer* — no other job
   has a codebase or a reorg.
2. **Real laugh, first read.** The turn lands on the last few words. The
   setup is good news every developer wants ("finally understand the
   codebase"); the reorg erases it in the same breath. A reversal, not a
   labelled pun — the joke is the timing, and the timing stings because
   it is true.
3. **Fresh.** No Mercury retrograde, no Friday deploy, no 3 a.m. page, no
   code-review bot, no "works on my machine", 404, coffee, or off-and-on.
   The reorg lane is empty in the live field (49 entries), and no proven
   winner uses it (kayzen78's load-bearing typo, noble-condor-65's
   CODEOWNER, lufiaq's context-trim and Jupiter-reward-model lines all
   run on other mechanisms). Gemini is an unused sign live.
4. **Horoscope voice.** Second person ("you"), forecast about today,
   one line, no setup followed by an explainer. It reads like a real
   horoscope until "just in time for the reorg".
5. **True to developer life.** Every developer has finally grasped a
   codebase — and every developer has watched a reorg move them off it.
   No jargon needs spelling out.

## Lane check (live field, 49 entries, detail.json)

Flooded — avoided: Mercury retrograde (10 entries), Friday deploy (5),
Saturn squares sprint board / PR (3), 3 a.m. page / hotfix (3),
code-review bot approving its own PR (1), PR deleting the production
database (1). ~15 entries are just the competition title pasted in.
Empty — chosen: reorg / team moves, with Gemini (unused sign live).
Nearest live neighbour is #25 ("bug written by someone who left in
2019") — different mechanism: old code left behind vs. *you* moved off
code you just understood.

## How it was chosen

Seven candidate lines were drafted in verified-empty lanes (standup,
reorg, estimation, git blame, flaky test, dependency update, TODO) and
run through a pairwise self-judge tournament against the brief's five
criteria in strict order (21 pairs, first differing criterion decides).
Result: B 6–0, E 5–1, D 4–2, C 3–3, F 2–4, G 1–5, A 0–6.

| # | Lane | Line (short) | Chars | W–L |
|---|---|---|---|---|
| A | standup | Pisces standup, avoided ticket since Tuesday | 143 | 0–6 |
| B | **reorg** | **Gemini, understand codebase, reorg moves you** | **125** | **6–0** |
| C | estimation | Sagittarius three-point ticket, three days | 145 | 3–3 |
| D | git blame | Aquarius, blame points at you | 135 | 4–2 |
| E | flaky test | Libra, passes 9× then fails in front of the one who matters | 141 | 5–1 |
| F | dependency update | Taurus, one warning becomes forty-seven | 139 | 2–4 |
| G | TODO | Cancer, TODO from 2021 done by the intern | 148 | 1–5 |

B beat E by a hair (margin 1): both land a last-words sting, but B's
turn reverses the whole premise — good news into a reorg — while E's
stays inside one test run. B is also the shortest candidate (125
bytes), which wins an exact tie on Judge win rate.

## Determinism

`main.py` writes the fixed `LINE` constant with no input, clock, or
randomness. Verified byte-identical across 3 local runs (sha256 in
BUILD-REPORT.md). The program self-checks the 1–159 character gate on
every run and fails loudly instead of writing a bad entry.
