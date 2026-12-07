# Configuration and capability records

Status: documentation convention v0.2. The [instance example](../examples/instance.example.json)
is descriptive, unconfigured and non-executable. No schema parser, installer or
runtime accepts it yet. Null values mean unresolved choices, not defaults to
invent. Setting a field does not create an authority grant.

## Four configuration scopes

| Scope | Record |
| --- | --- |
| Host | Human owner; operator/cloud/guest/billing identities; platform; capacity; private access and recovery; host patch/reboot and resource policy |
| Workspace | Agent/runtime/version; session manager and surfaces; provider/model/account mode; credential reference; budget/limits; tools, projects, roles, jobs, update and recovery policy |
| PIOS | Native runtime/version; adopted Core contracts and capabilities; provider/model/account mode; credential reference; budget/limits; canonical state and native service identities; updates and recovery |
| Connection | Local/remote location, actual endpoint/contract, actor/grant, capability scope, source/processing/disclosure permissions, expiry and secret reference |

The human owner may be common; runtime actors and grants remain distinct. Shared
provider accounts or allowances are explicit choices, never inferred from shared
hosting. Package settings and credential files are not one shared home directory.
Keep secrets out of JSON examples, repositories, images, command output and chat.

Record per-surface and per-capability status separately: planned, installed,
configured, authorized, reachable, tested/accepted, unavailable and known gaps.
These are local record labels, not new PIOS wire statuses. “Installed” does not
mean enrolled or ready. Owner help and machine discovery reflect actual state.

For every capability, keep the adopted requirement, actor, inputs/outcomes,
realization, authority, invocation, provenance, original/derived treatment,
error/retry states, exact versions, tests, limits and recovery/evolution method.
The [Liquid record example](../foundations/pios-solo-liquid/docs/capability-record.md)
provides the starting convention. Requirements, Skills, orchestration and concrete
implementation remain separate; avoid divergent copies of the same contract.

## Release inventory versus private instance state

Public inventory: package source/version, OS/platform, install/build recipe,
required dependencies, supported interfaces and licensing/redistribution status.
Private manifest: real accounts, identities, projects, endpoints, adopted grants,
secret-custody references, owner modifications and recovery contacts. Private
state: projects, pending edits, native session/checkpoint references and PIOS
accepted information. Secret custody: credentials and recovery keys. Preserve
all four appropriately without embedding private state in a golden release.

No model service, budget, instance or provider is selected by publication. First
boot can reuse prior valid choices; it need not ask again for every package when
a recorded delegation already supplies them. It must never infer missing identity,
spending, disclosure or ownership-transfer authority from technical access.

## Position and execution references

Follow the [Liquid continuity contract](../foundations/pios-solo-liquid/docs/agent-identity-and-history.md).
Within each package, record position definition/ID and source authority separately
from its accountable runtime/team assignment and actual harness/session/host.
Runtime OS users and Core/instance IDs retain their existing meanings. Names and
tags resolve to positions once those are adopted; no placeholder implies adoption.
Keep current delegation, scoped writers, pending work/operation references and
existing History sources with per-source coverage or explicit gaps. A current
inventory is a set of bindings/references, not a new accumulated narrative.

The example's null identities and adoption status are deliberate. It defines no
schema API and grants nothing. A single reference Builder pilot is sufficient for
selected handoff qualification; general identity infrastructure and migration of
all existing agents are not prerequisites for ordinary workspace use.

## Optional shared email

When selected, apply [shared email](shared-agentmail.md) for separate credential
custody, workspace/native authority, attribution, conversation/operation continuity,
actual send/Gmail acceptance and image/owner-transfer exclusions. No automatic
responder or native mailbox grant follows from installation.
