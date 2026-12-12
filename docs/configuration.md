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

## Portable identity and conversation bindings

A selected Pal records identity/name and the authoritative PAL.md or equivalent
source/revision. Keep definition, relationship scope, persistent thread, applicable
assignments and actual native sessions separate. Several scoped assignments can
represent one Pal without one global coordinator. General, when selected, has
one authoritative default per relationship scope. Preserve native field names
and IDs; an explicit legacy compatibility view retains the complete source record.
These references can use existing records without a new registry. Definition
loading and metadata grant neither workspace nor native Core authority.

## Optional shared email

When selected, apply [shared email](shared-agentmail.md) for separate credential
custody, workspace/native authority, attribution, conversation/operation continuity,
actual send/Gmail acceptance and image/owner-transfer exclusions. No automatic
responder or native mailbox grant follows from installation.
