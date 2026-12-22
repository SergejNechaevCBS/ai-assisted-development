# The end of the story and Q&A

**10 ordered − 4 delivered = 6 open for delivery.**

Before: the row disappeared after any delivery.

Goal: the report and the API show **the same open quantity**.

<!--
Let's go back to the question from the warehouse: where are the remaining six? At the start, we didn't know whether the item even reached the filter. Now we have a concrete condition to check, examples that separate the bug from normal behavior, and an acceptance criterion for the API response. I'm only listing what we saw in the live demos; everything else I call expected results. The main takeaway: AI speeds up the path to a hypothesis, but a solution is done when the right check confirms it.
-->

---

## What we saw along the way

| AI sped up | SAP was needed | A human decided |
|---|---|---|
| Map, hypotheses | Debugger | The 10/4 → 6 rule |
| Tests, CDS | ABAP Unit, ATC | Where the rule lives |
| Architecture options | Activation, publishing | What to entrust to AI |

<!--
Let's sum up across the three columns. AI sped up reading unfamiliar code, working through hypotheses, preparing tests and sources, and comparing architecture options. SAP tools were needed wherever we needed confirmation: the debugger, ABAP Unit, ATC, activation, publishing and the request to the service. And the decisions stayed with the human: which rule is correct, where it lives and what can be entrusted to AI at all.

No column replaces another. The speed of the first is worth nothing without the second, and the second is useless without the third.
-->

---

## Q&A: let's apply this approach to your task

- Where does context get lost outside the source code?
- Which check could disprove an AI answer?
- What would you not delegate?

<!--
If there are no questions, I'll ask you to name one typical defect, without any details of a customer landscape. Together we'll put together a synthetic example, an expected result and the first verification step. That way we finish not with a list of tools, but with a way to start on a small task.
-->
