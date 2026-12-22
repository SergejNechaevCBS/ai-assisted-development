# Performance analysis: ST05 and SAT

**ST05:** which SQL statements repeat?

**SAT:** where is time spent in ABAP execution?

AI gets an excerpt and suggests what to check in the code.

<!--
We've found a possible explanation for the missing row; that proves nothing about the report's speed. Let's give AI a few lines of an SQL trace with a repeating statement and point it to the call site. In ST05 we look at SQL operations, processed rows and duration; in SAT, at the measured section of ABAP and its calls. The number of processed rows in ST05 is not the number of calls in SAT, and we don't equate the sum of SQL durations with the time of the whole section.

SAP sources: [SQL Trace Analysis](https://help.sap.com/docs/ABAP_PLATFORM_NEW/6d9d967c861d4f78b5b90a4fe9b7d2e7/fcee1d4c512b48c281593c862858e983.html), [ABAP Runtime Analysis](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/ba879a6e2ea04d9bb94c7ccd7cdac446/3c74c6163ce4459888bc06dedda37685.html).
-->

---

<!-- _class: demo-step -->

## How to test the “SELECT in a loop” hypothesis

**Teaching model:** 12 items × 1 query per item → 12 calls.

**Alternative:** read as a set. Compare **the number of calls and the filter result**.

<!--
Twelve here is the arithmetic of the example, not an ST05 result. AI can compare JOIN, FOR ALL ENTRIES or CDS; our first question isn't “which is more modern?” but “did we keep the items and the quantities?” For example, if we read deliveries with an inner join, an item without a related record risks disappearing, and we need it in the report. We do the rerun with the same inputs. Fewer calls doesn't automatically mean less time.
-->

---

## Each option carries a risk for our rule

| Option | Risk for the rule |
|---|---|
| JOIN | An inner join loses 10/0 |
| FOR ALL ENTRIES | Empty driver table; collapsed duplicates |
| CDS, code pushdown | The rule leaves the report |

<!--
AI will list the standard options quickly. The value is in getting it to connect each one to our rule. JOIN is a single query, but an inner join will lose the 10/0 item, which has no deliveries yet. FOR ALL ENTRIES is the smallest change, but it has two classic traps: an empty driver table means reading without any restriction, and identical result rows get collapsed. If we sum deliveries and haven't selected the key fields, two deliveries of two pieces each turn into one, and the open quantity comes out wrong. Code pushdown into CDS moves the logic into the database, and that will be useful for our API, but then the rule no longer lives in the report; it lives in the model.

Without measurements, AI is guessing. Only a repeat measurement on the same data confirms an improvement.
-->

---

## 🎬 Demo

<!-- _class: demo -->

Link the repeating SQL to its call site. Name the check before and after the change.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through the 12-call model.

<!--
I record the input set, the number of executions of one statement and the time of the measured section. After the change I check the same items, including 10/0 and 10/4. If all I have is the original trace, I show the hypothesis and the comparison plan, but I don't promise a speed-up.

Bridge: “Any of these changes touches code our 10/4 item depends on. So before we change anything, we need a safety net: a test.”
-->
