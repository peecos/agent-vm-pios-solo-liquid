# Agent VM + PIOS Solo Liquid roadmap

Owner direction adopted December 6, 2026: create a separate complete combined
version and repository. This project owns its composition; the shared PIOS and
Solo Liquid masters retain their authority for their respective contracts.
Existing owner production roadmaps and deployments are unchanged.

| Milestone | Status | Exit condition |
| --- | --- | --- |
| 0. Select the combined version | Complete | One optional combined VM, full agent workspace, complete selected PIOS environment and independent configuration are selected; standalone and split placement remain possible. |
| 1. Publish the complete blueprint | Complete | Separate peecos repository and readable master are published; full stack, settings, bootstrap/handoff, image/recovery, source provenance and acceptance requirements agree and pass publication review. |
| 2. Prove one combined runtime | In progress — first development VM created | One clean authorized instance provides all default workspace surfaces, a useful workspace task, governed PIOS intake/readback, native Builder handoff, bounded shared load, restart and independent recovery. |
| 3. Release a golden image | Planned | A data-empty artifact built from the accepted recipe has provenance, exact inventory and checksum; two fresh boots prove unique identities, no inherited access and milestone-2 behavior. |
| 4. Prove independent evolution | Planned | Package update/rollback and a controlled combined-to-split move preserve accepted information, identities, grants, pending work and single-writer responsibility. |
| 5. Demonstrate growth and economics | Planned | Actual owner needs justify capabilities/Skills/software, with measured cost and reversible changes; maintainability and recovery remain useful in practice. |

## Current scope

Milestone 1 published the complete public composition specification and instruction
Skill. Current work prepares milestone 2 through a bounded implementation entry
package and the independent readiness findings below. The initial mode is a shared host OS with separated workspace and PIOS
runtime identities/state, without nested virtualization. The existing dedicated
Solo Liquid version remains a separate upstream implementation profile.

A documented option is not an accepted operating profile. No installer, runnable
runtime composition, model session, built image, cloud deployment or compatibility
certification is supplied by this first documentation release.

## Next action

Use the qualified private workspace entry and complete the selected CLI/native
first-use package: independent CLI scopes, governed Core intake/readback, native
Builder responsibility, remaining workspace surfaces, bounded shared load and
accepted-state recovery. Keep setup quiescent before native proof. The source
alignment below changes guidance, not the actual adoption or handoff phase.

## Publication validation — December 6, 2026

The complete 37-file package passes document/HTML link checks, JSON parsing,
exact verification of all 16 pinned foundation files and structural validation
of the combined and both upstream Skills. Desktop, mobile and mobile without
JavaScript render the full 16-section master, with working navigation and no
page overflow. One combined independent publication review found no material
findings, including initial setup, bounded support after interrupted handoff and
standalone profile routing. These results concern documents and instructions;
all runtime and image acceptance remains pending.

## Publication complete — December 6, 2026

