# Known limits and prompting lessons

Observed in real runs (Windows, openai-codex plugin 1.0.6, Codex CLI 0.163.0, October 2026).

## How the plugin runs Codex

- `task --write` runs Codex with sandbox `workspace-write` and approval policy `never`: any command Codex decides
  needs more than the sandbox allows is refused automatically ("blocked by policy"), with no one asked. Seen for
  starting a production server, setting environment variables for a smoke server, and a build script that rewrote a
  config file and deleted a temp folder. It is not consistent from run to run.
- Sandbox errors are separate: Codex's own optional lookups (`npx <package>`) fail with EACCES or ENOTCACHED, `git`
  on folders owned by another account fails with "dubious ownership", and writing outside the workspace (for example
  the system temp folder) fails with EPERM.
- So Codex does not build or start apps; Claude does during review.
- `codex-companion.mjs task --help` does not print help: it sends "--help" to Codex as a real task. Read the usage
  line in the script instead.
- The wrapper subagent forwards Codex's output including `[codex] …` progress lines; the final message follows them.
  It may also be blocked from passing prompts with unusual quoting; plain text and parentheses work best.

## Prompting lessons

- Exact files + the behavior that must hold + every check command keep Codex in scope and make it run all checks.
- Ask for grounding: a cited doc page or source line makes the diff quick to trust.
- State the project's traps up front; otherwise each run rediscovers them (for example a build tool rejecting a
  linked dependency folder).
- Freeze contracts before parallel runs and give each run disjoint files; then cherry-picks merge cleanly.
- Give user-facing strings verbatim in every language; Codex should not write them.
- With a stated "at most one test that meets the policy" Codex adds a boundary test and shows it fails when the
  behavior is broken; without it, expect extra tests.

## Choosing the level (evidence)

On one constrained task (resolve a worker path across dev, production bundles and plain Node), `gpt-6.1-sol` at
medium and `gpt-6-astra` at high wrote identical code; astra took longer and cited the framework's source. Mechanical
two-file edits were correct even on `gpt-6-luna` medium. The user chose astra for everything; complexity sets the
level.
