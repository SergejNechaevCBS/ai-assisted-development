<!-- _class: demo-step -->

# Understanding legacy code and documentation

| Step | Checkpoint |
|---|---|
| Data selection | Was the item with quantity 10 found? |
| Calculation | Is the delivered quantity 4? |
| Filtering | Was the row added to the result? |
| ALV | Did the output receive the row? |

<!--
We take a single item and, at every transition, ask AI to name the place in the code and the condition the next step depends on. If the item is gone after data selection, we don't waste time on the ALV. If it made it into the final table, then it makes sense to look at the output. The map narrows the search, but the marks in this table are still questions, not execution results.
-->

---

## Where AI loses the thread in legacy code

- INCLUDEs and macros
- Global variables changed by FORM routines
- Dynamic calls and enhancements

We ask AI to **flag these spots**, not to skip over them.

<!--
Legacy ABAP has places where the data flow isn't visible from the text of a single file. A report written “in 2010 style” is often scattered across includes, and it has a global table that one FORM routine fills and another one modifies. A dynamic call by a name held in a variable, or an implicit enhancement, is not visible at all without the system.

In places like these, the model tends to fill in the connection based on what seems to make sense. So I ask explicitly in the request: if a transition between steps goes through global state, dynamic calls or an enhancement, flag it as a place to check in the system. A good map is honest about where it has gaps. What we want is a short map with references to the code, not the lines retold in the model's own words.
-->

---

## How to read documentation that AI wrote

**Backed by code:** which branch excludes the item?

**For the business:** should a blocked item with an open quantity be shown?

We keep current and required behaviour apart.

<!--
From the source code you can tell which filter is applied today. That doesn't mean the filter was correct, or that it should stay that way after the fix. I want two short lists: observations with code references, and open questions. That way the document is useful to the next developer, and an unknown rule doesn't end up in new code as an established fact.
-->

---

## 🎬 Demo

<!-- _class: demo -->

Map → breakpoint before the filter → see 10/4 → step through `CONTINUE` → no row in the result.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through the map and the snippet from the previous slide by hand.

<!--
I ask AI to walk the chain in execution order and name two places: the entry into the filter and the point where the row is added to the result.

But a map is a reading of the code, not an execution. The VS Code guide to debugging with an agent says it plainly: “A confident explanation from static code reading is a hypothesis, not proof of the root cause” [Q45]. So I set a breakpoint before the filter. I show that the item arrives with 10 and 4, step through `CONTINUE`, and separately check that the row is not added. If I walk through it by hand, I say that we proved the behaviour of the snippet shown, but did not run the report in SAP.

Sources: [Q45].

Bridge: “The cause is confirmed. We will fix it after a red test.”
-->
