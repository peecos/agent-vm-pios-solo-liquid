# Agent VM Starter

Version 0.4 · December 12, 2026 · Standalone public workspace specification.

This is the canonical public master for the independently useful Agent VM. It
preserves the complete generic workspace contract adapted from the owner-provided
Starter v0.9 and its December 8 identity alignment. The generated index.html is
the readable publication of this source, not a competing editable master.
See [source authority and provenance](SOURCES.md). This documentation release
does not certify a runtime, installer or golden image.

## 1. Independently useful agent computer

**Staff in a Box** composes Pals or reusable Pal definitions, skills,
collaboration arrangements and execution capabilities. This Agent VM Starter
is its complete VM reference implementation. Pals may also be engaged or hosted
elsewhere. **Entourage in a Box** combines Staff with PIOS; the selected combined
repository realizes that composition using PIOS Solo Liquid. PAL is independent
of the VM, PIOS, EIOS, provider and runtime.

Provide a private owner-controlled computer for development, research, documents
and selected automations. The owner can connect, complete a real task, find the
result, reconnect to the correct work and recover after host loss. An installed
CLI or reachable service is insufficient. The workspace is useful with PIOS
disabled; a connection does not turn local projects into canonical PIOS records.

The complete default stack includes terminal, persistent Herdr sessions, Ovis
browser/mobile access, lightweight desktop, Chrome/Chrome Remote Desktop,
browser automation, development tools, wiki, selected-folder sync and private-first
publication capability. Hosting/capacity/agent/provider are profile choices.
Do not remove a default surface to make a smaller machine appear compliant.

## 2. Base, tools and version inventory

Ubuntu 24.04 LTS on x86-64 is the inherited reference family, not a permanent
platform requirement or an instruction to use an unpatched image. The inherited
4-vCPU/16-GiB/100-GiB reference is a workload-measurement starting point; this
standalone release has no measured minimum. Record OS, architecture, storage,
limits and exact software versions at capture. Qualify the selected workspace workload; shared-host compositions also qualify contention.

Provide Git, OpenSSH, curl, CA certificates, jq, ripgrep, tmux, unzip, build tools,
Python isolated environments, Node and an isolated dependency workflow such as
uv. Keep dependencies required by the actual chosen Herdr/Ovis/agent releases
in the versioned inventory. Use normal host/user service management. Offer a
constrained/rootless container workflow for development when suitable; routine
agents do not receive implicit rootful Docker or unrestricted host administration.

Use a lightweight desktop, with XFCE/light Greybird as the reference. Include
Chrome and Chrome Remote Desktop installation; enroll them to the intended
owner during activation. Select a currently compatible package and record any
pin, reason and retest condition. Reproduce and narrowly scope needed desktop
permission or lock fixes. An old instance workaround is not a universal recipe.
Human remote desktop and agent browser automation are separate surfaces.

Any capable agent/runtime can qualify for this workspace. Claude Code CLI and
Codex CLI are recommended reference options. This extends the inherited
Codex-first reference while preserving the full surface contract.
“Recommended” is not “tested with”: exact runtime, client, platform and scenarios
must be recorded. Alternative agents need actual session/approval/tool coverage;
an unsupported surface must be reported as unaccepted, not silently omitted.

## 3. One session across owner surfaces

| Surface | Required role |
| --- | --- |
| Terminal | Ordinary shell/CLI use and independent recovery; record native session and working directory |
| Herdr | Default persistent agent pane, workspaces and truthful agent/task state |
| Ovis browser/mobile access | Connect to the same intended Herdr agent; qualify chat, approvals/questions and terminal fallback on the chosen client |
| Chrome Remote Desktop | Owner-operated Linux desktop/browser with actual visible interaction |
| Agent browser automation | Isolated agent browser profile and tested adapter; never borrow personal authenticated desktop state implicitly |

The initial ready state has one named workspace and one correctly bound agent
pane. More agents can be added without creating duplicate conversation writers.
Opening another surface attaches to that work or clearly starts a separate
session. A running process, saved layout or HTTP response is not proof of
native-session restoration or owner-visible desktop access.

