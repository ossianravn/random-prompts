# Worked analytical examples

These are synthetic teaching examples. The teams, players, observations and
prices are invented for illustration. Use their reasoning structure with fresh
match evidence. The illustrative rate and distribution choices are not default
parameters for future forecasts.

Each example connects evidence, a calculated implication and the consequence for
the reader. Calculations use fixed-rate Poisson marginals:
mean = observed count × future minutes / observed minutes;
P(N ≥ k) = 1 − exp(−mean) × Σ(mean^j / j!, j = 0…k−1).
The raw-rate examples isolate one assumption at a time; a forecast using pooling
would repeat the comparison with its documented prior.

## 1. A starting role changes the relevant sample

**Illustrative evidence:** Winger A has 45 shots and 18 SOT in 900 minutes across
all appearances. His starts account for 30 shots, five SOT and 600 minutes.
The expected role is a start lasting 80 minutes.

| Sample / exposure | Expected SOT | P(1+ SOT) |
| --- | ---: | ---: |
| All appearances, 80 future minutes | 1.60 | 80% |
| Starts only, 80 future minutes | 0.67 | 49% |
| Starts only, 60 future minutes | 0.50 | 39% |

**Useful interpretation:** “Winger A's apparent 80% SOT estimate depends heavily
on his substitute appearances. Using the starting sample at the same 80-minute
exposure reduces it to 49%. A 60-minute start lowers it further to 39%. His
projected starting role makes sample choice the first uncertainty to resolve;
the season-wide percentage overstates how stable this finding is.”

**Why it works:** It separates historical rate relevance from future minutes.
The same sample boundary is applied to shots and SOT, preserving their relationship.
A shorter-minutes test alone would have left the influential substitute sample
unexamined. The conclusion becomes conditional on the role evidence and pooling
choice rather than inheriting the highest percentage.

## 2. Stable evidence can outrank a larger percentage

**Illustrative evidence:** Midfielder B has 25 fouls won in 1,000 minutes, including
eight in the latest 300 minutes and 17 in the earlier 700. Comparable starts and
the bench support 80 expected minutes. In this example's observation record,
he receives centrally while the opponent's midfield often challenges those receivers.

| Sample at 80 future minutes | Mean FW | P(2+ FW) |
| --- | ---: | ---: |
| Whole sample | 2.00 | 59% |
| Latest 300 minutes | 2.13 | 63% |
| Earlier 700 minutes | 1.94 | 58% |

**Useful interpretation:** “Midfielder B is one of the better-supported
foul-winning candidates. The central 59% estimate stays between 58% and 63%
across the recent and earlier samples at the same exposure. His receiving role
provides a plausible route to the relevant contacts. Minutes still matter:
using 70–90 minutes with the whole-sample rate gives 52–66%.”

**Why it works:** The ranking reflects the relevance and stability of the evidence.
Winger A's larger all-appearance percentage answers a different threshold question
and relies on a less suitable sample. The tactical observation explains an
opportunity without adding an unsupported numerical boost.

## 3. Role relevance and an outlier pull in different directions

**Illustrative evidence:** Player C has moved from deeper midfield to an advanced
role. His earlier six starts produced six shots in 540 minutes; two advanced
starts produced eight in 180 minutes, six of them in one match. Forecast exposure
is 75 minutes if he keeps the advanced role.

| Diagnostic sample at 75 minutes | Mean shots | P(2+ shots) |
| --- | ---: | ---: |
| All eight starts: 14 / 720 minutes | 1.46 | 43% |
| Both advanced starts: 8 / 180 | 3.33 | 85% |
| Advanced sample excluding six-shot match: 2 / 90 | 1.67 | 50% |

**Useful interpretation:** “The advanced role supports greater shot involvement,
but the 85% estimate draws heavily on one match. Removing that match leaves only
90 relevant minutes and produces 50%. The 43% all-role estimate also needs care
because most of its exposure came deeper. His final role and a suitable broader
prior should determine the forecast; the current evidence supports a conditional
assessment with substantial rate uncertainty.”

**Why it works:** Each sample has an explicit football interpretation and limitation.
The outlier test reveals dependence on one match rather than automatically deleting
it. A tactical change can justify considering new evidence while leaving its
numerical magnitude uncertain.

## 4. A modal draw can accompany a home-win lean

**Illustrative calculation:** Independent goal means of 1.60 for Harbor and 1.20
for Summit give home/draw/away probabilities of approximately 46.7% / 24.7% / 28.6%.
The largest individual score probability is 1–1 at 11.7%.

**Useful interpretation:** “Harbor have the result lean at 47%, while 1–1 is the
most likely individual score at about 12%. The home-win probability combines every
Harbor-winning score. The exact-score grid distributes that probability across
several results, allowing one drawn score to lead the individual cells.”

**Why it works:** The report distinguishes the aggregation of outcomes and preserves
the uncertainty in the exact score. The calculation supplies both conclusions
from one distribution.

## 5. A price advantage changes under a credible alternative

**Illustrative inputs:** A hypothetical regulation-time win price is 2.50, with
ordinary win/loss settlement. The central model assigns 44%; a credible alternative
sample assigns 36%. No evidence supplies probabilities for mixing those scenarios.

| Case | Event probability | Fair reference odds | Expected return per unit at 2.50 |
| --- | ---: | ---: | ---: |
| Central | 44% | 2.27 | +10% |
| Alternative | 36% | 2.78 | −10% |

**Useful interpretation:** “The central estimate exceeds the quote's 40% break-even
probability, giving +10% modeled return per unit. The alternative sample falls
below break-even and gives −10%. The apparent advantage therefore depends on which
sample better describes the fixture. The evidence supports a model disagreement
with the price and a fragile price conclusion.”

**Why it works:** The same event and settlement terms are used throughout.
Expected return is probability × decimal odds − 1. The alternative changes the
interpretation, and unsupported scenario weights are left unresolved.

## Apply the pattern

Develop the leading findings using the current evidence, then let that analysis
determine their priority in the opening. Choose the sensitivity capable of changing
the conclusion, preserve the changed inputs and explain its consequence.
Keep conditional scenarios, predictive ranges and evidence strength clearly labeled.

