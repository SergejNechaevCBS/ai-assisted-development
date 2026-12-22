# Why ABAP is “special” for AI

![w:1100 Iceberg: above the water is the program source, which the model sees; below the water are DDIC, enhancements and BAdIs, customizing, language version and release, and the process](assets/03-iceberg.svg)

<!--
Why does an agent stumble over ABAP more often than over Java? [Tip.] It sees the program source. [Below the water.] But much more than that defines the behavior. The type and unit of a field live in DDIC. Enhancements and BAdIs change data in the middle of processing. Customizing decides which statuses block an item. The language version determines which constructs and repository objects a program is even allowed to use [S01]. And what “open for delivery” actually means is known to the process, not to the code.

In a Java project all of this sits in the repository next to the code; in ABAP it lives in the system. An agent that sees only the file will confidently explain behavior that is partly defined somewhere else — and it won't tell you what it didn't see.

Sources: [S01].
-->

---

## There is 1,500 times more open Java code than ABAP

![w:1100 The Stack: JavaScript 127.8 GB, Java 57.5, Python 47.3, ABAP 0.04 — 1,500 times less than Java](assets/03-abap-corpus.svg)

<!-- _footer: "Source: BigCode, The Stack v1.3 · huggingface.co/datasets/bigcode/the-stack" -->

<!--
Why does a model know ABAP worse than Java? The Stack from BigCode is a corpus that open code models are trained on. [Bars, top to bottom.] JavaScript is 128 gigabytes, Java 57, Python 47. [Bottom row.] ABAP is four hundredths of a gigabyte: for every byte of ABAP there are fifteen hundred bytes of Java [A01], [A02]. In another popular corpus, GitHub Code, ABAP isn't there at all [A04].

Our code lives in closed SAP systems, not on GitHub. The training data of commercial models isn't disclosed, but the order of magnitude is clear — and it shows in the results.

Sources: [A01], [A02], [A04].
-->

---

## On the first try, models rarely write working ABAP

![w:1100 ABAP benchmark: first try and after 5 feedback cycles — Claude Opus 4.5 31.6→78.7%, GPT-5 19.3→77.1%, SAP ABAP-1 10.7→19.9%](assets/03-abap-benchmark.svg)

<!-- _footer: "Sources: TH Köln, 2026 · arxiv.org/abs/2601.15188 · Marian Zeis, 2026 · blog.zeis.de" -->

<!--
How does this affect the results? At TH Köln they built a benchmark of 180 ABAP tasks: HumanEval ported to ABAP plus practical SAP scenarios [A05]. Marian Zeis ran models against it [A06]. [Grey dots.] On the first try the best model solves less than a third of the tasks, GPT-5 less than a fifth. [Orange dots.] But after five cycles, where compiler and test errors are fed back to the model, it's almost 80%.

[Bottom row.] SAP's own model stands apart: 10.7% and 19.9% [A06]. SAP itself writes that “the current version of SAP-ABAP-1 is optimized for explaining ABAP code”, and code generation is experimental [A09]. The main takeaway isn't about which model to pick: in ABAP, feedback is what matters — the compiler, ATC and tests. We'll come back to this in the TDD topic.

Sources: [A05], [A06], [A09].
-->

---

## The model doesn't know which release you're on

![w:1100 25–38% of suggestions use a deprecated API (ICSE 2025); in ABAP, version means three questions: release, object language version, clean core](assets/03-api-gates.svg)

<!-- _footer: "Sources: Wang et al., ICSE 2025 · SAP: Cloudification Repository, ABAP Keyword Documentation, Clean Core — see notes" -->

<!--
The second trap is versions. [Left card.] A study at ICSE 2025 checked this: if a library has a deprecated API and its replacement, the model suggests the deprecated one in 25–38% of suggestions [V01]. It has seen code from all versions at once and doesn't know which one you have. If you give it the version and the documentation, things get better, but not perfect: from 48.5 to 58.5% of tasks solved [V04]. These studies are on Python, but in our world the same thing is called a release.

[Right.] In ABAP, the question “which version?” splits into three. First: does the API exist in our release? SAP publishes the Cloudification Repository with the list of released APIs and their successors [S03]. Second: is it allowed in the object's language version? In ABAP for Cloud Development only released APIs are available [S01], [S02]. Third: is it acceptable under clean core rules — levels A to D and ATC checks [S04], [S05].

Sources: [V01], [V04], [S03], [S01], [S02], [S04], [S05].
-->

---

## One development system for everyone

![w:1100 Left: agents in their own branches, merge, conflict in the diff. Right: one dev system, the object is locked, activation DDIC → CDS → class; Anthropic quote](assets/03-one-system.svg)

<!-- _footer: "Sources: SAP Help — ADT; Anthropic, How we built our multi-agent research system, 2025" -->

<!--
And one last difference — why changes are made by a single worker. [Left.] In the world of files, agents work in parallel: Codex, for example, runs each task in its own sandbox [E11], and conflicts surface in the diff at merge time. [Right.] In ABAP there is one shared dev system. As soon as an object is opened for editing in ADT, it's locked for everyone else [S33]. Activation follows dependencies, and unfinished work means inactive versions that your colleagues can see [S34], [S35].

[Quote at the bottom.] Anthropic itself writes that “some domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today” [E07]. So we parallelize analysis, the specification and test examples, while changes to SAP objects go through a single stream. With that in mind — on to our case.

Sources: [E11], [S33], [S34], [S35], [E07].
-->
