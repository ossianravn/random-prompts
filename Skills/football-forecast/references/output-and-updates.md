# Reports and updates

## Contents

- Full report contract
- Evidence-ranked interpretation
- Presentation and interpretation
- Reader-usefulness check
- Confirmed-lineup update procedure

Reviewing a forecast after its match, and evaluating forecasts across matches,
are covered in the [post-match review guide](post-match-review.md).

## Full report contract

An ordinary fixture research/forecast request selects the full report described
here, including a short prompt with only a match link or expected XI. Draft from
the [forecast template](../assets/forecast-template.md). Adapt section order to
the match while preserving each substantive unit and its explanation. Explicitly
focused requests use their selected subset.

1. **Main assessment.** Outcome lean, rounded 1/X/2 if justified, main score
   assessment, strongest player/event findings, and decisive condition.
2. **Fixture and lineup basis.** Exact date/time/venue, cutoff, current status,
   regulation-time scope, both XIs and meaningful bench/formation information.
   State whether selections are independently confirmed, predicted, or supplied.
3. **Published predictions.** Source, publication time, forecast, underlying
   method where known, assumed XI, and applicability after current selection.
4. **Football explanation.** The few important matchups, evidence supporting them,
   and the strongest competing explanation. Connect each to the affected outcome.
5. **Calculation.** Provider, period/exposure, actual input rates and weights,
   unadjusted goal means, numerical adjustments, final means, calculated
   distribution and decisive sensitivity. Show changed inputs behind numerical
   scenario claims so the reader can reproduce the important steps.
6. **Team events.** Both teams' shots/SOT, fouls committed/won, literal free kicks
   for/against, total tackles, corners and cards, with expected values, supported
   predictive ranges, definitions and evidence strength. Place a precise gap or
   labeled proxy in a field that remains unsupported after retrieval.
7. **Player events.** Both complete ten-player outfield tables with expected
   minutes and mean shots, SOT, FC, FW and total tackles; both keepers separately;
   collective substitute exposure/events and team reconciliation.
8. **Selected probabilities and price assessment.** Relevant thresholds, estimated
   probability, fair reference price, comparable observed price/time if available,
   settlement condition, and whether the conclusion survives uncertainty.
9. **What could change the conclusion.** Only the material remaining information
   gaps or scenario changes, placed with the affected findings where possible.

Use these compact schemas. In full mode retain the default player columns;
in focused mode adapt them to the explicit request:

| Team metric | Home expected value / range | Away expected value / range | Definition or evidence note |
| --- | --- | --- | --- |

| Player | Role / expected minutes | Shots | SOT | FC | FW | Tackles | Material condition |
| --- | --- | --- | --- | --- | --- | --- | --- |

| Event and threshold | Central probability / fair odds | Evidence and tested alternative | Comparable price / time / terms | Interpretation |
| --- | --- | --- | --- | --- |

Cover the two keepers separately. State their expected saves and clean-sheet
probability when supported, with specific unavailable evidence identified. A bench
row is a collective contribution, not a prop on any one substitute. Identify
players whose rate or expected exposure is materially uncertain. Do not silently
omit difficult players or fill missing data with zeros.

Mark tiny-sample, changed-role or prior-dominated rows beside the affected player,
using a short condition column, symbol with legend, or adjacent explanation.
Distinguish a minutes-only sensitivity range from a range that also tests event
rates or team allocation. Give the important raw-to-adjusted change when it
materially affects a shortlisted probability. Keep uncertain priors and bench
assumptions visible in the model explanation.

Include substantive interpretations of the leading shot/SOT, foul-won,
foul-committed and tackle candidates using the explanation unit below. Cover a
category's limitations when its evidence supports only a conditional finding.

For predicted XIs, label the base tables conditional on those players starting.
Identify plausible selection changes and their consequences. Reconcile starter
plus substitute means with team totals, including unknown or unattributed residuals
explicitly. A point-minutes table can remain conditional even when an uncertain
start probability prevents an unconditional player-price conclusion.

Use a compact source-comparison table that includes original published forecasts,
their timing and lineup assumptions. Include a comparable observed market or its
specific access limitation. A lone available forecast remains a lone forecast;
record the search for an independent view in working notes.

When the user requests team events for and against, label both directions.
For the same period and definition, one team's shots or free kicks conceded are
the opponent's shots or free kicks awarded. Player FC/FW attribution follows
its own defined accounting; use those labels for personal infringements.

For a slate, put all fixtures in an overview with status, time, outcome, score,
and selected events. Expand each enough to explain its decisive evidence and
conditions. Keep the fixture set complete; allocate deeper analysis where new
evidence can most change the decision.

## Evidence-ranked interpretation

For each leading result or player finding, write a connected explanation that
lets the reader assess the conclusion:

1. **Observed basis:** the decisive count/rate, denominator and relevant period.
2. **Applicability:** why that sample fits the expected role and minutes; identify
   changed roles, influential cameos, outliers or sparse samples when material.
3. **Matchup:** the observed opponent interaction that could affect events or
   exposure. Label tactical inference and the judgment behind any adjustment.
4. **Forecast:** the resulting mean or threshold probability and the relevant
   condition, with the important raw-to-adjusted change where it matters.
