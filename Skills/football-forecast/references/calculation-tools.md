# Deterministic calculation tools

## Contents

- Shared input rules
- `goals`: score distribution and match probabilities
- `counts`: tails and predictive quantiles
- `pool-rate`: exposure-weighted rate
- `odds`: complete-market probabilities and ordinary EV
- `returns`: refunds and partial settlement
- Regression checks

`scripts/forecast_math.py` calculates distributions and returns from explicit inputs using Python 3's standard library. It estimates no means, scenario weights, priors, dispersion parameters, or dependence parameters. The analyst supplies those inputs and retains their evidence, dates, units, and assumptions in the forecast.

Run from the skill directory:

```bash
python3 scripts/forecast_math.py --help
python3 scripts/forecast_math.py goals --input /absolute/path/input.json
python3 scripts/forecast_math.py counts --input -
```

Each subcommand reads one JSON object from `--input PATH`, or stdin when that option is omitted or `-`. Success prints one JSON object to stdout and exits 0. Failure prints `{"error":"explanation"}` to stdout and exits 2. `--help` prints ordinary help text and exits 0. The script opens only the requested input file, writes to stdout, and makes no network requests.

## Shared input rules

- Numbers must be finite JSON numbers; booleans, `null`, `NaN`, and infinity are rejected where a number is required. Unknown fields, duplicate object keys, missing required values, and conflicting input shapes are rejected.
- Scenario/state probabilities and supplied complete market probabilities must lie in `[0,1]` and sum to 1 within `1e-12`. Only a discrepancy within that tolerance is normalized away; the normalized values appear in the result.
- A distribution accepts either its direct mean fields or `scenarios`, with at most 32 scenarios. Every scenario must supply all its required fields, including those with zero probability. The examples below show the exact field names.
- A scenario mixture is calculated as `P(A) = sum(probability_s * P(A | s))`. Averaging means and then evaluating a single distribution generally gives a different answer.
- These are fixed-input predictive distributions: their quantiles describe variation in possible counts conditional on the supplied inputs. Parameter uncertainty is included only to the extent that the supplied, justified scenarios represent it. The calculations establish no empirical calibration or validation.
- Each operation calculates its stated distribution. Combining separate match, player, referee, and lineup event probabilities requires a joint model or explicit conditional scenarios. The tool assumes no independence between such separately calculated events.

## `goals`: score distribution and derived match probabilities

Direct input:

```json
{"home_mean":1.6,"away_mean":1.1,"top_n":5}
```

Equivalent interface for uncertain lineups or tactics:

```json
{
  "scenarios":[
    {"probability":0.7,"home_mean":1.7,"away_mean":1.0},
    {"probability":0.3,"home_mean":1.3,"away_mean":1.2}
  ],
  "top_n":5
}
```

Within each scenario, home and away scores are independent Poisson variables with the stated means. Mixing scenarios can induce dependence in the overall distribution. All means must be between 0 and 100. `top_n` is an optional integer from 1 to 100, default 10.

The result contains:

| Field | Meaning |
|---|---|
| `scenarios` | Validated inputs and probabilities |
| `means.home`, `means.away`, `means.total` | Probability-weighted expected goals |
| `one_x_two.home`, `.draw`, `.away` | Home win, draw, and away win |
| `top_exact_scores` | Descending probabilities with `home_goals`, `away_goals`, `probability` |
| `totals["1.5"]`, `["2.5"]`, `["3.5"]` | `under` and `over` total-goal probabilities |
| `both_teams_to_score.yes`, `.no` | Both teams score at least once, or its complement |
| `clean_sheets.home` | Away team scores zero |
| `clean_sheets.away` | Home team scores zero |
| `numerical_mass` | Retained grid mass, omitted estimate, analytic tail bound, 1X2 sum, score limits, and roundoff tolerance |

The score grid expands until each marginal's omitted right-tail bound is at most `5e-14`; the loop has a finite support limit. The `tail_upper_bound` combines the marginal bounds across scenarios. It describes truncation before floating-point roundoff. Check that `abs(1 - retained) <= tail_upper_bound + roundoff_tolerance` and that the 1X2 sum equals retained mass. Grid probabilities are left on their original scale. Totals, BTTS, and clean sheets are calculated directly from the scenario formulas.

