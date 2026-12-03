# Team forecasts, probabilities, and prices

## Contents

- Select the numerical basis
- Estimate goal means
- Handle unusual matches and adjustments
- Derive the distribution and sensitivity
- Forecast other team events
- Compare probabilities with prices

## Select the numerical basis

Use the strongest available basis in this order, explaining the actual choice:

1. A relevant existing model or rating with known inputs and appropriate temporal
   evaluation, if accessible. Inspect whether its current selections and scope
   match the fixture.
2. A transparent calculation from verified comparable performances, with explicit
   pooling and assumptions. This is the normal lightweight independent route.
3. A current complete market as a disclosed benchmark or baseline when independent
   data is too weak. Remove margin using a stated method and keep the result
   distinct from an independently derived forecast.
4. A qualitative or conditional judgment when none supports useful numerical precision.

When an external forecast or rating supplies the numerical baseline, name that
dependence. Distinguish the published numbers from your recalculation and
adjustments. Claim independence only to the extent that independent evidence and
estimation support it.

Do not invent fitted parameters, calibration, simulation runs, or model accuracy.
Running a score distribution verifies arithmetic conditional on its inputs; it
does not validate the input estimates. One close historical score does not supply
a universal tuning rule. Keep forecast quality and recent outcome luck separate.

For numerical work, retain an input table with sample dates, matches/exposure,
provider, raw values, and any weights. Missing xG can lead to a goal-based model,
but its additional finishing noise must affect the assessment. Do not label
observed goals as xG or fabricate chance quality.

## Estimate goal means

Begin with current team strength over a sufficiently relevant broader period.
Inspect home/away splits and recent comparable lineups. Explain any pooling with
older seasons, another competition, or a league baseline. Short venue splits can
be less reliable than a broader team sample; account for opposition and changes
in personnel before choosing their influence.

When consistent league baselines and adequate venue data are available, a simple
relative-strength benchmark is:

```text
lambda_home = home_team_home_xGF * away_team_away_xGA / league_home_xG
lambda_away = away_team_away_xGF * home_team_home_xGA / league_away_xG
```

All terms are rates per match from comparable data. Home xGA is naturally compared
with the league away-scoring baseline; away xGA with the league home-scoring
baseline. Estimate or pool the four team rates before combining them. Home
advantage is already represented by these venue-specific terms; avoid adding it
again. This multiplicative benchmark is an assumption, not automatically a fitted
attack/defence model.

For a rate estimated from a small sample, one transparent pooling form is:

```text
pooled_rate = (observed_total + prior_exposure * prior_rate)
              / (observed_exposure + prior_exposure)
```

Use exposure units consistently. Explain where the prior rate and its effective
exposure come from. Prefer previously evaluated pooling choices where available.
If the prior strength is an analyst choice, show its effect rather than presenting
it as learned from the data. Avoid counting overlapping match rows twice as
independent evidence. Include an unpooled or weaker/stronger-prior sensitivity
where it could change the conclusion.

If league normalization is unavailable but comparable venue rates exist, a useful
transparent diagnostic is:

```text
lambda_home = (home_team_home_xGF + away_team_away_xGA) / 2
lambda_away = (away_team_away_xGF + home_team_home_xGA) / 2
```

Label this as an equal-weight heuristic. Examine its sample and opponent bias,
compare with the broader baseline, and test a defensible alternative. Do not
hide arbitrary adjustments behind a formula. A complete 1/X/2 market by itself
does not uniquely identify goal means or exact-score probabilities.

## Handle unusual matches and adjustments

Keep the numerical bridge auditable in a compact table:

`source rates/counts and exposures -> weighted/pooled baseline -> unadjusted goal
means -> each material adjustment -> final means -> calculated output`

For a blend of venue and overall data, retain both component rates, sample sizes,
weights and the order of operations. If individual matches receive reduced weight,
show the weighted numerator and denominator, or enough match rows to reconstruct
them. Overlap between venue and full-season observations affects information
content; the blend is an analyst heuristic unless empirically fitted.

Give each numerical adjustment its actual size and unit, such as a multiplicative
factor or an additive change in expected goals. Identify judgment-based magnitudes
and test their removal or plausible alternatives. A citation for a player's
absence establishes the absence; the forecast effect remains your calculation
or judgment. For a claim that a lineup change moves the win probability, show
the alternative goal means and recompute the distribution.

Use these questions for each material input change:

| Question | Required answer |
| --- | --- |
| What was observed? | Dated evidence and its scope |
| Why should it transfer? | Football mechanism tied to the upcoming opponent and selection |
| What changes? | Attack, defence, exposure, event volume, or uncertainty |
| Is it already represented? | Baseline lineup/history/market may include the information |
| How large is the effect? | Fitted evidence, explicit analyst estimate, or direction only |
| What changes the conclusion? | A plausible alternative input or missing confirmation |

For dismissals, prefer phase-specific 11-versus-11 observations with exposure.
If only match totals exist, retain the card minute and compare reasonable
inclusion/relevance scenarios. A sixth-minute dismissal and a stoppage-time
dismissal have different relevance. A discretionary weight is a sensitivity
choice; it does not reconstruct unobserved 11-versus-11 xG. Avoid selectively
removing inconvenient high or low performances.

Inspect opposition strength, schedule, score state, penalties, and finishing
before attributing a result streak to changed ability. A goalkeeper's recent
goals prevented uses a different measurement from pre-shot xG. Preserve its
provider definition and own-goal treatment. Identify what the baseline captures:
pre-shot xG measures chances before the goalkeeper's save performance, while
goal-based, rating-based, and market-based baselines may already reflect
shot-stopping. Retain a no-extra-correction reference case. Apply an additional
keeper adjustment only with evidence for its persistence and relevance, and test
the effect of removing it. Never transfer a fixed percentage of recent goals
prevented merely because it worked in an earlier report.

