# Section to add to the project's AGENTS.md (or CLAUDE.md)

Paste below, then adjust the bracketed parts. Keep it short: the details live in `docs/codex-delegation.md`.

```markdown
## Delegating to Codex

Hand clearly defined implementation tasks to Codex through the Codex plugin (`codex:codex-rescue` in its own
worktree); keep user-facing behavior and wording, prompt and tool design, and architecture with Claude. Always use
`gpt-6-astra`; the task's complexity sets the level: medium for mechanical edits, high for multi-file work with clear
acceptance checks, xhigh for cross-cutting changes, hard constraints or root-cause diagnosis. Decide contracts first;
parallel tasks never share files. Codex leaves changes uncommitted and does not build; review the diff, build, and
rerun the proving check (and any check Codex reports as blocked) before committing.
Read `docs/codex-delegation.md` for the brief template, [this project's traps], cleanup, and log each refused command
in its tally.
```

If the project has no browser rule yet, add this too:

```markdown
Drive browsers only through a dedicated headless test browser (for example the agent-browser CLI with a named
session) on a server with throwaway state; never the user's installed browsers, their profiles, a headed window, or
the user's own running app.
```
