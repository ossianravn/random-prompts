---
name: football-forecast
description: >-
  Research and forecast association football matches with current sources,
  confirmed or predicted lineups, transparent calculations, and independent
  scrutiny. Use for match research and previews, result and exact-score predictions,
  team and player shots, shots on target, fouls won or committed, free kicks,
  tackles, corners, cards, goalkeeper events, and comparisons with published
  predictions or betting odds. Apply to confirmed-XI updates, supplied lineup
  images, multiple fixtures, and contextual requests such as "do the same for
  this match". Also use after the match on an earlier football forecast: check
  the outcome, show what the forecast hit and missed, and save the evaluation
  with a learnings file for that match. Use on request to fold saved learnings
  files into this skill. Simple result lookups, news summaries, general
  probability lessons, fantasy squad management, and forecasts outside
  association football use their own workflows.
---

# Football Forecast

Produce a self-contained forecast whose evidence, assumptions, calculations, and
practical implications can be checked. Preserve the distinction between observed
facts, published predictions, and your own estimates. Respond in the user's
language. The default is the complete match-and-player report below.

In full mode, deliver the developed analysis in the final response: explain the
evidence that determines the result assessment and the ranking of player findings.
Use the forecast template to carry that reasoning alongside the numerical tables.
The user's explicit scope and presentation preferences govern the workflow.

Carry forward the user's accepted scope, definitions, and preferences from the
conversation. For each new fixture, refresh match-specific evidence and construct
its own inputs; retain earlier numerical assumptions only with a current basis.

## Choose scope before researching

**An unqualified request to research, analyze, preview, or forecast a fixture
invokes full mode.** This includes a short prompt such as "research tonight's
game from expected lineups: [URL]", a lineup image, or "do the same for this
match". The skill supplies the research scope even in a fresh conversation.

Use focused mode when the user explicitly selects a smaller task, such as
"result only", "brief preview", or a particular player/market. Follow that scope
and load only its relevant resources. A short prompt by itself selects full mode.
An explicit request for a brief summary can shorten presentation; retain the
research needed to support the requested conclusions.

Use review mode when the skill is invoked on an earlier forecast (a previous
response, pasted text, or a file) whose match has finished, or when the user asks
how a forecast did. Confirm the match status first: the same invocation before
full time is a request to update that forecast. Review mode follows section 9
and the post-match review guide; sections 1–8 build a forecast.

A review saves its findings beside the evaluation and changes nothing in this
skill. The skill changes only when the user asks to go through saved learnings
files and update it; that request follows section 10.

### Full-mode coverage contract

| Research and output unit | Required coverage |
| --- | --- |
| Match and selections | Exact fixture, cutoff, both starting XIs, status of each selection, roles, meaningful bench/availability evidence |
| Results and goals | 1/X/2, ranked exact scores, relevant goal totals, BTTS and clean sheets from one calculated distribution |
| Both teams' events | Shots, SOT, fouls committed and won, literal free kicks for/against, total tackles, corners and cards; explicit definitions and supported ranges |
| All 20 outfield starters | Expected minutes and mean shots, SOT, fouls committed, fouls won and total tackles; rate/exposure basis and material conditions |
| Keepers and replacements | Both keepers' saves/clean sheets where supportable, collective substitute minutes/events and team reconciliation |
| External views | Original published forecasts and their assumptions; current comparable market prices where accessible; explain agreements and differences |
| Interpretation | Concrete tactical mechanisms, strongest event/player findings, selected useful thresholds, counterargument and sensitivity |

Predicted lineups support a complete **conditional-on-this-XI** report now. Mark
start probabilities separately if they can be supported. Any missing field gets
a specific evidence gap or labeled, defensible proxy after relevant retrieval
attempts. Keep every unit visible; distinguish investigated-but-unavailable data
from work still to do. Add user-requested metrics to this contract.

Assume search and page-reading tools. Use subagents for independent research and
review when available. Use a calculation runtime for quantitative work; the
bundled Python tools require only the standard library. With no runtime, use an
available calculator and reduce numerical scope to calculations you can verify.
Never describe a calculation or test as executed when it was only proposed.

## Resources and load conditions

For full mode, start the working record with the coverage contract and read the
forecast template so the intended deliverable is visible from the start. Load
the detailed guides at the stages below; a worker reads the guides relevant to
its assignment. Keep the coverage contract available throughout the task.
Focused mode uses the applicable subset. Review mode reads the post-match review
guide and its two templates.

