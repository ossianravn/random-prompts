# Research protocol

## Contents

- Match record and time integrity
- Evidence contract and source selection
- Match and player data collection
- Coverage record and retrieval fallbacks
- Discrepancy repair and search stopping

## Match record and time integrity

Record home/away identities, competition, category, season, date, kickoff, venue,
timezone, research cutoff, status, and forecast period. Verify a neutral venue or
relocation before applying home advantage. Use official competition fixtures or
club match information for identity. A scoreboard's labels need interpretation:
an empty FT/HT template or a page called “lineups” does not establish a result or
confirmed selection.

For user images, transcribe shirt name, team, position as displayed, and visible
bench. Resolve ambiguous identities using the team and fixture. A formation
graphic suggests starting positions; describe dynamic roles as tactical inference.
Keep user-provided, independently confirmed, and predicted selection distinct.
If real-world sources describe another fixture or substantially different squads,
check date, competition, and whether the supplied scenario is simulated before
using those sources to model it.

For historical cutoffs, today's season totals can include the target match and
later matches. Rebuild the relevant rows or use a verifiably dated snapshot.
Record later discoveries separately. A retrospective numerical exercise becomes
a pre-match forecast only if its inputs satisfy the chosen information cutoff.

For live work, capture score, minute, dismissals, substitutions, and observed
events together. Estimate remaining exposure and then combine observed counts
with the remaining forecast. A full-match pre-match Poisson mean is not a
remaining-time estimate; if the necessary live basis is unavailable, state the
conditional implications without an invented live distribution.

## Evidence contract and source selection

Keep this compact record for inputs that influence the conclusion:

`entity | metric/fact | value | denominator | units/definition | competition/season |
date range | provider | direct URL | published/observed time | status | use`

Use one row per material input or a clearly scoped data table. A source supports
the measured input; identify your interpretation and forecast separately. Retain
page titles or stable URLs in working notes. Transient citation IDs belong only
to the current response, never to reusable examples or scripts.

| Claim | Preferred evidence | Important check |
| --- | --- | --- |
| Fixture, XI, injury, suspension | Organizer, club, official team sheet, current press conference; specific reliable local reporting | Match, date, and exact availability status |
| Player/team counts and xG | Identified event provider or readable original match/player table | Competition filter, denominator, season, definition |
| Tactical usage | Recent starts, formation evidence, match reporting, relevant coach comments | Actual role and selection, then inference |
| Referee appointment/rules | Competition or officiating body | Current match and edition |
| Referee tendencies | Dated same-competition match sample | Sample size and consistent card/foul counting |
| Published forecast | Original model/editorial preview | Publication time, assumptions, lineup, method |
| Available price | Bookmaker/exchange market and its rules | Exact selection, time, full/partial/refund payout |

Examples of useful discovery routes include official clubs and leagues, Opta
Analyst, provider-identified match pages such as FotMob, and credible local
reporting. Verify current accessibility and coverage. A recognizable website name
is a lead, not blanket authority for every number it displays.

Open the relevant table or passage for decisive claims. Treat snippets as leads
unless they are the only accessible evidence; identify that limitation. Several
outlets copying one prediction count as one forecast origin. Search in relevant
local languages when it may resolve a decisive ambiguity.

Use one provider for a combined xG series. A second provider is a useful
cross-check or separate sensitivity model; it is not an interchangeable extra
row. Check whether a page's “shooting accuracy” denominator includes blocked
shots before using it as SOT divided by all shots.

Take a count from the provider's own stated total, not from a tally of its
event list. On FotMob, read shots on target from the explicit `ShotsOnTarget`
statistic in the match page's embedded data (`content.stats.Periods.All` for
teams, `content.playerStats` for players). The shot map's `isOnTarget` flag also
marks blocked attempts, so counting flagged events overstates shots on target.
Where a shot-map count is used, reconcile it with the explicit totals and
inspect the blocked events when they differ.

## Match and player data collection

Start with current-season team aggregates and a relevant longer baseline. Inspect
recent comparable matches and the home/away split. A practical starting window
is the last 5–10 relevant fixtures, expanded where rotation, opposition, or rare
events make it unrepresentative. This is a research window, not a prescribed
statistical weight or a stopping quota.

For material matches record: date, opponent, venue, competition, score, xG for
and against, shots/SOT, red-card timing, and notable selection/game-state changes.
For full-mode team-event models add shots, SOT, fouls committed/won, free kicks,
total tackles, corners and cards, including opponent counts where relevant. Use compact
tables; collect detail that can actually alter the forecast.

