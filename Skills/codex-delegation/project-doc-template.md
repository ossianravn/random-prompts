# Template for docs/codex-delegation.md

Copy into the project and fill the bracketed parts. The tally and the evidence table grow with every run.

```markdown
# Delegating tasks to Codex

Codex implements clearly defined tasks; Claude decides behavior, wording, design and contracts, briefs Codex, and
reviews. Workflow, levels and hard rules: the `codex-delegation` skill. This file holds what is specific to
[project].

## Project traps (put these in every brief's setup and action_safety blocks)

- Dependencies in a worktree: [e.g. junction to the main checkout's node_modules; never install]
- Build: [e.g. Claude builds; the build tool rejects linked folders / writes state outside the workspace]
- Ports in use by the user: [e.g. 3000 dev server, 3001 tests]
- Line endings: [e.g. mixed CRLF/LF, core.autocrlf=false]
- Local state the app writes: [paths; point them at temp directories when running anything]
- Verification policy: [e.g. no unit tests; one boundary test per feature at most]

## Evidence

| Date | Task | Model, level | Time | Result |
|---|---|---|---|---|

## Refused-command tally

Every command Codex was refused. Approval refusals ("blocked by policy") come from the plugin running Codex with
automatic approval set to never; sandbox errors come from its workspace limits. If refusals keep blocking checks that
matter, decide with the user whether to loosen Codex's permissions or patch the plugin.

| Date | Task (model, level) | Refused command | Kind | Covered by |
|---|---|---|---|---|

Running total: 0 approval refusals, 0 sandbox errors, in 0 runs.
```
