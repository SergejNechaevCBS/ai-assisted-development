# Trust but verify

| Claim | Evidence |
|---|---|
| "The filter lets 10/4 through" | Branch and values in the debugger |
| "The fix keeps the open quantity at 6" | Red → green test |
| "The fix made the report faster" | A repeat measurement in ST05 or SAT |

<!--
Let's take three similar claims and see why a single check doesn't fit all of them. The debugger explains one specific execution, a test protects the described cases against future changes, and a measurement confirms speed on the same data [S26], [S27]. And the reverse: a fast report says nothing about the open quantity, and a green unit test says nothing about speed. If we didn't get to a step, we say exactly what hasn't been confirmed yet.
-->

---

## Evidence doesn't transfer

| Check | Proves | Doesn't prove |
|---|---|---|
| Activation | Syntax, dependencies | Business logic |
| Green unit test | The rule on test-double data | Speed |

<!--
The most common mistake is carrying evidence over from one claim to another. "The object activated, so it works." Activation confirms the syntax and that dependencies are consistent, but it says nothing about whether we calculate the open quantity correctly. "The test is green, so the report got faster." A unit test checks the rule on test-double data and knows nothing about speed on real volumes.

With AI this mistake gets more dangerous, because the model is happy to report "done, everything works", and that sounds like the result of a check even though no check took place.
-->

---

## One question for every AI answer

> How do we verify this?

If there's no check, it's a **hypothesis**, not a result.

<!--
That leads to one simple rule I'd like you to take home. For every claim AI makes, we ask: how do we verify this? With the debugger, a test, a measurement. We pick the check that fits the claim, not the one that's most convenient.

If there's no suitable check, or we haven't run it, we honestly call the claim a hypothesis. That's not distrust of the tool; it's how we treat our colleagues' conclusions too. Trust but verify: we trust enough to spend our time on verification rather than on doubt.

But some questions can't be closed by a check: what AI is allowed to see and do in the first place. That's governance.
-->