For each outfield starter collect appearance/start count, minutes, role, shots,
SOT, fouls committed, fouls won, total tackles, and availability. Use the user's
explicitly narrower scope in focused mode. For shortlist players inspect recent start-by-start
minutes and counts. Keep starts and substitutes separable. Identify set-piece and
penalty duties from recent evidence; a familiar historical taker may have changed.
Record the bench and likely replacements as evidence for exposure, not a promise
that a specific substitution will happen.

Compare recent performance with the broader baseline. Examine whether clean
sheets, big wins, or shot streaks reflect opposition, finishing, keeper performance,
dismissals, or sustainable chance creation. Use head-to-head evidence only where
the present personnel and tactical matchup make it relevant.

## Coverage record and retrieval fallbacks

In full mode, maintain these research units from the start:

| Unit | Evidence needed before integration |
| --- | --- |
| Fixture/XIs | Authoritative identity/status, all 22 names, expected/confirmed status, visible bench and availability |
| Home/away team | Comparable goals/xG and event baselines, venue/full-season context, material match rows |
| Home/away players | Each starter's raw counts and exposure for all five outfield metrics, role and projected minutes; keeper/bench basis |
| Referee | Assignment, competition and sample for fouls/cards, or specific unresolved evidence |
| Published forecasts | Original prediction, date, method and lineup assumptions; evidence of agreement/disagreement |
| Prices | Current event/line, source/time and settlement for relevant comparisons, or precise access gap |
| Model/review | Input and adjustment bridge, calculated results, player/team accounting, sensitivity and independent challenge |

Track ownership and status: pending, evidenced, conditional, or unresolved after
retrieval. A conditional forecast has an identified assumption; an unresolved
field identifies the missing observation and attempts to obtain it. Keep the
status at field level: one absent literal-free-kick series need not prevent
useful foul or player-shot work.

Retrieve efficiently using this sequence, adapting to the tools available:

1. Open the supplied fixture and its relevant linked team/player pages. Prefer
   readable bulk squad/league tables for the complete metric set and exposure.
2. Read the actual table, expanded statistics or accessible public structured
   data when the page summary omits columns. Confirm headers, season and units.
3. Use targeted searches for the missing player/metric/season and a compatible
   provider. Inspect relevant match logs when totals or recent minutes are missing.
   A working alternate provider can supply a separately labeled series.
4. For a tiny or changed-role sample, seek comparable starts or a longer relevant
   baseline. A documented prior can support a forecast; record its provenance
   and effective exposure. Preserve transfer/competition uncertainty.
5. If the direct field remains unavailable, decide whether a sourced proxy can
   answer the question. State its definition and limitations beside the estimate.
   Otherwise retain that specific field as unresolved and continue the other units.

Open-page failure and missing data are different: one failed URL is a retrieval
problem to investigate through a purposeful alternative. Record URLs tried and
the consequential missing field. Respect access controls; repeated identical
requests do not add evidence. Stop attempts once plausible accessible alternatives
have been checked and further searching is unlikely to change that field.

For pivotal players, preserve recent start minutes and event counts, the broader
sample, expected exposure and matchup reason. This supports substantive player
findings beyond a name, position and a guessed mean. Team and player estimates
should have their own input basis before reconciliation.

## Discrepancy repair and search stopping

When values disagree, check in order:

1. Identity, season, competition filter, cutoff, and whether the target match is included.
2. Total versus per-match/per-90; starts versus appearances; minutes convention.
3. Provider and event definition, including penalties, own goals, blocked shots, and card conventions.
4. Table headers versus the actual dated rows, pagination, and delayed corrections.
5. Material remaining disagreement: keep alternative cases or mark the input unresolved.

Never average incompatible numbers to hide disagreement. Missing data stays
missing. Use a documented proxy, range, or qualitative estimate only with its
consequence for confidence visible.

Choose each next search to resolve a consequential gap in the full-mode contract
or focused scope, or to test the competing explanation. Before finishing, compare
the actual research record and draft with that contract. Resolve pending units;
mark investigated gaps specifically. A plausible winner prediction completes only
the result unit. Finish when every unit has been investigated, decisive evidence
is verified or explicitly unresolved, sensitivity is understood, and another
search is unlikely to materially change a forecast. Source count and report
length are not quality measures. Preserve enough notes to resume without repeating
completed research.