The public [repository](https://github.com/peecos/agent-vm-pios-solo-liquid) and
[standalone master](https://peecos.github.io/agent-vm-pios-solo-liquid/) are live.
GitHub Pages returned HTTP 200 with bytes identical to the committed master.
Milestone 1 is complete. This is a blueprint/Skill release; no runtime or image
acceptance is inferred. Milestone 2 is the next implementation work.

## Independent implementation-readiness audit — December 6, 2026

A fresh separate agent, Turing, reviewed published baseline
`5ed2d43a1a428b74060ae63efa254d660fc8ddec` independently of the author and
publication reviewer. Verdict: ready to begin engineering; no executable combined
provisioning recipe or transferable runtime exists yet. The
[findings and entry plan](docs/implementation-readiness.md) distinguish engineering
choices, consequential owner decisions and later release evidence.

Before implementing the handoff, its existing one-writer requirement is clarified:
quiesce setup mutations and record exclusive native responsibility before the
first native mutating proof. Record acceptance before retiring setup access;
interruption requires reconciliation before either actor writes again. The
combined master and Skill apply this ordering when consulting pinned instructions.
This corrects an ambiguous sequence; it adds no runtime or new approval gate.

Core source/contract selection, actor/session access and dependency qualification
are explicit milestone-2 prerequisites. Milestone exits and ownership are unchanged.
Milestones 0–1 remain complete; milestone 2 remains planned; milestones 3–5 remain
ahead. No roadmap progress: no runtime exit condition has passed in this audit.

## Fresh combined VM selected — December 6, 2026

Valto explicitly selected a fresh new combined VM. The existing Agent VM is the
build workspace only. Prepare a separate clean instance with the complete Agent
VM package and native PIOS package, distinct runtime identities/configuration and
storage, then qualify its owner surfaces and governed first use.

The Prifina default governs cloud identity and billing; current account, project
and billing verification must precede new resource creation. The first account
preflight encountered Google reauthentication-required errors on both authorized
execution machines. The cloud lane waits for renewed owner sign-in; prepare the
exact fresh-instance configuration and installation inputs meanwhile. No VM was
created, and no runtime acceptance is inferred from this preparation.

### First-instance platform qualification

Google sign-in was renewed by the owner; the selected Prifina organization and
open billing account now verify. The current Chrome Remote Desktop package needs
a library newer than Ubuntu 24.04 supplies. Qualify the fresh instance on the
official Ubuntu 26.04 LTS x86-64 image rather than shipping an unqualified older
remote-desktop package. The earlier 24.04 value remains an inherited reference,
not a required operating system. Full workspace acceptance and milestone exits
are unchanged.


## First fresh VM created — December 6, 2026

The owner renewed Google sign-in. A separate project and clean Ubuntu 26.04 LTS
VM were created under verified Prifina identity and billing, with separate
workspace/PIOS data disks, private IAP administration and a project alert budget.
The full workspace package installation passed, including current Chrome Remote
Desktop, Codex CLI, Herdr/Ovis build and isolated Playwright Chromium. The pinned
Core primitives passed all 12 selected tests on the fresh guest.

The [development recipe](docs/first-development-instance.md) records the exact
actor and service arrangement. The independent implementation reviewer identified
cookie-host isolation, listener binding and publication symlink confinement;
the corrected configuration passed source-boundary review and installed checks.
An empty upstream Core and native Builder instructions do not establish governed
intake, model authentication, native handoff or personal-data readiness.

The authentication blocker is resolved and the first instance now exists.
Milestone 2 remains current; its complete runtime exit is not passed. Milestones
0–1 remain complete and 3–5 remain planned. No milestone exit or sequencing changed.


### Installed-instance verification

All 44 installed-workspace/empty-Core checks passed before and after a real
guest reboot. The 17-file restart checkpoint was unchanged, including workspace
output, native instructions, Core bootstrap records and development keys.
An isolated restore on a different owner VM passed Core health and all 14
Core-service file hashes. Separate frontend hostnames passed browser cookie
isolation; all application listeners bound loopback; unauthenticated, invalid-token,
wrong-host, cross-user and publication-escape probes were denied as intended.

These checks do not include a paid model invocation, an owner-visible desktop
session, mobile pairing, configured remote sync, governed personal-information
intake or native acceptance. The installer is left quiescent awaiting selected
agent authentication and continued milestone-2 qualification. Milestone 2 stays
current; no golden-image readiness or production key custody is claimed.

## Owner browser entry selected — December 7, 2026

The owner selects his personal Tailscale network for initial browser access and
a later transfer to another user. The initial private browser route serves the
workspace; native PIOS retains its independent hostname, authentication and
responsibility. The [access and transfer procedure](docs/private-browser-and-transfer.md)
keeps network enrollment, application credentials, native handoff and cloud
ownership distinct. Later transfer is planned, not activated by this request.

Current cloud administration requires renewed owner Google sign-in. Access setup
is prepared, but Tailscale enrollment, HTTPS and owner browser use remain
unverified. This replaces model sign-in as the immediate milestone-2 action;
no milestone exit or product scope changes. No roadmap progress: milestones 0–1
remain complete, 2 current, and 3–5 planned.

### Private browser preparation — December 7, 2026

The owner renewed cloud authentication; IAP administration works again. The
fresh guest now has Tailscale 1.106.4 and a bounded workspace browser-entry
preparation. Independent review passed after per-start firewall restoration,
protected receipt setup and explicit treatment of userspace protocol endpoints.
Twelve isolated IPv4/IPv6 packet checks and twelve installed boundary checks
passed. Native authentication/host separation and pending handoff are preserved.

Cloud sign-in is no longer the named blocker. The next action is owner enrollment
of this fresh node into the selected personal tailnet, followed by exact node
policy/endpoint inventory and private Serve/Ovis qualification. No owner browser
session is accepted yet. Milestones 0–1 remain complete, 2 current and 3–5 planned;
no milestone exit or sequencing changed. The guarded preparation is in
`deploy/ubuntu/prepare_private_browser.py`, with an isolated verifier beside it.

### Private HTTPS workspace entry qualified — December 7, 2026

The owner completed personal Tailscale enrollment. The actual node identity,
effective policy, userspace protocol endpoints and guest restrictions were checked.
The private workspace route now uses a dedicated loopback frontend, exact HTTPS
hostname and injected owner identity, plus independent Ovis authentication. IAP
recovery and the separate native PIOS entry remain available. Public Funnel is off.

An independent agent passed the corrected activation/rollback package. A separate
owner device validated the certificate and HTTPS route; all 11 authentication,
secure-cookie, session, WebSocket, origin and native-host isolation checks passed.
SSH and internal application ports were unreachable over the tailnet. Taildrop
and Taildrive probes were refused; protocol endpoints are documented separately
from host firewall coverage. Automatic daemon update application is disabled for
bounded version qualification.

The private HTTPS setup blocker is resolved. An actual Chrome window opened the
workspace address; the owner's authenticated browser session remains pending
short-lived Ovis device pairing. Do not equate synthetic authentication checks
with owner-confirmed use. The setup agent remains quiescent with native acceptance
pending. CLI authentication, governed Core use, the remaining workspace surfaces,
shared load and accepted-state recovery still belong to milestone 2.

Milestones 0–1 remain complete, 2 current, and 3–5 planned. No milestone exit,
sequencing or product scope changed. The next action is owner browser pairing,
followed by selected CLI sign-in. User transfer remains a later operation.

### Position continuity added to native handoff — December 7, 2026

Owner selects persistent agent positions and existing Update/History context for
this first reference. Milestone 2's handoff now explicitly preserves position,
assignment, execution and work identities separately, consults current work beyond
known History coverage, and distinguishes published from acknowledged updates.
One selected native position is defined/bound/qualified during actual handoff;
missing position IDs remain pending until deliberate adoption under PIOS System
governance. Workspace identity remains separate; no global registry is required.

Prepare the exact upstream Liquid foundation, bootstrap instructions and factual
current continuity inventory on this VM. Installing those files does not establish
agent identity, model execution, effective access, context loading or native
acceptance. Multi-machine continuity belongs to milestone 4 when selected; image
milestone 3 must exclude adopted owner position/assignment identities and History.

Milestones 0–1 complete, 2 current, 3–5 planned. No roadmap progress: native
acceptance and the named runtime blockers remain open. The existing browser and
CLI first-use work continues; this owner-selected contract revision adds no general
identity-adoption gate to unrelated workspace work.

## Shared AgentMail selected — December 7, 2026

The owner accepts the assessed optional shared-inbox model for this reference.
Within milestone 2, implement one workspace mail connector with protected
inbox-scoped custody, on-demand CLI access, agent attribution, stable conversation
and operation references, normal reply threading and recoverable pending state.
Use existing History/context and preserve the independent native PIOS boundary.
Automatic replies, background agent execution and public mail webhooks remain
unselected. No unrequested test or other mail is sent.

Qualification covers private credential binding, read connectivity, synthetic
delivery/recovery/refusal checks and one separate-agent review before activation.
Real Gmail/send acceptance follows an explicitly requested message; capability
installation is not proof of delivered mail or model runtime acceptance. Images
exclude mail credentials, bindings, histories and pending outboxes.

This is an owner-selected optional milestone-2 capability, not a default
requirement for every combined instance. Milestones 0–1 remain complete, 2
current and 3–5 planned; the other runtime exits remain unchanged.

### Shared email connector installed — December 8, 2026

The owner-selected shared inbox now has a dedicated workspace connector and
on-demand CLI on the first reference. Inbox-scoped custody, provider read access,
workspace/native secret refusal, native socket denial, common CLI skill discovery,
private ledger integrity and service restart passed. Native phase and handoff
remain unchanged. A separate agent passed the corrected integration; 15 synthetic
tests include concurrency, ambiguous sends and restoration of an older draft.

This adds the selected workspace email interface. Actual model use, specific
message delivery/Gmail grouping and automatic replies are not established; no
email was sent during setup. Provider acceptance, owner acknowledgement and
canonical PIOS intake remain separate. Full milestone-2 runtime acceptance is
still open; milestones 0–1 are complete and 3–5 planned. Next complete selected
CLI authentication and native Builder/governed Core qualification. The first
owner-requested email can separately qualify actual sending and Gmail behavior.

## Standalone workspace source and agent identity alignment — December 8, 2026


The owner selects a separate `peecos/agent-vm-starter` public master for the
independently useful workspace. It supports PIOS absent or remote. This combined
profile will pin that complete source and the selected Solo Liquid foundation;
it does not maintain another workspace master. The December 8 PIOS persistent-agent
model informs demand-driven creation, distinct adoption/operation/runtime states,
source-linked History and owner transfer. No predefined personal roster is adopted.

This is source alignment within milestone 2's identity and native-handoff work.
Update the generic masters/Skills and templates, review one complete package,
then apply a versioned guidance upgrade to the selected reference instance.
The existing runtime development PR retains its independent acceptance boundary.
Milestones 0–1 remain complete, 2 current in the development track, and 3–5 planned.
Documentation publication and installed guidance do not pass runtime/image exits.

## Additional workspace models and Google media/search — December 8, 2026

The owner selects current existing Azure model alternatives and on-demand Google video, alternative image generation and Google-grounded search for the first reference. These are workspace tools within milestone2; they do not activate another agent, native Core access or automatic email replies. Verify provider-specific billing and protected credentials before live qualification; prepared tools remain distinct from accepted capabilities. Ownership handoff explicitly replaces the initial owner tailnet with the recipient’s own enrollment. Milestones0–1 remain complete,2 current,3–5 planned.

### Selected workspace model tools qualified — December 8, 2026

The first reference now has nine compatible deployed Azure text choices while retaining its existing default, key custody, assistant identity and native session. One bounded Azure Flare image request passed and its PNG was inspected. The optional Google video/image/grounded-search tools are installed with CLI guidance and pass offline/schema and synthetic response tests; they remain inactive pending provider-specific billing and scoped credential verification. A separate reviewer passed the corrected media output and synchronous response handling. Target acceptance corrected a non-secret config location without broadening the private system directory's permissions.

This advances the owner-selected workspace-provider portion of milestone 2; it does not pass the complete combined-runtime exit. Local Core integration/native Builder handoff, remaining workspace surfaces and recovery qualification remain. The later recipient-tailnet transfer is documented and not performed. Stages 0–1 complete, 2 current, 3 golden image, 4 independent evolution and 5 growth/economics remain planned.

## Enable selected email replies and Google tools — December 8, 2026

The owner now explicitly selects automatic replies for the existing assistant and activation of the prepared Google media/search tools, plus an available general-purpose Sol model on the existing Azure route. This supersedes the prior unselected automatic-reply state for the first reference only. Keep the existing recipient restriction, authenticated sender checks, durable operation IDs, reply-loop suppression and one-writer agent-session responsibility. Verify Google project/payer and service-specific prerequisites; no personal-account fallback or implicit prepaid-credit purchase. Qualify the complete communication/credential milestone with a separate agent before activation. Stages0–1 complete,2current,3–5remain; native handoff and later ownership/tailnet transfer remain separate.

### Authenticated email enabled; Google credential prepared — December 8, 2026

The first reference now has an active bounded email reply timer using the installed Codex CLI, the existing Personal Assistant position/assignment and separate sender/thread conversations. Provider-authenticated approved correspondents, attributed original-thread replies, durable delivery operations, conservative recovery and a tool-free email model surface passed 29 synthetic boundary tests plus independent review. An actual GPT-6.1 Sol CLI turn passed with no tool calls; installation acceptance corrected traversal on the two non-secret program directories. The browser default is also GPT-6.1 Sol with medium reasoning on the existing Azure key, preserving its exact conversation. The updated coordinated-runtime profile passes the official PIOS schema. No unsolicited setup mail was sent; real email delivery and Gmail behavior await the first eligible correspondent message.

Google APIs and a dedicated service-account-bound, API-restricted credential are configured under the verified Prifina project/payer. Protected custody and authenticated model discovery passed, including the selected search/image/video models; native PIOS cannot read either provider credential or use the mailbox socket. Google inference remains disabled because the Gemini-specific plan/status and any required Prepay balance have not been observed. An open Cloud billing account and a successful metadata request do not prove that readiness. No purchase, terms change or Google inference occurred.

This advances selected workspace communication and removes the Google credential/API blocker inside milestone 2. Its remaining Google action is the existing-project AI Studio readiness readout, then activation/live qualification under the already selected authority. Complete combined-runtime acceptance still requires governed local Core integration, native Builder handoff, remaining workspace surfaces and recovery. Stages 0–1 complete; 2 current; 3 golden image, 4 independent evolution and 5 growth/economics remain. Scope change: the owner explicitly selected standing email replies and Google activation; no other stage exit or sequencing changed.

### Google readiness verification clarified before execution

Independent policy review confirmed that the owner-selected activation and verified Prifina billing destination permit one bounded paid-only synthetic media request. The earlier UI-only prerequisite was an assessment choice, not an owner requirement. Readiness may now be established directly with one reviewed 1K image request, with no purchase, billing change, retry or free-tier fallback. A successful result permits the separately selected search/video qualification; an actual provider failure is retained under its original operation. The native scope and all stage exits remain unchanged.

### Google image, grounded search and video activated and qualified

The paid-only 1K image proof succeeded on the verified Prifina project/key, establishing operational readiness without a billing change or UI prerequisite. The two other owner-selected capability proofs then passed: Google search returned real search-result evidence and URL citations, and video produced a decoded H264 1280×720 three-second stream. Google is enabled for on-demand use by the existing workspace CLI assistant. Native credential/mail boundaries passed and the isolated automatic email runtime remains text-only. The plan label and credit balance are not inferred from successful requests.

Both owner-selected communication/provider exits have advanced inside milestone 2: email timer active with real CLI proof (first actual owner mail/Gmail acceptance still pending), and all three Google capabilities live-qualified. The full roadmap remains 0–1 complete, 2 current, 3 golden image, 4 independent evolution and 5 growth/economics remaining. Next combined-runtime action is governed local Core qualification and native Builder handoff. No owner decision blocks the selected email/Google activation.

## Dedicated product site — December 8, 2026

Owner-promoted publication milestone, complete: a dedicated GitHub Pages product
site under the peecos umbrella with canonical master/source authority preserved.
Agent VM Starter uses the nickname Staff in a Box. Exit: reviewed static site,
useful product/source/master links, mobile/no-JavaScript checks and verified live
publication. Runtime acceptance, agent activation and image exits stay unchanged.

The dedicated product site passed live desktop/mobile browser checks and exact
landing, asset, license and canonical-master readback on December 8, 2026.
All 95 existing master fragments and 24 landing anchors passed the combined
six-site browser check; the independent audit's three findings were corrected.
The GitHub organization catalog and repository website links provide discovery.
The peecos.org Products directory is merged in its source; the existing Lovable
Publish changes step and live umbrella verification remain open. This dedicated
site completion does not close a roadmap exit that requires peecos.org publication.

## PAL alignment — December 12, 2026

Owner-selected source and continuity milestone: consume the portable Pal model,
explicit definition loading, persistent threads and concurrent scoped assignments.
Update generic masters/Skills and reusable blueprints, preserve legacy identities
through a versioned mapping, and refresh downstream pins deliberately. The combined
reference may qualify an additive mapping of its existing assistant; this does not
activate another Pal or native Core/Builder authority. Existing runtime/image exits
remain unchanged. Source publication and actual runtime qualification are recorded
separately. No fixed roster or new general-purpose PAL service is required.