| Stage | Work product | Read before doing this work |
| --- | --- | --- |
| Establish scope and assignments | Fixture, cutoff, coverage and owners | Forecast template; agent briefs when delegating |
| Collect and select evidence | Comparable observations, samples, roles and gaps | Research protocol; team model for team sample selection; player events for player/referee samples and event definitions |
| Calculate and challenge | Inputs, distributions, material alternatives and review resolutions | Team model, player events and calculation tools as applicable; agent briefs for independent challenge |
| Synthesize and deliver | Ranked findings and complete reader-facing report | Output guide, forecast template and worked examples |

| Resource | Read or run when |
| --- | --- |
| [Research protocol](references/research-protocol.md) | Before gathering evidence for a new fixture or slate |
| [Agent briefs](references/agent-briefs.md) | Before delegating research or independent review |
| [Team model](references/team-model.md) | Before selecting team samples or producing result, score, or team-event forecasts |
| [Player events](references/player-events.md) | Before collecting player/referee samples, interpreting event definitions, or producing player forecasts |
| [Output and updates](references/output-and-updates.md) | Before writing a full report or applying lineup changes |
| [Forecast template](assets/forecast-template.md) | At the start of full mode and when drafting; adapt headings while preserving substantive coverage |
| [Worked examples](references/worked-examples.md) | Before synthesizing leading findings; use their reasoning pattern with this fixture's own evidence |
| [Post-match review](references/post-match-review.md) | Before reviewing a finished match against an earlier forecast, folding saved learnings files into this skill, or evaluating a set of forecasts |
| [Calculation tools](references/calculation-tools.md) | Before running `scripts/forecast_math.py`; contains exact input contracts and examples |
| [Working record](assets/working-record.md) | Maintain for full mode; use relevant fields for focused mode |
| [Evaluation template](assets/evaluation-template.md) | When writing the saved post-match evaluation |
| [Learnings template](assets/learnings-template.md) | When writing the learnings file for a reviewed match |
| [Behavioral cases](evals/evals.json) and [trigger cases](evals/trigger-evals.json) | When evaluating or changing this skill, rather than researching a live fixture |
| [Research evaluation](evals/research-evaluation.md) | When validating autonomous research from a short prompt; keep its rubric outside the tested agent's task |
| [Report synthesis evaluation](evals/report-synthesis-evaluation.md) | When comparing writing from frozen evidence; keep evaluator guidance outside the tested writer's task |
| `evals/test_forecast_math.py` | Run after changing numerical code |

## 1. Fix the match, cutoff, and coverage

Record the exact teams, competition, season, date, kickoff with timezone, venue,
and scheduled/live/finished status. Default match markets to regulation time plus
stoppage time. Distinguish that from qualification, extra time, and shootouts.
Convert the date and time for the user's timezone, including daylight saving.

Identify whether the task is a current fixture, a historical pre-match
reconstruction, or a supplied hypothetical/simulated scenario. Match a screenshot
to the intended fixture; transcribe every named player and the bench that is
visible. Treat it as user-supplied selection evidence. Upgrade it to independently
confirmed only after matching it to a current authoritative team sheet. Check
unusual transfers or coaches instead of replacing the supplied names from memory.
If the scenario is explicit, analyze it as given and label real-world statistics
as proxies where appropriate. Ask about an unresolved identity only if it changes
the analysis materially; complete the useful independent work first.

Keep the evidence cutoff and match status visible in your working record.
Record the skill path/revision, host, model/settings and available research,
calculation and delegation capabilities when exposed. Mark unavailable runtime
details unknown. Record the presentation mode and any material inherited constraint
that changes delivery, so later comparisons can identify the effective setup.
Historical reconstructions require inputs demonstrably available before the
chosen cutoff. Once kickoff passes, either timestamp a genuinely in-play analysis
or identify what remains a pre-match assessment. A finished match is an observed
result; use the actual earlier forecast for any evaluation.

For multiple fixtures, establish the requested set from an authoritative schedule,
track every fixture, and reconcile coverage before finishing. Prioritize imminent
kickoffs while keeping the agreed depth for the remaining matches.

**Proceed when:** match identity and time scope are fixed, or the exact unresolved
point is explicitly carried as a condition.

## 2. Establish the evidence plan and parallel assignments

