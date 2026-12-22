# Security and governance: isolation as a security measure

Testing the 10/4 rule doesn't need production:

**Test → filter logic → test-double source (10/4).**

The experiment is repeatable, and no real data is read.

<!--
In this case three synthetic items are enough. We replace the source the code under test would get deliveries from, and we check the logic itself. That makes the test repeatable, and the analysis doesn't require handing AI an extract from production. But having a test double doesn't by itself protect whatever data ends up in the chat, and it doesn't limit the agent's permissions: those are separate mechanisms.
-->

---

## Replace the dependency, remove the need for data

| Dependency | Test double |
|---|---|
| ABAP SQL | `cl_osql_test_environment` |
| CDS logic | `cl_cds_test_environment` |
| Class, interface | `cl_abap_testdouble` |
| RAP BO | RAP test doubles ⚠️ |

<!--
This is why the tests from topic twelve are also a security measure. Every row in this table is a way to replace a real data source with a synthetic one. If the database dependency is replaced via the OSQL test environment, the CDS logic via the CDS test environment, a class via `cl_abap_testdouble`, and a RAP BO via BO test doubles ⚠️ verify availability on the target release, then we don't need real data at all to develop and verify the rule.

And if we don't need it, AI doesn't need access to production or to a production copy with customer data. It works in dev on three synthetic items. The testability we built for the sake of quality also shrinks what can leak.
-->

---

## Isolating data doesn't replace isolating actions

| Decision | Boundary in this case |
|---|---|
| What we give AI | Synthetic example, code excerpt |
| What we allow the agent | Analysis and preparing sources |
| What stays with the human | Activation, publishing, verification |

<!--
Before handing over context, we also look at the tool's inputs: a trace may contain parameters that aren't visible on the slide and aren't needed for the question. Separately, we restrict the available actions; we don't grant broad permissions just to make one test convenient. Even in dev, the presenter controls activation and the request. These are two separate governance questions: what the tool receives and what it's allowed to do.
-->

---

## Isolation closes the loop of the story

- **Tests:** test-double data → AI doesn't need production
- **Context:** targeted excerpts → nothing extra lands in the chat
- **Rules:** in instruction files and tool settings

<!--
Isolation has run through the whole talk. In the TDD topic we isolated the code from the data, and AI never needed production. In the context topic we isolated tasks from one another and passed excerpts instead of full traces, so nothing that wasn't needed for the question ended up in the chat. These are the same practices: they improve the answers and reduce risk at the same time.

So that this doesn't depend on one person's discipline, we write the decisions down. What may be passed to AI goes into an instruction file. Which tools and servers are connected, and what they're allowed to do in SAP, goes into the tool settings and the technical user's authorizations ⚠️ verify what the specific integration supports. Governance isn't a ban on AI; it's explicit boundaries within which you can use it with confidence.

Who defines those boundaries? That brings us to the role of the senior developer and the architect.
-->
