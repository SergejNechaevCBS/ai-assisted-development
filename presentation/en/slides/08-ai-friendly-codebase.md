# AI-friendly codebase

![w:1100 Quote from Markus Borg, CodeScene, December 2026: Just like humans, AI struggles in unhealthy code. The smaller the model, the bigger the challenge. Claude Code on Sonnet 4.6, clean code versus messy code, 660 runs: share of solved tasks 92 → 91, unchanged; input tokens −7%; re-reads of edited files −34%; when the task spans several modules, −51%. Agentic review and fixing, 465 changes: on healthy code 22–35% fewer tokens for claude-sonnet-5, Qwen3.6, deepseek-v4-flash](assets/08-clean-code-agents.svg)

<!-- _footer: "Sources: M. Borg, CodeScene, 2026 · Trivedi, Schmitt, SonarSource, 2026 · Gullstrand Heander et al., Lund University, 2026" -->

<!--
In the previous topic we wrote the "why" down in words. Part of it can live in the code itself. Why does the same agent save hours in one project and get stuck in another? Thoughtworks coined the term "AI-friendly code design" back in 2025 [Q30]. Let's see what this year's data says about it.

[Quote.] Markus Borg of CodeScene, in December: frontier models no longer mess up small snippets of complex code, but "just like humans, AI struggles in unhealthy code. The smaller the model, the bigger the challenge" [Q31].

[Cards.] The cleanest experiment comes from SonarSource, May 2026: pairs of repositories with identical behaviour and different code cleanliness, Claude Code on Sonnet 4.6, 660 runs. The share of solved tasks didn't change. Something else did: on clean code the agent reads less and goes back to files it has already edited less often — and on tasks that span several modules, half as often [C37].

[Bottom row.] Lund University, October: agentic review and fixing on healthy code is 22–35% cheaper across three 2026 models [C38]. Both studies come from vendors of code analysis tools, so keep that in mind. The takeaway: an AI-friendly codebase isn't about whether the agent solves the task; it's about how much it wanders around and what that costs.

Sources: [Q30], [Q31], [C37], [C38].
-->

---

## Clean ABAP already describes AI-friendly code

![w:1100 Left, Clean ABAP rules; right, the effect for the agent according to 2026 data. Descriptive names, read_t005 → read_user_preferences: names work as instructions; with neutral names agents write vulnerable code in 7% of cases, with crafted names in 31%. Small methods, fewer than 20 statements: complex methods and conditions make fixes more expensive for all three 2026 models. Testable code: even on clean code the agent failed 9% of tasks; Trust the tests before you trust the agents](assets/08-clean-abap-rules.svg)

<!-- _footer: "Sources: SAP Clean ABAP · Chang et al., 2026 (preprint) · Gullstrand Heander et al., 2026 · Trivedi, Schmitt, 2026 · M. Borg, CodeScene, 2026" -->

<!--
[Left column.] Clean ABAP is SAP's style guide on GitHub, an adaptation of Robert C. Martin's Clean Code for ABAP [S19]. It was written for humans, but three of its rules map directly onto the data we've just seen.

[First row.] "Use names that convey the content and meaning of things": `read_user_preferences`, not `read_t005` [S19]. How much agents trust names was shown by the NameTrap preprint, October 2026: six agents, including Claude Code and Codex, running on Qwen 3.5. Only the variable names were changed. With neutral names, the agents completed the code with a vulnerability in 7% of cases; with crafted names, in 31% [C39]. To an agent, a name is a hint about where to go. Make sure it points the right way.

[Second row.] A method should have fewer than 20 statements, ideally 3 to 5, and do one thing [S19]. In the Lund University study, it was precisely complex methods and complex conditions that made fixes more expensive for all three models [C38]. The loop in our report reads, calculates, filters and colours — a textbook complex method.

[Third row.] Code should be testable in an automated way, and in legacy code at least the parts we add [S19]. Even on clean code, Claude Code failed about 9% of the tasks [C37]. Borg sums up the order of things: "Trust the tests before you trust the agents" [Q31].

Clean ABAP recommends ABAP Doc only for public APIs, because "it outdates quickly and then becomes misleading" [S19].

Bridge: "All of this only works if the agent can see these files."

Sources: [S19], [C39], [C38], [C37], [Q31].
-->

---

## Code in git: AI sees what the team sees

**abapGit / gCTS:** objects as files, history, diff.

**Without it:** AI only sees what was pasted into the chat.

<!--
An agent in the IDE works with files: it searches, reads and compares them. If the ABAP code lives only in the system, all the agent gets is what we manually copied into the chat — and that's exactly the selection where we already made our own mistake. abapGit serializes repository objects into files, including the dictionary metadata; gCTS connects the transport system to git ⚠️ verify availability on the target release. Either way, you get a change history and a diff: you can point to a specific line and check exactly what the agent changed.

By the way, the code for this talk is also stored in abapGit format: I pull it into the development system rather than copying text out of the chat.
-->

---

## Instruction files are the team's memory

`copilot-instructions.md`, `AGENTS.md`:

- release and ABAP language version
- released APIs and prohibitions
- naming and testing conventions

<!--
The last piece is instruction files. `.github/copilot-instructions.md` or `AGENTS.md` in the repository root are attached to the session automatically. This is the team's memory: which release we're on, whether we write ABAP for Cloud Development or Standard ABAP, which APIs are allowed, how we name classes and tests, and what the agent must never do. The exact set of supported file names depends on the tool ⚠️ verify for the IDE in use.

This presentation was also prepared with such a file: it says that all data is synthetic and that the agent does not work with the SAP system. An instruction file describes what is always true. But what about things that are in neither the code nor the instructions? That's the next topic.
-->
