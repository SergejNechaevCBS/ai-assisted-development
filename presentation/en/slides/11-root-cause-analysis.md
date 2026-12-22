# Root cause analysis: from symptom to fix

**10 ordered · 4 delivered · no row**

If the 10/4 item reaches the filter, we suspect **the filter**, not the data selection.

<!--
For our defect, AI can cut down the number of places where we set a breakpoint. We start where the hypotheses diverge: is the item there before the filter or not? If the quantities differ from what we expect, we look at the calculation. If we get ten and four, we check which branch runs and whether control ever reaches the point where the row is added. This isn't a review of the whole report; it's a search for the first deviation from what we expect.
-->

---

<!-- _class: demo-step -->

## AI proposes hypotheses, the debugger picks one

| Hypothesis | Where to stop | What refutes it |
|---|---|---|
| Item not selected | After data selection | The item is there |
| Wrong sum of deliveries | After the calculation | The value is 4 |
| The filter excludes the row | Before the condition | The row is added |

<!--
This is what a useful AI answer looks like in RCA. Not “the bug is on line 214”, but several competing hypotheses, and for each one a place to stop and an observation that would refute it. A list like this can be checked in the debugger in a few minutes. You can also ask for a conditional breakpoint on the item number, so you don't have to step through the loop for every row.

Notice that there's no assessment of overall code quality here. We're not asking whether this report is any good; that's a job for code review, and there will be a separate session on it. Root cause analysis answers one question: where is the first deviation from what we expect, and why.
-->

---

<!-- _class: demo-step -->

## Why the 10/4 row is skipped

```abap
IF ls_demo_item-delivered_qty > 0.  " 4 > 0
  CONTINUE.                        " row skipped
ENDIF.
```

The filter asks **“was anything delivered?”** when it should ask **“is there an open quantity?”**

<!--
This teaching snippet explains the mechanism of the defect: the early `CONTINUE` skips the rest of the iteration, and the item is never added to the result. We don't remove the filter altogether, because then a fully delivered item would show up in the report too. We formulate a targeted fix, but first we need a test that tells these cases apart. And the explanation on the slide doesn't mean the debugging has already been done.
-->

---

## 🎬 Demo

<!-- _class: demo -->

Breakpoint before the filter → see 10/4 → step over `CONTINUE` → check the result table.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through the snippet by hand.

<!--
I don't jump straight to the condition: I show which values arrive at it, and separately check that the row was not added. If I do it by hand, I say that we've proven the behaviour of the snippet shown, but haven't run the report in SAP.

Bridge: “The cause is confirmed and the fix is formulated. We'll apply it after a red test. But legacy reports usually come with a second complaint: speed. Let's look at that too.”
-->
