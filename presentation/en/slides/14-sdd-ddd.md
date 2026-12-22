# SDD and DDD: specification and domain language as a contract

**SDD:** first we pin down what counts as done.

Input 10/4 → the item comes back with an open quantity of 6.

Tasks: check the rule → design the read → compare the results.

<!--
The three test examples become acceptance criteria, not just a description of how the report behaves today. The criterion says what must come out, the plan says where we'll check it, and the tasks say what the agent is allowed to do right now. If we don't know what to do about a blocked item, we write that question into the specification. We don't ask AI to settle it with "common sense", and we don't pass off the report's current implementation as a business requirement.
-->

---

## Specification → plan → tasks → code

| Step | What we pin down | Who |
|---|---|---|
| Specification | Rule, examples, open questions | Human |
| Plan | Objects, where the rule lives | Human |
| Tasks | Steps with a definition of done | AI |
| Code | Sources for each task | AI |

<!--
Spec-Driven Development is a way of working where code comes last. First the specification: what we're building, by which rule, which examples we test it on, and which questions are still open. Then the plan: which objects will appear and where the rule will live. Then the tasks — small ones, each with its own definition of done. And only then the code.

For AI this matters for two reasons. First, the specification becomes a contract: we check the agent's result against it, not against a feeling that it "looks right". Second, the specification lives in a file. Remember the topic on context? A new session or a subagent starts from that file, not from an hour-long chat. The specification outlives any session.
-->

---

## The specification for our API

- **Rule:** open quantity = ordered − delivered; show the item when open quantity > 0
- **Examples:** 10/0, 10/4, 10/10
- **Open:** a blocked item with an open quantity
- **Out of scope:** writes, behavior

<!--
Here's what the specification for our case looks like. It's short — half a page. The rule is phrased in terms of open quantity, not in terms of whether a delivery happened: exactly the wording that was missing from the first prompt. The three examples from the test become acceptance criteria for both the report and the future API. The question about blocked items is recorded as open: until the business answers, the agent doesn't decide it on its own. And it says explicitly what is not part of the task: no writes and no behavior. Without that line, the agent may well generate a full RAP BO with every operation "just in case".
-->

---

## When a specification is overkill

**A one-line fix:** a test is enough.

**Several objects, agent mode:** without a specification the agent will invent the boundaries itself.

<!--
An honest caveat for the skeptics. Writing a specification, a plan and tasks to fix a single condition is bureaucracy: for a change like that, a test with three examples is the specification. SDD pays off when the task touches several objects and we give the agent more freedom: it decides which files to create and where to put the logic. Without written boundaries, the agent fills them in with its own assumptions, just like in the first naive prompt, only across several objects. And that's exactly the kind of task waiting for us in the next topic.
-->

---

## DDD: give this rule a precise name

**Item open for delivery:** in our case, an open quantity greater than zero.

These are not synonyms: **"order is open"**, **"there was a delivery"**, **"item is open"**.

<!--
The report and the API can both say "open" but mean the whole order, or an item with a non-zero open quantity. We agree on which term we mean and where that definition applies: here we're looking at delivery at item level. A bounded context helps mark that boundary of meaning; we don't automatically derive the structure of software components from it. Likewise, we don't declare a RAP BO composition an aggregate: first we discuss which invariants have to hold together. For our read, what matters more is keeping a single meaning of the rule.
-->

---

## DDD analogies in ABAP are a prompt to check, not an equation

| DDD | Where to look in ABAP |
|---|---|
| Ubiquitous language | CDS names, fields, ABAP Doc |
| Bounded context | Software component, packages |
| Aggregate | RAP BO composition |

<!--
Why does DDD reduce hallucinations? The model connects concepts through words. If the specification says "open item", the code says `pending` and the CDS view says `remaining`, the model has to guess that they're the same thing. One shared language in all three places removes the guesswork.

The ABAP analogies are useful as questions. A bounded context resembles a software component: it has its own boundary, and in ABAP Cloud, using objects across that boundary is restricted ⚠️ verify. An aggregate resembles a RAP BO composition: a root and child entities that are locked and saved together ⚠️ verify. But that's a reason to ask "do the boundaries match?", not a rule that "every component is a context".

We have a specification, and the language is agreed. Now we can hand the agent something bigger than a one-line fix.
-->
