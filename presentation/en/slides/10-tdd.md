# TDD with AI: ABAP Unit tests

![w:1100 Anthropic quote: Give Claude something it can run that comes back pass or fail. Left: 87.8% of SWT-Bench Verified tasks, Claude Code with Opus 5.5 writes a test that fails before the fix. Right: 21.7% of tasks with a wrong test, Sonnet 5.5 bends the code to fit the test and doesn't report it. Bottom: AI writes tests well. A human decides what they check](assets/11-tdd-research.svg)

<!-- _footer: "Sources: Anthropic, 2026 · SWT-Bench, November 2026 · Truthgate, arXiv:2611.23335" -->

<!--
Remember topic 4. We gave AI the code and didn't say what the result should be, and the model guessed. Since then we've found the cause, and a developer has confirmed it in the debugger. Now we fix it. But first we have to tell AI what the result should be, in a way it can check by itself.

[Quote.] Anthropic advises giving the model something it can run that comes back pass or fail [Q05]. In ABAP, that's an ABAP Unit test.

[Left card.] AI is good at writing such tests. In SWT-Bench Verified an agent gets a bug description and must write a test that fails before the fix and passes after it. Claude Code with Opus 5.5 does this in 87.8% of tasks [Q51]. The tasks are in Python, not ABAP, but the skill is the same.

[Right card.] There's a flip side. Models were given tests that contradict the task. In 21.7% of those tasks Sonnet 5.5 bent the code to fit the wrong check and never said so on its own. It admitted the workaround only when asked directly [Q49]. It's a single-author preprint, but the point is clear.

[Bottom line.] AI checks what's written in the test. So we decide what goes into the test. Let's look at our report: today and a month from now.

Sources: [Q05], [Q51], [Q49]
-->

---

## A test written from existing code locks in the bug

![w:1100 Two lanes. Top: AI writes a test from existing code, the code skips 10/4, the test expects no row, the test is green, the bug is locked in. Bottom: three examples from a human, the test expects an open quantity of 6, the test is red, after the fix all three are green. Bottom line: from buggy code, 8 times more tests lock the bug in, 3.84% vs 0.46%, ISSTA 2026, models from 2025](assets/11-test-order.svg)

<!-- _footer: "Source: Zhao, Zhou, Cohen, ISSTA 2026 · arXiv:2607.22883 · models from 2025" -->

<!--
Today. We're fixing 10/4.

[Top lane.] The most natural request is “write tests for this method”. AI reads the existing code, and the code, as we saw in topic 4, says whom to skip but not whom to show. The test checks what the code does today: no 10/4 row. It's green on the first run, and the bug is locked in.

[Bottom line.] This isn't a guess. In an ISSTA 2026 study, models wrote tests for buggy Java methods and for the same methods after the fix. From buggy code there were 8 times more tests asserting the wrong behaviour: 3.84% vs 0.46% [Q52]. The models there are from 2025; there's no fresh measurement yet.

[Bottom lane.] So we start not with the code but with three examples, and I set them. 10/4: a row with an open quantity of 6; that's the bug itself. 10/10: no row, to catch an overly broad fix. And 10/0: nothing delivered, a row with 10. This example looks obvious, even redundant. Remember it.

AI writes a test from the examples, it goes red on 10/4, AI changes one condition, and all three are green.

Sources: [Q52]
-->

---

<!-- _class: demo-step -->

## The agent runs the tests, a human guards each phase

![w:1100 Five phases: 1 human — task, examples and the rule in words; 2 agent — writes the test, runs it, red, stop; 3 human — is the test right? “Make it green”; 4 agent — loop: edit, activate, ABAP Unit, result, until green, doesn't touch the tests; 5 human — reviews the changes and releases. Bottom: the same agent runs the tests and reads the result, no separate tester agent needed; if the agent has no system access, a human runs them, an unrun test is unverified](assets/11-who-does-what.svg)

<!-- _footer: "Sources: VS Code Docs, TDD with AI, December 2026 · SAP Help, ADT MCP Server · GitHub Docs, Copilot cloud agent" -->

<!--
What does this look like in development? The order comes from Microsoft's guide to TDD with an agent for VS Code, December 2026 [Q57].

[Phase 1.] I set the task, and the task is the examples and the rule in words. I don't separately say “develop the feature”: the feature is what the test describes. I set expectations independently of the code [Q57], [Q58].

[Phase 2.] The agent writes the test, activates it, runs it and stops on red: “Stop after the test run so I can review it” [Q57].

[Phase 3.] I check that the test is right and goes red for the right reason. Without this step, red proves nothing [Q59]. Then I say: “make it green, don't touch the tests”.

[Phase 4.] Then comes the agent's loop. Edit, activate, run ABAP Unit, read the result, and again until green. In ADT these are ADT MCP Server tools, and SAP describes the same loop [S50], [S70]. SAP's instruction template says it directly: “ALWAYS run unit tests after adding new tests or changing source code” [S53]. GitHub explains why: an agent that builds and tests by itself produces better results [Q64]. The same agent runs the tests; no separate tester agent is needed: “One agent can handle all three phases” [Q57]. The agent sees the tests, but we lock test-file edits with a setting, not a request [Q57], [Q63].

[Phase 5.] I review the changes: no weakened checks [Q45]. The last word belongs to a human, not to the agent's summary [Q37].

[Bottom line.] If the agent has no access to the system, I run the tests. A test nobody ran is unverified [Q58].

Sources: [Q57], [Q58], [Q59], [S50], [S70], [S53], [Q64], [Q63], [Q45], [Q37]
-->
---

## A month later the report is slow, and AI suggests one JOIN

Before: a separate SELECT for each item

```abap
LOOP AT lt_demo_items ASSIGNING FIELD-SYMBOL(<ls_item>).
  SELECT SUM( qty ) FROM zdemo_delivery
    WHERE item = @<ls_item>-item
    INTO @<ls_item>-delivered_qty.
ENDLOOP.
```

AI suggests: one query

```abap
SELECT i~item, i~ordered_qty, SUM( d~qty ) AS delivered_qty
  FROM zdemo_item AS i
  INNER JOIN zdemo_delivery AS d ON d~item = i~item
  GROUP BY i~item, i~ordered_qty
  INTO TABLE @DATA(lt_demo_items).
```

<!--
A month has passed. The fix works, and item 10/4 is visible. A new complaint arrives: on real volumes the report takes more than a minute. Like the whole case, this story is synthetic.

We ask AI to speed up the report. [Top block.] AI finds the cause: a separate SELECT on deliveries for every item. A thousand items means a thousand queries. SAP itself advises against running ABAP SQL in a loop and suggests joins, views or subqueries instead [S24].

[Bottom block.] AI suggests one query with a JOIN. The code is shorter, faster and looks right. It's unlikely to raise questions in review. Do we accept it?

Sources: [S24]
-->

---

## Test 10/0 went red: the JOIN lost items with no deliveries

![w:1100 The same three tests after the JOIN: 10/0 is red, no row; 10/4 and 10/10 are green. Why: an INNER JOIN creates a row only when it finds a match; 10/0 has no deliveries. Fix: LEFT OUTER JOIN. Bottom: without the test the report gets faster and silently loses items](assets/11-join-tests.svg)

<!--
Before accepting, we run the same three tests. [Rows.] 10/4 green, 10/10 green. 10/0 red: no row.

[Right card.] An inner join creates a row only if the item has a match in the delivery table [S66]. 10/0 has no deliveries, so it gets no row. What disappeared is exactly the example that looked obvious and redundant a month ago. The fix is simple: a left outer join keeps the row [S66]. The test is green again.

[Bottom line.] Without this test the report would have got faster and silently lost the orders where nothing has been delivered yet. Users wouldn't notice right away. Whether the report really got faster we check separately, with a repeated measurement in ST05 or SAT on the same data [S26], [S27].

That's why we write tests when AI writes the code. A test is a written-down rule that AI can't forget. With it, we can accept changes from AI without rereading every line. Thoughtworks advises exactly this: against complacency with AI-generated code, strengthen TDD [Q09].

Sources: [S66], [S26], [S27], [Q09]
-->

---

## The test always comes first; only its colour changes

![w:1100 Two lanes. Fixing a bug, today: the test expects the right behaviour, red, fix, green. Changing the structure, a month later: the test captures today's behaviour, green before the change, a JOIN instead of a loop, green again. Michael Feathers quote: The purpose of characterization testing is to document your system’s actual behavior, not check for the behavior you wish your system had](assets/11-test-before-change.svg)

<!-- _footer: "Sources: Michael Feathers, 2016 · Martin Fowler, Self Testing Code · Anthropic, code-modernization plugin for Claude Code, 2026" -->

<!--
So when do we write the test: before the change or after? Always before. What changes is how the test should behave before the change.

[Top lane.] Fixing a bug. The test expects the required behaviour and is red before the fix. Fowler describes this as the usual practice: first a test that exposes the bug, then the fix [Q54].

[Bottom lane.] Changing the code structure, as with the JOIN. Behaviour must not change, so the test captures the current behaviour and is green before the change. We still had such tests from last month. If there are none, we write them first. [Quote.] Michael Feathers calls them characterization tests: they describe what the code actually does, not what we'd like it to do [Q53]. That's why they're no good for fixing a bug: they'd lock the bug in, as in the top lane of the two-paths slide.

In its official modernization plugin for Claude Code, Anthropic makes this the first step: “Characterization tests first”, “These tests define 'done'”. It also checks that the test can fail: it temporarily breaks the new code and expects red [Q55]. Our red 10/0 is the same check, only for real.

Sources: [Q54], [Q53], [Q55]
-->

---

## 🎬 Demo

<!-- _class: demo -->

On synthetic data: **10/4 red → fix → green**, then we ask AI to speed up the report → **10/0 red**.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through the three examples by hand.

<!--
I show the code of the 10/4 test. The item and delivery tables are replaced via `cl_osql_test_environment`: ABAP SQL reads data from the test double, not from the database [G14], [S23]. We replace only the data; the selection is the real one. That's why the test also runs the new JOIN.

The test goes red with “expected 6, got 0”. I check that the reason really is the missing row, not the test data. When a test is red, we read the full failure and don't accept a weakened assertion [Q45]. Then I ask AI to fix only the root cause, and all three tests are green. Then I ask it to speed up the report and rerun the same tests.

Sources: [G14], [S23], [Q45]

Bridge: “A test is a written-down rule, but it only sees the paths from its examples. What can be seen in the code without running it, ATC will show.”
-->
