<!-- _class: demo-step -->

# Context decides: what to give the AI

![w:1100 At the top, what the AI has already seen: the request "Fix the report" and the condition that skips an item with a delivery. Below, three additions: the expected result 10/4 → open quantity 6, the related code and an instruction file with the release and the rule to separate findings from assumptions](assets/05-prompt-additions.svg)

<!--
Back to the same report. [Top box.] This is what the AI has already seen: the request and one condition. [Cards, left to right.] I add three things. First, the expected result as an example: item 0010, ten ordered, four delivered, the row is needed with an open quantity of six. Anthropic advises starting with exactly that, a success criterion, and only then improving the prompt [C08]. Second, the related code: the delivered-quantity calculation and the whole selection loop, not just one line. The third I don't type at all: the system release and the rule to separate what was found in the code from assumptions live in the repository's instruction file [C09]. We'll talk about such files in detail in the AI-friendly codebase topic. I also change the request itself: "find the likely cause, don't change the code yet."

[Bottom row.] The prompt got only slightly longer. Anthropic describes good context as the smallest possible set of high-signal tokens [C01]. We closed exactly the gaps where the model was guessing in the previous topic [Q01].

Sources: [C08], [C09], [C01], [Q01].
-->

---

<!-- _class: demo-step -->

## A good answer points to the next check

![w:1100 Found in the code: the condition skips an item with a delivery. Assumption: item 0010 reaches the condition with 10/4. How to check: stop before the IF and look at ordered_qty and delivered_qty. We see 10 and 4: the cause is the condition; otherwise the cause is earlier](assets/05-checkable-answer.svg)

<!--
What do I expect from the answer to a prompt like this? [Left.] What the model found in the code: the condition skips any item for which anything has been delivered. You can see that right in the source. [Middle, dashed.] What it assumes: our item reaches the condition with ten and four and gets dropped exactly here. That isn't visible in the code. [Right.] How to check: stop before the IF and look at both fields.

[Fork.] Either outcome settles something. We see ten and four: the cause is the condition. Other values, or no item at all: we look earlier, in the selection or the calculation, and it's too early to touch the condition.

OpenAI explains why models guess confidently: training rewards guessing over acknowledging uncertainty [Q01]. That's why we ask explicitly to separate "found" from "assume". And we judge the answer by a checkable result, not by gut feeling [C08].

Sources: [Q01], [C08].
-->

---

## 🎬 Demo

<!-- _class: demo -->

Repeat the request with the 10/4 example. Compare: **did we get a concrete breakpoint?**

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through "fact → hypothesis → check".

<!--
For a clean comparison I use a separate chat, so the second answer doesn't build on the first. I compare what the answers mean, not how many words they have. If the model suggests a different check, we work out which hypothesis its result tells apart.

Bridge: "Context helped. So the more, the better? No, and that's the next topic."
-->
