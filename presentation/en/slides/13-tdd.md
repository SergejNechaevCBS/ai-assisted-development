<!-- _class: demo-step -->

# TDD with AI: ABAP Unit and RAP tests

| Ordered / delivered | Expected | Old filter |
|---|---|---|
| 10 / 0 | Row, open quantity 10 | Row |
| 10 / 4 | Row, open quantity 6 | **No row** |
| 10 / 10 | No row | No row |

<!--
The 10/4 case separates the old behaviour from the required one. The 10/10 case catches an overly broad “just delete the filter” patch. The 10/0 case keeps us from losing items with no delivery. In each example we check whether the item is present and, where it is, the open quantity. The last column describes how the condition shown behaves on these inputs; it's not the result of an ABAP Unit run.
-->

---

<!-- _class: demo-step -->

## Who does what in the red → green cycle

1. **A human** sets the examples and the expectation
2. **AI** writes the test, and it has to fail
3. **A human** checks why it is red
4. **AI** writes the minimal fix → green

<!--
The split of roles here is essential. The expected behaviour is set by a human: the three rows of the table on the previous slide are a decision, not something derived from the code. AI writes the test from these examples, and the test must fail on the old code. Here's the main trap: if you ask AI to “write tests for this method”, it will write tests that lock in the current behaviour, bug included. The test will be green and useless.

That's why the third step is mine: I look at why the test is red. It should fail because the 10/4 row is missing, not because the test data was set up wrong. Only then does AI write the minimal fix, and the whole suite turns green.
-->

---

<!-- _class: demo-step -->

## The smallest change to the rule

```abap
DATA(lv_demo_open_qty) = ls_demo_item-ordered_qty
                       - ls_demo_item-delivered_qty.
IF lv_demo_open_qty <= 0.
  CONTINUE.
ENDIF.
```

Now 10/4 gives **6 > 0**, so the item stays.

<!--
First I give AI the examples and ask it to write a test for the existing contract behaviour, not the code of the fix. Then I run the test: it should go red because the row is missing, not because the test data was set up wrong. Only after that do I change the rule. The snippet illustrates a targeted change inside the loop; if the business logic sits behind its own boundary, we test it without the ALV.
-->

---

## What to replace and what to keep real

| What we test | What we replace |
|---|---|
| The filter in ABAP | The source of deliveries |
| The rule in CDS | Data of the CDS sources |
| The RAP BO call | The BO/EML dependency ⚠️ |

<!--
We don't replace the filter under test: otherwise the test would pass even with the old condition. The ABAP SQL Test Double Framework replaces a source read by ABAP SQL, including CDS. The CDS Test Double Framework replaces the sources of the CDS view under test, keeping its logic under test. RAP BO test doubles isolate a dependent BO at the EML boundary; we ⚠️ verify the specific variants and APIs on the target release. The 10/4 test doesn't replace a check query against the published API.

SAP sources: [Managing Dependencies with ABAP Unit](https://help.sap.com/docs/ABAP_PLATFORM_NEW/c238d694b825421f940829321ffa326a/04a2d0fc9cd940db8aedf3fa29e5f07e.html), [RAP BO Test Doubles](https://help.sap.com/docs/abap-cloud/abap-development-tools-user-guide/managing-dependencies-on-rap-business-objects-with-abap-unit).
-->

---

## 🎬 Demo

<!-- _class: demo -->

On synthetic data: **10/4 red → fix → all three green**.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through the three examples by hand.

<!--
First I show the reason behind the red message, then I rerun the same test suite. If the test doesn't go red before the fix, I find out whether it actually reached the filter, instead of jumping straight to a green result. A table worked out by hand explains the rule, but it doesn't replace a test run.

Bridge: “A test is a contract at the code level. But where did these three rows come from? From an agreement worth writing down before any code.”
-->
