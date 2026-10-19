---
name: codex-delegation
description: Delegate clearly defined implementation sub-tasks from Claude Code to Codex subagents (the user's Codex/ChatGPT subscription, via the openai-codex plugin), or set a project up for it. Use when handing a well-specified fix, refactor or feature to Codex, when choosing Codex model or reasoning level, when reviewing or cleaning up a Codex run, or when the user asks to set up Codex delegation in a project.
---

# Delegating sub-tasks to Codex

Codex (OpenAI models through the user's subscription) implements **clearly defined** tasks well and cheaply. It is
weak at abstraction: what a user needs, interface and wording choices, prompt or tool design, architecture. Claude
decides those, writes a precise brief, and reviews the result. The user wants their Codex tokens used.

## Model and reasoning level

Always `gpt-6-astra`; the task's complexity sets `--effort`:

- **medium**: mechanical edits (configuration, renames, a documented one-file change).
- **high**: multi-file implementation, fixes and refactors with clear acceptance checks.
- **xhigh**: cross-cutting changes, tricky constraints (code that must work in several runtimes), root-cause
  diagnosis, adversarial review.

Tighten the brief before raising the level. Model names change: list what the account offers with
`node <this skill folder>/list-models.mjs` and update this section if astra is gone.

## Set up a project (once)

1. Check the plugin: run the `codex:setup` skill. It must report Codex available and logged in. If the CLI is
   missing, the setup skill offers to install it; login is the user's own step (`codex login`).
2. Find the project's traps and write them into its brief setup block (see [brief-template.md](brief-template.md)):
   how dependencies reach a worktree, build tools that reject linked folders, ports the user's own servers use,
   line-ending conventions, where the app writes local state.
3. Add the section in [agents-md-section.md](agents-md-section.md) to the project's AGENTS.md (or CLAUDE.md), and
   create `docs/codex-delegation.md` from [project-doc-template.md](project-doc-template.md) for the brief, the
   evidence and the refusal tally.

## Delegate a task

1. **Decide first.** Settle behavior, wording, design and the contracts (types, schemas, API shapes) yourself, and
   commit them, so Codex only implements against fixed interfaces. Parallel Codex tasks must not edit the same files.
2. **Isolate.** Use the Agent tool with `subagent_type: "codex:codex-rescue"`, `isolation: "worktree"`,
   `run_in_background: true`, and a prompt starting `--wait --write --model gpt-6-astra --effort <level>`.
3. **Brief like an operator**: the XML blocks in [brief-template.md](brief-template.md) with exact files, the
   behavior that must hold, the project's traps, every check command, and what not to do (commit, build, browse).
4. **Review.** Codex leaves changes uncommitted. Read the diff; run the build yourself; rerun the check that proves
   the behavior and every check Codex reports as refused; verify UI in a browser yourself on an isolated server.
   Discard files a build regenerated.
5. **Land it.** Commit in the worktree naming the model and level in the message, then cherry-pick or merge.
6. **Clean up** with [cleanup.md](cleanup.md): links first, then the plugin's leftover processes, then the worktree.
7. **Log** every command Codex was refused in the project's tally, so the user can decide whether to loosen Codex's
   permissions or patch the plugin.

## Hard rules

- Codex never launches browsers, the user's apps, or anything on the user's own ports; it never commits or pushes.
- Never point any automation at the user's installed browsers or real profiles; use a dedicated headless test
  browser on a server with throwaway state.
- Keep model-facing prompts and tool descriptions, learner- or user-facing wording, and architecture with Claude.
- Briefs carry the user's testing policy (the `proportional-verification` skill): no unit tests, at most the one
  boundary test step 4 allows, shown to fail when the behavior breaks.

Limits and prompting lessons from real runs: [known-limits.md](known-limits.md).
