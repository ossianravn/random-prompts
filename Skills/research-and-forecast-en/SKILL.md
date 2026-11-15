---
name: research-and-forecast-en
description: >-
  English-language edition of research-and-forecast. Conduct thorough web research
  and turn current, conflicting evidence into reasoned analysis, comparisons, and
  forecasts. Use for requests for in-depth research, evidence-backed judgments, or
  analysis of a complete set of events or options, especially football match
  previews, Nations League analysis, outcome and score predictions, match events,
  and odds assessment. Prefer this edition when English skill instructions are
  requested. Routine factual lookups, simple summaries, and prose editing do not
  need this workflow.
---

# In-depth Research and Forecasting

Deliver an analysis that makes the main conclusion, its strongest evidence, and
the conditions that could change it clear to the user. Use the web to resolve the
decisive unknowns; use informed judgment to connect the evidence to the conclusion.

Start from the user's purpose. Adapt the sequence, depth, and presentation to
the task. Maintain comprehensive coverage, traceable evidence, and honest treatment
of uncertainty; choose the most effective way to achieve them. Respond in the
user's language.

## Assumptions and relevant guides

Assume access to web search and website reading. Use other tools, local
calculations, or parallel agents when available and useful for a specific subtask.
Work sequentially with brief working notes if only search and reading are available.
Create separate files only when the task or the available environment requires them.

- Read [football analysis](references/football-analysis.md) before analysing football matches.
- Read [probabilities and odds](references/probabilities-and-odds.md) when providing
  numerical probabilities, score predictions, player events, or assessments of betting prices.
- Read the relevant [judgment examples](references/judgment-examples.md) when sources
  conflict, data is weak, or it is unclear how new evidence should change a prediction.

## Define the question the analysis must answer

Establish the topic, population, period, geography, and intended outcome:
understanding, comparison, recommendation, or forecast. Use the visible conversation
context. When a reasonable default interpretation is available, proceed and briefly
state any material assumption. Ask only when alternative interpretations would
produce materially different answers.

For comparisons and recommendations, make the user's decisive criteria and
constraints explicit. Separate documented attributes from the weight you assign
to them. If an unknown priority could reverse the ranking, show the relevant
conditional choices.

Translate words such as "all" into a verifiable set. Establish an authoritative
list of matches, products, candidates, or other subjects. Track which have been
covered and reconcile the final result against the list. Identify unclear or thin
evidence alongside the affected subject so that overall coverage is maintained.
For an open set such as "all relevant tools," define inclusion criteria, search
broadly against them, and describe the actual basis for coverage rather than
promising completeness that cannot be verified.

For current information, establish an evidence cutoff and the user's time zone.
Separate events that have already been observed from future predictions. For a
historical forecast, the evidence must be traceable to before the chosen cutoff.

## Let the decisive unknowns guide the research

First form a provisional view of the main drivers. Then identify the information
that could realistically change the conclusion, its strength, or the user's choice.
Prioritise factors with substantial impact, genuine uncertainty, and a realistic
prospect of clarification. Use these as questions for informed judgment; an
artificial scoring system rarely adds value.

Usually begin with a brief overview of the entire task. Then investigate more
deeply where a decision is sensitive, sources disagree, or new conditions may
have been overlooked. Maintain a common minimum of evidence across subjects,
and give more attention to cases where additional work most affects the assessment.
Let the user's decision deadline also guide the order. Complete the most
time-sensitive part first when kick-off or another deadline is approaching.

Choose the next search to address a specific gap in knowledge. Move between broad
searches, named primary sources, local languages, and precise dates as needed.
Also seek evidence that could weaken the provisional explanation. Open decisive
sources and read the passage supporting the claim; a search snippet is a lead
to the source.

When delegating, assign coherent subsets with the same scope and evidence cutoff.
Request sources, decisive facts, disagreements, and uncertainties alongside the
conclusion. Consolidate shared assumptions centrally and reread decisive or disputed
evidence before synthesis. Another agent's confident wording is not independent evidence.

## Assess each source against the claim it must support

Choose sources with direct access to the relevant knowledge. For example, use the
organiser's current regulations for competition rules, a team's latest announcement
for a withdrawal, and original measurements for a result. Use expert analysis for
interpretation and independent scrutiny. A source's authority in one area does not
automatically extend to its forecasts, marketing, or explanations.

For information that supports the conclusion, retain the following in working
notes or a compact evidence table as needed:

| Information | Required provenance |
| --- | --- |
| Precise claim | What the source actually says and any conditions that apply |
| Origin | Direct URL, publisher, and original source where applicable |
| Time and scope | Event date, publication/update, season/version, and population |
| Status | Confirmed, provisional, disputed, superseded, or unresolved |
| Significance | Which part of the analysis the information could change |

