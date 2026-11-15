# Probabilities, score predictions, and odds

## Contents

- [Choose an honest basis for probabilities](#choose-an-honest-basis-for-probabilities)
- [Check consistency across forecasts](#check-consistency-across-forecasts)
- [Define and read odds correctly](#define-and-read-odds-correctly)
- [Assess price and uncertainty together](#assess-price-and-uncertainty-together)
- [Handle dependencies and evaluation](#handle-dependencies-and-evaluation)

## Choose an honest basis for probabilities

Choose an informed estimate, a documented model, or a market as the starting point,
and briefly state which approach was used. An estimate can be useful when it makes
relative assessments and assumptions visible. Use rounded percentages or ranges
when the evidence is coarse; choose a defensible level of precision.

Make the basis of the number itself open to scrutiny: a dated and defined market,
an actual model, or comparable observations with an explained assessment of the
opposition and other conditions. A few results and a plausible narrative may
support a qualitative lean, while a detailed probability distribution and a
calculated price advantage may require stronger evidence. Calling it an
"informed estimate" does not resolve that information gap. Present an indicative
distribution only on a defensible basis, and adapt subsequent price calculations
to the uncertainty as well.

Establish a reasonable baseline before current conditions shift the assessment.
Let the impact of new evidence depend on its strength, freshness, and mechanism.
Keep the direction of an adjustment clear without inventing a universal rule
such as "an injury costs five percentage points." Also assess whether the
information is already reflected in the baseline.

When starting from a market, remove the margin using an explained method and
disclose the reliance on the market. A conclusion that largely repeats the market
does not provide independent evidence of an edge against that same market. Treat
disagreements with the market as reasons to investigate overlooked information,
differences in timing, and assumptions.

When using an actual statistical model, state the inputs, period, method, and
relevant assumptions. A simple goals model can help make score and event forecasts
internally consistent. Its quality depends on how expected goals are estimated
and on assumptions about matters such as independence, match dynamics, and
variation. Averages from a few international matches do not automatically produce
a reliable model. Describe a model as tested or calibrated only when an actual
evaluation using information available at the appropriate time supports that claim.

If the evidence is insufficient, provide a qualitative main assessment, a range,
or clearly conditional scenarios. Missing data should affect confidence and
precision while the task is still answered as far as the evidence allows.

## Check consistency across forecasts

For a complete outcome distribution, use mutually exclusive outcomes that cover
the entire defined outcome space, and check that probabilities add up to 100%.
Allocate any rounding remainder so the table is unambiguous. Three separate
uncertainty ranges need not jointly form a single distribution; explain what
the ranges mean if they are used.

Distinguish the overall probability of winning from one particular scoreline.
A team can have the highest chance of winning while 1–1 is the most likely
individual result, because its winning probability spans many different scorelines.

Describe a manually chosen score prediction as a plausible main scenario. Use
"most likely exact score" only when an actual distribution supports it. Consider
including a nearby alternative if it illustrates the decisive uncertainty.

Check that the score prediction, goals expectation, and explanation of the match
fit together. A main scenario of 2–1 and an under 2.5 goals prediction require an
explanation of the distribution; mechanically requiring one scenario to satisfy
every market prediction would also be incorrect. Explain substantive nuance and
correct accidental contradictions.

When giving numerical event probabilities, also check known relationships. For
example, the probability of both teams scoring cannot exceed the probability of
at least two goals, and a joint event cannot be more probable than any of its
components. Use calculation tools when available; keep the amount of numerical
work manageable when they are unavailable.

For a player, distinguish the unconditional probability of scoring from the
probability conditional on starting or playing a given number of minutes. A
prediction conditional on 80 minutes of play is not directly comparable with a
market that only requires the player to participate. Clarify relevant settlement
rules for substitute appearances and non-participation when assessing a price.

## Define and read odds correctly

Record the market, line, settlement period, bookmaker or aggregator, observation
time, and decimal odds. Confirm that prices being compared concern the same match
and terms. Aggregators may mix timestamps, bookmakers, kick-off times, and markets;
retain the source and timestamp, and disclose when a displayed price has not been
verified directly.

For standard two-outcome or 1/X/2 markets with no stake refund:

- Raw implied probability at decimal odds O: q = 1 / O.
- Total raw probability: S = the sum of q across all outcomes in the same market.
- Simple proportional removal of the margin: p_i = q_i / S.

Use a coherent set of prices from the same bookmaker and timestamp for this
calculation. "Best odds" from different bookmakers do not represent one bookmaker's
margin. Describe proportional normalisation as an approximation; other margin
allocations can yield different probabilities, particularly when favourites and
outsiders are priced far apart.

Check settlement separately for handicaps, draw-no-bet, refunds, and partial
wins or losses. Replace the simple binary pricing formula with the correct
payout distribution when an outcome can produce something other than a full
win or a full loss.

## Assess price and uncertainty together

For a binary event with no stake refund and probability p:

- Fair decimal odds implied by your estimate: 1 / p.
- Expected net return per unit staked at odds O: p × O − 1.
- Break-even probability: 1 / O.

These formulas translate an estimate into a price. The estimate's credibility,
the market terms, and any costs determine how meaningful the comparison is.
A high probability of winning and an attractive price are separate assessments.

Test whether a price advantage survives reasonable alternative assumptions.
If an estimate of 58% is compared with odds of 1.80, the calculated expected net
return is 4.4%. At 55%, it becomes −1%. In that situation, describe the sensitivity
rather than calling the calculated difference demonstrated value. These figures
are an illustrative calculation.

Be more restrained with strong value claims when inputs rest on small samples,
unknown line-ups, or an untested estimate. Explain a large departure from the
market through specific evidence and assumptions. Invent neither available odds
nor an edge when a current price or defensible estimate is missing.

## Handle dependencies and evaluation

For joint events, P(A and B) = P(A) × P(B given A). Multiplying the two unconditional
probabilities is valid only under independence. A team winning and its striker
scoring often share the same match dynamics; the same may apply to goals and
corners, or to several matches with shared competition scenarios.

If the conditional probability is unavailable, describe the dependence qualitatively
and omit any claim to a precise combined probability. For a player starting,
appearing as a substitute, or being absent, scenarios can be weighted by their
respective likelihoods and scoring probabilities when both are justified.
Weighted scenarios are only as good as their inputs.

For repeated evaluation, retain the timestamp, inputs, original predictions,
market prices, and actual outcomes. Compare with a suitable baseline at the same
information cutoff. Assess calibration across groups of forecasts, and optionally
use a Brier score or log loss with the convention clearly stated. Evaluate betting
returns separately from the ability to predict outcomes. Retrospective explanations
of individual successes cannot establish calibration or a sustained financial edge.
