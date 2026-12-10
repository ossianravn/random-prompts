# Evaluation template

Copy the structure below the line. Replace the bracketed text, write headings
and prose in the user's language, and keep the four marks unchanged. The example
rows show the cell format; replace them. Omit a section only when the forecast
contained nothing of that kind. Player-table cells carry the mark and the two
numbers only, and notes are a few words. Grading rules and causes are defined in
`references/post-match-review.md`.

---

# [Home] [home goals]–[away goals] [Away]: forecast review

**Match:** [competition, date, venue]
**Forecast reviewed:** [cutoff time and timezone, lineup status, version]
**Result data:** [provider(s)], retrieved [time and timezone][, provisional]

✅ Hit · 🟡 Close · ❌ Miss · ⚪ Not graded

## Scorecard

| Area | ✅ Hit | 🟡 Close | ❌ Miss | ⚪ Not graded | In short |
| --- | --- | --- | --- | --- | --- |
| Result and goals | [n] | [n] | [n] | [n] | [one plain phrase] |
| Team events | [n] | [n] | [n] | [n] | |
| Player events | [n] | [n] | [n] | [n] | |
| Priced selections | [n] | [n] | [n] | [n] | |
| **All items** | **[n]** | **[n]** | **[n]** | **[n]** | |

> One match is a small sample. The marks show what happened; they cannot show
> whether the probabilities were right.

- **Biggest hits:** [two or three, each with its forecast and actual value]
- **Biggest misses:** [two or three, each with its cause in a few words]
- **What changed the game:** [red card, injury, late withdrawal, or "nothing unusual"]

## Result and goals

| Forecast item | Forecast said | What happened | Probability given to what happened | Mark |
| --- | --- | --- | --- | --- |
| Outcome | Home 44% · draw 27% · away 29% | Away win | 29% | ❌ Miss |
| Exact score | 1–1 first (13%), then 1–0, 0–1, 2–1 | 0–2 | 5% | ❌ Miss |
| Total goals 2.5 | Under 54% | 2 goals | 54% | ⚪ Not graded: no lean |

Chances behind the score: xG [home]–[away] ([provider]) against forecast goal
means [home]–[away]. 1/X/2 Brier score: [value] ([convention]).

## Team events

| Metric | Team | Forecast (range) | Actual | Difference | Mark |
| --- | --- | --- | --- | --- | --- |
| Shots | [Home] | 13.3 (8–20) | 5 | −8.3 | ❌ Miss · after red card 12' |

## Player events

Each cell shows actual (forecast mean). An unmarked cell was inside the
forecast's 90% range; 🟡 and ❌ cells were outside it; ⚪ cells were not graded.

### [Home]

| Player | Minutes | Shots | SOT | FC | FW | Tackles | Note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Player] | 90 (85) | 1 (0.6) | 0 (0.1) | 2 (1.7) | 1 (0.9) | ❌ 8 (2.6) | [definition, role or exposure note] |
| [Player] | did not start (80) | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | Withdrawn in the warm-up |
| [Player] | 12 (70) | ⚪ 0 (1.9) | ⚪ 0 (0.7) | ⚪ 1 (1.2) | ⚪ 0 (0.8) | ⚪ 0 (0.3) | Sent off 12' |

### [Away]

[same table]

### Player thresholds

| Forecast item | Forecast probability | What happened | Mark |
| --- | --- | --- | --- |
| [Player] 2+ shots | 75% | Did not start | ⚪ Not graded: did not start |
| [Player] 3+ shots | 68% | 5 shots | ✅ Hit |

Outside the 90% range: [n] of [N] graded cells (about one in ten or fewer is
expected by chance). Direction by metric: [above/below the forecast mean].
Keepers and substitutes: [saves and bench events against the forecast].

## Priced selections

| Selection | Forecast probability | Price | Result | Net units | Mark |
| --- | --- | --- | --- | --- | --- |
| [Player] 3+ shots | 68% | 2.20 | 5 shots | +1.20 | ✅ Hit |

Net: [total] units on [n] settled selections at one unit each. An outcome, not
evidence of an edge.

## Why it went this way

| Finding | Cause | Evidence in one line |
| --- | --- | --- |
| [missed item or group of related misses, or a hit worth auditing] | [Ordinary variance / Match event / Condition not met / Process error / Possible pattern] | [what was and was not knowable at the cutoff] |

[A short paragraph for each finding that needs more than its line, process
errors above all: what was available before the cutoff and what it would have
changed.]

## Learnings

[Either "No proposed learnings from this match." with one sentence of reasoning,
or each proposed learning and each observation in one line. Then the name of the
match's learnings file. Nothing in the skill was changed.]

## Sources

[Result, lineup, event-data and settlement sources with retrieval times.]
