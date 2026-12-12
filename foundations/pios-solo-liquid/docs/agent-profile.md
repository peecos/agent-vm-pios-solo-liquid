# Agent choice and validation profile

Status: selected Solo Liquid requirement, version 0.2, December 6, 2026.
Supersedes the exclusive CLI rule of December 5. No successful Solo Liquid VM
bootstrap or golden image is certified by this document.

## Open choice, recommended references

**Any capable agent/runtime may perform external setup, native Builder or other
PIOS responsibilities if it meets the same operating contract. Claude Code CLI
and Codex CLI are recommended reference options and initial test targets.**
They are recommendations, not an exclusive allowlist. Using another runtime,
including an SDK-based, API-based or custom implementation, is eligible under
the same requirements; no particular framework is required.

| Agent option | Recommendation / eligibility | Recorded Solo Liquid validation |
| --- | --- | --- |
| Claude Code CLI | Recommended reference option and initial test target | VM bootstrap, native handoff, restart/recovery and image acceptance not yet demonstrated |
| Codex CLI | Recommended reference option and initial test target | VM bootstrap, native handoff, restart/recovery and image acceptance not yet demonstrated |
| Other capable agents/runtimes | Eligible when the operating contract is met | No compatibility or runtime-validation claim; assess the selected profile |

Untested does not mean ineligible. Recommended does not mean validated.
Current checks cover documents, Skill structure and website publication only.

Realize Main, Coordinator, Builder, Interface, Backup and Security as documented
responsibilities with shared instructions, Skills and durable operating context.
Roles may share an agent/session; one process or model per role is not required.
Prefer the smallest realization that serves actual use. Agent choice does not
require creating a framework or prebuilding capabilities that are not needed.

## Operating contract for every selected agent

Keep one authoritative version of the adopted PIOS foundation, capability
requirements, role instructions and Skills. Use the selected agent's supported
loading mechanisms and verify what it actually received. Thin runtime-specific
entry files or adapters can reference the shared material; do not maintain
conflicting copies of the requirements.

The instance record identifies the real working directory, owner and native
actor, agent/runtime version and source, adopted document revisions, authorized
tools, data authority, pending work, actual capabilities and recovery procedure.
Preserve enough accepted context to continue in a fresh or replacement session.
Model memory and session history cannot be the sole information master,
permission record or recovery source.

Use the owner's approved account, authentication and service arrangement. Keep
secrets in protected instance custody, outside shared images and public records.
Agent availability or successful login does not establish spending permission.
Open agent choice does not itself authorize an existing instance's migration,
new grants, deployment, data disclosure or paid service use.

Native PIOS server responsibilities execute inside the PIOS VM. An approved
remote inference service can supply intelligence without moving those native
responsibilities to the external setup environment. Preserve the shared PIOS
boundary and the selected runtime's permission and sandbox controls.

## Enduring positions and current runtimes

Follow the [position and History contract](agent-identity-and-history.md).
The durable position definition and stable ID, accountable runtime/team assignment,
actual execution instance and work provenance are separate. A CLI/session/host
change preserves an adopted position; a Linux account or pane ID does not create
one. Load existing Update/History context and current work by source coverage.
Record missing definitions, assignments and coverage honestly until adopted.

## First interaction and continuity

Document a real owner entry into native PIOS. For the recommended CLI options,
a protected local or remote terminal is sufficient. Another agent may provide
its own usable interface. A new browser application is not a prerequisite;
optional browser, MCP/API or other adapters expose the same governed capabilities.
Deterministic retrieval and recovery need not invoke a model.

Record and test how the owner or an authorized launcher starts/re-enters native
PIOS after disconnect and VM restart. A session is not automatically a persistent
service. Distinguish manual restart from unattended operation. Schedules and
launchers stay within the owner's selected execution policy and delegated scope.

Follow the [handoff contract](bootstrap-and-handoff.md): a real native request
and durable acceptance inside the VM, one responsible writer during transfer,
retirement of temporary setup access, installer disconnection and restart proof.
Setup and native agents may differ. Preserve the native agent's approved account
configuration and the owner's independent recovery route. Native operation must
not depend on the external setup session staying alive. The external helper
returns only for an owner-requested bounded check or recovery.

The [golden image](golden-image.md) prepares one selected agent profile where
installation and redistribution terms permit, its dependencies, shared Skills
and minimal information/recovery tools. Owner identity, login and recovery
settings remain first-run inputs; no authenticated profile or producer access
is embedded. Other agent choices need their own declared packaging and evidence.

## What “tested with” must mean

Record the exact agent/runtime version and distribution source, OS/platform,
recipe and foundation revisions, loaded instructions, invocation, permission
scope, test date, scenarios, results, evidence and known limitations. Identify
any invalidation conditions, such as changing the runtime or startup method.
A version check, document review or successful login is not VM acceptance.

Demonstrate synthetic intake, exact retrieval and independent recovery, native
handoff after installer disconnection, and continuation after restart using
durable PIOS context. Record how native PIOS was restarted/re-entered. For an
image, also prove independent boots, unique identities and no inherited access.
An end-to-end result applies to that recorded configuration and tested scope;
it does not certify every version, provider, platform or other agent.

List a profile as “tested with” only when those stated tests have actually run,
and report partial or failed results explicitly. Until then label it proposed,
recommended or an initial test target, as appropriate.

## Persistent identity is a separate profile

This file qualifies technical execution. The [PAL identity contract](agent-identity-and-history.md) describes the optional persistent human-facing collaborator, its authoritative definition, threads and concurrent assignments. A chosen CLI/model is not a Pal, and installing it does not instantiate a roster. Technical services can operate without individual Pal profiles.
