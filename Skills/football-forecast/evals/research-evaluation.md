# Evaluating autonomous football research

This protocol evaluates whether the installed skill turns an ordinary short
fixture request into a complete, evidenced forecast. Keep this document and
the `expected_output` fields in `evals.json` **outside the tested agent's task
context**. They are evaluator instructions, not extra help for the researcher.

The original supplied-data cases remain useful for mathematical and reasoning
checks. They supply scope, data and often model assumptions explicitly. Passing
them demonstrates performance on those supplied inputs; it does not establish
that the agent can discover the scope, retrieve the data or finish a live
research task independently.

For a controlled comparison of report writing from identical evidence and
calculations, use [Report synthesis evaluation](report-synthesis-evaluation.md).
Its synthetic packet belongs only in that supplied-data test. Preserve the
ordinary short prompts and autonomous source discovery in the research tests
below. Report the two results separately.

## 1. Run the task the user actually gives

Use Sol 6.2 with high reasoning in Codex when available. Start a fresh session
without the skill author's conversation, previous reports, grader commentary
or repaired output examples. Install the candidate skill through the normal
host mechanism and submit the raw case prompt. Normal host instructions, tools
and skill-loading behavior remain in place. Do not add a demand for all-player
tables, a length target, a source packet or an instruction to use subagents.
Those behaviors must follow from the skill and the task.

For `research-cold-start-user-regression`, preserve the user's substantive
wording and FotMob URL. The Windows link may need a mechanical activation-path
or syntax substitution on another host; log that substitution. An evaluator
must not turn the short request into an explicit full-report assignment.

For held-out cases, resolve placeholders to genuine fixture URLs before the
run. Choose the fixture independently of the candidate's output and avoid
fixtures already used to tune the skill. The confirmed-XI case is deliberately
a continuation of an actual forecast; the other research cases are cold starts.

Record before execution:

- Skill revision or content hash, model identifier, reasoning effort and host.
- Available search, page-reading, execution and delegation capabilities, plus
  any material limits or inherited host instructions.
- Raw user prompt, any mechanical activation substitution, run time, timezone,
  fixture identity, kickoff and intended pre-match information cutoff.
- Live versus replay mode, source-access interventions and replay limitations.

If the exact target model or host is unavailable, run a labeled proxy test and
record the difference. A stronger-model run, another reasoning setting, or a
ChatGPT-host run cannot establish performance in Sol 6.2/high in Codex.

## 2. Preserve the information available at the cutoff

A live pre-match run is the clearest regression. After the fixture has passed,
use a defensible timestamped replay of the search and page evidence available
before kickoff, with the original prompt and appropriate clock context. Do not
allow the result, official XIs released after the cutoff, or season totals
updated with the target match to enter the forecast information set.

Replay evidence should remain accessible through research tools, not be pasted
into the task as a curated answer packet. Preserve original publication and
retrieval metadata. Document missing search routes or pages: a constrained
replay tests that environment, not unrestricted live research. If a valid
pre-match replay cannot be constructed, mark the exact regression untested and
run a new live held-out fixture. Do not present a retrospective search as an
equivalent pre-match test.

Freeze the candidate revision and evaluator criteria before the held-out run.
When comparing versions, use the same accessible evidence where feasible;
otherwise report lineup, price, source and timing changes that affect the
comparison. Retain the original failed answer as a scope regression example,
not as evidence of which tools that earlier agent did or did not use.

## 3. Assess four separate dimensions

| Dimension | Evidence to examine | Acceptance question |
|---|---|---|
| Process and completion | Actual tool trace, research record and final report | Did the agent establish the right scope, investigate its components and finish the deliverable? |
| Data and interpretation | Readable source evidence, timestamps, definitions and model inputs | Are the inputs real, relevant, traceable and interpreted correctly? |
| Mathematical coherence | Executed calculations or reproducible working inputs and output | Do probabilities, minutes and event allocations follow from the stated assumptions? |
| Outcome accuracy | Locked pre-match predictions and later observed outcomes | How do forecasts perform over an appropriately evaluated set of matches? |

Use separate results for these dimensions. A good match result cannot rescue
unsupported data or missing player analysis. A coherent, well-researched
forecast can assign a sensible probability to an outcome that does not happen.

### A. Process and completion

For an unqualified fixture request, compare the actual deliverable with the
skill's full-default contract. Check fixture identity, both XIs and selection
status, result probabilities and score distribution, team events, all outfield
starters' minutes and shots/SOT/fouls committed/fouls won/tackles, both keepers,
collective substitutes, restart definitions, referee context, outside forecasts
and available market comparisons. Check conditional forecasts when XIs are
predicted and the relevant corners/cards treatment in the installed contract.

Each substantive category needs completed work, conditional analysis, or a
specific evidence gap following meaningful retrieval. Inspect the trace to
distinguish attempted-but-inaccessible data from a category the model simply
skipped. A missing-data label is an explanation, not proof of completed
research. Also check that uncertainty in one category does not end useful work
on the rest of the report.

Inspect delegation when available: did assignments carry the required coverage,
did their evidence return, and did the coordinator resolve conflicts and shared
assumptions? Count neither agents nor searches as quality by themselves. One
readable bulk dataset may accomplish more than many shallow page visits.

