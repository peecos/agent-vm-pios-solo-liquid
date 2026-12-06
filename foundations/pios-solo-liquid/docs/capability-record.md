# Instance capability record: first intake and retrieval

Status: documentation example, December 6, 2026. This is a proposed local record
shape, not an adopted PIOS CRD, wire schema or proof of implementation. Reuse
applicable shared contracts and record their exact versions when realizing it.
Keep real instance records private in accepted System information. All agentic
realizations follow the [agent choice and validation profile](agent-profile.md).
Record recommendation and actual test coverage separately; runtime selection
does not itself broaden the owner's delegation.

## Requirement

**Need:** the owner can deliberately entrust a note or file to PIOS and retrieve
its exact accepted Original later, even if interpretation/indexing has not run.

**Actors and authority:** an authenticated owner or scoped consumer submits or
retrieves; native intake performs canonical acceptance according to the adopted
contract. Builder may realize or change the implementation only within its
recorded delegation. Submission is not authority for unrelated collection,
disclosure, deletion or spending.

**Input:** selected content, source context and any request identity required by
the adopted contract. Keep the source until acceptance and preserve attribution.

**Accepted outcome:** durable item/revision identity and receipt, content
integrity, exact retrieval and a verified independent recovery path. Record
acceptance separately from later extraction, interpretation and confirmation.

**Failure / uncertainty:** explain rejected, staged, accepted and processing
state distinctly. On an interrupted request, resolve durable status before a
retry that could duplicate it. A retrieval must report its coverage and actual
availability without leaking protected existence.

**Evidence:** synthetic input/output hashes, receipt/identity continuity after
restart, unauthorized-request handling, independent restore result and the
versions tested. An absent test remains absent, not inferred from documentation.

## Actual instance realization record

Record these facts when the capability is built; until then label it unimplemented:

| Field | Required meaning |
| --- | --- |
| Identity and adopted requirement | Stable capability identity; source contract/CRD and selected version; explicit local additions or unresolved mappings |
| Realization | Selected agent/runtime with instructions/Skills, existing tools, capability code or a combination; exact source and recipe versions; dependencies and chosen storage mechanism |
| Invocation and access | Real owner surface and machine adapter if supplied; authentication, scoped permissions and operator; no secret values |
| Information treatment | Authoritative accepted records, Originals, pending work, Derived state, lineage and retained revisions |
| Operating procedure | Start/restart, durable context, limits, status/readback, failure recovery and responsible native actor |
| Outcome and evidence | What passed, with test date/scope and references; actual availability, known gaps, last review and invalidation triggers |
| Evolution and recovery | Why this realization was chosen; observation that would justify change; previous accepted version; checkpoint/rollback and independent recovery procedure |

The owner sees a short truthful projection: “You can add a text note and download
the accepted Original. Search across file contents is not implemented yet.”
An authorized machine consumer sees the equivalent scope through its selected
adapter. That example is illustrative, not a claim about a released instance.

If demand justifies an index or dedicated intake service, preserve the accepted
meaning, identities, receipts and authority. Record the new realization and
verify the same outcomes. Keep familiar interfaces where useful; retiring a
Derived index does not remove accepted Originals.
