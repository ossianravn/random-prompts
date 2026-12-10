# Football forecast learnings

Read this file before collecting evidence for a forecast. Post-match reviews maintain it under the rules in `references/post-match-review.md`.

- **Learnings** are checks to carry out when their scope matches the fixture. Each directs attention to evidence; it supplies no numerical adjustment.
- **Watch list** entries are unconfirmed patterns. Reviews update their tallies.

## Learnings

### Read FotMob shots on target from the explicit statistic

- Scope: FotMob public embedded match JSON; team and player shots on target.
- Do: During extraction, read the explicit `ShotsOnTarget` statistic in `props.pageProps.content.playerStats` and `content.stats.Periods.All`. Reconcile any shot-map-derived count against those player and team totals. Inspect blocked events when the counts differ; the shot map's `isOnTarget` flag alone is insufficient. Preserve the provider's explicit total rather than applying a universal blocked-shot filter.
- Evidence: In [FC Copenhagen v Lugano, 2026-12-10](https://www.fotmob.com/matches/lugano-vs-fc-kobenhavn/26z56f), Robert had 2 explicit shots on target, while 4 of his shot-map events carried `isOnTarget=true`, including 2 blocked attempts. Copenhagen had 6 explicit shots on target versus 13 flagged shot-map events. This source-field distinction applies regardless of the result.
- Added: 2026-12-10 · Last confirmed: 2026-12-10

## Watch list

None yet.
