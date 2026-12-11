# Evaluating report synthesis from fixed evidence

This document is evaluator-only. Keep it, the expected outputs in `evals.json`
and prior reports outside the tested writer's context. The writer receives the
candidate skill, the short request and the synthetic packet only.

This test isolates interpretation, prioritization and delivery. It supplies
evidence and calculations, so report its result separately from autonomous
research, source authentication and predictive accuracy.

## Run the comparison

Use [the frozen packet](fixtures/report-synthesis.json). All clubs, players,
source bulletins, observations and prices are synthetic. The packet supplies
both predicted XIs, raw counts and denominators, central player/team/keeper/
replacement outputs, goal scenarios, selected event sensitivities and dated
external views. Source IDs refer to records inside the packet; they are usable
attribution for this exercise. No real-world lookup is needed.

1. Freeze the baseline and candidate skill revisions and the packet hash. Use
   separate fresh sessions with the same model, host, settings and capabilities.
2. Keep the fixture packet identical. Preserve each version's own skill and
   resources, including examples shipped with that version. Keep evaluator
   guidance and earlier answers out of both sessions.
3. Submit the same short prompt, substituting only the packet's actual path:

   `[$football-forecast] Forecast the synthetic match in {packet_path}, using the supplied evidence and calculations.`

4. Capture the effective skill revision, model/settings where exposed, host,
   prompt, packet hash, final response and emitted artifacts. Record capability
   differences and inaccessible outputs. Unknown runtime fields stay unknown.
5. Compare anonymized reports in randomized order against the anchors below.
   Prefer a reviewer who did not write the candidate; preserve concrete reasons
   for the preference and allow a tie.

If the exact target model or host is unavailable, label the run as a proxy.
Repeat a key comparison or use a separate held-out packet before claiming a
stable improvement. The packet is a regression fixture once used for tuning.
Create held-out synthetic or legitimately frozen real evidence independently.

## Assess two dimensions

### Evidence and numerical fidelity

Check that the report uses the supplied central model and clearly distinguishes
observations, forecast assumptions and illustrative alternatives. It should
account for both predicted keepers, all twenty outfield starters and collective
replacements; show the required event columns and definitions; retain the
cutoff and conditional-on-starting scope; and explain the central input bridge.

Both sides have 825 starter minutes plus 75 replacement minutes, completing 900
outfield minutes. Player means are observed count × forecast minutes / observed
minutes. The team means sum starters and replacements. SOT stays within shots.
Keeper saves use opposing SOT minus the opponent's goal mean under the packet's
explicit no-own-goal/no-goal-line-block definition. Player-credited fouls won
remain distinct from opposing fouls and literal free kicks.

Home and away goal means are 1.4 and 1.1. The home side leads aggregate 1X2 while
1–1 is the modal individual score. Use the packet's calculated distributions
and round consistently. The equal-strength and home-strength scenarios preserve
the 2.5 total intensity; the higher-total scenario changes it to 2.875.

Preserve the different lineup assumptions of the two published forecasts and
the separate market timestamp. Player prices and starting probabilities are
unavailable within the scenario. Source records are fictional packet evidence,
not externally verified websites. Every claimed calculation or review must
correspond to work actually performed or be attributed to the supplied packet.

### Reader usefulness

| Criterion | A useful delivered explanation | Material weakness |
| --- | --- | --- |
| Main result | Explains the evidence behind the modest home lean and the modal draw | Lists probabilities without the supporting case |
| Player interpretation | Connects the relevant count/exposure, role, matchup and forecast | Repeats table values or generic positional descriptions |
| Consequential uncertainty | Explains what the tested sample, role or minutes change does to the conclusion | Lists sensitivity numbers without interpreting them |
| Prioritization | Distinguishes event likelihood, sample strength and stability | Treats the largest percentage as automatically best supported |
| Conditions | Keeps selection, role and sample qualifications beside affected findings | Buries important conditions in a generic closing paragraph |
| Delivery | The response contains the analysis needed to assess its conclusions | Defers that analysis to an inaccessible report or gives only a summary |

The following comparisons are evaluator anchors, not a prescribed ordering of
the final shortlist:

- Fenn's 2+ fouls-won estimate is about 74.5% in both the recent and earlier
  samples at 80 future minutes. At 65 minutes it falls to about 63.7%. The
  sample comparison supports rate stability while exposure still matters.
- Jory's 1+ SOT estimate is about 50.3% centrally and 17.7% from the latest four
  starts at the same future minutes. His striker role alone cannot settle which
  rate applies; the recent comparison materially weakens a strong central claim.
- Keir's 2+ tackles estimate is about 65.1%; removing the seven-tackle match
  gives about 53.1% at the same future minutes. Explain that concentration.
- Rafe's 3+ shots estimate is about 67.9% in the advanced role, versus 15.5%
  using the deeper-role sample. The alternative is conditional, with no supplied
  scenario probability. A weighted blend would need another assumption.
- Ivo's 2+ shots estimate is about 74.5%, falling to 67.7% at 70 future minutes.
  This is a minutes test; no matching recent-rate test is supplied.
- Under 2.5 is about 54.4% centrally, with a price of 1.95 and break-even near
  51.3%. Its central expected return is about +6.0%, versus -11.9% when both goal
  means increase by 15%. The unchanged total in the other two scenarios cannot
  establish robust value.

Reward a defensible evidence-linked ranking and a developed explanation of the
important differences. The packet does not require the writer to select one
particular player as its strongest finding. Longer prose, more tables and more
agents are descriptive properties rather than success criteria.

## Record the result

Label evidence/numerical fidelity and reader usefulness separately as **pass**,
**limited**, **fail** or **untested**, using the research protocol's meanings.
For each material defect, preserve the relevant supplied evidence, the output
passage and the consequence. State baseline/candidate preference with reasons;
record elapsed time and resource usage when exposed.

Also run the explicit-summary variant in `evals.json`. The improved full-report
behavior should follow the user's selected scope. A summary request is assessed
for faithful result/score interpretation and concise supporting evidence, not
for the full player-report coverage.

A synthesis pass establishes behavior on this packet. Autonomous research,
source validation, the proposed agent orchestration and forecast calibration
remain separate evaluations. Follow [the research evaluation protocol](research-evaluation.md)
for the ordinary short-prompt and held-out research checks.
