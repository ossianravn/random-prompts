# Player events, minutes, and metric definitions

## Contents

- Define the event
- Estimate exposure and role
- Estimate rates and expected counts
- Calculate probabilities coherently
- Reconcile teams, referee, and goalkeepers
- Worked decision examples

## Define the event

Record the provider's metric and the bookmaker's settlement metric separately.
Verify current definitions where they affect the calculation. The
[Opta event definitions](https://www.statsperform.com/opta-event-definitions/)
are a useful primary starting point; other providers can differ.

| Event | Interpretation to establish |
| --- | --- |
| Total shots | All attempts in the selected definition, including the treatment of blocks |
| Shots on target (SOT) | Targeted attempts including goals and saves; Opta also includes defensive last-line blocks; woodwork alone is generally off target |
| Fouls committed (FC) | Penalized infringements; confirm treatment of penalties and advantage |
| Fouls won/suffered (FW) | Fouls credited to the player receiving the infringement; attribution can exclude some team infringements |
| Free kicks | Actual restart awards; separate these from player fouls won and direct free-kick attempts |
| Total tackles | Under Opta, ball-removing ground challenges with won/lost outcomes determined by subsequent possession |
| Tackles won | A subset under the relevant provider; distinguish attempted tackles, interceptions, and defensive duels |
| Cards | Specify yellow/red, second yellows, player or team, and any booking-points rules |

When the user says player “free kicks for/against,” usually interpret this as
fouls won/committed, state that interpretation, and use those labels. Treat direct
free-kick shots as a separate forecast only when requested. For literal team free
kicks, prefer direct restart data. If estimating from infringements, reconcile
penalties, offside awards, other indirect-free-kick offences, and attribution under
the exact definitions. Opponent FC is a useful foul-award proxy, not a universal
identity for every restart.

For a synthetic settlement definition that includes offside free kicks and
excludes penalties, 14 opponent fouls including one penalty, plus three offside
awards and no other incidents, implies 14 - 1 + 3 = 16 free kicks. Apply this
only when the supplied definitions and incident data justify the reconciliation.

## Estimate exposure and role

Full mode covers all ten outfield starters on each team, plus keepers and the
collective replacement contribution. Before calculation, the evidence record
contains each player's observed minutes, starts/apps, shots, SOT, FC, FW and total
tackles from a stated provider/period, or identifies the exact missing field and
retrieval attempts. Use readable squad tables for breadth and relevant player
match logs for exposure, changed roles and high-impact candidates.

With predicted lineups, compute the base player table conditional on that XI
starting. Selection uncertainty changes its interpretation and scenarios; it
does not remove the need to research player events.

Separate confirmed starting status from expected minutes. Use recent comparable
starts, substitution patterns, fitness, schedule, coaching comments, role, and
bench competition. A strong substitute can affect the starter's exposure and the
team's eventual event totals.

Before confirmation, use mutually exclusive start/substitute/absent scenarios
when probabilities are defensible. Within a confirmed start, early withdrawal,
ordinary substitution, and full-match scenarios may still matter. If weights
cannot be supported, show a conditional range rather than inventing a mixture.

Use a documented point-minutes estimate for the full-player mean table. Reserve
detailed mixtures for the shortlisted thresholds and price decisions that are
sensitive to exposure; this avoids inventing scenario weights for every starter.

Tie rates to roles within each scenario. Starting centrally for 80 minutes and
appearing wide for 20 minutes can have different event intensities. Minutes,
role, and rate can be dependent. Maintain a consistent clock convention: nominal
90-minute rates and the standard 900 outfield minute budget, or a clearly defined
alternative. Historical provider minutes may handle added time differently.

Account for all expected outfield exposure through starters and replacements.
Use a collective bench allocation when individual substitute probabilities are
uncertain. Never add a named substitute projection and the same minutes again in
the collective bench row. Keep goalkeeper exposure separate.

## Estimate rates and expected counts

For a compatible sample:

```text
raw rate per 90 = 90 * total events / total minutes
event mean in scenario s = rate_per90_s * minutes_s / 90
```

Aggregate counts and minutes before computing the rate. Averaging individual
per-90 values gives a short cameo excessive influence. Record sample size in
minutes as well as appearances. Inspect whether one game supplies most of a
player's events.

A future start can require a different rate from past substitute appearances.
For a leading selection whose cameo or single-match concentration matters,
compare all-appearance and relevant-start samples using the same documented
prior. Hold future minutes fixed for this diagnostic, then vary minutes
separately. Report how the probability or ranking changes; prefer a conditional
assessment when neither small sample clearly dominates. Carry the scenario
through team reconciliation when that allocation materially affects the result.

Choose a broader prior relevant to the player's role, league, and level. Pool
with explicit prior exposure, using `pool-rate` or equivalent arithmetic. A
previous-season role, comparable starts, or role/league cohort can be useful;
cross-league and role changes require additional uncertainty. State any analyst
choice of prior strength. Missing observations are unknown, whereas an observed
zero count is usable evidence. Sparse samples justify pooling or a range, not
an invented exact rate.

Record the prior's actual source counts/exposure or its explicit analyst basis.
An assumed on-target share or bench rate remains a judgment input even when its
value looks plausible. When a later source supersedes a worker's sample, update
the final input record with that selected source and denominator.

Adjust for the actual matchup only after establishing the baseline. Explain the
opportunity affected: a dribbler facing a full-back, a midfielder defending
transitions, or a striker asked to occupy defenders while wide players shoot.
Avoid stacking several unexplained percentage multipliers for the same signal.

For SOT, estimate attempt volume and on-target share separately. Use SOT/total
attempts with the same denominator definition and consider shrinkage toward a
relevant longer-run share. Then a coherent simple construction is:

```text
N_shots ~ Poisson(lambda_shots)
N_SOT given N_shots ~ Binomial(N_shots, q_on_target)
lambda_SOT = lambda_shots * q_on_target
```

This construction gives coherent Poisson marginals and preserves SOT <= shots in
joint simulations. Separate marginal forecasts are acceptable if their means and
tails are coherent; drawing them independently does not provide a valid joint
simulation. Finishing, shot location, role, and penalties affect scoring beyond
the raw attempt count. Allocate any scorer means consistently with the team's
attack and expected minutes; a position label alone supplies no numerical rate.

## Calculate probabilities coherently

For an illustrative fixed-rate Poisson count with mean mu:

```text
P(N >= k) = 1 - exp(-mu) * sum(mu^j / j!, j=0..k-1)
P(N >= 1) = 1 - exp(-mu)
```

Use `counts` for actual arithmetic. Treat Poisson as a transparent approximation,
not an automatic empirical truth. A negative-binomial alternative needs a
documented dispersion basis. A scenario mixture can represent uncertain minutes
or role explicitly. Distinguish predictive spread, parameter uncertainty, and
uncertainty about whether the correct scenario was chosen.

For scenarios s with probabilities w_s:

```text
E[N] = sum(w_s * mu_s)
P(N >= k) = sum(w_s * P(N >= k given s))
```

Compute tails in each scenario first. If role and minutes vary together, keep
their paired values. Any DNP void or replacement-inclusive settlement needs a
separate payout model. Conditional-on-starting, conditional-on-participation, and
unconditional probabilities answer different questions.

Check monotone tails, valid probability bounds, and the same-threshold SOT/shot
nesting. For integer counts, E[N] equals the sum of all positive integer tails;
even a partial tail sum cannot exceed the stated mean. Forecasting 1.0 mean shots
with 70% for 1+ and 50% for 2+ is impossible, because those tails already sum to 1.2.

## Reconcile teams, referee, and goalkeepers

Add projected player events, including replacements and keepers where applicable,
and compare them with the team estimate. Sum full-precision values before
rounding. Allow explicitly unattributed events where the metric requires them.
Resolve large differences through data, exposure, roles, and the team model;
explain a small deliberate scaling adjustment if it is the chosen reconciliation.

Inspect the size and effect of each allocation factor. For a leading player
finding materially changed by reconciliation, retain raw and adjusted means and
threshold probabilities. Test a defensible alternative team budget or allocation;
exact equality after scaling is an accounting check. When bench exposure is
material, derive its aggregate from documented role minutes and reserve rates,
or label the aggregate rates as analyst assumptions and test their influence.

Reconcile player scoring means, including replacements, with the team's expected
player-credited goals. Reserve any own-goal contribution separately. Under
compatible event definitions, mean non-own goals and same-threshold goal tails
cannot exceed SOT for the same scope and participation conditions. Summing
players' scoring probabilities is not the same as summing their scoring means.

For referees, verify the assignment and relevant competition sample. Use foul and
card averages separately. Pool a small sample toward a meaningful longer history
or league baseline, or use it qualitatively. Team matchup and match selection can
explain a high referee average; a causal multiplier for every player needs more
evidence. Preserve team totals when distributing a justified volume adjustment.

For keepers, forecast saves from opposing on-target opportunities, finishing, and
the keeper's role. Opponent SOT minus goals is only an approximate reconciliation:
own goals and last-line defensive blocks can break that identity. Keep pre-shot
xG, post-shot xG/xGOT, goals conceded, and goals prevented distinct. Model a keeper
change explicitly when it matters, with appropriate regression of short samples.

## Worked decision examples

All numbers and players below are synthetic patterns, never reusable live inputs.

**Minutes and settlement:** At 2 events per 90, a player who plays 90 minutes with
50% probability and otherwise does not appear has E[N]=1 but P(1+)=43.23%.
Using Poisson(1) would give 63.21%. Conditional on appearing, P(1+)=86.47%.
If DNP voids a bet at 1.50, EV per original unit is
0.5 * (0.8647 * 1.50 - 1) = +0.1485. The fixture-event probability and settled-bet
probability differ because of the void state.

**Role and exposure:** With equal probabilities of a 90-minute start at 1 event/90
and a 15-minute cameo at 3 events/90, the mean is
0.5*1 + 0.5*0.5 = 0.75. Multiplying separately averaged minutes and rates loses
their dependence and overstates the mean.

**Rate concentration:** One tackle in 10 minutes and two in 90 minutes imply
2.7 tackles/90 across 100 minutes. Averaging 9 and 2 would yield an inappropriate
5.5. If most tackles also came at full-back, moving the player to winger requires
a role-relevant prior or broader uncertainty.

**Attempts and target rate:** A forward with many recent shots but few SOT may
support a stronger shots forecast than SOT forecast. A striker with few attempts
can have lower 1+ SOT probability than a shooting winger. Investigate actual
counts, minutes, and shot role before ranking either player.
