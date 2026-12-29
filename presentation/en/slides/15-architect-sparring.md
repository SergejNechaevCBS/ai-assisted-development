<!-- header: "Act 3 · Resolution" -->

# AI as the architect's sparring partner

| Option | What we gain | What we check |
|---|---|---|
| Keep the calculation in the report | The fix is already under test | Whether it's fast enough |
| Move the rule into CDS | Calculation in the database | Whether a copy stays in the report |

<!--
After the fix, the rule lives in the report's ABAP loop, and in the TDD topic AI already suggested moving it into CDS. I ask AI to look at two options and to name the conditions under which its recommendation would change. If the calculation is tied to the ALV and the screen state, I don't consider it ready for reuse. If we move the filter into a CDS model, we don't call it equivalent until we've run the same examples. AI plays a useful role here: it spells out the data we're still missing to make the decision.
-->

---

## The criteria AI uses to compare

| Criterion | Report logic | CDS model |
|---|---|---|
| Consistency | The rule sits where the test is | Rule and test both move |
| Performance | Loop in ABAP | Calculation in the database |
| Maintenance | Coupled to the ALV | Separate object |

<!--
I ask AI to compare the options along three axes, and the answer is useful precisely as a table, not as a recommendation. On consistency, the current option wins: the rule already sits where the test checks it, and moving it into CDS means moving the test to `cl_cds_test_environment` as well [S23]. On performance, CDS pushes the calculation down to the database, but that's a hypothesis until we've measured it in ST05 or SAT [S26], [S27]. On maintenance, the report logic is coupled to the ALV and the screen, while the CDS model is a separate object with its own life cycle that can be reused.

Neither option wins on every axis. So the decision depends on facts that aren't in the code. And that's exactly where AI is most useful as a sparring partner: not choosing for us, but naming what's missing to make the choice.
-->

---

## Clarify before choosing the architecture

- Does anyone besides the report need the rule?
- How much data does the report read?
- Who runs the examples when something changes?

<!--
If other reports will need the rule, the CDS model gains an advantage: one place instead of copies. If the data volume is large, we assess it with a measurement, not with the label "CDS is faster". If different people change the rule, a shared set of examples matters more than a verbal promise to keep everything in sync. The decision belongs to the architect and the rule owner. AI helps compare the options and phrase assumptions we can actually test.
-->

---

## The key finding is the risk of drift

> A rule that lives in two places will drift apart one day.

The answer: **a single source** for the rule or **shared examples**.

<!--
The main value of this conversation isn't picking an option; it's the risk that became visible. If the rule moves into CDS but a copy stays in the report's ABAP loop "just in case", a year from now someone will fix one place and forget the other. Different screens will show the warehouse different numbers, and it will surface as an incident.

There are two honest answers. Either the rule lives in one place — in the report loop or in a CDS model that the report reads. Or the copies stay, but they're kept in sync by the shared examples 10/0, 10/4, 10/10, which run on every change. Which path to take is the architect's call. But the fact that the question came up at all, before an incident, is the merit of a well-run sparring session.
-->

---

## The role of the senior developer and the architect

| Who | What they decide in this case |
|---|---|
| AI | Proposes hypotheses and drafts |
| Senior | Pins down 10/4 → 6 and how to verify it |
| Architect | Decides where the rule lives and who owns it |

<!--
If the model suggests including blocked items, that's not a technical detail: it takes a decision from the process owner. The senior turns the agreed expectation into a check, and the architect makes sure similar rules don't quietly live in two different places. AI can speed up both discussions, but it doesn't become the owner of the result, and it doesn't accept the result on the team's behalf.
-->

---

## Work shifts toward decisions

**Less:** reading code, typing code, drafts.

**More:** expectations, ways to prove them, boundaries.

<!--
What does this mean for us personally? AI noticeably speeds up things that used to take hours: reading an unfamiliar report, working through hypotheses, preparing sources and tests. Time spent typing code goes down. But the work doesn't disappear; it shifts.

The senior developer defines the expected behavior and how to prove it: which three examples separate the bug from normal behavior, which check confirms the cause. The architect decides where the business rule lives and who's responsible for its examples. The faster code gets generated, the more a wrong decision costs, because it simply gets replicated faster. So the experience in this room becomes more valuable, not less.

So how do we make sure that everything we did in this session actually works?
-->
