# Agent VM Starter

A complete owner-controlled computer for AI agent work, useful independently and
optionally connected to an external PIOS through governed interfaces.

- [Public master](SPECIFICATION.md) and [readable publication](https://peecos.github.io/agent-vm-starter/)
- [Persistent agents, roles and History](docs/agent-identity-and-history.md)
- [First-use worksheet](docs/FIRST-USE.template.md)
- [Standalone acceptance](docs/acceptance.md) and [roadmap](ROADMAP.md)
- [Bootstrap and bounded support Skill](skills/agent-vm-bootstrap/SKILL.md)
- [Sources and authority](SOURCES.md)

The full default workspace includes terminal, Herdr/Ovis, lightweight desktop,
Chrome Remote Desktop, isolated browser automation, development tools, wiki,
selected-folder sync and private-first publication capability. Any capable agent
may qualify; Claude Code CLI and Codex CLI are recommended references. Actual
tested versions and scenarios must be recorded before claiming validation.

This is a versioned blueprint and instruction release. No standalone installer,
accepted runtime or golden image is released here. Skills do not activate services,
adopt a named roster, grant access or authorize spending when installed.

The [PIOS Solo Liquid repository](https://github.com/peecos/pios-solo-liquid)
owns native PIOS. The [combined repository](https://github.com/peecos/agent-vm-pios-solo-liquid)
pins this workspace source and Liquid without becoming another master for either.
PIOS may be absent or remote; an agent-only deployment never silently creates it.

Edit SPECIFICATION.md and relevant companions; regenerate index.html with
`python3 scripts/render.py` using the recorded build dependency. The committed
standalone HTML is readable without JavaScript or remote assets.

Conceptual direction: Valto Loikkanen. Documentation is AI-assisted. Documentation
uses CC BY 4.0; rendering code uses Apache-2.0. See LICENSE.md and OPENNESS.md.
