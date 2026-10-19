# Worked cases

| Change | Behavior and failure | Checks and direct verification | Lasting test? | Stop when |
|---|---|---|---|---|
| Small behavior | A study-plan reply may show the level-check card. Failure: the card is refused with a misleading error. | Type check. One run through the tool's entrypoint, or one live model turn showing the card. | No: the rule is visible in one place and cheap to re-observe. | The card appeared and the other reply kinds get the corrected message. |
| Bug fix | Saving a draft twice creates two records. Failure: duplicate rows after a retry. | Reproduce through the HTTP route before the fix; fix; rerun the same request. | Yes, if retries cross a persistence boundary that will change again: one route-to-database test. | The reproduction fails before and passes after; the test fails when the idempotency key is removed. |
| Integration | Switch a model provider. Failure: tool calls or reasoning signatures rejected on the follow-up turn. | Build. A small live multi-turn call with a tool round trip against the real API. | Yes: one offline test of the request contract, with the provider faked at its HTTP boundary. | The live run passed and the contract test fails when the signature is dropped. |
| Presentation | Restyle a settings panel. Failure: overflow at phone width or unreadable contrast in dark mode. | Type check. Look at wide and narrow widths, light and dark; run the screen's existing end-to-end spec. | No: appearance is checked by looking. | All four views look right and the existing spec passes. |
| Model-facing tool or prompt | A tool description or error reply changes. Failure: models misuse it or loop on errors. | A small live run against each model that uses it, reading the tool calls and failures. | Rarely; fixtures you wrote only prove the shape you intended. | Each model used it correctly, or recovered from one field error. |

## Test smells to reject

- **Restating the implementation**: asserting exact instruction text, log wording or the order of internal calls.
  Seen in practice: a test compared a prompt line word for word and broke on a wording tweak with no behavior
  change; it should check the contract (which concepts reach the model, in which order).
- **Mocking your own code**: `jest.mock`, `unittest.mock`, spies or fakes on the project's modules, stores or queries.
- **Tautologies**: getters and setters, "the mock was called", logic copied into the assertion.
- **Relabelled unit tests**: a helper called with fixtures, moved into an "integration" folder.
- **Coverage for its own sake**: a test whose failure would never change a decision.

## When the existing suite fails after your change

Read why before touching it. If it caught a real regression, fix the code. If it encoded the old contract on purpose,
update it to the new contract. If it restated implementation details, rewrite it to the behavior it protects (or
delete it when existing checks already cover that behavior) and say which you did.
