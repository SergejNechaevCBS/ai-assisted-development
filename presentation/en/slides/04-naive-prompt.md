<!-- _class: demo-step -->

# We gave AI the code but never said what the result should be

![w:1100 Left: the request "Fix the report: it doesn't show some of the orders" and code that skips an item with a delivery. Right: AI doesn't know that the 10/4 item must stay with an open quantity of 6](assets/04-naive-prompt.svg)

<!--
Let's start the way people often really start. [Top left.] We write to the AI: "Fix the report: it doesn't show some of the orders." [Below.] And we attach a snippet from the old report, the very one where the bug sits: if anything has already been delivered for an item, the row is skipped.

[Right.] And here's what we didn't say: which row the business expects to see. Item 0010: ten ordered, four delivered, six units still waiting. So the row has to be in the report. That's neither in the request nor in the code.

[Bottom row.] The code honestly tells you whom to skip. But it doesn't tell you whom to show. Maybe the report was meant as a list of items with no delivery at all, and then the condition is correct. How the model fills this gap, we'll see on the next slide and in the demo.
-->

---

## When they don't know the answer, models often guess

![w:1100 AA-Omniscience, December 2026: when a model doesn't know the answer, it answers wrongly: DeepSeek V4.1 Flash 64%, Claude Opus 5.5 50%, GPT-6.1 Terra 35%, Grok 4.7 20%, Gemini 4 Neon 14%; OpenAI quote](assets/04-guessing.svg)

<!-- _footer: "Sources: Artificial Analysis, AA-Omniscience, December 2026 · OpenAI, Why language models hallucinate, 2025" -->

<!--
Why doesn't the model ask instead of filling in the blanks? Artificial Analysis tests this independently on three thousand questions: the model works without search and is explicitly asked not to guess [Q20]. We look only at the cases where it doesn't know the right answer: did it say "I don't know", or did it confidently answer wrong?

[Bars, top to bottom.] The spread is huge. In this situation DeepSeek V4.1 Flash answers wrongly 64% of the time, Claude Opus 5.5 half the time, GPT-6.1 a third of the time, Grok a fifth, Gemini 4 Neon 14% [Q20]. And this isn't about how smart the model is: the most accurate one here, Claude, guesses three times as often as Gemini.

[Callout.] OpenAI gave the explanation: standard training and evaluation procedures reward guessing over acknowledging uncertainty. A lucky guess scores a point, "I don't know" scores zero [Q01].

Our prompt has no expected result. The model will see that rows with a delivery are skipped and will easily make up the rule "there's a delivery, so don't show it", in the same confident tone. Let's check it live.

Sources: [Q20], [Q01].
-->
---

## 🎬 Demo

<!-- _class: demo -->

1. I give the AI a piece of code and the request "fix the report", without explaining what result we need.
2. Together we go through the answer: what the model took from the code and what it made up on its own.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

If the demo doesn't work out, I'll show a saved answer prepared in advance.

<!--
First I give only the original request and the snippet. Then I ask the audience where the answer needs knowledge of the business rule. I don't apply the fix and I don't bend the model's result to match a prepared example.

Bridge: "It's not the model's fault that we didn't say what we expect. Let's say it and see what changes."
-->
