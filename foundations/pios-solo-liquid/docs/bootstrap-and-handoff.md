# Bootstrap and handoff to the native Builder

Status: Solo Liquid requirements, version 0.3, December 6, 2026. The Skills
are executable instructions for a capable authorized agent, but no selected
runtime profile or successful VM handoff has been demonstrated by this release.

Read the [master](../index.html#bootstrap), [initial interfaces](initial-interfaces.md)
and [bootstrap Skill](../skills/pios-liquid-bootstrap/SKILL.md). The owner remains
the principal throughout. Handoff transfers operating responsibility within an
existing delegation; it does not transfer ownership or create broader grants.

## Two starting routes, one operating result

- **Fresh VM:** the owner's external agent follows the bootstrap Skill, records
  a chosen OS/agent/runtime/tool profile and realizes the minimum useful baseline.
- **Golden image:** the same Skill verifies the selected image's provenance and
  completes first-run owner binding and configuration. The image has already
  materialized the repeatable parts of that baseline.

Both routes must reach the same observable result: the owner can reach native
PIOS, preserve/retrieve one selected item, see actual capability state and
recover independently. The [golden-image profile](golden-image.md) specifies
what can be prepared in advance and what must be unique to the instance.

The external setup agent works in the owner's existing environment. The native
Builder executes inside the dedicated Solo VM; setup and native agents may
differ. Any capable agent/runtime meeting the [agent profile](agent-profile.md)
is eligible. Claude Code CLI and Codex CLI are recommended reference options
and initial test targets, not exclusive or already VM-validated implementations.
Logical roles use shared instructions and Skills; several may share a session.
Use the selected agent's approved service connection and preserve durable context,
permission boundaries and restart/re-entry evidence.

## What is handed over

Keep a versioned instance handoff record, with references rather than copied
secrets, covering:

- Owner identity, delegated scope, reserved decisions, spending/resource limits,
  and the identity that currently holds operating responsibility.
- Position definition/ID and its declared authority or pending adoption; separate
  assignment, team membership, runtime/session/host and scoped writer references.
- Existing Update/History references, per-source coverage or explicit unknown gaps,
  reported versus acknowledged state, original work/operation IDs and uncertain effects.
- Adopted PIOS/Liquid revisions, installed Skill versions, actual source and
  dependency revisions, start/restart procedure and tool permissions.
- Information locations and authority, Originals and acceptance/revision rules,
  retained pending work and any explicitly adopted existing sources.
- Actual interface addresses or invocation methods, access identities,
  capability records, known gaps and the next owner-selected need.
- Secret-custody references, recovery material locations and the owner's
  independent administration route; never credential values in the record.
- Acceptance/recovery results and exact evidence locations, handoff state,
  temporary bootstrap grants to retire, and the agreed external support scope.

The information belongs to the owner's instance and its recovery set. The
external agent can retain a minimal owner-approved support record pointing to
it; that record cannot become a second configuration or information master.

## Transfer states and evidence

These are local lifecycle labels, not new PIOS wire statuses. An implementation
may encode them differently while preserving their meaning.

| State | Responsible actor | Evidence needed to advance |
| --- | --- | --- |
| Setup in progress | Named external setup agent within its temporary scope | Selected baseline, owner binding, usable native entry, complete handoff record and synthetic first-use checks |
| Native acceptance | Native Builder validates its own dependencies and delegated tools | It reads the record, identifies itself and its limits, serves a new owner request and records acceptance using its own runtime context |
| Native active; external standby | Native PIOS has routine operating responsibility | Durable responsibility transition, setup credentials/jobs retired as agreed, and an owner-to-native request succeeds after installer disconnection |
| Owner-requested support | External helper under a new or still-valid specific owner instruction | Named purpose, permitted access, time/exit boundary and coordination with the native Builder; return to standby recorded on completion |

A successful upload of the handoff document is not native acceptance. The
Builder must execute and acknowledge from the target runtime. Passing the test
through the setup agent's credentials or context does not prove independence.

Implement the responsibility transition durably: quiesce setup mutations and
establish exclusive native responsibility for the affected scope before any native
mutating proof. Record verified acceptance and the active native assignment before
retiring temporary setup access, then verify the resulting state. Preserve the native agent account configuration
that belongs to the accepted instance, rather than revoking it with setup access. Preserve an owner-controlled recovery route.
Do not leave two routine writers active. A crash or unknown transition state
requires reconciliation of the last durable checkpoint before either agent
resumes mutations. Never resolve uncertainty by silently creating a second Core,
reinitializing ownership or discarding pending work.

If native acceptance fails, keep the setup incomplete and preserve the
checkpoint. Continue only within the original setup scope. If it fails after
transfer, the owner can request bounded support through the recorded independent
route; failure alone does not re-authorize the external agent to take over.

## External standby and owner-requested checks

After successful transfer, the external agent stops routine operation,
self-scheduled checks and maintenance. It may remain available as a backup
helper. Availability is not standing administrative access. Remove bootstrap
keys/tokens and jobs created for setup as agreed; do not revoke the owner's
independent administration access or unrelated existing identities.

When the owner asks for a check, first read the current declared instance state
through the permitted interface and report findings. A check request authorizes
that check's scope, not arbitrary repair, spending or broader information access.
Use a scoped temporary grant when access is needed. Repair may proceed under an
explicit repair request or an existing applicable delegation, with one active
writer, a retained checkpoint and a return-to-native handoff.

An unavailable native Builder does not authorize automatic takeover. During an
owner-authorized recovery, establish exclusive recovery responsibility, restore
and verify the declared scope, then repeat native acceptance and retire helper
access. Preserve the owner's identity and accepted records across reconstruction.
The external helper is separate from the optional PIOS Backup responsibility
that maintains information copies under the owner's configured policy.

## Handoff acceptance exercise

On one selected, recorded agent/runtime profile:

1. Bootstrap with synthetic content and an independently available recovery copy.
2. Reconcile the selected native position and its authoritative home, then bind the
   actual assignment. Quiesce setup and record exclusive proof responsibility.
   Have the Builder load its durable context, existing Update/History references
   and newer work by source coverage under the [continuity contract](agent-identity-and-history.md).
   It identifies actual authority, interfaces, preserved item, limits and recovery.
   Keep unresolved adoption and context gaps explicit; a file copy is not acceptance.
3. End the setup-agent session and remove its temporary runtime access while
   retaining the owner's recovery route.
4. From the owner entry, issue a fresh request; verify native execution and exact
   retrieval. Restart the VM, start or re-enter the native agent using the recorded
   owner-authorized procedure, and repeat with retained state. Report whether
   restart was manual or automated; do not imply unattended operation. A fresh
   occupant must retain adopted position/work IDs, recover owner-facing commitments
   and reconcile a pending/unknown operation without duplicate execution. Actual
   runtime/host attribution changes independently of the represented position.
5. Demonstrate a bounded owner-requested external check, then return the helper
   to standby. Verify it has not acquired a routine scheduler or competing writer.
6. Restore the synthetic scope independently and compare Originals, identities,
   receipts and the minimum usable behavior. Record failures and limitations.

A checklist, Skill validation or website test is not evidence that these steps
have run. Publish synthetic results with exact source/runtime versions before
claiming a profile is ready for other owners.

## Demand-driven profile selection

Recognize the responsibilities needed for first use; select the native technical execution and its scoped assignment. Establish a Pal only when a continuing human-facing relationship is wanted. One Pal may represent multiple independent assignments. Apply the [identity contract](agent-identity-and-history.md), preserving original execution attribution. A named roster, all PIOS role definitions or a profile service is not a bootstrap prerequisite. Definition, configured availability and observed runtime remain separate; setup does not pre-activate later agents.