Start the working record with every full-mode coverage unit, or the user's
explicitly focused scope. Track each as pending, evidenced, conditional, or
unresolved after retrieval. Identify uncertainties that could change the winner,
goals expectation, player ranking, or price assessment. Assign one owner to each
fact or data table; centralize the model and final reconciliation.

For full mode with subagents available, delegate the home team and all its
players, and the away team and all its players. Assign fixture/markets/referee
to a third worker or the coordinator, according to capacity. Give all agents the
same match, cutoff, lineup status, default metric set, definitions, and handoff
format. For a slate, delegate coherent fixture groups and preserve coverage.

Ask for counts, minutes, dates, source URLs, and unresolved discrepancies. Reopen
the decisive or disputed original evidence yourself. Several agents repeating one
feed remain one source. Use any freed agent for an independent challenge before
the final report. Work through the same assignments sequentially if agents are
unavailable; describe only work actually performed.

## 3. Gather comparable team, player, and competition evidence

Follow the research protocol. Establish current team strength from a broader
sample, then examine relevant home/away performances and recent comparable
lineups. Inspect the underlying match rows when a short sample drives a conclusion.
Record opposition, minutes, starts/substitute use, roles, and red-card exposure.
Use the same statistical provider, competition, period, and event definition for
quantities being combined. Keep distinct providers' xG models separate.

Verify availability, suspensions, rest, venue, and competition incentives only as
far as they matter. Interpret qualification and rotation using current rules and
selection evidence. Needing a win affects possible behavior; its effect on team
strength requires evidence. Prefer current matchup evidence to old head-to-head
narratives.

For all starters in full mode, retrieve counts for shots, SOT, fouls committed,
fouls won and total tackles alongside appearances, starts and minutes. Seek bulk
team/player tables first, then resolve missing columns or players through
profiles and match logs. Inspect recent comparable starts for likely shortlist
players, tiny samples and changed roles. Look for rates dominated by one match,
a different position, or substitute appearances. Check the bench before
forecasting playing time. Follow the research protocol's fallback sequence for
an inaccessible or incomplete table.

**Proceed when:** every decisive numerical input has an identified source,
denominator, scope, and definition; missing inputs remain explicit rather than zero.

## 4. Compare published forecasts and market evidence

In full mode, actively research published predictions and prices even when the
user has not named a bookmaker. Read credible statistical previews and relevant
expert analysis where available. Seek an additional independent forecast origin
to test agreement; report the evidence actually available if only one exists.
Record each source's publication time, prediction, stated method, and assumed
lineup. Explain which predictions remain applicable after the actual XI. Seek
different evidence chains; never fabricate a consensus to fill the table.

For any price comparison, capture the bookmaker, exact market and line, settlement period,
price, observation time, and replacement/refund rules. Use a coherent set of
prices to remove margin. An inaccessible or stale quote can be a dated observation,
but it cannot be presented as a freshly verified price.

Keep the source comparison separate from your own forecast. If prices supply
your numerical baseline, label the forecast as market-based and avoid treating
its agreement with those prices as independent confirmation.

## 5. Build and challenge the team forecast

Use the team-model guide to choose a defensible baseline. Preserve a reproducible
bridge: source rates/counts and denominators -> row weights/pooling -> unadjusted
means -> each numerical adjustment -> final means -> calculated probabilities.
Report the material inputs and adjustment magnitudes. "A small reduction" alone
cannot explain a precise final mean. For each change specify evidence, mechanism,
affected quantity, magnitude or direction-only status, and whether the baseline
already includes it. Use a transparent simple model when richer estimation is
unsupported. Show the changed inputs behind each numerical lineup scenario.

Connect tactical analysis to this chain: observed role/usage -> opponent
interaction -> affected event or exposure -> forecast implication. Explain why a
matchup changes a count, minutes estimate, ranking or uncertainty. Ground claims
about pressing, width, transitions and set pieces in current personnel and usage.

Calculate one coherent distribution for the reported 1/X/2, scorelines, goal
totals, both-teams-to-score, and clean sheets. Call the leading exact score the
modal score only when the calculated distribution establishes that. A team's
overall win probability can lead while 1–1 is the most probable individual score.

Investigate the strongest competing explanation. Vary the assumptions that could
reverse the conclusion: comparable-match selection, lineup, exposure, or the
strength of a proposed adjustment. Preserve a clear main assessment and show
how fragile or stable it is. Avoid deriving universal injury penalties, red-card
weights, or goalkeeper corrections from one successful earlier forecast.

