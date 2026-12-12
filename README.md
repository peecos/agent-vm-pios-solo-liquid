# Agent VM + PIOS Solo Liquid — Entourage in a Box

[Dedicated product website](https://peecos.github.io/agent-vm-pios-solo-liquid/) · [peecos umbrella](https://www.peecos.org/) · [Technical master](https://peecos.github.io/agent-vm-pios-solo-liquid/master.html)

**A complete agent computer and PIOS Solo Liquid in one optional VM, with
independent settings, authority and recovery.**

**Entourage in a Box** combines Staff in a Box with PIOS. This repository is
its Agent VM + PIOS Solo Liquid reference implementation. Staff brings Pals,
skills, collaboration and execution; the workspace VM is one concrete hosting
choice. PAL identity is independent of hosting and does not grant PIOS access.
It includes the full Agent VM Starter workspace specification and a pinned Solo Liquid foundation. Each
package remains independently useful/deployable, and the same composition can
use separate hosts. The default combined design uses one host OS with separated
runtime identities/state; it does not require a VM inside another VM.

## Read the master

- [Published master](https://peecos.github.io/agent-vm-pios-solo-liquid/master.html)
- [Standalone master source](index.html)
- [Roadmap and actual evidence status](ROADMAP.md)
- [Independent readiness audit and first implementation package](docs/implementation-readiness.md)
- [First development instance and executable recipe](docs/first-development-instance.md)
- [Optional shared agent email and CLI](docs/shared-agentmail.md)
- [Optional workspace media and Google-grounded search tools](deploy/model_tools/README.md)
- [Read-only PAL compatibility preparation](deploy/pal/README.md)
- [Source authority, pins and deliberate adaptations](SOURCES.md)
- [Pal definitions and thread integration](foundations/agent-vm-starter/docs/pal-integration.md)

Master **0.4**, December 12, 2026. This is a complete blueprint and instruction
release. **No accepted combined runtime or golden image is released yet.**
This draft runtime track includes the first development VM recipe and bounded instance evidence. Documentation and Skill checks do not establish runtime readiness.

## What is included

- Full workspace: terminal, persistent Herdr sessions, Ovis browser/mobile
  access, lightweight desktop, Chrome/Chrome Remote Desktop, isolated browser
  automation, development tools, persistent projects/tasks, wiki, selected-folder
  sync and private-first publication capability.
- PIOS: Core and selected native Builder, information processing, retrieval,
  knowledge, History, governance and operational responsibilities realized
  through agents, Skills and software as use requires.
- Separate agent/model/provider, credential, budget, permission, session, state,
  update and recovery configuration for each package.
- Combined, agent-only, PIOS-only and split deployment contracts.
- A combined bootstrap Skill, native PIOS handoff, installer standby and
  first-use, shared-load, recovery and golden-image acceptance requirements.

Any capable agent/runtime may qualify. **Claude Code CLI and Codex CLI are
recommended reference options.** “Tested with” requires recorded versions,
scenarios and results; neither has passed this combined runtime acceptance here.

The workspace consumes PIOS through governed interfaces even locally. Colocation
does not grant canonical writes or turn independent applications into PIOS-native
services. Native device interfaces remain on owner devices.

## Work with the specification

1. Read the master and [complete public Starter foundation](foundations/agent-vm-starter/SPECIFICATION.md).
2. Select a [deployment profile](docs/deployment-profiles.md) and record its
   [independent configuration](docs/configuration.md). The
   [JSON example](examples/instance.example.json) is descriptive, not executable.
3. Use the [combined bootstrap Skill](skills/agent-vm-pios-bootstrap/SKILL.md)
   within actual setup/development authority, the
   [handoff contract](docs/bootstrap-and-handoff.md), and the
   [owner first-use guide](docs/first-use.md).
4. Prove the [acceptance outcomes](docs/acceptance.md), then prepare the
   [golden image and recovery recipe](docs/golden-image-and-recovery.md).

The included [Liquid documents and Skills](foundations/pios-solo-liquid/README.md)
are an exact pinned upstream snapshot with [per-file hashes](foundations/pios-solo-liquid.manifest.json).
The combined master explicitly adapts physical placement; the original standalone
profile and shared PIOS contracts retain their own authority. Public Starter
requirements are adapted from the owner-provided v0.9; private source/instance
records are not redistributed.

## Related projects

[PIOS framework](https://github.com/peecos/pios) ·
[PIOS Solo Liquid](https://github.com/peecos/pios-solo-liquid) ·
[Liquid Software](https://valto.github.io/liquid/) ·
[peecos.org](https://www.peecos.org/)

## Attribution and contribution

Conceptual direction: **Valto Loikkanen / peecos**. Documentation is AI-assisted.
Read [AGENTS.md](AGENTS.md) before changes. Edit the master and companions here;
refresh pinned foundations explicitly rather than editing upstream snapshots.
Keep private instance state and credentials out of the public repository.

Documentation, instructional Skills and descriptive examples use **CC BY 4.0**.
See [LICENSE.md](LICENSE.md), [NOTICE](NOTICE), [OPENNESS.md](OPENNESS.md) and
[TRADEMARKS.md](TRADEMARKS.md). No third-party software binary or disk image is
included. Implementation scripts under deploy/ use Apache-2.0, declared in deploy/LICENSE.

## Independently maintained workspace

[Agent VM Starter](https://github.com/peecos/agent-vm-starter) is the standalone
workspace master, useful with PIOS absent or external. This repository pins its
complete source alongside Solo Liquid. Pals emerge from useful enduring relationships; their portable definitions,
persistent threads, concurrent scoped assignments and technical executions remain separate. Installing a
template does not create or enable a named roster.
