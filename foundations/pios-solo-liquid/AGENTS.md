# PIOS Solo Liquid repository guidance

Read README.md, index.html and ROADMAP.md before changes.

## Authority and scope

- This is the canonical public master for PIOS Solo Liquid. The peecos/pios master governs shared PIOS architecture, semantics, compatibility and owner authority.
- Liquid Software principles inform realization choices; a publication here does not silently change the upstream PIOS framework or another implementation.
- Preserve the owner's central intention: minimal initial VM; PIOS emerges through actual usage; native Builder realizes capabilities, which may remain Skills rather than dedicated software.
- Any capable agent/runtime may perform setup and native PIOS roles under the same operating contract. Claude Code CLI and Codex CLI are recommended reference options and initial test targets, not exclusive requirements. Read docs/agent-profile.md before agent/runtime or bootstrap work. Keep recommendation separate from measured test coverage; claim “tested with” only for recorded versions, scenarios and results. Preserve shared Skills, durable context, native handoff and owner recovery. A usable native agent interface is sufficient for first use; browser/machine adapters are optional.
- Keep the dedicated server VM for PIOS itself. Independent applications and assistants normally run outside it. Native device interfaces remain part of PIOS on their devices.
- The bootstrap must preserve accepted information and enforce owner authority. Describe implementation evidence honestly.

- Apply docs/agent-identity-and-history.md when changing agents, context, handoff
  or image/recovery behavior. Position definitions, assignments and execution
  instances remain separate; reuse existing Update/History context without another
  accumulating summary. Pending adoption must not be represented as operational.

Apply the December 8 PIOS persistent-agent semantics through the identity companion. Names/personas are optional; role recognition, profile creation/adoption, operation and observation remain distinct. Real demand governs expansion, with no fixed roster or extra registry prerequisite.

## Editing and publication

- index.html is the single master authoring source. Keep it standalone, accessible, light-themed and usable without JavaScript or remote assets.
- README.md is the repository entry point; ROADMAP.md tracks this public project, not any individual's operational roadmap.
- Keep all master styling scoped to .pios-liquid-document because peecos.org embeds the document.
- Synchronize the exact committed index.html to peecos-web with its source revision and content hash. Never maintain a competing edited master in the website.
- Validate HTML structure, anchors, links and the affected website build before publication.
- Use one combined review at a publication milestone, not one review per file.
- Record changed compatibility claims and their evidence. Do not label a proposed response vocabulary or agent role as an adopted PIOS-wide standard.

## Public-content boundary

Publish generic architecture, recipes, Skills, contracts and attributable evidence only. Exclude owner-specific records, internal hostnames, private operating instructions, credentials and raw discussion transcripts. A public blueprint does not activate services, create grants or authorize spending.

Retain attribution to Valto Loikkanen and distinguish AI-assisted writing from measured implementation results.