Test uncertainty in the quantity behind each leading conclusion. Goal totals
need changes in combined scoring intensity as well as which team scores. Player
thresholds need event-rate/sample sensitivity as well as future minutes when both
are uncertain. Test material changes separately before combining them; opposing
adjustments can cancel and create a misleadingly narrow range. Call a price view
robust only across the relevant tested assumptions and applicable costs/terms.

Model shots, corners, fouls, tackles, and cards using their own evidence. A goal
expectation alone does not determine those volumes. Keep central means,
predictive ranges, and uncertainty about those means distinct.

## 6. Build player forecasts from role and exposure

Use the player-events guide. In full mode, complete this process for every
outfield starter and account separately for keepers and replacements. In focused
mode, apply it to the selected players:

1. Establish starting/appearance status and current role.
2. Estimate minutes from relevant starts, substitutions, fitness, schedule, and bench competition.
3. Calculate a role-relevant rate from event counts and exposure.
4. Pool sparse samples with a documented prior, or widen the estimate when a suitable prior is unavailable.
5. Apply only defensible matchup changes and identify each judgment-based input.
6. Convert exposure and rate into event means; calculate threshold probabilities when justified.

Use a documented point estimate of minutes for the all-player mean table and
initial screening. For shortlisted thresholds or prices where exposure can
change the decision, use supported minute/role scenarios or a sensitivity range.
When a projected starter's sample contains influential substitute cameos, compare
the pooled all-appearance rate with relevant starts and an appropriate prior.
Recompute any affected ranking or price judgment; a future-minutes range alone
leaves this rate uncertainty untested.
Calculate each scenario's event probability before weighting the probabilities;
one average minutes figure can distort event tails. Align the scenarios with
the market's non-participation and replacement rules. Use conditional results
when scenario probabilities lack evidence.

Separate shot volume from on-target probability. Define fouls committed, fouls
won, literal free-kick restarts, and tackles once, using the relevant provider's
definitions. State the interpretation of ambiguous user wording and continue
when it is clear from context. Avoid translating a player's position directly
into a high shot, tackle, or foul estimate.

## 7. Reconcile the complete forecast

Check the full-precision values before rounding the report:

- 1/X/2 sums to 100%; the chosen score and totals come from the stated model.
- Shots on target are within shots at player and team level. Threshold
  probabilities decrease as thresholds increase, and on-target tails cannot
  exceed total-shot tails at the same threshold for the same player and period.
- Player plus substitute event means reconcile with team budgets where the
  definitions permit. Account for rounding and explicitly unattributed events.
- Player scoring means, including substitutes, reconcile with team player-credited
  goals. Keep own goals separate. Expected non-own goals and their event tails
  remain within SOT under compatible definitions and participation conditions.
- On a nominal 90-minute, 11-versus-11 basis, outfield starter plus replacement
  minutes total 900 per team and goalkeeper minutes total 90. Use a different
  explicit exposure budget for another duration or numerical-strength model.
- Fouls won and free kicks use the specified attribution rules. Do not force
  credited player fouls won to equal every opposing foul or restart.
- Goalkeeper saves, opposing shots on target, and goals are plausibly related
  after provider treatment of own goals and defensive goal-line blocks.
- Odds and probability refer to the same event, period, player/replacement scope,
  and participation conditions. Refunds and partial wins use payout-state math.
- Every numerical advantage is tested against plausible input changes. Related
  selections use a joint model or a qualitative dependence discussion.

When totals disagree materially, revisit minutes, roles, source scope, and team
volume. Explain any reconciliation adjustment; avoid silently multiplying every
player's projection to force a desired team total.
For adjustments that materially change a leading finding, show the raw and
reconciled mean/probability and test the team budget or allocation choice.
Document the bench rates and role weights that produce a material bench share.
Keep evidence strength visible beside estimates driven by tiny or changed-role
samples. Reconciled totals establish accounting consistency; the inputs and
allocation method still need an evidence basis.

## 8. Review evidence, synthesize, and deliver

### Evidence completion and independent challenge

Ask an independent reviewer, where available, to identify the strongest failure
case, unsupported input, stale source, and numerical contradiction. Supply the
working record and draft numbers without coaching the desired conclusion.
Resolve fixable findings and rerun affected calculations.

