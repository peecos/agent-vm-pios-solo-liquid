# Golden image, updates and recovery

Status: design v0.1. No artifact, installer or measured minimum is released.

## Compose a reusable seed

Keep base preparation, full Starter workspace and selected PIOS Liquid recipes
independently versioned. The combined image materializes all three for convenient
first boot. It uses one host OS by default; separate services/identities/state
preserve package boundaries. Record actual packaging, dependencies, version pins,
licenses and reproducible instructions. Check third-party redistribution terms
before shipping binaries. No general framework or specialist SDK is mandatory.

Prepare the source image from a clean intentional environment. Do not sanitize
an owner's live machine into a public seed. Remove projects, transcripts, keys,
provider authentication, browser/remote-desktop sessions, paired devices, VPN
identities and producer entry paths. Regenerate clone-sensitive host and package
identity material using the selected platform's documented procedure.

The public release includes a checksum, authenticated source/build provenance,
software inventory, platform scope, first-boot instructions, acceptance results,
known limits and update/recovery policy. Use an appropriate image distribution
channel; bulk disk files do not belong in Git. A manifest is not a built artifact;
byte-for-byte reproducibility is claimed only if measured.

First boot binds the intended owner and actual administration/billing arrangement,
configures package-specific authorized provider/service connections and budgets,
private access and device pairing, storage and independent recovery. Protected
claiming prevents an unauthenticated first-claim race. It reuses valid recorded
choices without silently extending grants. Show a concrete result and remaining
unaccepted capabilities after the same bootstrap/handoff exercise as a fresh VM.

## Independent state and recovery

Preserve workspace files, uncommitted/pending work, wiki, role instructions, native
session references and accepted checkpoints. Preserve PIOS Originals, identities,
receipts, accepted records, required native service definitions and adopted
contracts. Treat Derived indexes according to their reconstruction requirements;
a rebuilt process is not proof of useful retrieval. Keep secrets/recovery material
in declared protected custody with an independent recovery path.

Separate package volumes aid reconstruction but still share the host failure
domain. Keep a verified recovery copy and required keys outside that domain.
Sync/versioning and a successful snapshot job are not restore acceptance.
Restore synthetic scope in isolation, compare bytes/identities/relationships,
verify useful operations, and reconcile interrupted jobs before external effects.

## Updates and transfer

Template refresh prepares a new release; it does not automatically upgrade owner
VMs or imply a central maintenance SLA. Each owner chooses package updates and
host security/reboot policy. Preserve data, native sessions, pending work and
compatible connection versions. Document rollback behavior for records accepted
since an update; a fresh image cannot replace an owner's data disk as an upgrade.

For full owner transfer, verify actual cloud/guest/billing/recovery ownership,
external dependencies and removal of inherited/provisioner administration. For
split placement, use the [profile transition](deployment-profiles.md) with one
active writer, destination proof and protected source retention. These are
separate from generic new-owner cloning. No provider-specific consumer transfer
promise is made without current platform/account evidence.

Two independent golden boots must have unique host/package identity, no shared
owner authentication and no producer access. Run the [acceptance plan](acceptance.md)
on the declared release. Exact agent/session-manager/desktop versions and all
runtime/image outcomes remain unselected or unproved in this documentation release.

## Agent position continuity

Include neutral definitions and loading instructions from the pinned Liquid
[continuity contract](../foundations/pios-solo-liquid/docs/agent-identity-and-history.md).
Exclude adopted owner position IDs, assignments, personal History and pending
operations from reusable images. Restore/move of the same accepted instance
preserves those identities and work references; a fresh owner defines/adopts their
own positions unless a governed transfer explicitly selects continuity. Host or
Tailscale ownership changes do not transfer the former owner's agent relationship.

## Optional shared email

When selected, apply [shared email](shared-agentmail.md) for separate credential
custody, workspace/native authority, attribution, conversation/operation continuity,
actual send/Gmail acceptance and image/owner-transfer exclusions. No automatic
responder or native mailbox grant follows from installation.

## Persistent profiles and owner transfer

Images may contain redistributable Pal/staff blueprints and Skills without individual IDs. Exclude actual individual identities, private definitions/personas, assignments, History, credentials and runtime bindings. Actual need and an attributable mandate govern deliberate profile creation/adoption after setup. Same-owner recovery preserves identities and pending operations; different-owner transfer explicitly selects what can carry and establishes that owner's relationships. Source upgrade alone does not activate agents.
