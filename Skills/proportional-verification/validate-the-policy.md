# Checking that the policy works in a project

The policy is judged by behavior and measured effort, not test counts or coverage.

1. **Baseline** from recent history: lines of test code against lines of app code, and for each recent bug which kind
   of check found it (unit test, existing check, direct verification, live call, user report).
2. **Run the next two or three comparable tasks** under the policy, with the same model settings and starting points
   where possible.
3. **Compare** total effort (time, tokens, reruns, test lines) and detection (which relevant failures were caught, and
   by what). Write down any failure the reduced approach missed.
4. **Keep it** if effort drops without new misses. If a miss shows up, tighten the step that should have caught it
   (usually step 1, naming the failure, or step 4, the boundary rule) rather than returning to unit tests.

## Reference: where it came from

One project (an AI tutor web app built mostly by coding agents), two days and about seventy feature commits under a
"cover consequential behavior" rule: 5,644 lines of app code, 3,221 lines of tests (a 0.57 ratio). The unit tests
caught one bug; live use and live model checks found six (wrong provider routing, reasoning not shown, a hydration
error, a model failing a tool's input format, cluttered progress rows, a tool refusing a case its own prompt asked
for). Under this policy the following features each added at most one boundary test, and their defects were found
by screenshot review, live model runs and existing specs. That is one project's experience, not a general proof.
