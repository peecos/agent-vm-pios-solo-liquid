# Private browser entry and later user transfer

This optional procedure extends the first development instance's workspace entry.
It does not replay the installer, initialize Core or accept the native handoff.
It is prepared guidance; an active browser address requires per-instance receipts.

## First owner access

1. Verify owner authorization, the selected personal tailnet identity, cloud
   administration and independent IAP recovery. Install Tailscale using its
   official signed package repository for the actual guest OS. Record the version
   and source. Do not copy another device's node state or authentication.
2. Before enrollment, inspect effective inbound and outbound tailnet grants,
   wildcard rules, sharing and reachable host services. Include ordinary OpenSSH,
   desktop and sync listeners: disabling Tailscale SSH does not restrict those.
   Check whether node membership would expose extra services or permit workspace
   connections to personal devices. Resolve excess reach through narrow reversible
   restrictions within the authorized scope; otherwise obtain a bounded owner
   decision. Do not assume unchanged personal-tailnet policy is sufficiently narrow.
   Enroll this instance freshly under the selected owner. Verify the actual
   tailnet, machine DNS name, identity, device approval and key-expiry status.
   Browser entry requires no exit node, subnet advertising, Tailscale SSH or
   public Funnel. Preserve existing network policies; do not widen access merely
   because a connection fails. Resolve any paid-plan decision separately.
3. Preserve a hash-checked copy of the workspace Caddy configuration. Keep the
   IAP frontend on loopback 4180 and add a separate loopback 4182 frontend for
   Serve. The new frontend requires the exact verified DNS hostname and the
   selected owner's Tailscale-User-Login header in addition to Ovis authentication.
   Do not allow the IAP localhost hostname on the Serve frontend: HTTPS SNI and
   HTTP Host can differ. Keep the workspace runtime user, backend 4280 and
   wrong-host rejection. Validate before replacement or restart. Forward HTTPS
   and the actual verified Host/client information for secure cookies and origin
   checking. Native PIOS remains on its separate frontend with separate credentials.
4. Inspect current Serve configuration before changing it. On a fresh node with
   no existing routes, configure private HTTPS proxying to the workspace frontend:

   ```sh
   sudo tailscale serve --bg --https=443 http://127.0.0.1:4182
   ```

   Confirm the installed CLI's syntax, tailnet HTTPS availability, actual request
   Host/origin behavior and certificate provisioning. Inspect onboarding consent
   for bundled Funnel permissions; do not authorize public Funnel or broader grants
   as part of HTTPS setup. Verify the resulting Serve configuration and absence
   of public access. Use the exact URL it reports.
   Do not remove host checks to accommodate an unqualified proxy configuration.
5. Keep workspace Ovis authentication required. Tailnet membership is not proof
   that the browser user is the owner. Retrieve the fresh workspace token through
   the owner's administrative channel; never put it in a URL, chat, Git, shared
   file or History. Alternatively, use the installed Ovis version's authenticated
   device-pairing flow to issue a single-use short-lived code for the owner's
   browser. Treat that code as a credential: deliver it privately, exclude it
   from repository/shared/History records, and verify the device cookie and
   actual browser connection after use. Do not expose the long-lived workspace
   token to create a convenient sign-in link. No native credential enters the
   workspace, even for a test.
6. Verify HTTPS and login from an authorized tailnet device, rejected anonymous
   and synthetic invalid API/WebSocket authentication, authenticated Ovis behavior,
   wrong-host rejection at Caddy and through Serve, cross-origin protection, and
   continued loopback-only application listeners. Confirm proxy/forwarded headers
   do not bypass Ovis authentication. Check
   that public Funnel is off. Preserve native isolation and independent IAP access.
   A headless browser check does not prove owner-visible use or native acceptance.

`deploy/ubuntu/activate_private_browser.py` applies the qualified two-listener
configuration to an already prepared, enrolled fresh node with empty Serve
configuration. It checks the enrolled owner, preserves the old configuration,
validates workspace authentication and host separation, then enables the single
HTTPS route. It must not be replayed after activation: reconcile its receipt and
current services first. The route still needs actual client TLS/authentication,
WebSocket, origin and owner-browser qualification. Record automatic-update
preferences explicitly; the reference instance keeps application of daemon updates
off until a bounded maintenance operation requalifies the installed version.

The direct route opens the general workspace first. Native PIOS remains reachable
through its documented independent administrative/forwarded entry until a separate
private hostname and credential route is qualified. Do not publish native access
under the workspace hostname at another path or port: cookies are scoped by host,
not port. Open native PIOS on the owner's own device, not a workspace browser.

Rollback restores the exact previous workspace frontend configuration and removes
only the new node's workspace HTTPS route. Attempt and verify both independently;
a Serve cleanup timeout must not skip frontend restoration, and incomplete rollback
must be reported explicitly. Keep IAP available. Do not reset other
services' Serve routes or other machines' enrollment. Browser rollback does not
remove Tailscale membership. If node identity or network qualification fails,
disable and remove only this fresh enrollment using the verified independent IAP
channel; revoke its node registration and confirm no residual access. Preserve
all prior runtime state and other machines' identities.

## Optional browser-only guest boundary

