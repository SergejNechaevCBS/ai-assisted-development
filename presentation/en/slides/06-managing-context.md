# Working with context: the window, the noise, long sessions

![w:1100 Four quotes: Karpathy — too much context raises costs and lowers quality; Breunig — longer contexts do not generate better responses; OpenAI — each compaction can leave out details about why a fix failed; Anthropic — you'll rarely run out of context, but you still pay for context you don't need. Bottom: Anthropic's conclusion — the smallest possible set of high-signal tokens](assets/06-context-quotes.svg)

<!-- _footer: "Sources: Karpathy, 2025 · Breunig, 2025 · OpenAI, 2026 · Anthropic, Claude Code docs, 2026 · Anthropic, 2025" -->

<!--
We've just added useful context. Now the opposite question: what should we stop carrying forward? Intuition says: give the model more and it will understand better. [Top left.] Karpathy warns: "Too much or too irrelevant and the LLM costs might go up and performance might come down" [C06]. [Top right.] Drew Breunig puts it bluntly: "in reality, longer contexts do not generate better responses" [C04]. Chroma tested 18 models: as input length grows, quality drops for every one of them [C02].

[Bottom row.] And this isn't last year's problem. OpenAI wrote in 2026 that each compaction of a long session can leave out details about why a fix failed or how a component behaves [C34]. Anthropic's Claude Code docs: these days you'll rarely run out of window, but you still pay for context you don't need [C07].

[Callout.] Hence Anthropic's conclusion: not "as much as possible", but "the smallest possible set of high-signal tokens" [C01].

Sources: [C06], [C04], [C02], [C34], [C07], [C01].
-->

---

## The window is already full before we ask our question

![w:1100 Diagram of the context window: instructions, MCP tool descriptions, session history, a 4,000-line include, ST05 and ATC output, and a narrow strip at the end — our question](assets/06-context-window.svg)

<!-- _footer: "Example: Anthropic, Advanced tool use, November 2025 · anthropic.com/research/advanced-tool-use" -->

<!--
Let's look at what our question is competing with. [Left to right.] Instructions. Descriptions of connected tools: in Anthropic's example, five MCP servers bring 58 tools and around 55K tokens before the user has typed a single word [C19]. The session history, with every dead end. Open files — and we have a legacy include of four thousand lines, where the loop we care about takes forty. Tool output: a full ST05 trace or a list of ATC findings. [Point to the orange strip.] And somewhere at the very end — our question about item 0010.

That's why we feed in ABAP specifics as excerpts: the method that matters, the three DDIC fields on the item's path, the trace lines relevant to the question. And it's not just how much sits in the window that matters, but where.

Sources: [C19].
-->

---

## The middle of a long context is still a blind spot

![w:1100 Left: the U-shaped Lost in the Middle curve — quality drops when the relevant information sits in the middle of the input. Right, 2026: the dip exists before training (Chowdhury); Opus 4.6 catches a dangerous agent action 98.6% of the time in a short transcript and 88% after 800K tokens of work (Anthropic)](assets/06-lost-in-the-middle.svg)

<!-- _footer: "Sources: Liu et al., TACL 2024 · Chowdhury, 2026 · Martin, Roger, Anthropic, 2026" -->

<!--
[Left.] Lost in the Middle: models make the best use of what sits at the beginning or the end of the input, and noticeably worse use of what's in the middle [C03]. You'd think newer models would have outgrown this. [Top right.] A theoretical paper from 2026: the dip in the middle is already there in a transformer before any training, and standard training doesn't remove it [C33].

[Bottom right.] And this one is about coding agents. Anthropic researchers checked whether a model notices a dangerous action by a coding agent. In a short transcript, Opus 4.6 catches 98.6% of those actions; after 800K tokens of ordinary work, 88%. It's worst when the action is buried in the middle of the transcript [C32]. Meanwhile, flagship models have mastered finding a phrase in a long window: GPT-6 Astra scores 96% on MRCR at a million tokens [C34]. Noticing what matters in the middle of a long session is a different task.

[Bottom row.] The takeaway: put what matters at the beginning or the end, and cut the rest.

Sources: [C03], [C33], [C32], [C34].
-->
---

## Models handle a task in pieces worse than as a whole

![w:1100 The whole task in one message — 100%. The same task in pieces across a conversation, where the model answers with a guess right away — 39% worse on average across 6 tasks and 200,000+ conversations. The early guess stays in the history](assets/06-multiturn.svg)

<!-- _footer: "Source: Laban et al., Microsoft Research & Salesforce Research, 2025 · arxiv.org/abs/2505.06120" -->

<!--
Remember the quote about the model that took a wrong turn? Here's the experiment behind it. [Top row.] Microsoft Research and Salesforce gave models a task in full, in a single message. [Bottom row.] Then they handed out the same task in pieces, like a normal chat: first one condition, then a second, then a third. Every top model did noticeably worse in conversation — 39% worse on average, across six task types and two hundred thousand conversations [C05].

[Dashed bubble.] You can see why in the conversation itself: "LLMs often make assumptions in early turns and prematurely attempt to generate final solutions, on which they overly rely" [C05].

In our story, that's the guess from the first demo: "there's a delivery, so don't show the item." We disproved it, but it stayed in the session history. Drew Breunig calls this context poisoning: an error makes it into the context, where it is repeatedly referenced [C04].

Sources: [C05], [C04].
-->
---

## Compact the state, start fresh, delegate the reading

![w:1100 Session 1, full of dead ends, is compacted into a task card stored in a file; session 2 starts from the card; a subagent reads the ST05 trace and returns 10 lines](assets/06-context-practices.svg)

<!-- _footer: "Sources: Anthropic — Effective context engineering, 2025; Claude Code best practices" -->

<!--
So what do we do about it? Anthropic names three techniques for long-running tasks: compaction, structured note-taking and sub-agents [C01]. [Left to right.] We don't keep going in a session full of dead ends. We compact the task state into a card: the goal, the contract "10/4 — open quantity 6", code excerpts, and what we still don't know. The card is a file in the repository, not chat memory. A new session starts from it — the Claude Code docs recommend exactly this: clear the context between unrelated tasks [C07].

[Bottom strip.] Heavy reading — a trace, a long include — goes to a subagent. It reads in its own context and returns ten lines with references [C01]. One caveat from the VS Code docs: the main context gets smaller, but the total cost isn't necessarily lower [C14].

Sources: [C01], [C07], [C14].
-->

---

## 🎬 Demo

<!-- _class: demo -->

Same question, same code fragment: **a long session with an outdated assumption** versus **a fresh session that starts from the card**.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through the task card on the slide.

<!--
We ask the same question about the 10/4 item twice: in the session where the assumption "any delivery closes the item" is still alive, and in a fresh session that starts from the card. We look at which rule the answer relies on. If there's no visible difference, I say so — and show how the card removes the old assumption.

Bridge: "A clean session gives a precise answer. But a precise answer doesn't mean I understand the code I'm accepting."
-->
