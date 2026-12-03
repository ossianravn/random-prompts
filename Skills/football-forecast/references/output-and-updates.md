# Reports, updates, and evaluation

## Contents

- Full report contract
- Presentation and interpretation
- Confirmed-lineup update procedure
- Evaluation of actual forecasts

## Full report contract

An ordinary fixture research/forecast request selects the full report described
here, including a short prompt with only a match link or expected XI. Cover the
following in a readable order. Combine sections where that improves flow; keep
all substantive units. Explicitly focused requests use their selected subset.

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

| Event and threshold | Estimated probability | Fair odds | Observed odds and time | Interpretation / settlement |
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
foul-committed and tackle candidates. Explain the measured rate, expected minutes,
opponent interaction and main uncertainty for the candidates that matter most.
Rank the strength of the evidence as well as the estimated event probability.
The table gives coverage; these explanations make its strongest findings useful.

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
an older report, or an attached calculation file. Provide files when useful or
requested while retaining the main findings and reasoning in chat.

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

## Evaluation of actual forecasts

Separate three questions:

1. Was the research and calculation process faithful to the available evidence?
2. Were the probabilities and count distributions accurate across repeated forecasts?
3. Were selections profitable at the prices and settlement rules actually available?

Freeze each forecast with timestamp, fixture, sources/cutoff, inputs, model version,
lineup assumptions, probabilities, count means/distributions, prices, and terms.
Keep pre-XI and confirmed-XI forecasts as distinct timestamped versions. Evaluate
each against a baseline with the same information cutoff. Record the full set of
forecasts and selections instead of retaining only successful examples.

Use Brier score or log loss for categorical/threshold probabilities and state
the convention. For example, three-class probabilities (0.5, 0.3, 0.2) with a draw
give a summed Brier score of 0.78, or 0.26 under the mean-per-class convention.
Use count errors and predictive-interval coverage for event forecasts; identify
whether the point estimate is a mean or median. Assess calibration across enough
comparable observations to make the uncertainty visible.

Group related observations by fixture when assessing uncertainty: multiple props
and thresholds from one game share conditions. Review failures in minutes,
role, sample selection, definitions, and settlement separately from ordinary
outcome variability. Update reusable assumptions only when repeated evidence or
a clear process error supports the change. A successful score or a losing prop
alone does not establish model quality.
