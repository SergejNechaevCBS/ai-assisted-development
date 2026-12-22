<!-- header: "Act 1 · Setup" -->

# AI in development: history, forecasts, reality

![w:1100 Timeline: 2021 autocomplete, 2023 chat, 2025 agent, 2025–2026 multiple agents; in ABAP: Joule 2025, ADT MCP Server 2026](assets/ai-dev-timeline.svg)

<!--
Let's start with what kinds of AI there actually are. In five years the tools have climbed four steps, and at each step the AI gathers more context on its own and takes more actions on its own.

[First column.] June 2021: GitHub unveils Copilot, an "AI pair programmer" that suggests whole lines and functions based on the code around the cursor [E01]. I start typing a condition, and the suggestion finishes it. But the business rule that condition exists for is not written anywhere near the cursor.

[Second column.] November 2022 brings ChatGPT [E22], and at the end of 2023 Copilot Chat arrives in the IDE [E23]. The explanation will be a good one, for whatever you pasted in. The courier carrying the context is a human.

[Third column.] 2025: agent mode in VS Code fixes its own mistakes [E24]; Claude Code works in the terminal [E25]; the Copilot coding agent takes an issue and brings back a pull request [E03]. You give an agent a task, not a question: it finds the relevant code itself and checks its own change.

[Fourth column.] Next come subagents, each with its own context window and its own permissions [E08], and Agent HQ, where a single issue can be handed to several agents [E04], [E05].

[Bottom strip.] ABAP is following the same path, just with a lag: Joule for Developers in ADT arrived in February 2025 [S07]; the ADT MCP Server, which lets Copilot work with the system, came in 2026 [S10], [S11].

Sources: [E01], [E22], [E23], [E24], [E25], [E03], [E08], [E04], [E05], [S07], [S10], [S11].
-->

---

## Forecasts up to 2045 and what they are based on

