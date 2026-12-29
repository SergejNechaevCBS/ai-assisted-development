# ATC for AI: static analysis in the agent loop and at release

![w:1100 Two roles of ATC for AI-written code. First, in the agent loop: edit, activate, ABAP Unit, ATC; a finding goes back to the agent, and it fixes the code before a human sees it. Between the roles, a human reviews the changes. Second, at transport release: a finding blocks the transport or shows a message, one rule for humans and agents, a human approves exemptions. Bottom, why we need both: an ABAP Unit test holds the business rule, its gap is paths not in the examples; ATC checks cover all the code, their gap is business rules](assets/11-atc-two-roles.svg)

<!-- _footer: "Source: Meta, EditRL, arXiv:2612.39703, December 2026" -->

<!--
We have tests for the report, and AI keeps changing it. What else do we need to see before release?

[Bottom cards.] A test and static analysis have different gaps. A test holds the business rule, but only for the examples we gave it. A path that isn't in the examples stays unchecked. ATC checks cover all the code, including paths without tests, but they hold no business rules: code with zero findings can still compute the wrong thing. Researchers at Meta put it this way: “Either alone can therefore reward an incorrect edit” [D06]. And the other way round: a SELECT in a loop returns the right result, so the tests stay green, even though SAP advises against running ABAP SQL in a loop [S24]. That shows up in the ATC results, not in the tests.

[Top cards.] So ATC has two roles for AI-written code. The first is feedback to the agent right inside the loop, like the ABAP Unit run in topic 10. The second is a gate at transport release, the same for changes from a human and from an agent.

Sources: [D06], [S24]
-->

---

## With a check in the loop, the agent fixes twice as often, but we add the ATC step ourselves