The inherited reference is Herdr TUI with its compatible Ovis integration.
Herdr Core is a separately qualified next-runtime/connector candidate; do not
assume TUI and Core share sockets, APIs or resume behavior. Record the actual
runtime, installer/plugin, compatible client/server versions and native-session
identity. Do not infer that standalone Ovis terminals are the existing Herdr panes.
No exact current command/flag or version compatibility is certified here.

Verify an intentional service/startup arrangement, actual executable, working
directory, environment sources, restart policy and owner re-entry method.
Avoid a second competing server. Owner linger, where applicable, does not
itself create a working service. Test logout/disconnect and reboot separately;
retained layout, live-process persistence and resumed task state are distinct.
A restart must not replay uncertain external actions.

Load selected provider settings into the intended agent process through its
supported service/launcher mechanism. Keep per-instance authentication private;
require fresh Ovis authentication and intended-owner device pairing. A token
gates clients but does not exclude host root or same-authority readers. Support
native mobile/browser/home-screen choices only with their actual client evidence;
no universal phone compatibility claim follows from a browser test.

## 4. Private access and owner administration

Private authenticated administration is the default. Record normal access and
an independently usable recovery route; the inherited provider example uses
private networking with an independent cloud-console/IAP-style recovery route.
Actual network, SSH, firewall, metadata and workload policies are platform-specific.
Inspect the effective rules and test the intended paths; a private network is not
proof that every connected client is the owner.

Keep terminals, session-control sockets, Ovis driving authority, sync administration
and secrets out of public web roots. Public app execution receives separate scoped
identities and files. Test its access to private neighbors, loopback, metadata and
credential paths. A limited tool menu does not constrain a caller that also has
raw shell-equivalent access. Preserve native agent permission controls and reviewed
working-directory trust; never manufacture another owner's onboarding state.

The human owner ultimately controls guest, project/cloud administration, billing
and recovery. An explicitly selected provisioner, including Prifina where chosen,
may administer during setup. The accepted ownership transfer must identify and
remove that authority unless the owner separately retains it. Application/package
isolation is not isolation from a privileged host administrator. In combined mode,
that administrator's reach includes both packages and must be disclosed.

Keep owner identity, operator, guest admin, cloud/project admin, billing owner and
recovery contact separately recorded. No owner data, grants or accounts become
shared merely because two packages use the same host.

## 5. Model routes and spending

Support an explicitly selected owner-account mode or scoped gateway/API route,
as the chosen agent actually supports. Show the active provider, model and
billing/usage context. Use per-instance or per-workload credential references;
no shared upstream key in an image and no silent fallback after provider, quota,
expiry or login failure. Available credentials do not grant spending authority.

Record owner/instance budget identity, child-workload allocations, expiry,
concurrency/output bounds, stop behavior, usage period and recipient of alerts.
Distinguish alerts, token quotas, estimated money stops and any independently
verified provider monetary cap. A token-to-currency estimate is not an invoice
ceiling. Rate/throughput quota is not a monthly spending cap. Rotation keys do
not create a new allowance. Cloud infrastructure and paid tools have separate
costs; a model gateway alone does not cap them.

Exact deployment aliases, headers, model catalogs, protocol/API support and
streaming/tool behavior are implementation-version details. Verify the complete
chosen route, including cancellation, retry, session continuity and attachments,
with bounded authorized tests. No historical provider configuration or price is
a universal default. Leave unknown integrations unavailable rather than implying
support from successful configuration parsing.

## 6. Workspace and information authority

A portable workspace contains START-HERE, instructions, owner context, operations,
inbox, shared material, wiki, projects, tasks, outputs, references and exports.
Record the actual layout; one documented root is sufficient. Keep tool-native
configuration/session locations and recovery references intact. Do not duplicate
native histories into an invented information master.

