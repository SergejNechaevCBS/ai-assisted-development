# Reusable assets: prompts, custom agents, skills

| Asset | What we reuse |
|---|---|
| Prompt | “Find where the row disappears” |
| Custom agent | An analyst who reads code but never edits it |
| Skill | The steps for setting up an isolated test |

<!--
What's valuable in our report request isn't the text about ten and four, it's the pattern: symptom, example, code, evidence. That pattern is what we keep as a prompt. If we want the analyst to stay read-only every single time, we describe that role separately from the task itself. If we want a repeatable procedure for setting up a test with a replaced dependency, we describe it as a skill. None of these three things grants SAP authorizations; whether a given ADT/Eclipse integration supports such assets ⚠️ still needs to be verified.
-->

---

<!-- _class: demo-step -->

## A reusable template for analysis requests

**Input:** the symptom, an expected example, the source code.

**Output:** a flow map with code references, a hypothesis and a way to check it.

**Constraint:** do not change the code.

<!--
Here's the wording you can reuse: “Trace the given item from data selection to output. For each step, point to the place in the source, the values you can check there, and a possible reason the item disappears. List separately the questions the source code can't answer. Don't edit the code.” The next analyst plugs in their own example without copying our case.
-->

---

## A skill and a custom agent from our case

**Skill:** ABAP Unit with `cl_osql_test_environment`, following our team conventions.

**Custom agent:** a “legacy code analyst” that maps the data flow and never changes code.

<!--
Two examples we'll need later on. A skill is an instruction plus templates for one procedure: how our team writes an ABAP Unit test that replaces the database through `cl_osql_test_environment`, how test methods are named, and that the data is synthetic only. The agent pulls in the skill when the task matches its description.

A custom agent is a role with restricted tools. Our “legacy code analyst” can read and search, but it can't edit files. What it produces is a data-flow map with references to the code and a list of questions the code doesn't answer. All of these files live in the repository next to the code and change through pull requests, just like the code itself. VS Code supports them; for ADT/Eclipse ⚠️ verify the current feature set.
-->

---

## 🎬 Demo

<!-- _class: demo -->

Plug 10/4 into the template. Check that the answer gives **a map and a breakpoint**, not a patch.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: name the fields — input, output, how to check.

<!--
If there's no time to run a session, I show the previous slide as a ready-made template and ask the audience to name the inputs for one of their own reports. This demonstrates the shape of the request; it's not a promise that every client supports it the same way.

Bridge: “The techniques are saved. But where did the three rows of our tests come from? From an agreement worth writing down before any code.”
-->
