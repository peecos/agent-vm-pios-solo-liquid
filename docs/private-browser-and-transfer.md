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
3. Preserve a hash-checked copy of the workspace Caddy configuration. Add only
   the verified tailnet DNS hostname beside `agent-pios.localhost` in its host
   allowlist. Keep loopback binding, the workspace runtime user, backend 4280 and
   wrong-host rejection. Validate before replacing or restarting this frontend.
   Keep the native PIOS frontend and its credentials separate.
4. Inspect current Serve configuration before changing it. On a fresh node with
   no existing routes, configure private HTTPS proxying to the workspace frontend:

   ```sh
   sudo tailscale serve --bg --https=443 http://127.0.0.1:4180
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
   file or History. No native credential enters the workspace, even for a test.
6. Verify HTTPS and login from an authorized tailnet device, rejected anonymous
   and synthetic invalid API/WebSocket authentication, authenticated Ovis behavior,
   wrong-host rejection at Caddy and through Serve, cross-origin protection, and
   continued loopback-only application listeners. Confirm proxy/forwarded headers
   do not bypass Ovis authentication. Check
   that public Funnel is off. Preserve native isolation and independent IAP access.
   A headless browser check does not prove owner-visible use or native acceptance.

The direct route opens the general workspace first. Native PIOS remains reachable
through its documented independent administrative/forwarded entry until a separate
private hostname and credential route is qualified. Do not publish native access
under the workspace hostname at another path or port: cookies are scoped by host,
not port. Open native PIOS on the owner's own device, not a workspace browser.

Rollback removes only the new node's workspace HTTPS route and restores the exact
previous workspace frontend configuration. Keep IAP available. Do not reset other
services' Serve routes or other machines' enrollment. Browser rollback does not
remove Tailscale membership. If node identity or network qualification fails,
disable and remove only this fresh enrollment using the verified independent IAP
channel; revoke its node registration and confirm no residual access. Preserve
all prior runtime state and other machines' identities.

## Later access delegation or owner transfer

Select which operation is intended: temporary access, a new operator, or complete
owner transfer. Record the recipient's identity, intended data scope and recovery
responsibility before changing any account. Network access alone does not transfer
PIOS information authority, model subscriptions, cloud ownership or billing.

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
