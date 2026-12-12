# First interfaces and their Liquid contracts

Status: Solo Liquid starting-profile requirements, version 0.3, December 6,
2026. These interfaces are specified, not yet released or VM-validated.
Authority: [master sections 10–12](../index.html#contracts), the selected
[PIOS framework contracts](https://github.com/peecos/pios), and the owner's
delegation. This profile creates no new PIOS-wide protocol or compatibility level.

## What the owner can use first

The first useful interaction is: **tell PIOS what you need, give it one item,
and get that item back with evidence that it was preserved**. The interaction
must reach PIOS-native responsibilities after bootstrap; the external setup
agent's chat cannot be the only way to operate the instance.

| Surface | First useful interaction | Starting profile |
| --- | --- | --- |
| Conversation with native PIOS | “Keep this note”, “Find the file I gave you”, “What can you do now?”, “Make me a view of these items” | Required owner entry through the selected native agent in the PIOS VM. Main/Interface and Builder are documented roles and Skills; they may share an agent session. Claude Code CLI and Codex CLI are recommended options. |
| Small owner console in a browser | Complete first-run setup; chat or submit text/files; see accepted items and pending work; download the Original; inspect operating, access and recovery status | Optional convenience interface. The selected agent’s usable native interface is sufficient for fresh-VM and golden-image first use. The console exposes the same governed capabilities. |
| Governed machine interface | An owner's existing assistant or application requests available capabilities, submits an item or retrieves permitted information | Optional first entry when selected. Bind one documented API, MCP adapter or agent-message format to the same accepted semantics and identity rules. Do not promise all adapters at launch. |
| Owner recovery / administration | Reach instructions and diagnostic state when the model or normal interface is unavailable; restore the selected independent copy | Required recovery route. A protected VM console or SSH route is sufficient; it can also provide normal access to a native CLI when selected. Recovery must remain possible without fresh model inference. |

Use the [agent profile](agent-profile.md). Any capable agent/runtime is eligible
under the same authority, handoff and recovery requirements. The recommended
CLI options are initial test targets, not yet VM-validated profiles. Ordinary
deterministic tools may serve capabilities directly.

No dedicated mobile app, voice channel, email connector or broad historical
import is required to begin. The Builder can add an owner-selected one later.
Do not describe an existing PIOS app as compatible with Liquid until its actual
contract and end-to-end behavior have been verified.

A golden-image first run should require only the instance's necessary owner
binding/access setup, the selected agent
account/authentication arrangement and resource
limits, and the selected storage/recovery policy. Reuse the deploying owner's
valid choices; do not ask again merely because the native agent is different.
Model credentials must enter protected custody, not chat transcripts.

## Stable meaning, adaptable presentation

Liquid's [Adaptive Interface](https://valto.github.io/liquid/concepts/adaptive-interface/)
starts with what is needed, by whom, where and why. A conversation, list, table,
form or temporary view can fulfill the same need. The layout is replaceable;
accepted information, authority and meaningful outcomes survive the change.

Give the owner a stable way to find conversation, items, status and access /
recovery controls. A generated view may be previewed, kept, revised or removed
without silently changing its records. Preserve familiar choices while improving
the machinery. Voice or rich dashboards become useful alternatives when the
owner needs them, not compulsory steps toward a supposedly mature interface.

Present an original, a summary and an inferred interpretation distinctly.
A plausible answer is not evidence that an item was stored. A generated screen
is not a new permission grant. Model failure must not conceal accepted data or
make the documented exact retrieval/recovery path depend on fresh reasoning.

## Document four different concerns

[Documentation as Executable Foundations](https://valto.github.io/liquid/concepts/documentation-as-foundations/)
distinguishes requirements, Skill instructions, orchestration and implementation.
Use these layers without duplicating them into competing masters:

| Record | What it must explain | Authority / location |
| --- | --- | --- |
| Capability requirement | Purpose, actors, inputs, accepted outcomes, authority, states/failures, source lineage and how to check the result | Reuse the relevant versioned PIOS CRD/contract. This starting profile fills local gaps explicitly; local requirements are not adopted shared CRDs. |
| Skill | How an authorized agent can fulfill or realize the capability, when to stop, what to record and how to recover | Versioned public recipe where reusable; see [bootstrap](../skills/pios-liquid-bootstrap/SKILL.md) and [Builder](../skills/pios-liquid-builder/SKILL.md). |
| Instance capability record | Actual supported operations and entry points, adopted versions, chosen realization, grants, dependencies, evidence, limitations and rollback | Private accepted System information in the instance, with provenance and retained revisions. Secrets remain in separate protected custody. |
| Owner-facing help and discovery | What works now, how to invoke it and what to expect; pending, unsupported, partial or unavailable behavior | Produced from the actual instance record. Keep human help and authorized machine discovery consistent. |

The [capability-record example](capability-record.md) supplies a small recording
shape. It is a local documentation convention, not a universal schema. Keep
implementation knowledge sufficient for a replacement Builder to continue
without the original setup conversation or an undocumented external machine.

## First-use acceptance: one note or file

Use a harmless synthetic item before irreplaceable information. The selected
implementation must make the following outcomes observable:

1. **Submit:** establish the requester's identity and authorized scope; keep the
   source until acceptance. Distinguish upload/staging from canonical acceptance.
2. **Accept:** return a durable receipt identifying the accepted item, revision,
   integrity value and result under the selected contract. If interrupted, make
   status queryable and retry behavior explicit; do not silently create duplicates.
3. **Retrieve:** show the accepted item through the owner interface and return
   the exact Original bytes. Summaries and indexing may still be pending.
4. **Explain availability:** distinguish no known authorized result, unprocessed
   information, partial coverage, unsupported capability, temporary failure and
   denied access. Do not leak protected existence to an unauthorized requester.
5. **Continue:** after the native runtime and VM restart, recover the same item
   and receipt and accept a fresh authorized request without the setup agent.
6. **Recover:** reconstruct the declared scope from an independent verified copy
   and independently available recovery material; compare original bytes and
   important identities/relationships, not just a successful process start.

The native agent may initially present these outcomes through conversation and a
simple item listing. A search index, vector database or bespoke application is not
an acceptance prerequisite. Existing mandatory PIOS contract requirements
still apply to any claimed compatibility level.

## Explain agent state without inventing a roster

Through the selected native interface, the owner can ask which responsibilities/capabilities are available, who is accountable, and which profiles are recognized, adopted or enabled versus actually observed working. Answers use existing records and expose unknowns; a separate profile UI or registry is optional. Creating a named agent is a demand-driven decision under the [identity contract](agent-identity-and-history.md), distinct from starting a task or changing interface/model.

## Pal continuity across interfaces

Where an interface represents a Pal, resolve its authoritative definition and
relationship-scoped thread before use. Preserve native conversation identifiers
as namespaced bindings; changing model, interface or host does not create a new
Pal or continuing thread. General is an optional scoped default, not an exclusive
route for work. Keep actual executor attribution and simultaneous assignment
scopes explicit. PAL.md is explicitly loaded context, not proof of an installed
adapter or access to Core. Follow the [identity contract](agent-identity-and-history.md).