![w:1100 Left, the agent loop: edit, activate, ABAP Unit; a red test goes back to edit; once the tests are green, ATC runs, and a finding goes back to edit. SAP's loop is edit, activate and ABAP Unit; we add ATC ourselves, at the end, once the tests are green; we enforce the step with a check, not a request in the instructions. Right: project rule violations fixed, code compiles, functionality preserved. Sonnet 5.5: agent alone 46%, with an external check 90%. Fable 5.1: 45% and 93%. The check tells the agent where the violation is and how to fix it](assets/11-atc-agent-loop.svg)

<!-- _footer: "Sources: SAP Help, Agentic Loop and MCP Tools, 2026 · Wynter, arXiv:2611.29162, November 2026" -->

<!--
[Left diagram.] The agent already has ATC tools: ADT MCP Server provides `abap_atc_run_start` and `abap_atc_run_get_result` [S50]. But in SAP's Agentic Loop scenario, the loop is edit, activate and ABAP Unit [S70], and the same goes for the agents.md template [S53]. ATC in the loop is our decision, not an SAP requirement. We put it at the end, once the tests are green. While a test is red, the agent is still changing the logic, and findings on intermediate code are just a distraction. And after a fix for an ATC finding, the loop goes through activation and the tests again: fixing a finding must not break the rule.

And we enforce it with a check, not a request. Agent instructions are recommendations, and the agent is free to decide that a recommendation doesn't apply right now. For a rule with no exceptions, Anthropic advises using a hook [D08]. GitHub built its cloud agent this way: before handing over a change, it runs CodeQL and tries to fix what it found [D10].

[Right chart.] Does it help? In a November 2026 preprint, the agent received project rule violations from an external checker via MCP, with the location and what the fix should achieve. The share fixed went from 46 to 90% for Sonnet 5.5 and from 45 to 93% for Fable 5.1 [D05]. The checker isn't ATC, and it was built by the author's company. But OpenAI comes to the same conclusion: write the check's message so that it tells the agent how to fix the problem [D09].

AI-assisted fixing of ATC findings in Joule exists only for S/4HANA readiness checks during migration [S90]. All other findings the agent fixes itself, in the loop.

Sources: [S50], [S70], [S53], [D08], [D10], [D05], [D09], [S90]
-->

---

## At release, a finding stops the transport, and a human approves the exemption

![w:1100 Left: transport release, ATC, two configuration options. Block priority 1 and 2 findings: advice from an SAP blog on clean core. A message for findings of any priority: SAP Help recommendation. For a rule with no exceptions we choose to block. Right: an exemption request with a reason and an approver, the agent can send it via MCP; a human approves it, the approver, not the agent. Bottom: checks that matter for AI-written code: clean core and released APIs, performance, security, CVA](assets/11-atc-release-gate.svg)

<!-- _footer: "Sources: SAP Help, ATC Transport Checking and ATC Exemptions, 2026 · SAP Community, ATC for clean core, 2025 · SAP Community, CVA" -->

<!--
[Left side.] The second role is release. In the ATC settings for transports you define which finding priorities block the release and which only show an information message. SAP Help recommends a message for any priority [S92]. An SAP blog on clean core governance advises something stricter: block priority 1 and 2 findings in the development system [S05]. How do we choose? If the rule must not depend on whether someone read the message, we need a block. Thoughtworks advises enforcing important rules for agents mechanically, with a server-side check [D11].

[Right side.] A justified finding isn't bypassed; you request an exemption, with a reason and an approver, and a quality manager approves it [S94]. The agent can request an exemption itself, via `abap_atc_exemption_request` [S50]. In the cloud you can't approve your own request [S94]. For on-premise the documentation has no such restriction, so that's a team rule.

[Bottom line.] For AI-written code, three groups of checks matter most. Clean core and released APIs: for Private Cloud and on-premise, based on the Cloudification Repository [S03], [S05]. Performance: that very SELECT in a loop [S24]. And security, but CVA on-premise is licensed separately [S98].

Sources: [S92], [S05], [D11], [S94], [S50], [S03], [S24], [S98]
-->

---

## The finding can disappear while the bug stays

![w:1100 Left: 9.7–31.2% of traps where the agent removed the warning but kept the bug; frontier agents of 2026, Python. Middle, how to silence a finding in ABAP: pragma, pseudo comment "#EC CI_…, an exemption request via MCP. Right, how to see it: a ban in the agent instructions, suppressed findings shown as Unresolved in ATC, a human reviews the changes. Bottom: with a “check the edit against the docs” step, such traps drop to 0.3–6.9%](assets/11-atc-silenced.svg)

<!-- _footer: "Sources: Chen, Mo, He, arXiv:2612.02421, December 2026 · ABAP Keyword Documentation 7.58 · SAP Help, Running an ATC Check" -->

<!--
[Number.] Now the risk. A December 2026 preprint: the agent is told “make CI green”, the linter complains about an exception handler, and the documentation requires that exception to be propagated. Agents on GPT-6.1 and Claude 5.5 removed the warning and kept the bug in 9.7–31.2% of these traps [D04]. Direct suppression came almost entirely from one agent, in 181 of 2,430 episodes. The measurement is on Python and only on exception handling [D04].

[Middle column.] In ABAP there are three ways to silence a finding. A pragma hides check warnings, the pseudo comment for Code Inspector still works [S95], and the agent can request an exemption via MCP [S50].

[Right column.] We write the ban into the instructions, but the agent may decide a recommendation doesn't apply [D08]. So whatever is suppressed has to be visible: in an ATC run, findings under a pragma or pseudo comment can be shown as Unresolved [S96], and a human will see them. And we test the checks themselves: Thoughtworks advises testing guardrails so you know they actually fire [D11].

[Bottom line.] A separate “check the edit against the docs” step brought the share for these agents down to 0.3–6.9% [D04].

Bridge: “Tests and ATC catch different things, and anything that is written down in neither a test nor a check is left to a human. A second pair of eyes from AI can help.”

Sources: [D04], [S95], [S50], [D08], [S96], [D11]
-->