`top_exact_scores` contains only the requested leading positive-probability cells. It is not the full score distribution and its probabilities generally sum to less than 1. A zero/zero mean produces only the 0–0 cell.

## `counts`: tails and predictive quantiles

Poisson input:

```json
{"mean":3.2,"thresholds":[1,2,3,5],"quantiles":[0.05,0.5,0.95]}
```

An explicitly overdispersed mixture, including a nonappearance scenario:

```json
{
  "scenarios":[
    {"probability":0.2,"mean":0},
    {"probability":0.8,"mean":4.0}
  ],
  "dispersion":2.0,
  "thresholds":[1,3,5],
  "quantiles":[0.05,0.5,0.95]
}
```

`mean` is the expected count over the modeled observation period. With no `dispersion`, each scenario is Poisson, with variance equal to its mean. A supplied positive `dispersion = k` selects a negative-binomial distribution with variance `mean + mean²/k`. The same `k` applies to every scenario. The input is an explicit modeling choice; the script fits no dispersion.

Means must be between 0 and 10,000. `thresholds` is an optional array of up to 64 integers between 0 and 1,000,000; its default is empty. `quantiles` is an optional array of up to 16 probabilities strictly between 0 and 1; its default is `[0.05,0.5,0.95]`. An empty quantile array requests no quantiles.

Each element of the returned `thresholds` has these exact meanings:

| Field at threshold `t` | Probability |
|---|---|
| `below` | `P(X < t)` |
| `at_most` | `P(X <= t)` |
| `at_least` | `P(X >= t)` |
| `above` | `P(X > t)` |

For example, over 2.5 counts uses `at_least` at threshold 3. Integer-line settlement also needs the mass at the line: `P(X=t) = at_most - below`. Pass those resulting settlement-state probabilities to `returns` when a push is possible.

Each returned `predictive_quantiles` element is `{"probability":q,"count":n}`, where `n` is the smallest nonnegative integer for which `P(X <= n) >= q`. A zero-mean scenario is a point mass at zero and contributes to these quantiles. The returned mixture variance includes both within-scenario variance and the variance of scenario means:

`variance = sum(w_s * (variance_s + (mean_s - mixture_mean)²))`.

For the exact input `{"mean":2,"dispersion":1,"quantiles":[0.1,0.5,0.9]}`, the predictive quantile counts are `[0,1,5]` and the variance is 6. This is the geometric special case of the negative binomial.

Tail calculations use bounded numerical series/continued fractions, with special handling of zero rates and small tails. Quantile searches stop at 1,000,000; a requested quantile beyond that limit produces an error. Nonconvergence or unrepresentable finite output also produces an error. These are computational limits rather than caps applied to the modeled random variable.

## `pool-rate`: explicit exposure-weighted rate

```json
{"events":6,"minutes":180,"prior_per90":1.0,"prior_minutes":360}
```

All four fields are required. `events` is an integer from 0 to `10^12`; minutes, prior rate, and prior minutes are finite and nonnegative. Positive observed events require positive observed minutes. Combined observed and prior minutes must be positive. Missing event counts or minutes must remain missing until evidence supplies them; an absent input is rejected rather than filled with zero.

The calculation is:

`pooled_per90 = (90 * events + prior_per90 * prior_minutes) / (minutes + prior_minutes)`.

Equivalently, it weights the observed per-90 rate and the explicit prior rate by their respective exposures. The example returns a pooled rate of `5/3` per 90, an observed rate of 3, prior expected events of 4, and data/prior weights of `1/3` and `2/3`.

Output fields are `pooled_per90`, `observed_per90`, `prior_expected_events`, `total_events_including_prior`, `total_minutes`, `data_weight`, and `prior_weight`. With observed minutes and events both zero, the prior supplies the pooled rate and `observed_per90` is `null`. The analyst chooses and justifies the prior rate and its exposure; neither is inferred by this helper.

