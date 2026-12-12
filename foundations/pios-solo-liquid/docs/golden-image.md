# Minimal PIOS Solo Liquid golden image

Status: selected design direction, version 0.3, December 6, 2026. **No image
artifact is released by this document.** Formats, platform, exact agent/runtime version, image
location and measured resource requirements remain to be selected and tested.

A golden image is a prepared starting realization of Liquid. It saves repeated
setup work and gets an owner to the first useful interaction sooner. Capabilities
can still be fulfilled by intelligence or Skills, evolve, become software when
useful, or retire. The image does not freeze the owner's future implementation.

Both the image and [fresh-VM route](bootstrap-and-handoff.md) use the same
versioned recipe, [interface contracts](initial-interfaces.md), native Builder
Skill and handoff acceptance. Keep shared setup in that recipe; image packaging
adds only what its supported platform needs.

## Included in the minimal seed

- A maintained base OS and one selected capable agent/runtime, with its required
  tool dependencies, exact versions, official source and build/install recipe.
  Verify the selected distribution's packaging/redistribution terms. Claude Code
  CLI and Codex CLI are recommended reference options and initial test targets;
  other agents meeting the same operating contract are eligible.
- Pinned PIOS/Liquid foundation references and enough locally available
  documentation to understand startup and recovery without the setup agent.
- Shared bootstrap and native Builder Skills/instructions with durable PIOS
  context, loaded through the selected agent's supported mechanisms. Roles may
  share an agent session; no particular framework is required.
- A documented native agent entry for protected first-run setup, text conversation,
  deliberate intake, receipts/status and exact retrieval. A browser console
  is optional; the selected agent’s usable native interface is sufficient.
- The selected baseline's minimal preservation and recovery mechanisms,
  logically distinct PIOS information zones, and scoped operating records.
- Durable startup/restart behavior, bounded diagnostics and an owner recovery
  console path that remains understandable if the intelligence route is down.

A build manifest lists what is present and verified. An optional adapter or
connector is not advertised as available merely because its recipe is included.
The selected agent/runtime must run on the supported platform, load the shared PIOS
instructions and have a documented restart/re-entry/context procedure. Copied
instructions alone do not establish an executing agent. Follow the
[agent profile](agent-profile.md).

## Unique first-run setup

The instance begins unbound. Establish or confirm the owner's identity and
administration/recovery route, generate its unique instance identity, connect
the owner-selected approved agent authentication/service arrangement and resource limits, and
select storage plus the independent recovery destination/policy. Use protected
credential entry and custody. Do not store secrets in conversation or ordinary
System records. If an existing delegation supplies these choices, use it without
repeating approval requests.

Protect first-run claiming through a deployment-specific owner-controlled
channel. No public shared password or unauthenticated claim race is acceptable.
After binding, close or constrain the bootstrap enrollment path, start native
responsibilities, run the same synthetic first-use/handoff checks as the
fresh-VM route, and show a concrete “ready for this scope” result.

The independent copy must be retrievable with recovery material available
outside the failed VM. If it is not configured and verified, report setup
incomplete for the recoverable-use profile. A continuous Backup agent can still
be optional; an on-demand verified copy may satisfy the selected first-use scope.

## Contents that must not be cloned

Do not include owner information, prior conversations, provider tokens, private
keys, authenticated agent profiles or personal session history, shared owner
credentials, pre-enrolled devices or standing access for the
image producer/setup agent. Remove build-time secrets and temporary grants.
Regenerate machine/host and instance identity material according to the selected
platform's documented image preparation procedure; verify uniqueness by booting
two instances. The image producer must not be able to enter future instances
using a baked-in access identity.

A copy of an already used owner VM is a private backup or migration artifact,
not a generic golden image. Do not convert an existing personal instance into
a public image by assuming selected folders contain all sensitive state.

## Release evidence

A publishable image release records:

- Source and recipe revision, base-image origin, agent/runtime/dependency versions,
  license/redistribution terms, supported architecture/hypervisor and actual
  artifact format and location.
- Artifact checksum, authenticated release provenance and a build/dependency
  manifest; instructions for reproducing the build. Do not claim byte-for-byte
  reproducibility unless it has been measured.
- Tested minimum resources, storage growth expectations, required outbound
  dependencies and owner effort for first-run setup. Record intelligence and
  infrastructure cost assumptions without promising a universal price.
- Two isolated boots proving unique identities, protected owner binding and
  absence of inherited credentials/access; installer disconnection and native
  operation; restart, exact retrieval and independent restoration results.
- An update/support policy with known limitations and the authority for adoption.
  An update must preserve owner data, working changes and adopted contracts;
  replacing the data disk with a new seed is not an upgrade procedure.

Store source and manifests in this repository. Choose an appropriate artifact
release channel for the built disk image; do not commit bulk images into Git.
Start with one supported profile. Additional clouds and disk formats need their
own demonstrated boot evidence rather than an unsupported portability claim.

## Why this remains Liquid

The image prepares one selected starting environment, shared instructions and
ordinary capability tools. The recommended CLI options offer initial reference
targets; packaging a different agent requires its own verified profile. Keep the
seed limited to what first use needs.

The image is selective materialization of a repeated need: getting a dependable
starting environment. Its value is reduced setup effort and earlier useful
outcomes. Measure those benefits against image maintenance and upgrade costs.
The owner's information, capability commitments and delegated authority persist
while the Builder adapts the installed realization through actual use.

## Position identity and context hygiene

Apply the [position and History contract](agent-identity-and-history.md). Ship
neutral definitions/templates only; exclude adopted owner position IDs, assignment
bindings, personal History and pending work. A new owner's first-run adoption is
separate from image boot and Linux/instance identity creation. Recovery of the same
instance preserves its adopted position/work IDs and context references. Owner
transfer must explicitly select what may transfer; never relabel old attribution
or inherit the former owner's agent relationship merely by copying the VM.

## Pal blueprints and first use

Ship redistributable neutral Pal/staff blueprints and Skills without individual
IDs, private definitions/history, grants or runtime sessions. A reusable optional
persona does not establish an individual. Demand selects the Pals and technical
responsibilities actually needed; booting the image starts no roster or paid loop.
A new Pal has its own identity/name. Same-Pal recovery or authorized transfer
preserves identity, threads and permitted source references while destination
relationships and effective access are established separately. Read the
[identity contract](agent-identity-and-history.md); PAL.md does not by itself
restore sessions, confer affiliation or make confidential context transferable.
