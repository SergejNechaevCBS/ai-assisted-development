<!-- _class: demo-step -->

# Where generation ends and work in SAP begins

| Step | What it confirms |
|---|---|
| Service definition | What we want to expose |
| Service binding | Which protocol and service type |
| Request in dev | What actually comes back |

<!--
A service definition lists the exposed entities independently of the protocol. The binding sets the protocol and the service type. In dev I check that the binding is active and which publishing option is available; a local Publish, where available, is not the same as activating the service in another system. For on-premise and Private Cloud, the exact procedure ⚠️ we verify against the release, the Gateway configuration and authorizations. A model saying "I've published it" is no substitute for the state of the system.

SAP sources: [Service Definition](https://help.sap.com/docs/abap-cloud/abap-rap/service-definition), [Service Binding](https://help.sap.com/docs/abap-cloud/abap-rap/service-binding).
-->

---

<!-- _class: demo-step -->

## A successful response is more than HTTP 200

**Request:** read one specific synthetic item, 10/4.

**Check the body:** its key came back, **open quantity = 6**, no duplicates.

<!--
The status confirms that the system answered the request; we also want to check the read contract. I compare the key, the quantity, and that there's exactly one row. If the request isn't authorized, I don't call that a selection defect. If the service is reachable but the row is missing, I don't call that a publishing problem. That's how we separate the system boundary from the behavior of the rule.
-->

---

## Three boundaries of generation

| Boundary | Question |
|---|---|
| Integration | What can the tool actually do in the system? |
| Release | What is available in the system at all? |
| Authorizations | What am I, and the agent, allowed to do? |

The same applies to transports and customizing.

<!--
Generation runs up against three boundaries. The first is integration: can the tool do anything in the system at all, or does it only work with files? The second is the release: which object types and publishing options are available on our system. The third is authorizations: what I'm allowed to do, and what we've decided to allow the agent to do.

This isn't only about services. A transport request, a customizing setting, a role assignment — in every case, a model saying "done" means nothing. Execution confirms the state of the system: the object is active, the transport is released, the request returned data.
-->

---

## 🎬 Demo

<!-- _class: demo -->

The presenter requests the item in dev. On screen: status, key and open quantity.

[Workbook template](../../workbook/_template.md) · scenario in preparation.

Fallback: walk through the expected response, not the actual one.

<!--
If local publishing and preview are available on the demo system, I use them. If there's no access or the service isn't ready, I show only the expected response on the previous slide and name the check that's missing.

Bridge: "The service works. But now one rule lives in two places — in the report and in the API. That's already an architecture question."
-->