5. **Challenge and consequence:** the plausible alternative most capable of
   changing the finding; its changed inputs, calculated effect and implication
   for strength, ranking or price assessment.

Use the uncertainty appropriate to the finding. A future-minutes comparison
addresses exposure; changing a historical sample addresses rate uncertainty.
When both matter, test them separately before combining them. A direction-only
alternative remains labeled as such. Explain its limitation without inventing
a numerical effect. Demonstrated stability is useful evidence too.

Prioritize the shortlist by support for the sample, role and exposure, stability
under the relevant alternatives, and price where comparable. Retain the central
probability as a separate property: different thresholds have different base
rates. Explain why a seemingly attractive candidate is downgraded when that is
one of the match's important findings. A tactical story supplies a mechanism;
its numerical effect still needs an evidence basis.

Read the [worked examples](worked-examples.md) before synthesizing the findings.
They demonstrate this explanation pattern with synthetic data. Use current
fixture evidence for the actual report and retain its own model assumptions.

## Presentation and interpretation

Lead with the conclusion and then the evidence needed to assess it. Use prose
for mechanisms and tables for parallel numbers. Distinguish the fact, inference,
and estimate in the sentence that contains them. Cite the factual input rather
than implying that a source independently endorses your derived probability.

Explain FC, FW, SOT, and the tackle definition once. A forecast mean of 1.4 is an
average across possible outcomes; it is not an achievable final count. Label a
range with its actual meaning, such as a central model-based predictive range or
an input-sensitivity range. Round event means to useful precision and probabilities
usually to whole percentages. Retain more precision internally for reconciliation.

A modal exact score can have a small probability even when the outcome lean is
clear. For example, independent Poisson means 1.4 and 1.1 give approximately
43.8%/26.6%/29.6%; the modal score is 1–1 at
about 13%. These illustrative figures describe different levels of aggregation.

Keep price, probability, and evidence strength separate. A likely event can be
poorly priced, while a longer-priced selection may offer only a fragile model
advantage. Use a shortlist to highlight the best-supported conclusions, without
pretending every requested category contains an attractive bet. Explain concrete
correlations when combinations matter; avoid generic warning blocks.

Make the main findings easy to scan, then develop their evidence. A complete
single-match report naturally needs substantial space for the two player tables,
team estimates, source comparison and model explanation. Give each what it needs;
avoid compressing full mode into a result-only summary or padding toward a word
count. Review the actual draft against the full-mode contract before finalizing.

Use the host's supported citation format, or direct links to pages actually read.
The completed report must stand on its own without requiring earlier commentary,
an older report, or an attached calculation file. In full mode the final response
contains the developed match and player analysis, including complete forecast
tables and decisive explanations. A saved report can accompany it; raw source
rows and full-precision calculation objects can sit in its appendix. Follow an
explicit user request for a summary or file-only delivery. When a real interface
limit prevents full inline delivery, provide an accessible complete report and
retain the decisive evidence, interpretation and conditions in chat, stating the
delivery limitation. Use the host's file-link mechanism for deliverables.

## Reader-usefulness check

After the evidence review and calculations, read the final draft as a user who
has only this report. The coordinator can perform this pass; an available
reviewer can identify consequential gaps. Check:

- The main result follows from specific evidence and includes the strongest
  credible competing explanation.
- The leading player findings expose the measured basis, relevant role/minutes
  and the uncertainty that most affects their interpretation.
- A material sensitivity changes the conclusion or demonstrates its stability;
  the opening and shortlist reflect that result.
- Player-row conditions and unresolved fields remain visible beside the estimates.
- Headline numbers, table values and price judgments match the final reviewed
  calculation and its conditions after rounding.
- The complete requested scope is delivered through usable text and links.

Repair missing explanation from the evidence record. Reopen targeted research
only where the missing support could change the conclusion. Record material
review findings and their resolution in the working record.

## Confirmed-lineup update procedure

Preserve the previous forecast and cutoff. Read the new team sheet or image and
identify actual changes, including formation, captaincy only where relevant,
keeper, starters, and substitutes. Verify current identity and selection status.

Propagate each material change through this dependency map:

| New evidence | Revisit |
| --- | --- |
| Starter replaced or benched | Start/sub/absent state, minutes, role, own event means and probabilities |
| New replacement/bench strength | Other players' expected minutes and the team's bench allocation |
| Formation or role change | Rate relevance, direct opponent matchups, possession and pressing assumptions |
| Creator/finisher/defender change | Team attack/defence baseline and event budgets where the function warrants it |
| Team goal means change | 1/X/2, all exact scores, totals, BTTS, clean sheets, scorer and save implications |
| Referee change | Relevant foul/card assumptions and uncertainty |
| New price or terms | Comparable market baseline, payout model, break-even and price judgment |

Recompute affected values from the same recorded inputs and method unless a
specific reason warrants changing the method. If the original base scenario
already anticipated the confirmed XI, state that its central estimate remains
applicable and explain any reduction in lineup uncertainty. Confirmation alone
does not require manufacturing a numerical change.

Check all totals and related market recommendations again. Refresh material
prices and match status. Deliver a complete revised report with a short opening
account of the material changes; avoid a patch list that depends on the earlier
answer. Label earlier source forecasts whose assumed lineups are now outdated.