## `odds`: complete-market proportional margin removal and ordinary EV

```json
{
  "prices":{"home":2.1,"draw":3.5,"away":4.0},
  "probabilities":{"home":0.5,"draw":0.25,"away":0.25}
}
```

`prices` must map 2–64 nonempty outcome names to finite decimal prices of at least 1. Supply a complete set of mutually exclusive, collectively exhaustive outcomes with the same market line, settlement rules, bookmaker, and timestamp. Checking that real-world coherence is the analyst's responsibility; arbitrary key names cannot establish it. Optional `probabilities` must have exactly the same outcome keys and sum to 1.

For outcome `i`, the script returns:

| Output | Calculation |
|---|---|
| `raw_probabilities[i]` | `1 / prices[i]` |
| `raw_probability_sum` | Sum of all raw implied probabilities |
| `overround` | Raw probability sum minus 1; may be negative |
| `normalized_probabilities[i]` | Raw probability divided by their sum |
| `market_fair_odds[i]` | Reciprocal of normalized implied probability |
| `model_probabilities[i]` | Supplied probability after tolerance-only normalization |
| `model_fair_odds[i]` | `1 / model_probability` |
| `unit_ev[i]` | `model_probability * decimal_price - 1` |

Proportional normalization is a stated margin-removal convention, not a fitted estimate of true probabilities. Without supplied model probabilities, the three model-dependent output fields are `null`. A model probability of zero yields `null` fair odds (infinite break-even price) and EV of −1. In the example, model fair odds are 2, 4, and 4; unit EVs are 0.05, −0.125, and 0.

This command's EV formula applies to ordinary full-win/full-loss markets. Use `returns` for refunds or partial settlements.

## `returns`: pushes, half settlements, and voids

```json
{
  "odds":2.0,
  "states":[
    {"probability":0.4,"win_fraction":1.0,"loss_fraction":0.0},
    {"probability":0.2,"win_fraction":0.5,"loss_fraction":0.0},
    {"probability":0.1,"win_fraction":0.0,"loss_fraction":0.0},
    {"probability":0.1,"win_fraction":0.0,"loss_fraction":0.5},
    {"probability":0.2,"win_fraction":0.0,"loss_fraction":1.0}
  ]
}
```

`odds` is a finite decimal price of at least 1. Supply 1–128 mutually exclusive, collectively exhaustive settlement states. Every state requires `probability`, `win_fraction`, and `loss_fraction`; the latter two are nonnegative and sum to at most 1. The remainder of the unit stake is refunded. A full push or void has both fractions zero; a half win uses `(0.5,0)` and a half loss `(0,0.5)`.

For a unit initial stake, state profit is `win_fraction * (odds - 1) - loss_fraction`. Let `W` and `L` denote the expected winning and losing stake fractions:

`unit_ev = W * (odds - 1) - L`

`fair_odds = 1 + L / W`, when `W > 0`.

The example has `W=0.5`, `L=0.25`, expected refunded fraction 0.25, unit EV 0.25 at odds 2, and fair odds 1.5. Output includes all states with their refund fractions and net returns, expected stake fractions, `unit_ev`, `expected_gross_return = 1 + unit_ev`, `fair_odds`, and `fair_odds_status`.

When `W=0` and `L>0`, fair odds are `null` with status `no_finite_break_even`. If all stake is refunded, EV is zero at every price, fair odds are `null`, and status is `any_odds`. Otherwise status is `finite`. These calculations treat the supplied states as the full settlement distribution; they do not infer joint-event probabilities.

## Regression checks

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s evals -p 'test_forecast_math.py' -v
```

The stdlib suite checks zero rates, mass conservation, score symmetry and moments, known Poisson/geometric probabilities, negative-binomial dispersion, mixture variance and quantiles, retained nonappearance mass, margin arithmetic, refunds, finite search limits, malformed/nonfinite input, and successful/error CLI exits. These checks verify deterministic arithmetic and interface behavior, not predictive performance on football data.
