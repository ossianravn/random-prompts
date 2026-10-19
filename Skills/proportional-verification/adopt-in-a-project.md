# Adopting the policy in a project

## Existing project

1. Read the repository's agent instructions (AGENTS.md, CLAUDE.md, .cursor/rules or equivalents), test runner
   config, CI config and package scripts.
2. Install the section below in the agent instructions file. Replace every [bracketed placeholder] with the project's
   real commands, entrypoints, persisted state, external contracts and third-party services. Remove or rewrite
   instructions that conflict (coverage targets, "add tests for every change", mandatory TDD, test-per-function rules)
   and list each one changed.
3. Inventory the existing tests by what each one exercises and asserts, not by folder or name:
   - unit: calls an internal function, class or module directly, with fixtures or mocks
   - boundary: runs a public entrypoint (HTTP route, CLI, public API, job) through to persisted state or an external
     contract
   - end-to-end: drives the real UI or the whole system
   - mocks internals: stubs, spies on or fakes the project's own code, stores or queries
   Report counts, lines of code per kind, and how long the suite takes.
4. Propose, don't delete yet. For each test or group recommend keep (a boundary or end-to-end test that passes the
   survival and sabotage gate), rewrite (it guards a contract nothing else covers but mocks internals; describe the
   boundary version) or delete (unit tests, tautologies, duplicates of what the type checker or other checks already
   establish). Name the few tests worth keeping and the contract each protects. Wait for the user's approval:
   deleting tests is their decision.
5. After approval, delete and rewrite as agreed, fix test scripts and CI so the remaining suite runs, run all existing
   checks, and report what passed.

During adoption, add no new tests, coverage tooling or test infrastructure.

## New project

Install the section below (create AGENTS.md if none exists; keep CLAUDE.md or other tool files pointing at it) and
fill its placeholders. Where the project has no integration folder yet, name where it will go and leave it uncreated.
Do not scaffold a test framework, fixtures, coverage tooling or CI test jobs; the first lasting test arrives only when
a change meets step 4, and its setup comes with it.

## Section for AGENTS.md (or CLAUDE.md)

```markdown
## Verification and testing

Verify the requested behavior with the least total effort; writing, fixtures, setup, running, rerunning, diagnosing
and maintaining checks all count. Never create unit tests. A new lasting test is the exception; zero new tests is a
normal outcome.

1. **Name the behavior and the failure.** State the observable contract that must hold ([HTTP responses, persisted
   database state, CLI output, emitted events, what the user sees]) and the realistic failure that would break it.
   Derive expected results from requirements, contracts or independent examples, never from the code you wrote.
2. **Run the existing checks that reach it:** [type check command] and [lint command] always; [build command] when
   [routes, module boundaries or dependencies] change; the targeted integration test or end-to-end spec for the
   changed path, and the whole suite only for shared code.
3. **Verify directly what those checks miss:** a request against the running app, a one-off script through a public
   entrypoint, a look at the changed screen, or a small live call to the real third-party API ([services]) with
   credentials loaded from the environment and never printed. Keep throwaway scripts outside the repository. Run
   live and browser checks against your own server on a spare port with throwaway state, never the user's running
   app ([port]) or their data.
4. **Add a lasting test only for a boundary that will change again and that steps 2–3 would not keep catching:** a
   fixed bug's reproduction, persisted data formats, data deletion, [the project's key external contracts]. It runs
   the real path from a public entrypoint ([HTTP route, CLI command, public module API]) to its observable result, in
   [integration test location] or [end-to-end test location]. What a check exercises defines it: one helper called
   with fixtures is a unit test in any folder. Use real local instances (temporary databases, temp directories, local
   servers) and never stub or spy on the project's own modules, stores or queries; committed tests run offline,
   faking third-party APIs only at their network boundary. A lasting test passes when internals are rewritten
   without changing behavior and fails when its invariant breaks; never assert getters, that a mock was called,
   exact wording of messages or prompts, or logic copied from the implementation.
5. **Stop** when the named behavior was observed through its real entrypoint and the named failure is caught or
   ruled out; more passing runs of the same path add nothing. Report evidence by kind (existing checks, direct
   verification, live calls, new tests) and say why each new test earns its place.

For example: a small behavioral change gets the type check plus one direct or live run showing the behavior; a bug
fix is reproduced through its entrypoint before the fix and rerun after, kept as a test only if it sits on a boundary
likely to regress; an integration change (a provider, storage format or wire contract) gets a build, a small live
call and one offline integration test of the contract; a presentation-only edit gets the type check and a look at
wide and narrow widths in light and dark, plus the screen's existing spec.
```

## Optional add-ons (append where they apply)

Legacy tests:

```markdown
Tests that predate the verification section, including unit tests and tests that stub the project's own code, are
not a pattern to copy. When a change touches one, replace it with a boundary check if it guards a contract nothing
else covers, or delete it if the existing checks already establish that behavior. Say which you did.
```

Browsers:

```markdown
Drive browsers only through a dedicated headless test browser (for example the agent-browser CLI with a named session,
or the end-to-end runner's own browser build); never the user's installed browsers, their profiles, or a headed
window.
```

AI and model-facing behavior:

```markdown
Write model-facing tools for the model as a reader with no access to this codebase: state formats and ids with a
worked example, accept the forms models naturally write, and make every failure reply name the field or cause it
can fix and when to stop retrying. Check a new or changed prompt, tool description or tool reply with a small live
run against each model that uses it ([live check location]); fixtures you wrote yourself only prove the shape you
intended.
```

Evidence in pull requests:

```markdown
PR descriptions list verification by kind: existing checks run (with results), direct verification performed, live
calls made, and any new lasting test with the boundary it protects and why existing checks would not keep catching
that failure.
```

## Per-task reminder (append to a task prompt when an agent drifts back to unit tests)

```text
Verify this per "Verification and testing" in AGENTS.md: name the behavior and the failure, run the existing checks
that reach it, verify directly what they miss, add a lasting test only for a boundary that will change again, and stop
once the behavior is observed and the failure is caught or ruled out. Report evidence by kind.
```
