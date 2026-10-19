# Codex brief template

Fill every `<…>`. Keep the blocks; drop a line only when it cannot apply. Pass it as the Agent prompt for
`codex:codex-rescue` (the first line holds the routing flags the plugin strips off).

```text
--wait --write --model gpt-6-astra --effort <medium|high|xhigh>

<task>
Repository: <stack and versions, e.g. Next.js 16 / TypeScript strict / Node 24>; you are in an isolated worktree copy of it.
Read <AGENTS.md / CLAUDE.md and the spec file(s)> first and follow them.
<What to change, exact files, the behavior that must hold afterwards, and the contracts it builds on (and must not
change). For UI text, give the exact strings in every language.>
</task>

<setup>
<How dependencies reach the worktree. Example for a large node_modules on Windows:
First command: if node_modules does not exist in the worktree root, run
cmd /c mklink /J node_modules <main checkout>\node_modules
Never delete, install into or modify anything under node_modules. Do not run npm install or npm ci.>
Do not run the production build or start the app: Claude builds and checks it in the browser during review.
</setup>

<action_safety>
Only edit <files or folders>. Do not touch <areas other tasks own>. Preserve each file's line endings
<(e.g. mixed CRLF/LF with core.autocrlf=false)>; confirm the changed files and their line counts. <Size limits.> <Testing policy, e.g.
no unit tests.> Never launch a browser. Never use ports <the user's ports>. Leave all changes uncommitted; do not use version-control commands.
</action_safety>

<grounding_rules>
Back any claim about framework or tool behavior with the doc page or source you read (path or link).
If a command is refused ("blocked by policy" or a sandbox error), do not work around it: report the exact command
and message, and carry on with the remaining checks.
</grounding_rules>

<verification_loop>
<Exact commands and expected results, e.g. typecheck; lint/size checks; the test command; a reproduction that fails
before the change and passes after; at most the one lasting test the project's policy allows, shown to fail when the
behavior is broken.>
</verification_loop>

<compact_output_contract>
Final message: the approach, files changed, each command with its result, any refused command verbatim, and
anything not done.
</compact_output_contract>
```

## Writing the task block

- Name files, entry points and the observable behavior; leave out how to implement unless a constraint forces one
  approach (then state the constraint and why, e.g. "must work in dev, production bundles and plain Node").
- Point at existing code that solves a similar problem ("mirror how X does it").
- For several parallel tasks, give each a disjoint set of files and say which areas belong to the others.
- Prefer one task per run; split unrelated asks.

Keep the word "git" out of the brief: a worktree-isolated launcher may refuse any text that names git, even in prose.
