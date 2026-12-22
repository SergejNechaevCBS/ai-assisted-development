<!-- header: "Act 3 · Resolution" -->

# AI as the architect's sparring partner

| Option | What we gain | What we check |
|---|---|---|
| Reuse the report's calculation | Fewer copies of the rule | Whether it suits API reads |
| Separate CDS model | Independent data selection | Whether the rules will drift apart |

<!--
The report and the API now claim to give the same answer. I ask AI to look at two options and to name the conditions under which its recommendation would change. If the report's calculation is tied to the ALV and the screen state, I don't consider it ready for reuse. If we move the filter into a separate read model, we don't call it equivalent until we've compared the same examples on both sides. AI plays a useful role here: it spells out the data we're still missing to make the decision.
-->

---

## The criteria AI uses to compare

| Criterion | Report logic | CDS model |
|---|---|---|
| Consistency | One home for the rule | A second home for the rule |
| Performance | Loop in ABAP | Calculation in the database |
| Maintenance | Coupled to the ALV | Separate contract |

<!--
I ask AI to compare the options along three axes, and the answer is useful precisely as a table, not as a recommendation. On consistency, reuse wins: the rule lives in one place. On performance, CDS pushes the calculation down to the database, but that's a hypothesis until we've measured it on real volumes. On maintenance, the report logic is coupled to the ALV and the screen, while the CDS model is a separate contract with its own life cycle.

Neither option wins on every axis. So the decision depends on facts that aren't in the code. And that's exactly where AI is most useful as a sparring partner: not choosing for us, but naming what's missing to make the choice.
-->

---

## Clarify before choosing the architecture

- Do the report and the API share one rule owner?
- What read volume does the API have to handle?
- Who runs the shared examples when something changes?

<!--
If two teams ship changes independently, a shared set of contract examples matters more than a verbal promise to keep the rules in sync. If we expect a high read volume, we assess it with an experiment, not with the label "CDS is faster". The decision belongs to the architect and the rule owner. AI helps compare the options and phrase assumptions we can actually test.
-->

---

## The key finding is the risk of drift

> A rule that lives in two places will drift apart one day.

The answer: **a single source** for the rule or **shared contract examples**.

<!--
The main value of this conversation isn't picking an option; it's the risk that became visible. If the report calculates the open quantity in an ABAP loop and the API does it in CDS, a year from now someone will fix one place and forget the other. The warehouse and the external system will see different numbers, and it will surface as an incident.

There are two honest answers. Either the report starts reading the same CDS model, and the rule lives in one place. Or both places stay, but they're kept in sync by the shared examples 10/0, 10/4, 10/10, which run on every change. Which path to take is the architect's call. But the fact that the question came up at all, before an incident, is the merit of a well-run sparring session.

So how do we make sure that everything we did in this session actually works?
-->