Distinguish source records, authoritative project work, working copies, originals,
derived indexes, caches and pending edits. Pending work may be the only copy.
Retain identity, source, revision, provenance and export behavior. A useful context
package includes purpose, authority, current task, required complete inputs,
result location, provider/budget and recovery contacts. It does not require whole
vault import, embeddings, or PIOS-specific directories.

Use a source-preserving Markdown wiki with navigation, first-use/role guides,
ingest/query/link/lint procedures and truthful capability cards. A particular wiki
plugin or repository is optional. Include selected-folder Syncthing capability;
installation is separate from pairing and authorized folder selection. Whole-home
sync and secret/session mirroring are not defaults. Sync/versioning is not an
independent backup guarantee.

For PIOS, connect through a named actor, scope, endpoint/contract and credential
reference; verify permitted operations and denied operations. Local placement is
not a grant. Adopt information progressively with identity, revision, read/edit,
recovery and owner acceptance. Git-owned sources may retain Git authority.

### Persistent agents and demand-driven creation

Use [Pal identity and continuity](docs/agent-identity-and-history.md) and the
[small integration guide](docs/pal-integration.md). Pals sustain human relationships;
technical agents provide execution. A minimal Pal has an identity and name, with
optional purpose/persona/detail. Technical services need not be Pals. Keep one
authoritative PAL.md or equivalent definition and explicitly load it.

One Pal may have multiple persistent threads and concurrent scoped assignments.
Keep native session/transport IDs and actual execution attribution separate.
General is an optional relationship-scoped default conversation, not a mandatory
coordinator. Additional capacity need not create another Pal. Recognize needs
first; use the [staff blueprint](examples/staff-blueprint.md) as a reusable example,
not a roster. Existing assignments, grants and writer scopes still govern actions.

