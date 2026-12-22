# The role of the senior developer and the architect

| Who | What they decide in this case |
|---|---|
| AI | Proposes hypotheses and drafts |
| Senior | Pins down 10/4 → 6 and how to verify it |
| Architect | Decides where the rule lives and who owns the contract |

<!--
If the model suggests including blocked items, that's not a technical detail: it takes a decision from the process owner. The senior turns the agreed expectation into a check, and the architect makes sure similar rules don't quietly live in two different places. AI can speed up both discussions, but it doesn't become the owner of the result, and it doesn't accept the result on the team's behalf.
-->

---

## Work shifts toward decisions

**Less:** reading code, typing code, drafts.

**More:** expectations, ways to prove them, boundaries.

<!--
What does this mean for us personally? AI noticeably speeds up things that used to take hours: reading an unfamiliar report, working through hypotheses, preparing sources and tests. Time spent typing code goes down. But the work doesn't disappear; it shifts.

The senior developer defines the expected behavior and how to prove it: which three examples separate the bug from normal behavior, which check confirms the cause. The architect decides where the business rule lives and who's responsible for the service contract. The faster code gets generated, the more a wrong decision costs, because it simply gets replicated faster. So the experience in this room becomes more valuable, not less.

Where do you start to test this on your own task?
-->