In full mode, compare the evidence record with the full-mode coverage contract. Verify both
XIs; both ten-player samples; team, keeper and bench projections; investigated
referee/forecast/market evidence; reproducible calculations; tactical consequences;
competing case and sensitivity; and reconciled minutes/counts. Repair pending
units with targeted research. Carry local evidence gaps with their exact scope,
attempted sources and effect on the forecast. An entire unresearched player or
team-event section remains pending work.
In focused mode, apply this check to the user's selected scope.

### Final refresh

Immediately before delivery, refresh only volatile decisive facts: match status,
confirmed XI, late withdrawals, referee changes where relevant, and quoted prices.
Update the cutoff and all dependent forecasts. Keep the last actually verified
timestamp when a refresh fails.

### Synthesize the findings

Use the reviewed record to decide which result and player findings deserve
attention. Separate a high event probability from strong evidence and a favorable
price. For each leading finding, connect the measured sample, role/exposure,
opponent interaction, calculated result and consequential sensitivity. Explain
what the alternative changes about its strength, ranking or interpretation.

Identify the best-supported findings, the appealing estimates weakened by review,
and the selection changes that could alter them. Update the opening, shortlist
and affected explanations together when analysis changes a conclusion. Consult
the worked examples for this reasoning pattern; use this fixture's own inputs.

Follow the output guide and use the forecast template for full mode. Lead with
the outcome lean, main score assessment, and strongest player/event findings
within the requested scope. Explain the evidence and model enough that the
report stands on its own. Cite factual inputs close to their claims using the
host's citation format or direct URLs. Keep conditions beside the affected
forecast and use rounded probabilities consistent with input quality.

A confirmed-XI update is a complete revised report with a short account of the
material changes. Preserve the original timestamped forecast for evaluation.

### Reader-usefulness and delivery check

Compare the actual final draft with the reviewed numbers and agreed scope.
Check that the reader can explain why the result is favored, which player findings
have the strongest evidence, and which plausible changes would alter them. Keep
material conditions beside the affected rows and expose the decisive sensitivity
in the interpretation. Verify that every headline and table uses the final model
version and that the opening reflects the review's resolutions.

Deliver all requested fixtures and the full default scope unless the user
explicitly narrowed it. Use compact tables and substantive explanation; report
length follows the evidence and coverage, rather than a short-answer habit or a
word quota. The final answer stands on its own and preserves useful conclusions
alongside the specific remaining uncertainties. Keep the full analytical report
in the final response by default; place raw evidence and full-precision working
in an appendix or accessible file when useful. If the interface imposes a real
output limit, provide the complete accessible report and preserve the decisive
evidence, interpretation and conditions in chat, explaining the delivery limit.

## 9. Review a finished match

Follow the post-match review guide. Work from the actual earlier forecast, quoted
as written, in the last version issued before kickoff. Retrieve the result, the
actual lineups and minutes, and every team and player count the forecast covered,
from the forecast's own provider and definitions.

Grade each forecast item with the guide's fixed marks and rules, and show beside
each mark how probable the forecast made what happened. Leave ungraded, with the
reason, any item whose condition did not occur, such as a projected starter who
did not start.

Keep the grade and the diagnosis separate. A forecast is a probability statement:
a sound one misses often and a flawed one sometimes hits. Explain the misses and
audit the leading hits using only what was knowable at the cutoff. Whatever that
evidence does not show to be a process error is ordinary variance or a match
event. One close score is no proof of calibration, and one miss is no proof of a
flaw; evaluate repeated forecasts against a relevant baseline and the information
available at each cutoff.

Write the evaluation from the template, lead with the scorecard, save it as a
markdown file, and give the main findings in the response too. Save a learnings
file for the match beside it. A finding is a proposed learning only when it
passes the guide's admission tests. Most single-match reviews propose none, and
saying so is a complete result.

**Complete when:** every forecast item is graded or marked not graded with its
reason; each headline miss has a cause with evidence; and the evaluation and the
match's learnings file are saved and their paths given.

## 10. Fold saved learnings into the skill

Do this only when the user asks for it, and follow the consolidation section of
the post-match review guide. Read every learnings file the user points to, group
the entries that describe the same finding, and count distinct fixtures. Adopt
what meets the guide's thresholds by editing the instruction it belongs to in
this skill, show the user each change, and mark every entry's outcome in its
learnings file.

**Complete when:** every entry in every file read is adopted, kept open or
rejected with its reason, and the user has the list of changes made to the skill.

