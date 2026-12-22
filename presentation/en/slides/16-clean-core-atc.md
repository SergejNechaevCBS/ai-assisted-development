# Clean core and ABAP Cloud readiness through ATC

**Input:** the object, the ATC finding text, the check variant and the release.

**AI output:** a replacement candidate with a link to the source, not "Cloud readiness".

<!--
Let's take one object that the open-item read depends on. Instead of saying "make it clean core", we give AI a concrete finding and the ATC variant. In the Cloudification Repository, for the target edition and release, we look up the API status and the successor, if one is listed. A Classic API status doesn't mean released for the usage we need, and a successor is a replacement candidate, not a guarantee of identical behavior.

SAP sources: [Static Code Checks](https://help.sap.com/docs/ABAP_PLATFORM_NEW/7bfe8cdcfbb040dcb6702dada8c3e2f0/3f2f0b6f8d8045c480293803b57939b4.html), [Cloudification Repository](https://github.com/SAP/abap-atc-cr-cv-s4hc).
-->

---

<!-- _class: demo-step -->

## The agent loop: ATC → fix → ATC

1. ATC reports a finding
2. AI looks up the successor **in the Cloudification Repository**
3. Fix
4. Same ATC + the 10/4 test

Without a source, AI **invents** the replacement.

<!--
This is a good working loop for an agent: run ATC, fix the finding, run it again. The key word here is source. The Cloudification Repository is a list published by SAP of objects with their released status and the successors for deprecated ones. If we give it to the agent as context, the replacement rests on a fact. If we don't, the model will suggest a plausible-sounding class name — exactly the hallucination we saw in the topic on context, only now in the form of a ready-made change.

And the last step is twofold: the same ATC variant and the same 10/4 test. The finding is gone — that's one claim. The item still gives an open quantity of 6 — that's another.
-->

---

## Two different results after the replacement

**ATC:** is the finding gone with the same check variant?

**Contract:** does the 10/4 item still give 6?

One doesn't prove the other.

<!--
Rerunning ATC answers the question posed by the selected set of static checks. It doesn't confirm that the new dependency counts deliveries the same way. That's why I repeat the behavior check. If there's no suitable replacement, that's a useful result too: we record the limitation and bring the decision up for discussion, instead of inserting an invented API or quietly suppressing the finding.
-->

---

## 🎬 Demo

<!-- _class: demo -->

Take one finding → check the candidate against the source → rerun the same ATC.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through the acceptance criteria.

<!--
I show a concrete finding only if one exists on the demo system. I don't substitute a made-up check message. If I don't have time to rerun ATC, I call the replacement a candidate, not a fix.

Bridge: "The sources are clean and checked. But they're not in the system yet. Where does AI's work end?"
-->