![w:1100 2027: METR, 200-hour tasks at 50% success; 2028–2030: Gartner, 90% of developers using AI, and Epoch AI, AI fixes bugs on its own; 2045: Kurzweil's singularity, while a survey of researchers says 2116; Amodei quote](assets/02-forecasts.svg)

<!-- _footer: "Sources: METR 2026 · Gartner 2025 · Epoch AI 2025 · Kurzweil 2024 · AI Impacts 2024 · CFR 2025 (see notes)" -->

<!--
So what comes next? [Left.] The most measurable piece is the METR trend: the length of tasks that models solve at least half the time doubles roughly every 3.6 months. A naive extrapolation gives 200-hour tasks by July 2027, and the authors themselves call it naive [F02]. [Center.] Gartner: by 2028, 90% of enterprise software engineers will use AI code assistants [F05]. Epoch AI: by 2030, if the trend holds, AI will autonomously fix issues and implement features, as long as the problem is well defined [F03]. [Right.] 2045 is Kurzweil's singularity [F16]; meanwhile a survey of almost three thousand researchers puts a 50% chance of full automation of all occupations only as late as 2116 [F15].

[Callout.] Even Amodei's boldest forecast leaves the programmer the main job: specifying the conditions [F09]. But that is the future. What does AI give developers right now?

Sources: [F02], [F05], [F03], [F16], [F15], [F09].
-->

---

## Perception diverges from measurement

![w:1100 We feel: ×1.4–2 by self-assessment (METR 2026). We measure: −18% time, with an interval crossing zero; +3.5% completed work; +26% tasks on early Copilot. We pay: QA +300%, incidents +125% (Faros 2026)](assets/hook-perception-vs-measurement.svg)

<!-- _footer: "Sources: METR, 2026 · MIT & Anthropic, 2026 · Cui et al., Management Science, 2026 · Faros AI Q2 and Q3 2026 (see notes)" -->

<!--
What does AI give us right now? Let's separate three kinds of data from late 2026.

[Left card.] Perception. In spring 2026 METR surveyed 349 technical specialists: by their own estimate, the value of their work with AI went up 1.4 to 2 times, and their speed tripled [E26].

[Middle card.] Experiments. METR's new estimate is minus 18% time per task, but the interval runs from −38% to +9%, and the authors themselves call it very weak evidence [E15]. MIT and Anthropic gave Claude Code to 960 researchers: 14% more projects were started, and completed ones showed no significant difference [E27]. The largest effect, +26% tasks, was measured on early Copilot [E16].

[Right card.] Where the load moves to. Two Faros reports covering 22 thousand developers. [Top.] Spring 2026, the transition to AI: merged PRs per developer up 16%, but incidents per change up 3.4 times [E37]. [Bottom.] Autumn, with AI already rolled out: incidents per change only up 14.5%, but tasks sit in testing four times longer. That's because changes are 72% larger, and PRs merged with no review at all are up 76% [E29]. The verification nobody did earlier lands on testing.

Which brings us to the question of this session: where does AI shorten the path to a confirmed result, and where does it push work further downstream? We'll test the answer on a case, but first, the loudest trend of 2026: multiple agents.

Sources: [E26], [E15], [E27], [E16], [E37], [E29].
-->

---

## Vendor experience: one agent changes the code

![w:1100 Anthropic: 16 agents, $20,000; Cursor: 20 agents work like 2–3; GitHub: no file locking; OpenAI: an isolated copy of the code; Cognition: writes stay single-threaded](assets/02-multi-agent-tradeoff.svg)

<!-- _footer: "Sources: Anthropic · Cursor · GitHub · OpenAI · Cognition, 2026 (see notes)" -->

<!--
What do the vendors say from their 2026 experience? [First card.] Anthropic had 16 agents write a C compiler: in two weeks they produced 100 thousand lines that build the Linux kernel, at a cost of about 20 thousand dollars [E31]. In their own docs they write that agent teams use significantly more tokens and work best only when teammates can operate independently [E32]. [Second.] Cursor: twenty agents with locking worked like two or three, spending most of their time waiting [E33]. [Third.] GitHub warns that subagents write to shared files with no file locking, and the last one to finish wins, silently [E34]. [Fourth.] That's why OpenAI gives every Codex agent its own isolated copy of the code [E35].

[Bottom callout.] The most telling U-turn is Cognition. In 2025 they wrote "Don't Build Multi-Agents" [E10]. In April 2026: a narrower class works, where agents contribute intelligence while writes stay single-threaded [E36]. Remember that formula; we'll need it for ABAP.

Sources: [E31], [E32], [E33], [E34], [E35], [E10], [E36].
-->

---

## 2026 research: more agents doesn't mean better

![w:1100 SWE-bench: Cambridge+Google, 1 agent 66.2% at $0.87, multiple 60.0% at $1.29; UIUC+Amazon, 1 agent 59.1%, multiple 67.4%; MIT+Google, above 45% single-agent success extra agents add zero or less; Harvard+MIT, PR conflicts 41.7% vs 19.8%](assets/02-multi-agent-independent.svg)

<!-- _footer: "Sources: Cambridge & Google 2026 · UIUC & Amazon 2026 · MIT & Google, Nature MI 2026 · Harvard & MIT 2026 (see notes)" -->

<!--
And what does the 2026 research say? [Top pair.] Cambridge and Google, in December: on SWE-bench Lite a single agent solved 66% of tasks for 87 cents, while a four-role team got 60% and cost more [N03]. [Bottom pair.] In the summer UIUC and Amazon got the opposite: a multi-agent scaffold on SWE-bench Pro scored 67% against 59% [N02]. So what matters is not the number of agents but the task, the model and how the system is built.

[Top card.] MIT and Google's paper in Nature Machine Intelligence gives a rule: if a single agent already solves more than 45% of tasks, additional agents add zero or make things worse [N09]. [Bottom.] Harvard and MIT looked at real PRs: concurrent changes from different agents conflict at merge twice as often, 42% versus 20% [N06].

The takeaway: split off the independent parts, such as code analysis or preparing test cases, and let a single executor make the changes. Why this matters especially for ABAP is the next topic.

Sources: [N03], [N02], [N09], [N06].
-->
