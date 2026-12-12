---
name: agent-vm-pios-bootstrap
description: Establish an owner-authorized combined Agent VM and PIOS Solo Liquid instance, qualify its full workspace and native PIOS handoff, or perform a requested bounded support check. Use this composition for shared-host or split deployment; it does not install or activate anything merely by being loaded.
---

# Bootstrap the combined environment

Instruction draft v0.3. No runnable installer, accepted runtime or image is
released here. Any capable agent may execute this Skill within its actual
capabilities and delegation. Claude Code CLI and Codex CLI are recommended
references, not exclusive requirements or certified profiles.

Read the [master](../../index.html), [profiles](../../docs/deployment-profiles.md),
[full workspace foundation](../../foundations/agent-vm-starter/SPECIFICATION.md),
[handoff](../../docs/bootstrap-and-handoff.md) and
[acceptance plan](../../docs/acceptance.md). Read image/recovery guidance when
using or creating an image. The included [native Builder Skill](../../foundations/pios-solo-liquid/skills/pios-liquid-builder/SKILL.md)
provides native PIOS responsibilities. This composition changes its dedicated
physical placement to the declared PIOS environment on a combined host; it does
not relax its authority, continuity or handoff requirements.

## Select Pals and execution from demand