For absences, compare the function of the selected replacement and the relevant
opponent. Model a creator, ball carrier, recovery defender, and penalty taker
through their actual functions. A precise percentage penalty for every missing
starter has no universal evidential basis.

## Derive the distribution and sensitivity

With nonnegative goal means, a transparent baseline is independent Poisson:

```text
P(home=i, away=j) = exp(-lambda_home) * lambda_home^i / i!
                    * exp(-lambda_away) * lambda_away^j / j!
```

Sum that grid for 1/X/2, scorelines, totals, both teams scoring, and clean sheets.
Use the bundled `goals` calculator or an equivalent verified calculation.
Inspect omitted tail mass. A low-score dependence correction, dynamic match
model, or fitted dispersion is useful only when its parameters have a basis;
adding a named method does not establish improved accuracy.

For alternative lineup or strength scenarios, compute a distribution per scenario.
If their probabilities are justified, combine the distributions using those
probabilities. If weights are unknown, present scenario results side by side.
Do not replace an uncertain intensity with its average when calculating nonlinear
event probabilities without checking the approximation.

Vary the few uncertain inputs that matter most. Report low/base/high or named
scenarios with the corresponding outcome/market changes. Describe an input range
as a sensitivity range; a statistical confidence interval needs an actual
estimation basis. A predictive interval describes match outcomes conditional on
the model, and can be wide even with well-estimated means.

Check that the scenarios exercise the recommendation's actual risk:

| Conclusion | Relevant sensitivity |
| --- | --- |
| Winner/handicap | Relative strengths, home/away balance, lineup functions |
| Total goals/BTTS | Combined intensity and its allocation, chance creation/finishing, dependence if modeled |
| Player event/price | Start/role, future minutes, rate/sample selection, prior and team-volume reconciliation |
| Keeper saves | Opposing SOT volume, finishing and keeper exposure |

Run an important uncertain input on its own before combining it with a second
change. For example, increasing home scoring while decreasing away scoring by
the same amount leaves an independent-Poisson total unchanged. Stability across
those scenarios measures allocation sensitivity, not uncertainty in the total.
Use a defensible alternative total from the data, model or market, or show an
explicitly illustrative intensity sensitivity when no fitted interval exists.
Keep descriptive scenario bounds separate from claims about robust value.

For prices, identify which plausible input removes the apparent advantage and
whether that input is supported. Include relevant exchange commission or label
the comparison before costs when the actual rate is unknown. A displayed price
with unverified execution status remains a conditional comparison.

## Forecast other team events

Build an independent evidence basis for every full-mode team event, or the user's
explicitly selected events in focused mode:

| Metric | Baseline and matchup evidence |
| --- | --- |
| Shots/SOT | Team attempts, opponent attempts allowed, expected personnel, shot quality and accuracy |
| Fouls committed/won | Team and opponent rates, possession contests, roles, referee context |
| Literal free kicks | Defined restart counts or an explicitly reconciled proxy |
| Tackles | Defined tackle counts, possession/pressing context, opponent carriers and dribbles |
| Corners | Team corners and opponent corners conceded, attack routes, match state |
| Cards | Same-definition cards, player roles/exposure, referee and competition |

A simple attack/opponent-allowed average can serve as a baseline for counts when
the quantities match. Explain any adjustment and compare with player allocations.
Possession changes opportunity differently across metrics; avoid one universal
possession multiplier. Player totals and team means should be built iteratively
until the discrepancy has a football or accounting explanation.

Use Poisson event tails as a disclosed approximation where suitable. Counts may
be overdispersed through role, minutes, opponents, and score state. An explicit
scenario mixture or negative-binomial distribution can model that variation when
its inputs are supported. Many zeros at a low mean are already expected under
Poisson; zero inflation requires additional evidence.

## Compare probabilities with prices

For a coherent complete ordinary market with decimal prices O:

```text
raw implied probability = 1 / O
overround = sum(raw implied probabilities) - 1
proportional no-margin probability_i = raw_i / sum(raw)
```

Use prices from the same bookmaker and observation time for that normalization.
Best prices across books are a price-shopping comparison, not one bookmaker's
margin. Disclose proportional normalization as an approximation. An exchange may
also require commission and executable liquidity to assess the actual price.

For a full-win/full-loss event with probability p:

```text
fair decimal odds = 1 / p
expected net return per unit = p * O - 1
```

For pushes, voids, half-wins, or half-losses, enumerate payout states. With expected
winning stake fraction W and losing stake fraction L:

```text
EV = W * (O - 1) - L
fair odds = 1 + L / W  (when W > 0)
```

The remaining stake fraction is refunded. The `returns` calculator implements
this arithmetic. At least two events, Over 2.0, and Over 1.75 are distinct
settlements. Resolve promotional guarantees and replacement-inclusive markets
from their current terms. Fair odds from a named player's event distribution
cannot simply be compared with a selection that includes replacements.

Compare the edge with uncertainty. For example, an illustrative 58% estimate at
1.80 implies +4.4% EV; at 55%, EV is -1%. Such a price assessment is sensitive to
the inputs. Label a price interesting, robust, fragile, or unavailable according
to the actual evidence. Never manufacture a quote or a demonstrated edge.

For combinations use P(A and B) = P(A) * P(B given A). Team results, goalscorers,
shots, corners, and opposing-player duels can share causes. Use a defensible joint
model or discuss the dependence qualitatively; avoid multiplying marginal
probabilities merely because individual estimates are available.
