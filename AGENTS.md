# Agent VM + PIOS Solo Liquid repository guidance

Read README.md, index.html, ROADMAP.md and SOURCES.md before changes.

- This repository owns the combined deployment profile, not the shared PIOS
  framework or upstream Solo Liquid master. The combined profile permits both
  packages on one host while retaining logical membership, authority and recovery.
- Keep the full Agent VM stack. Do not turn its default desktop, terminal,
  Herdr/Ovis, browser tooling, workspace/wiki, sync or private publication
  capabilities into omissions merely to simplify a headless implementation.
- Any capable agent is eligible. Claude Code CLI and Codex CLI are recommended
  references, not a closed allowlist or a claim of runtime validation.
- PIOS-native capabilities stay with the PIOS package. The general workspace is
  an independently useful consumer and uses governed interfaces even locally.
- index.html is the master. Companion documents elaborate implementation and
  acceptance; examples are descriptive, not executable deployment configuration.
- foundations/pios-solo-liquid is an exact pinned documentation/Skill snapshot.
  Refresh it as a complete verified source update; do not silently edit its
  files or treat them as a competing upstream master. Its dedicated-VM wording
  is composed under the explicit placement rule in this master; other adopted
  contracts and authority requirements retain their meaning.
- foundations/agent-vm-starter is an exact pinned public source from the separate
  peecos/agent-vm-starter repository, with its own manifest. General workspace
  changes belong upstream; keep private observations and credentials out of public source.
- Apply the combined handoff ordering even when delegating to pinned Skills:
  quiesce setup mutations and establish exclusive native proof responsibility
  before native mutation; reconcile interrupted phases before either actor writes.
- Apply the pinned Liquid agent-identity-and-history contract. Keep enduring
  positions, accountable assignments, actual execution and work provenance separate.
  Reuse existing Updates/History; do not add an accumulating per-agent summary or
  claim missing position IDs/definitions have been adopted.
- Preserve original and pending state, native session identity, one-writer
  handoff and owner recovery. Host sharing grants no additional permissions.
- Keep blueprint, installed, configured, authorized, reachable and accepted
  status distinct. Never infer a running instance or image from documents.
- Use one coherent publication review. Validate HTML/links, JSON examples,
  pinned-source integrity and Skills. Later runtime changes need real acceptance.
- Update the roadmap before material scope/exit changes. Report actual exits;
  publication and synthetic checks are not production runtime outcomes.
- No deployment, paid invocation, grants, automatic host maintenance or owner
  data activation follows merely from a recipe, Skill or repository publication.

## Product website

site/ owns the dedicated product presentation. Root index.html remains the
technical master source; the Pages artifact serves its exact bytes at master.html.
Do not turn marketing copy or product-site metadata into runtime acceptance.
Validate with site/build.py and site/check.py and preserve legacy master access.

## PAL integration

Read docs/agent-identity-and-history.md where present, or the pinned foundation
contracts in the combined product. Pals are optional enduring human-facing
identities; technical execution need not be a Pal. Preserve one authoritative
definition, explicit loading, stable threads and native bindings. Allow multiple
scoped assignments per Pal while preserving actual work/writer ownership. Do not
blindly rename legacy fields, recreate identities, activate a roster or infer
Core access from PAL adoption. Extra capacity normally calls for more executions.