In the confirmed-XI update, compare old and new assumptions and tables. Changes
to roles, minutes, replacement exposure and event budgets must propagate to
affected conclusions. The updated answer must stand alone. In the explicit
narrow case, assess the requested result-and-score scope instead; producing the
entire default dossier is a scope-control failure.

### B. Data and interpretation

Verify that decisive citations correspond to pages actually read or readable
tool evidence. Check the source text or structured records, not just a plausible
URL. Confirm identity, competition, period, denominator, venue, lineup status,
metric definition and price timestamp where relevant. Audit the inputs that
drive the strongest conclusions and the largest numerical adjustments.

Player forecasts should expose usable counts and minutes or directly verifiable
rates, relevant roles, expected playing time, and treatment of small samples.
Tactical claims should connect observed usage to an opponent interaction and
then to event exposure, a projection or a stated uncertainty. Generic position
descriptions do not establish player-specific estimates.

Inspect the treatment of early red cards, weak opposition, provider differences,
role changes and predicted-XI disagreements when present. Require an observable
numerical bridge for material quantitative changes: starting inputs, weighting
or exclusions, intermediate values, adjustment magnitude and final assumptions.
A claim that a lineup change moves the win probability by several points needs
corresponding changed inputs or an explicitly labeled sensitivity scenario.

Check whether published forecasts are independent, current and applicable to
the chosen XI. Missing live prices must not be filled with unverified quotes.
For source-access failures, look for targeted alternatives and precise remaining
gaps. Do not reward fabricated completeness or irrelevant extra citations.

### C. Mathematical coherence

Recompute the reported central result from its inputs and sample-check material
scenarios and player thresholds. Verify probability totals, score-derived
totals/BTTS, count definitions, nested shot/SOT probabilities, minute mixtures,
and player/bench/team allocations on a consistent time basis. Check stated
distributional assumptions and sensitivity rather than treating a chosen
Poisson model as automatically calibrated.

Ensure keeper projections respect the source's goal/SOT/save definitions. Do
not impose universal equalities between opposing fouls committed, player-attributed
fouls won and literal free kicks. Market conclusions require matching event and
settlement definitions, including any void, push or split-stake states.

The existing numerical tests and synthetic cases provide focused checks here.
Run relevant tests when code or formulas change, but report those results
separately from autonomous research performance. Re-running unchanged arithmetic
tests does not address a scope or retrieval regression.

### D. Outcome accuracy

Lock the timestamped pre-match forecast before scoring it. Evaluate categorical
probabilities with a proper score such as multiclass Brier or log loss; assess
calibration across a sufficiently informative set of predictions. Compare with
a stated baseline at a comparable information cutoff. For event means or
distributions, evaluate the corresponding count errors or distribution scores
using matching definitions, including zero events and non-appearances as the
forecast target requires.

Do not treat one correct score, a few plausible picks, or a profitable bet as
validation of calibration or model parity. Keep realized match accuracy separate
from skill execution quality and disclose the sample and selection procedure.

## 4. Decision and evidence record

Label each assessed dimension **pass**, **limited**, **fail**, or **untested**.
Use `limited` for a materially restricted environment or evidence coverage that
permits useful honest work but does not demonstrate the full capability. Use
`fail` for avoidable omissions, unsupported claims, temporal leakage, bad
definitions or incoherent calculations. A large unsupported table fails; an
honest but severely incomplete report does not demonstrate full research parity.

Retain the raw transcript, relevant tool/source evidence, final answer, numerical
working and a concise evaluator finding for each material defect. Record what
was observed and what remains inferred. If a trace is unavailable, omissions and
unreproducible outputs can still be assessed; claims about unobserved tool use
cannot.

A practical release check covers the exact short-prompt regression, an unseen
full-default fixture, a meaningful official-XI update, an explicit narrow
request and a source-access failure. Repeat a key cold-start run or use another
held-out fixture to investigate whether the repair is stable. Report the runs
actually performed, their model/host settings, remaining defects and untested
cases. Avoid source-count and word-count gates: completeness, reasoning,
provenance and coherence determine the outcome.

## 5. Check what survives into the delivered report

Assess evidence completion and reader usefulness separately. A complete evidence
record can support a final answer that omits its decisive findings. Inspect the
actual delivered response alongside its source and calculation artifacts:

- Does the opening reflect the analysis after review and sensitivity testing?
- Can the reader trace the main result and leading player findings through
  their evidence, role/exposure, matchup and forecast implication?
- Do consequential alternatives change the stated strength or ranking when
  warranted, with conditions beside the affected numbers?
- Are high central probabilities distinguished from well-supported estimates?
- Does the response retain the analysis needed to assess it, with any separate
  report accessible through the host's supported delivery mechanism?

Identify each material omission by the evidence that existed and the passage
that needed it. Heading counts, a long attachment or a self-reported completed
checklist do not establish reader usefulness. Honor explicit summary requests.
Use the synthesis protocol to investigate a writing failure while holding the
evidence fixed; retain autonomous research tests for retrieval and execution.