Distinguish the access date from the date of the information. A recently reindexed
page may still describe an old situation. Multiple websites repeating the same
announcement form one information chain. Seek independent evidence when independence
matters to the assessment.

When sources disagree, compare the exact subject, date, definition, and direct
access to knowledge. A current, specific confirmation generally carries more weight
than an earlier expectation. Preserve unresolved disagreement as uncertainty or
alternative scenarios and make its consequences visible. Never settle a factual
question by counting search results.

Check figures in the original table or context. Look for differences in scope,
totals, units, data sources, and time zones before explaining a discrepancy.
If access is unavailable, seek a relevant alternative source, specify what has
actually been verified, and adjust the strength of the conclusion. Leave a
specific information gap unresolved when that is the most accurate account.

## Build an assessment the evidence can support

Use a relevant starting point: a base rate, comparable cases, a longer history,
or a clearly defined baseline. Adjust it for current conditions and their likely
effects. Consider whether an observation reflects the opposition, selection,
a small sample, the measurement method, or a changed environment.

Connect material information to an understandable mechanism:

**Observation → expected effect → implication for the conclusion → material condition.**

Distinguish an observed association, a possible mechanism, and an investigated
causal effect. A reliable association may be useful for forecasting even when its
cause is unclear. A plausible mechanism supports an explanation; the size of the
effect requires its own evidence. Adapt the chain to the type of knowledge available.

Example: A confirmed absence of a chance creator may weaken a team's build-up play.
Its impact depends on the replacement's role and the opponent's pressing. It may
reduce confidence in a win prediction or change a goals prediction; the absence
alone does not determine a precise percentage adjustment.

Distinguish documented facts, your interpretation, and your estimate in the wording.
Use phrases such as "the source reports," "this supports," or "my estimate is" where
the distinction matters. A source supporting a premise establishes that premise;
it does not automatically establish the conclusion you draw from it.

Challenge the first intuition from the perspective of a capable domain expert.
Find the strongest relevant counterargument and assess whether it changes the
direction, strength, or conditions of the conclusion. Also ask what new information
would cause you to revise the assessment. Use this scrutiny to improve the
conclusion; it need not become a fixed section in every response.

Avoid counting the same signal more than once. A results sequence, a league table,
and a form index may all derive from the same matches. Market prices may already
incorporate the public information just discovered. Explain what each additional
observation contributes before assigning it independent weight.

## Make uncertainty useful

Separate uncertainty about facts, natural variability in outcomes, and uncertainty
in the estimate. A well-documented match may still be evenly balanced. A likely
favourite may also have an uncertain expected line-up.

Connect uncertainty to the specific assessment: what is unknown, how much could
it matter, and what information would resolve it? Use conditional scenarios when
a later choice or outcome depends on an earlier event. Retain an overall main
assessment so that the user can see where you lean.

Express probabilities at a precision the evidence can support. Label judgment-based
numbers as estimates. Use qualitative assessments when a percentage distribution
would conceal more uncertainty than it explains. Never invent measurements,
models, calibration, or simulations. Briefly describe any model actually used
and its limitations.

## Complete the research with the decisive checks

Stop when the agreed set is covered, decisive facts are verified or marked
unresolved, the counterargument has been investigated, and further searching is
unlikely to materially change the direction or strength of the conclusion.
The number of sources is a means to that outcome.

Make a final, targeted freshness check of rapidly changing conditions that could
overturn the conclusion. If the work takes long enough for the status to have
changed, update both the status and the evidence cutoff. Reopen other research
only to address a specific gap.

Check consistency between the overview, calculations, prose, and recommendation.
Pay particular attention to times, completeness, the sources' actual support,
and the consequences of corrections across multiple subjects.

## Present analysis the user can use

Lead with the conclusion and the decisive findings. State the material scope and
the timestamp for current data. Use tables for parallel subjects and prose for
explanations; give complex cases more room than straightforward ones.

Connect the main findings to their significance and place specific conditions
beside the predictions they affect. Attach citations to the factual claims they
support. Use the host's citation format when available; otherwise link directly
to the pages read. Never store transient source IDs in reusable instructions or templates.

Adapt the format to the user's request. A thorough analysis should stand on its
own as an explanation; internal working notes, research history, and repeated
standard caveats rarely belong in the useful final product.

For a later update, preserve the original assessment and timestamp, explain which
new evidence changes it, and update the affected conclusions. For evaluation,
compare against the actual dated forecasts and a relevant baseline, and assess
patterns across multiple observations. A single correct or incorrect outcome can
illustrate the method; demonstrated forecasting quality requires repeated measurement.