`deploy/ubuntu/prepare_private_browser.py` prepares an installed combined guest
while Tailscale is still in `NeedsLogin`. It installs one dedicated nftables table:
TCP 443 is the only incoming host service on `tailscale0`; new outbound peer
connections and forwarding on that interface are denied. Other interfaces retain
their existing rules, including IAP recovery. The script does not enroll a node,
configure Serve, change Ovis tokens or initialize PIOS.

The Tailscale daemon depends on this rule service and validates/reapplies the
rules on every daemon start. Taildrop and Tailscale SSH are disabled by daemon
settings; remote web administration remains disabled. Its LocalAPI runtime
directory is root-only, so ordinary workspace/native processes cannot use local
proxy APIs to bypass the outbound rule or change Serve. Host administrators retain
full authority. These rules cover kernel-delivered host services; they do not
filter Tailscale's own userspace peer protocol. Built-in identity-scoped diagnostic
and DNS peer endpoints remain part of the selected Tailscale network. Do not claim
that nftables alone denies them. Inspect the enrolled node's actual peer endpoints,
capabilities and feature settings before enabling the Ovis route. Verify
`RemoteConfig=false` and no Taildrive shares. Built-in authorized debug requests
can expose the daemon's own environment: never put Ovis, native or provider secrets
in `tailscaled` environment/configuration. Taildrop, remote
SSH, file shares, forwarding and public Funnel are not enabled by this profile.
The rule is a bounded browser-entry profile; a later need for
peer SSH, sync or another service requires its own explicit scope/configuration.

Run `verify_private_boundary.py` as administrator to check the packet rules in
isolated disposable IPv4/IPv6 namespaces before preparation. It verifies baseline
reachability, permitted HTTPS/response, rejected SSH and new outbound peer TCP,
loopback continuity and scoped rule reload. Then run the preparation script and
verify both non-admin identities cannot reach LocalAPI, existing browser scopes
remain intact and independent IAP works. Do not replay preparation against an
existing receipt or enrolled node; reconcile the actual state first.

Fresh enrollment uses `--accept-dns=false --accept-routes=false --ssh=false`,
with no subnet or exit-node advertisements. Confirm `RunWebClient=false` and
`RemoteConfig=false` in the actual preferences before and after enrollment;
`--webclient` is not an accepted `tailscale up` flag in the installed reference. Inspect the new node's own effective
policy and identity after enrollment; an existing peer's map is not complete
proof of its permissions. Retain the guest boundary even when the policy appears
permissive. Qualify actual Serve/Ovis behavior before claiming owner browser access.

A global firewall reload must be coordinated: stop `tailscaled` through IAP,
perform the separately scoped firewall change, restart
`combined-tailnet-boundary.service`, then start `tailscaled` and reverify the
boundary and IAP. Do not flush or replace the whole firewall with the daemon
running. This profile does not install an autonomous monitor for administrator
firewall changes; administrators retain responsibility for that operation.

Rollback or transfer first disables the affected browser route/enrollment using
IAP. Removing the browser frontend alone does not remove node membership; do not
remove the guest guard while assuming an enrolled node has no remaining access.

## Later access delegation or owner transfer

Select which operation is intended: temporary access, a new operator, or complete
owner transfer. Record the recipient's identity, intended data scope and recovery
responsibility before changing any account. Network access alone does not transfer
PIOS information authority, model subscriptions, cloud ownership or billing.

For position and context transfer, follow the [Liquid continuity contract](../foundations/pios-solo-liquid/docs/agent-identity-and-history.md).
Identify which adopted agent relationships, definitions and work may transfer, or
establish new positions for the recipient. Preserve historical authorship and
original operation IDs; do not relabel the former owner's History as the new owner's.
Network enrollment and a renamed workspace are not identity/context adoption.

For a full transfer, prepare independent administrator recovery and reconcile
native sessions, pending work and backups first. Quiesce affected writers under
the handoff contract. Replace Tailscale enrollment with the recipient's own fresh
identity, regenerate HTTPS for its actual DNS name, remove the old hostname from
the workspace allowlist, and revoke old node sharing/grants. Verify old access fails.

Rotate workspace and native Ovis credentials within their respective scopes;
revoke browser/device pairings and sessions, and terminate already-open affected
connections. Test that old sessions cannot continue or reconnect. Inventory and explicitly transfer or
revoke CLI authentication, remote desktop, sync, SSH/OS Login/IAM and relay access
as applicable. Preserve originals until the recipient's accepted recovery and
information handoff. Do not silently overwrite the Core owner binding or transfer
the former owner's personal data: those require the governed PIOS procedure.
Cloud and billing transfer need their own approved operation and verification.

Verify the new user's browser access and independent recovery before relinquishing
setup access. Verify removal of inherited administrator and recovery authority
before declaring full transfer; token rotation alone is insufficient. Golden images exclude Tailscale node state, Ovis tokens, model login
and owner information. Actual transfer is never implied by this procedure.

## Sources

Current commands must be checked against the installed version and official
[Tailscale package instructions](https://pkgs.tailscale.com/stable/),
[Serve command documentation](https://tailscale.com/kb/1242/tailscale-serve) and
[Serve access documentation](https://tailscale.com/kb/1312/serve).
The [first-instance recipe](first-development-instance.md) and
[combined handoff contract](bootstrap-and-handoff.md) retain their authority.
