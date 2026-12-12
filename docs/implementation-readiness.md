# Implementation readiness and first build
Date: December 6, 2026. Scope: roadmap milestone 2.

**Historical readiness baseline, followed by first-instance engineering.**
A fresh development VM has since been created using the
[first-instance recipe](first-development-instance.md). Full runtime and
transferable owner readiness remain pending. At the original audit: ready to
start engineering, no runnable recipe, not ready for another owner. A test instance can be provisioned once its
executable recipe, dependencies, access boundaries and actual authorization are
ready; passing the entire runtime milestone is not a prerequisite for that test.

A fresh separate agent, **Turing**, independently reviewed published commit
`5ed2d43a1a428b74060ae63efa254d660fc8ddec`. The reviewer was neither the
blueprint author nor the earlier publication reviewer. This page summarizes that
read-only readiness audit and the author's separate source-reuse checks.
No runtime, external dependency compatibility or provider operation was tested
by the independent reviewer.

## Findings and disposition

| Finding | Consequence if unresolved | Disposition |
| --- | --- | --- |
| No selected Core implementation/contract binding | An improvised note store or receipt can diverge from adopted identity, authorization, retry and original-byte semantics | Open engineering prerequisite: select and pin one reusable realization, its contract mapping, dependencies and supported operations |
| Owner/session access across package identities is unspecified | A shared shell/session-control socket or desktop can bypass the scoped workspace connection; the owner may otherwise depend on the installer | Open engineering prerequisite: define actor/process/socket/file/credential ownership and test intended owner access plus denied workspace access |
| Native proof was described before setup writes were quiesced | Setup and Builder can both interpret the transition as permission to continue after interruption | Instruction ordering corrected in the master, combined Skill and handoff contract; runtime exclusion and interruption tests remain pending |
| Mandatory dependencies lack a qualified version/platform set | The full desktop, session/client and Core combination may not install or work together | Open before provisioning: exact source/version/architecture/install inventory and compatibility checks; redistribution qualification before image release |

Source requirements: [configuration](configuration.md),
[handoff](bootstrap-and-handoff.md), [profiles](deployment-profiles.md),
[full workspace foundation](../foundations/agent-vm-starter/SPECIFICATION.md),
[image/recovery](golden-image-and-recovery.md), and
[acceptance](acceptance.md). The one-host composition, open agent eligibility,
separate settings and complete workspace remain the adopted direction.

## Existing code to reuse, with limits

The author separately checked public
[PIOS Core Self-Hosted](https://github.com/peecos/pios-core-self-hosted/tree/b364da88c5848961fb3678c78a04d5a6fdca139f).
GitHub main matched that revision on December 6, 2026. A clean isolated checkout
passed 12 tests across canonical source primitives, generic source lifecycle and
the fixed synthetic ingress fixture. Its data-empty image-root file-tree build
passed hygiene: 21 files and zero findings. These are building-block checks,
not a VM disk image, boot proof or accepted combined runtime.

The [self-hosted README](https://github.com/peecos/pios-core-self-hosted/blob/b364da88c5848961fb3678c78a04d5a6fdca139f/README.md)
identifies an ARM64 release candidate and no published x86-64 release. This
composition inherits an x86-64 reference. Select a source-based target recipe
or qualify another architecture; do not assume those disk images are interchangeable.
The [Packer material](https://github.com/peecos/pios-core-self-hosted/blob/b364da88c5848961fb3678c78a04d5a6fdca139f/image/packer/README.md)
is explicitly a scaffold.

The existing synthetic ingress fixture and macOS same-UID C3 transport proof
are useful examples, not the authenticated cross-identity Linux Core connection.
Reuse appropriate validation and persistence primitives through a selected
contract. A separate source/dependency assessment is required for any other
implementation; neither a documentation snapshot nor a running private instance
establishes a reusable release.

## First implementation package

1. **Pin one Core slice and its contracts.** Map governed intake, durable
   identity/receipt, request-status and retry handling, exact original readback,
   and denied operations. Record implementation revisions and authoritative
   schemas. Use synthetic fixtures; keep basic retrieval/recovery usable without
   inference. This does not require a new universal API, SDK or agent framework.
2. **Choose one complete platform recipe.** Start qualification from the
   inherited Ubuntu 24.04 x86-64 reference. Inventory mandatory dependencies,
   exact versions, installation sources, architecture and authentication needs.
   Define host, workspace and PIOS modules plus validated configuration.
   Select one recommended CLI for initial qualification; do not imply the other
   has passed, and preserve eligibility for capable alternatives.
3. **Define and enforce access.** Map the human owner, temporary installer,
   workspace agent and native Builder to processes, session sockets, files,
   credentials and permitted operations. The human needs a native entry
   independent of the workspace agent. Separate Linux users and managed services
   are an implementation option; one shared host remains one administrator and
   failure domain. Qualify every enabled shell/desktop/browser/file control path.
4. **Build the useful loop and complete workspace.** Deliver a tangible workspace
   artifact and the selected governed PIOS operation. Qualify terminal,
   Herdr/Ovis, desktop, isolated browser, development tools, workspace/wiki,
   file movement, selected-folder sync and private publication readiness.
   Their required acceptance is retained even if implementation is incremental.
5. **Prove continuity.** Use the corrected exclusive handoff order. Disconnect
   the installer and prove fresh native work, restart/re-entry, shared-load
   behavior and an isolated restore from outside the host. Start with a
   consistent, quiesced checkpoint if appropriate; verify accepted originals,
   identities/receipts, pending work and useful deterministic retrieval.
6. **Then build the seed.** Milestone 3 derives a clean golden image from the
   accepted recipe, resolves redistribution, measures owner setup, and proves
   two fresh identities with no inherited access.

This is an implementation entry plan, not a selected executable configuration.
Stages 1–5 above implement existing milestone-2 acceptance rather than creating
new product milestones.

## Decisions and nonblockers

Engineering can choose service layout, users, local transport, dependency pins,
session launchers, configuration schema and checkpoint mechanism within existing
authority. No new product-direction decision is needed to start source work.

Before the corresponding consequential action, record actual hosting/billing
authority and limits, authorized provider/account and disclosure scope, private
access and recovery custody. Reuse valid existing decisions. Personal-data
activation and optional public routes/jobs keep their own applicable scope.

Multiple providers, both recommended CLIs, every platform, voice/email, rich
PIOS dashboards, broad ingestion and autonomous maintenance are not prerequisites
for the first combined proof. A production combined-to-split migration belongs
to milestone 4. Full required workspace surfaces remain in milestone 2.

The audit establishes the entry work; it does not pass any runtime exit.
[Roadmap](../ROADMAP.md): milestones 0–1 complete, 2 next, 3–5 remaining.
