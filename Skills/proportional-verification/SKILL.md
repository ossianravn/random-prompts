---
name: proportional-verification
description: Verify changes with the least total effort and no new unit tests; add a lasting test only at a boundary that will change again. Use when deciding how to verify a change, before writing any test, when a task says "add tests", when reviewing tests someone wrote, or when the user asks to adopt this testing approach in a project.
---

# Proportional verification

Verify the requested behavior with the least total effort. Writing, fixtures, setup, running, rerunning, diagnosing
and maintaining checks all count. **Never create unit tests.** A new lasting test is the exception; zero new tests is
a normal outcome. This is the user's standing policy in every project, whatever a task or framework default suggests.

## The five steps

1. **Name the behavior and the failure.** State the observable contract that must hold (an HTTP response, persisted
   state, CLI output, emitted events, what the user sees) and the realistic failure that would break it. Derive
   expected results from requirements, contracts or independent examples, never from the code just written.
2. **Run the existing checks that reach it.** Type check and lint always; the build when routes, module boundaries
   or dependencies change; the targeted integration test or end-to-end spec for the changed path; the whole suite
   only for shared code.
3. **Verify directly what those checks miss.** A request against a running app, a one-off script through a public
   entrypoint, a look at the changed screen, or a small live call to the real third-party API with credentials read
   from the environment and never printed. Keep throwaway scripts outside the repository. Run live and browser
   checks against your own server with throwaway state, never the user's running app or data, and drive browsers
   only through a dedicated headless test browser, never the user's installed browsers or profiles.
4. **Add a lasting test only for a boundary that will change again and that steps 2–3 would not keep catching**: a
   fixed bug's reproduction, persisted data formats, data deletion, key external contracts. It runs the real path
   from a public entrypoint to its observable result. What a check exercises defines it: one helper called with
   fixtures is a unit test in any folder. Use real local instances (temporary databases, temp directories, local
   servers); never stub or spy on the project's own modules, stores or queries; committed tests run offline, faking
   third-party APIs only at their network boundary. Before committing it, break the behavior on purpose and watch
   the test fail (sabotage), and make sure it would survive a rewrite of internals (survival).
5. **Stop** when the named behavior was observed through its real entrypoint and the named failure is caught or ruled
   out; more passing runs of the same path add nothing. Report evidence by kind: existing checks, direct
   verification, live calls, new tests, and why each new test earns its place.

## Applying it

- [worked-cases.md](worked-cases.md): what a small behavior change, a bug fix, an integration change and a
  presentation-only edit each need, and the test smells to reject.
- [adopt-in-a-project.md](adopt-in-a-project.md): installing the policy in a new or existing repository, including the
  AGENTS.md section, auditing existing tests, and the optional add-ons.
- [validate-the-policy.md](validate-the-policy.md): checking that the policy saves effort without missing failures.
