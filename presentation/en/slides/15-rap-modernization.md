# Modernizing toward RAP in agent mode

A new data consumer, **not a new selection rule**.

**Agent input:** the specification and three examples.

**Output:** a CDS projection and a service definition for reading.

<!--
The report is still needed by its own users, but now another consumer wants the data. We don't ask the agent to "rewrite everything in RAP". We ask it to keep the rule and propose a narrow read-only contract: the item key and the open quantity. Let the agent first show where the value will be calculated and where the condition will be applied, and name any unknown dependencies on the system. We don't add write operations or behavior just for the sake of the demo.
-->

---

## The report stays, an API is added

- The warehouse keeps working with the report
- The new consumer needs **data**, not a screen
- The shared contract is the **specification** from topic 14

<!--
Let's continue the story. The business says: "Another system needs these same open items." The first reflex is to rewrite the whole report in RAP. But the warehouse uses that report every day, and rewriting something that's already fixed and covered by a test, just to make it prettier, is risk without benefit. The new consumer needs data, not an ALV.

So the task is framed narrowly: add a read-only model with the same selection rule. The agent doesn't have to invent anything: the rule, the examples and the task boundaries are already written down in the specification. This is where the work from the previous topic pays off.
-->

---

<!-- _class: demo-step -->

## Agent mode: the plan comes before the files

1. The agent reads the specification and proposes a plan
2. A human approves the list of objects
3. The agent writes the sources to git
4. Activation is done by a **human**

<!--
Here's what that looks like in agent mode. First the agent reads the specification and proposes a plan: a CDS view entity with the open-quantity calculation, a projection and a service definition. I approve the list of objects — and that's exactly where I cut anything extra, like a behavior definition or write operations. For a read without transactional logic they aren't needed ⚠️ verify the requirements for a read-only service on the target release.

Then the agent generates the sources in abapGit format, and I review the diff. The agent isn't connected to the SAP system: it doesn't activate and doesn't publish. That's our decision for this talk, and also a good default boundary. Activation and publishing are done by me — more on that two topics from now.
-->

---

<!-- _class: demo-step -->

## How to spot a mismatch between the report and the API

| Scenario | Report and API must return |
|---|---|
| 10 / 0 | The item, open quantity 10 |
| 10 / 4 | The item, open quantity 6 |
| 10 / 10 | No rows for this item |

<!--
If the projection looks tidy but the read says "delivered equals zero", we've reproduced the old defect in a new place. If the item gets multiplied by a join, we've also failed the contract: we need the item key and a single row with the correct open quantity. First we compare the design against the examples; the actual API response we can only check after publishing.
-->

---

## 🎬 Demo

<!-- _class: demo -->

Ask the agent to point out **where the open quantity is calculated and where zero is filtered out**.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: check the read design against the table.

<!--
Prompt: "Prepare only the sources for reading. For each example, state which operation determines the result, and list release assumptions separately." I accept the explanation only if the agent traces the path from the source to the filter, rather than claiming the API already works.

Bridge: "The new objects have to comply with clean core. Let's check that not by eye, but with ATC."
-->
