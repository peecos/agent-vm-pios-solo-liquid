# Deployment profiles

Status: design contract v0.1; no runtime profile has passed acceptance.

| Profile | Placement | Required behavior |
| --- | --- | --- |
| combined | One host OS; full workspace and PIOS runtime have separate identities, configuration, state and lifecycles | Complete workspace contract plus selected Liquid first-use contract and shared-host acceptance |
| agent-only | Workspace on its own host; PIOS absent or remote | Complete workspace remains useful; any PIOS connection uses scoped contracts |
| pios-only | PIOS package on its own host | Upstream selected Solo Liquid baseline; no workspace desktop requirement |
| split | Workspace and PIOS on separate hosts | Same package contracts and governed connection, with actual destination dependencies and trust |

The initial combined reference uses managed services and/or rootless containers
under distinct non-root identities. The implementation chooses and records its
mechanism. Separate pane names or prompt files under one unrestricted identity
are not isolation. Ordinary agents receive no implicit host sudo, shared rootful
container control or unrestricted access to the other package's state.

Host administration belongs to the human owner and any explicit bounded delegate.
Do not imply privacy against privileged host administration. A common host shares
OS reboot, failure and resource pressure. Reserve PIOS headroom, bound heavy
workspace tasks and storage growth, and test real contention. A container or
service definition is not proof of effective CPU/memory/disk limits.

A nested VM is an advanced profile only if a chosen guest OS/kernel or appliance
requires it. It needs its own provider/platform, boot, networking, image and
recovery proof. It is not the normal combined architecture and does not remove
the outer host from the failure/administration boundary.

## Native versus consumer behavior

PIOS Core and its native ingestion, processing, indexing, retrieval, knowledge,
History, governance, connectors and operational agents belong to the PIOS package
as selected through use. Independent assistants, development, public applications
and general workflows belong to the workspace. Software brand and physical
location do not decide membership. Device-native PIOS remains on its devices.

The workspace uses a governed PIOS endpoint locally or remotely. No routine direct
canonical-database access, unrestricted PIOS data mount or shared privileged
credential is part of the connection. Maintain one accepted Core identity and
source authority; workspace copies, private indexes and project files keep their
own declared treatment until information adoption is explicit.

## Independent evolution and separation

Pin both package recipes independently. Record compatible connection/contract
versions, pending work and ownership. For a move to split placement: checkpoint,
quiesce the affected writer, preserve/export accepted state and protected recovery
material, reconstruct the destination, rebind identity/trust/grants as appropriate,
verify accepted operations, then switch responsibility and retire the old writer.
A new URL alone does not prove the move. Preserve originals and rollback records;
never create a second active Core or replay interrupted consequential work.

## Independent workspace source

The [standalone Agent VM Starter](https://github.com/peecos/agent-vm-starter) owns the complete workspace contract. Its source is pinned here. Agent-only deployments remain useful with PIOS absent or remote; connecting an external PIOS does not bootstrap or take over that instance. Combined and split deployments retain separate package identities, settings, accepted scope and authority.