PIOS is optional and may be external. A selected connection records the destination
owner/Core, contract, scoped actor/grants and recovery; it does not provision or
administer that PIOS instance. Native services stay with the PIOS package. A shared
host is a separately specified [combined composition](https://github.com/peecos/agent-vm-pios-solo-liquid).

## 7. First use and result delivery

Prepare credential-free START-HERE instructions and a separate protected setup
path. Explain the actual computer, owner role, runtime, model route, tools,
permissions, source authority and result location. Define one bounded role and
complete a low-risk task with a tangible verified artifact. Demonstrate real
upload/download and reconnect to the correct native task/checkpoint on the chosen
surface. Do not substitute a connectivity ping for this result.

This first-use card describes a bounded work assignment, not a new persistent
agent or professional-role definition. It identifies purpose, project, inputs, permitted tools/actions,
reserved decisions, excluded disclosures, provider/budget, expected outcome and
stop/recovery rules. A prompt is not an enforced permission boundary. Installed,
configured, authorized, reachable and accepted capability states remain distinct.

Keys and reusable access tokens use protected custody/delivery. File permissions
exclude only the identities they actually constrain; same-identity shell, tools,
helpers and desktop paths must be considered. Test claimed secret protections
with synthetic values across enabled paths. No secrets in ordinary chat, email,
shared notes, synchronized folders or public output. Short-lived enrollment codes
need explicit recipient binding, expiry and replay protection.

## 8. Optional integrations

Optional email follows the [shared-inbox contract](docs/shared-email-inbox.md).
Prefer one owner-environment inbox with explicit agent attribution and accountable
routing. New conversations use an agent label and unique conversation reference;
replies preserve the subject/header chain, including during agent handoff. Keep
agent, assignment, execution, work, conversation and send-operation identities
separate. Use scoped connector custody, selected recipients and durable uncertain-
send recovery; inbound email is not action authority. Confirm the intended account
and owner through a protected setup route, with device pairing and revocation/
recovery where applicable. Normal workspace access remains useful without email;
no provider, responder or mailbox is activated by this specification.

Optional voice reuses an existing separately selected voice agent and adds a
bounded connector to the chosen session runtime. Preserve its speech stack,
conversation/memory, client and provider choices. Discovery, scoped delegation,
status/result retrieval and exact approval binding must be demonstrated without
duplicate tasks or speech. Ovis dictation is not a substitute for a voice-agent
integration. Raw runtime sockets remain shell-equivalent within their authority;
a trusted bounded adapter must enforce any narrower access claim.

GitHub, publishing tools, search, maps, messaging, image/audio, specialist SDKs,
GPU/local inference, Android or Apple runner connections are optional capability
cards with versions, account/cost/permission/disclosure requirements and disable/
recovery instructions. Do not preinstall every specialist workload or treat an
unverified Skill as an installed connector.

## 9. Publishing and continuous work

Install the selected Caddy/approved publication capability with public exposure
disabled. An owner-selected route names the service/artifacts, audience, sources,
rights, identity and permitted operations. Keep publication state separate from
source authority; publishing a derived view does not publish its private sources.

Continuous operation is optional. Each activated job declares purpose, actor,
input/output scope, provider/budget, schedule, maximum runtime, retry policy and
notification route. Preserve queued/running/waiting/completed/failed/cancelled/
interrupted distinctions, execution ownership, bounded retries and reconciliation
of uncertain external effects. Provide stop controls and shared resource admission.
Do not create unattended work merely because a clone boots.

## 10. Golden release, upkeep and ownership transfer

Keep four artifacts separate: data-empty golden release; non-secret instance
manifest; owner working state; protected secrets and grants. Build the golden
source from a clean intentional environment. The normal deployment duplicates
that release and personalizes it; documented reconstruction is the fallback.
A release needs an exact inventory, source/build recipe, platform scope, checksum,
provenance and real boot/first-use/recovery evidence. This blueprint supplies none
of those runtime results yet.

Reusable Pal/staff blueprints and licensed Skills may be included without individual IDs.
Exclude actual Pal identities, private definitions/personas, assignments and History as well as
owner projects, prior transcripts, authentication, browser/remote-desktop
sessions, enrolled devices/tokens, private keys and producer access. Regenerate
clone-sensitive machine and instance identities; prove uniqueness in two boots.
An owner-used snapshot is a private backup/transfer artifact, never a public
image. Cloud networking, IAM, billing, DNS and recovery dependencies need their
own manifest; a disk image alone does not transfer them.

Template refresh does not automatically update deployed owner machines. The
owner chooses upgrades, OS/reboot policy and optional support. Preserve working
changes, native sessions, the workspace's data and selected integration compatibility. Document a
rollback that preserves newly accepted state; replacing a working data disk with
a fresh seed is not an update. No central upkeep or support SLA is implied.

At ownership transfer, verify effective destination cloud/guest administration,
billing, recovery, retained working state and all required surfaces. Reconcile
organization/inherited roles, provider service identities, enrollment, private
network, storage encryption, DNS and external dependencies. An IAM role or copied
image alone proves neither independence nor authority removal. Qualify either
in-place transfer or owner-specific image transfer for the actual destination;
retain reconstruction/state restore as fallback. Do not promise a provider's
consumer-account transfer before verifying its current policy and actual route.

Independent backup/recovery includes pending edits, instructions, wiki, task and
native-session references, required configuration and credential recovery.
Reconstruct in isolation and reconcile interrupted effects. The source remains
until accepted transfer and explicit disposition; no bulk deletion is implied.

## 11. Acceptance and status

The [standalone acceptance plan](docs/acceptance.md) covers this complete workspace.
A combined deployment separately adds PIOS and shared-host proof. A release must prove all default surfaces,
a real task/result, the chosen model/tool route, unauthorized-access handling,
reconnect/reboot continuity, pending-state recovery, exact inventory, clone hygiene
and the selected ownership arrangement. Optional capabilities have their own
results. Nothing here certifies a VM, image, connector, provider or client version.

Persistent identity recovery and new-owner transfer follow the [identity contract](docs/agent-identity-and-history.md). Definition, enabled operation and runtime observation must remain distinct in first-use evidence.
