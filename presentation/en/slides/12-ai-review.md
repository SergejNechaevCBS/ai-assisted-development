# AI review went mainstream, and human review got harder

![w:1100 One company, 802 developers, 196,212 changes. The share of changes with AI review grew from 19% in 2024 to 84% in 2026, the share of changes with human review fell from 89% to 68%. The load per reviewer doubled. People discuss AI-written changes over 11.8% more review rounds, 300 open-source projects](assets/12-review-shift.svg)

<!-- _footer: "Sources: Carnegie Mellon and Stanford, arXiv:2607.01904, 2026 · Queen’s University, arXiv:2603.15911, 2026" -->

<!--
The change with the JOIN has passed the tests and ATC in topics 10 and 11; now a reviewer looks at it. Code review as a team process gets its own session. Here we cover only the AI reviewer and how a human should check changes from AI.

[Top line.] Carnegie Mellon and Stanford, 2026: one company, 802 developers, almost 200,000 changes. The share of changes with AI review grew from 19 to 84%. [Bottom line.] Changes with human review: 68% instead of 89%. [Left card.] The load per reviewer doubled. Reverts and post-merge fixes didn't increase, though [D02]. It's not a disaster. AI just looks at the code more often now.

[Right card.] Queen’s University, 300 open-source projects: people discuss AI-written changes over 11.8% more rounds than human code [D03].

That leaves two questions: what can an AI reviewer do, and what should a human look at themselves?

Sources: [D02], [D03]
-->

---

## An AI reviewer finds almost every bug, plus many false ones

![w:1100 168 changes in TypeScript, Python, Go and Java. Injected bugs found and the share of correct findings: GPT-6 Astra in Codex 91.6% and 57.6%, Claude Opus 5.5 in Claude Code 89.2% and 62.0%, Gemini 4 Argon in Antigravity 70.7% and 87.1%. Bottom left, vendor data from Capy: changes over 500 lines are 37% of changes and yield 74% of bugs found. Bottom right, GitHub warns: an AI reviewer can miss bugs, especially in large and complex changes, and quality depends on how much data exists for the language](assets/12-review-precision.svg)

<!-- _footer: "Sources: TLE Labs, October 2026 · Capy, 2026, vendor data · GitHub Docs, Copilot Agents" -->

<!--
[Bars.] TLE Labs, October 2026: 168 changes in four languages, most of them with bugs injected in advance. Codex on GPT-6 Astra and Claude Code on Opus 5.5 find nine bugs out of ten, but 38–42% of their findings aren't bugs. Antigravity on Gemini 4 Argon finds 71%, but 87% of its findings are correct [D12]. The author is upfront about it: Claude wrote the corpus, and the judges were the same models [D12]. The takeaway is simple: we check every finding against the code [D18].

[Left card.] Capy, which itself sells AI review, reports from its own data: changes over 500 lines make up 37% of all changes but yield 74% of the bugs found [D13].

[Right card.] GitHub says it plainly: the reviewer can miss problems, especially in large and complex changes, and can point to problems that don't exist. About its cloud agent it adds that quality depends on how much data there is for the language [D16]. ABAP isn't in any of these measurements. And Anthropic: a review with no findings doesn't mean there are no bugs [D15].

Sources: [D12], [D18], [D13], [D16], [D15]
-->

---

## The reviewer starts fresh and only reads; a human decides

![w:1100 The author agent writes the change. The reviewer agent: a fresh session, hasn't seen the author's reasoning; read-only, finds problems but doesn't edit code; review rules from the base version, the author can't adjust them in the same change. A human checks every finding against the code and decides. Bottom left: a reviewer from a different model, models from the first half of 2026: Claude Opus 4.7 reviews GPT-5.5, 71.6% → 89.7% of tasks solved; GPT-5.5 reviews Claude Opus 4.7, 91.4% → 82.8%. The benefit doesn't go both ways. Bottom right: ATC checks formatting and code rules, tests check behaviour, we don't put them into the review rules](assets/12-review-setup.svg)

<!-- _footer: "Sources: Claude Code Docs · Xiang et al., arXiv:2607.21656, 2026 · OpenAI, Codex Docs · VS Code Docs" -->

<!--
[Middle block.] A fresh session. Anthropic: a fresh reviewer helps because it hasn't seen the author's reasoning [Q63]. Their security plugin doesn't ask the same instance that wrote the code to grade itself [D15]. Read-only: the reviewer keeps only the Read, Grep and Glob tools, and the restriction is enforced by a setting, not a request [Q63]. For VS Code, Microsoft offers a prompt for this: review the changes without editing a single file, and give the file and line for every finding [D18]. Anthropic takes the review rules from the base version, not from the change under review [D15].

[Bottom left card.] Do we need a different model? A 2026 preprint on models from the first half of the year: Opus 4.7 raised GPT-5.5's solve rate from 71.6 to 89.7%, while GPT-5.5 lowered Opus's from 91.4 to 82.8%. Self-review gave GPT-5.5 84.5% and changed nothing for Opus [D14]. In TLE Labs, a reviewer from a different model didn't fix noticeably more bugs than the agent alone [D12]. So we test any model pairing on our own changes.

[Right card.] OpenAI advises keeping mechanical checks in CI, not in the review rules [D17]. For us, that's ATC and ABAP Unit. And remember: a reviewer asked to find problems will always find something [Q76].

Sources: [Q63], [D18], [D15], [D14], [D12], [D17], [Q76]
-->

---

## Both changes are green; the only difference is in the test file

![w:1100 After the INNER JOIN, test 10/0 is red, and there are two ways to make it green. Fix the code: INNER JOIN replaced with LEFT OUTER JOIN, test 10/0 unchanged and expects a row with an open quantity of 10, all tests green, the human accepts. Fix the test: INNER JOIN stays, test 10/0 changed and expects no row, all tests green, the human sends it back to the agent. Bottom: what a human checks first in a change from AI: same requirements, tests not changed or weakened, ATC findings not suppressed, the change is small](assets/12-review-two-greens.svg)

<!-- _footer: "Sources: VS Code Docs, 2026 · Claude Code Docs · Thoughtworks Technology Radar, vol. 35, November 2026" -->

<!--
Back to the JOIN. Test 10/0 is red, and there are two ways to make it green. [Left.] Fix the query. [Right.] Change what the test expects. Both are green. Microsoft advises against accepting weakened checks [Q45]. You can lock the tests against edits with a setting, but the agent can still change a protected file with a shell command [Q63]. So the first thing I check is whether test 10/0 was changed. In the Agents window in VS Code you can view tests separately from the code; that's the Separate Test Files setting [D18].

[Bottom row.] Requirements: we check behaviour against them, not just syntax [D18]. Suppressed ATC findings, pragmas and pseudo comments, we saw in topic 11 [D04], [S95]. Size: in large and complex changes an AI reviewer can miss problems [D16].

Thoughtworks calls approval without a real check human-in-the-loop theater. Their advice: keep human review where a human can actually judge, according to risk, and check the rest with tests [G31], [G35]. And don't overestimate yourself: programmers recognised wrong postconditions in 49% of cases and correct ones in 74%, with the same confidence either way [C44]. AI review doesn't approve or block a change. The decision is a human's [D15].

Sources: [Q45], [Q63], [D18], [D16], [G31], [G35], [C44], [D15]

Bridge: “A fresh session, a read-only reviewer, rules from the base version. Right now we set this up from scratch every time. The next step: save the proven techniques so the whole team can use them.”
-->
