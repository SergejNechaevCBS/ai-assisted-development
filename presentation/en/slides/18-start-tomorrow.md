# Where to start tomorrow

**One small defect.** Give AI a synthetic example and ask for a hypothesis with a way to check it.

Time it **from reproduction to the test that caught the defect**.

<!--
Start where you can reproduce the problem and check the answer without real data. Pass along only the code that's relevant, and don't ask "fix it"; ask "what would tell the two most likely causes apart?". Include preparing the context, follow-up questions and re-checking the answer in your measurement. One experiment won't measure a team's productivity, but it will show you where the tool genuinely saved you time and what the verification cost.
-->

---

## A starter scenario

1. A small, reproducible defect
2. An anonymized example
3. Hypotheses and a test from AI
4. Confirmation in the debugger
5. One test in the repository

<!--
If we boil it all down to one scenario for tomorrow, it looks like this. You take a small defect you know how to reproduce. You build an anonymized example, like our ten and four, with no customer data. You ask AI not to fix it, but to propose hypotheses and a test that tells the bug apart from normal behavior. You confirm the cause in the debugger. And at the end, the repository has one test it didn't have before.

Measure the benefit by the time to a confirmed result, not by the number of generated lines. Lines are worth nothing; a confirmed cause and a test that catches it are worth a lot. And now, back to the warehouse.
-->
