# Losing control of the code

![w:1100 At the top, the Thoughtworks quote on cognitive debt: the gap between a system's implementation and the team's understanding of how and why it works; the debt builds up in people's heads, not in the code. Left: AI proposed a change, the item is skipped only if delivered is at least ordered; the 10/4 test passes. Right, two questions: how — why the row appeared, the answer is in the code; why — why it should appear, the code has no answer. At the bottom, a check: a blocked item with an open quantity of 6](assets/07-two-whys.svg)

<!-- _footer: "Sources: Thoughtworks Technology Radar, vol. 34, 2026 · M.-A. Storey, 2026 · Borg et al., ICSME 2025" -->

<!--
Back to our report. Say that after a good prompt, the AI proposes a change. [Left.] Skip the item only if what was delivered is at least what was ordered. We check the 10/4 item: the row is there. Can we accept it?

[Right.] First I have to answer two questions. Why did the row appear? Because the condition now compares delivered against ordered. Why should it appear? Because the business needs the items that still have something left to deliver. The answer to the first question is in the code. The answer to the second one is not.

[Quote at the top.] This gap already has a name. Thoughtworks put codebase cognitive debt on its Technology Radar: the growing gap between a system's implementation and a team's shared understanding of how and why it works [Q24]. How and why — those are exactly our two questions.

Margaret-Anne Storey distinguishes three kinds of debt: technical debt lives in the code, cognitive debt lives in people's heads, and intent debt means nobody ever wrote down why the system is built the way it is [Q22]. The code itself can be perfectly fine. In an experiment with 151 participants, other developers evolved AI-written code just as fast and with the same quality [Q26]. What breaks is understanding. Thoughtworks describes where that leads: small changes trigger unexpected failures, and fixes introduce regressions [Q24].

[Bottom row.] Testing yourself is simple: what will the report show for a blocked item with an open quantity of 6, and why? If we can't answer, we've already lost control, even though the change itself is correct.

Sources: [Q24], [Q22], [Q26].
-->
---

## With AI the task got done, but the code was understood worse

![w:1100 Comprehension quiz right after the task: without AI 67%, with AI 50%; with AI about 2 minutes faster, the difference is not significant; the biggest gap was on debugging questions. Below, under 40%: handed code and debugging over to AI; 65% and above: questioned the AI, asked for explanations, asked conceptual questions](assets/07-skill-formation.svg)

<!-- _footer: "Source: Anthropic, How AI assistance impacts the formation of coding skills, 2026" -->

<!--
How real is this? Anthropic ran a controlled experiment: 52 developers learned an unfamiliar Python library, and half of them worked with AI [Q21]. [Left.] Right after the task came a quiz on the code they had just written: 67% without AI, 50% with AI. The time saved was about two minutes, and it wasn't statistically significant. The biggest gap was in debugging — exactly the skill you need to catch the AI's mistakes [Q21].

[Right.] What matters more than the average is how people worked with the AI. Low scores went to those who handed it the coding and the debugging. High scores went to those who questioned it, asked for explanations and asked conceptual questions [Q21]. A caveat: the participants were mostly juniors, and each working-style group had only a handful of people. It isn't AI that takes understanding away; it's the way we work with it.

Sources: [Q21].
-->

---

## We only accept what we can explain

![w:1100 Before the code: a human approves the plan, changes stay small. While the agent works: a step-by-step walkthrough with snippets from the files, a human writes the business rule. Before accepting: at least one human understood the whole change, and the reason it was done this way is written down. In the case: the test 10/4 → open quantity 6 and the rule “show it while something is left to deliver”](assets/07-keep-control.svg)

<!-- _footer: "Sources: Claude Code Docs · S. Willison, Agentic Engineering Patterns, 2026 · M.-A. Storey, 2026" -->

<!--
So what do we do about it? [Top row.] Before any code, the agent proposes a plan and a human approves it. Claude Code has a dedicated mode for this: edits are blocked until the plan is approved [G23]. Keep the changes small. Simon Willison puts it bluntly: "Don't file pull requests with code you haven't reviewed yourself" [G22].

[Middle row.] While the agent works, we ask for a step-by-step walkthrough with real snippets from the files. Willison calls this a way to pay down cognitive debt [Q28]. The agent can leave the business rule to a human: in Learning mode, Claude Code puts in a TODO(human) [Q29]. These are the same habits that earned the high scores in the Anthropic study [Q21].

[Bottom row.] Before accepting, at least one human understands the whole change, and we document not just what changed but why [Q23]. In our case, the test protects the "what" and the sentence about the rule protects the "why". "Tests are necessary. They are not sufficient" [Q25].

Bridge: "Part of that 'why' can live in the codebase itself — if the codebase is ready for it."

Sources: [G23], [G22], [Q28], [Q29], [Q21], [Q23], [Q25].
-->
