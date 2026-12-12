# Sources, authority and composition changes

This combined version is directed by Valto Loikkanen and prepared with AI
assistance. Its first master is version 0.1, December 6, 2026.

| Foundation | Adopted basis | Local material / authority |
| --- | --- | --- |
| Agent VM Starter | Standalone public master 0.4; source commit `7545e3d321c6afd2262c9689db6850635074071e` | [Exact pinned workspace source](foundations/agent-vm-starter/SPECIFICATION.md) and [manifest](foundations/agent-vm-starter.manifest.json). [Upstream](https://github.com/peecos/agent-vm-starter) owns general workspace requirements. |
| PIOS Solo Liquid | Master 0.7; source commit `c79372187c1d5da5bf3eca542b2ce50090c22d78` | [Exact pinned documents and Skills](foundations/pios-solo-liquid/README.md), with [file hashes](foundations/pios-solo-liquid.manifest.json). [Upstream](https://github.com/peecos/pios-solo-liquid) retains authority over that standalone profile. |
| Shared PIOS framework | Reviewed framework commit `0faffaba4e077b345d33456b0d3efc14c9cb36eb` | [Official master](https://github.com/peecos/pios/blob/0faffaba4e077b345d33456b0d3efc14c9cb36eb/index.html) and [hosting/boundary companion](https://github.com/peecos/pios/blob/0faffaba4e077b345d33456b0d3efc14c9cb36eb/docs/hosting-core-boundaries-and-portability-principles-v0.1.md). Shared contracts are not redefined here. |
| Liquid Software | Reviewed source commit `c6f6f8f3f13c1a4e743e8ebfe226587d5e72cd5d` | [Principles](https://valto.github.io/liquid/) and [versioned source](https://github.com/valto/liquid/tree/c6f6f8f3f13c1a4e743e8ebfe226587d5e72cd5d). Information continuity, adaptive interfaces, capability economics and documentation as foundations guide realization. |

Private-source provenance: the owner-provided Starter v0.9 source has SHA-256
`30bb5c6c2ec65825043a1c5c0b33ad5a33ac904a67ac20f2b5de6539b28611e3`.
A hash identifies the assessment source; it does not make the private source
public, prove runtime behavior or transfer source authority.

## Deliberate adaptations

1. The combined profile places the independent workspace and PIOS package on
   one host OS with separate configuration, actors and state. The pinned Liquid
   master describes a dedicated PIOS VM. In this composition only, its physical
   placement is applied to the PIOS runtime environment within the shared host.
   Core contracts, native responsibility, information authority, handoff and
   recovery retain their meaning. This does not edit the upstream default.
2. Any capable agent/runtime may qualify. Claude Code CLI and Codex CLI are
   recommended references. This follows Liquid 0.4 and opens Starter's inherited
   Codex-first reference without dropping its full interaction requirements.
3. Starter's complete default surfaces remain required for the workspace.
   Liquid's minimum native interface remains sufficient for the PIOS package;
   it need not adopt a desktop. Browser/mobile access to a general agent is not
   automatically an accepted PIOS-native owner interface.
4. Private host/account/customer observations, credential recipes, historical
   addresses and unverified package pins are replaced with generic requirements
   and version-specific acceptance. No private source or instance is vendored.
5. Optional voice uses an existing selected voice agent through a bounded
   connector; no replacement speech stack, model service or mandatory email
   integration is introduced.

6. The independent readiness audit clarified the existing one-writer handoff:
   setup mutations stop and exclusive native responsibility is recorded/enforced
   before a native mutating proof. Verified acceptance precedes the committed
   transfer and setup-access retirement. This ordering governs this composition
   when it delegates to pinned Skills; no pinned foundation file is edited.
   Interruption requires writer/effect reconciliation before mutation.

## Refresh and conformance

Pinned foundation files are references, not competing editable masters. Refresh
from an explicit source commit, retain licenses/notices, regenerate the manifest,
review changed contracts and repeat affected acceptance. Do not automatically
adopt upstream HEAD into owner instances. Record implementation versions and
actual tests separately from documentation pins. No PIOS compatibility level,
wire protocol, deployed adapter or tested runtime is conferred by this repository.

## Standalone workspace source — December 8, 2026

The complete public workspace is now authored in `peecos/agent-vm-starter`.
This composition consumes exact selected files; its old adaptation path is only
a navigation pointer. Refresh both upstreams deliberately and retain their own
masters/roadmaps. A source pin is documentation provenance, not runtime adoption.
The PIOS persistent-profile schema remains a draft optional representation.
No private named roster, owner History or profile assignment is embedded here.

## PAL composition — December 12, 2026

Master 0.4 consumes [PAL at ab251934fc96354c316f8277132412cebd03ae5a](https://github.com/peecos/pios/blob/ab251934fc96354c316f8277132412cebd03ae5a/docs/pal-v0.1.md) through the refreshed Staff and Liquid foundations. PAL is independent of hosting and intelligence ecosystems. This VM composition retains native/workspace authority and records actual compatibility separately from source alignment. Foundation hashes below identify the exact committed package; installing definitions does not adopt a roster or migrate an instance.
