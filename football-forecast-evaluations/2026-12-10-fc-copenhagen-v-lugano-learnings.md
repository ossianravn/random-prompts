# Learnings: FC Copenhagen v Lugano, 2026-12-10

- **Result:** 1–1 · **Competition:** Conference League
- **Forecast reviewed:** not recorded in the original file
- **Event data:** FotMob, [match page](https://www.fotmob.com/matches/lugano-vs-fc-kobenhavn/26z56f)
- **Scorecard:** not recorded in the original file
- **Match events:** not recorded in the original file
- **Evaluation file:** not held in this folder

Converted on 2026-12-10 from the central `learnings.md` that the first version
of the review procedure wrote into the skill folder. The entry below is the
original finding. Its evaluation was written in another environment, so the
header fields above could not be filled from it; result and competition are
from the FotMob match page.

## Proposed learnings

Findings that passed all five admission tests.

### Read FotMob shots on target from the explicit statistic
- Scope: FotMob public embedded match JSON; team and player shots on target.
- Do: During extraction, read the explicit `ShotsOnTarget` statistic in `props.pageProps.content.playerStats` and `content.stats.Periods.All`. Reconcile any shot-map-derived count against those player and team totals. Inspect blocked events when the counts differ; the shot map's `isOnTarget` flag alone is insufficient. Preserve the provider's explicit total rather than applying a universal blocked-shot filter.
- Evidence: Robert had 2 explicit shots on target, while 4 of his shot-map events carried `isOnTarget=true`, including 2 blocked attempts. Copenhagen had 6 explicit shots on target versus 13 flagged shot-map events. This source-field distinction applies regardless of the result.
- Verified at consolidation, 2026-12-10, against the match page's embedded data: team `ShotsOnTarget` 6 (Copenhagen) and 3 (Lugano); shot-map events with `isOnTarget=true` 13 and 3; 7 of Copenhagen's 13 also carry `isBlocked=true`. Robert: `ShotsOnTarget` 2, total shots 5, blocked shots 2; 4 shot-map events flagged on target, 2 of them blocked.
- Status: adopted 2026-12-10: references/research-protocol.md, Evidence contract and source selection; pointer added in references/post-match-review.md, step 2

## Observations

Possible patterns and lapses seen in this match alone. They count only if other
matches repeat them.

None recorded in the original file.

## Direction of errors

Not recorded in the original file.
