# First development instance

This recipe prepares a fresh GCP Ubuntu 26.04 LTS x86-64 host with the full
workspace packages and an empty, separately owned PIOS Core. It is a development
recipe, not a transferable accepted runtime or golden image. The source scripts
under `deploy/` are Apache-2.0; documentation retains CC BY 4.0.

## What the recipe installs

- XFCE, Chrome and Chrome Remote Desktop; remote-desktop enrollment is separate.
- Herdr 0.9.5 and separate Ovis 0.5.15 services for workspace and native PIOS.
- Codex CLI 0.174.0 without inherited login. Claude Code CLI remains recommended;
  other capable agents remain eligible. Neither model route is accepted merely
  because a CLI starts.
- Python, Node/npm, Git, build tools, Playwright 1.65.3 with isolated Chromium,
  selected-folder sync tooling, and private Caddy publication.
- Pinned public Core source `b364da88c5848961fb3678c78a04d5a6fdca139f`,
  empty Core initialization, native Builder instructions and exact foundations.

Exact OS, package inventory, downloaded-artifact hashes and test receipts belong
to each private instance record. Apt packages and current Chrome are resolved at
installation and recorded afterward; this is not yet a fully locked image build.

## Identity and storage

| Actor | Home / responsibility | Entry |
| --- | --- | --- |
| Owner administrator | OS Login identity, host administration and recovery | Google IAP SSH |
| Workspace | `agent`, `/srv/agent/home` | Herdr; Ovis on loopback 4180 |
| Native Builder | `pios`, `/srv/pios/home/Builder` | Separate Herdr; Ovis on loopback 4181 |
| Core custodian | Non-login `pios-core`, `/srv/pios/core-service` | Owner administration; no general agent access |

Workspace and PIOS homes are mode 0700. Neither agent receives sudo, a cloud
service account, or the other's session credentials. Host administrators retain
access to all scopes. Separate disks enable later movement, but do not remove
the shared host's root, kernel and failure domain.

The empty Core uses upstream **development file keys**. This is not production
key custody or personal-data activation. Its synthetic harness is not a general
Core API; a governed cross-identity adapter and its actual acceptance remain
required. Do not replace that boundary with raw writes to the PIOS disk.

## Execution sequence

1. Verify current owner authorization, cloud identity, organization and billing.
   Record current regional pricing and an alert budget; alerts are not a cap.
2. Create a new custom VPC with TCP 22 allowed only from IAP, a Shielded VM with
   OS Login and no service account, and blank `workspace` / `pios` disks.
   Preserve all disks on VM deletion. Set the explicit metadata marker
   `pios-combined-instance=fresh-v1` only on this new host.
3. Transfer and hash-check `deploy/ubuntu/first_instance.py`. Run it as the
   administrator with `--owner-id` and `--owner-slug`. It refuses existing
   installation state or disk signatures. On failure inspect its phase and
   actual changes; **never replay the whole script** against initialized disks.
4. Install this exact specification tree at `/opt/pios-combined/spec`, then run
   `configure_instance.py` with the same owner binding after independent
   boundary review. The native Builder's reference files retain source pins.
5. Test services, denied cross-identity access, browser/tool execution, publication,
   restart and separate storage. Record installed/configured/authorized/reachable/
   accepted independently.
6. The owner selects and signs into each CLI scope and pairs desktop/mobile
   surfaces. Qualify governed PIOS intake, then follow the exclusive native
   proof and handoff contract. Setup must become quiescent before native mutation.
   Authentication alone does not transfer responsibility.

## Private owner access

Use the actual project and zone from the private instance record:

```sh
gcloud compute ssh INSTANCE --project=PROJECT --zone=ZONE \
  --account=OWNER_ACCOUNT --tunnel-through-iap
sudo -iu agent
herdr
```

From the owner administrator shell, `sudo -iu pios` opens the independent PIOS
scope; `cd ~/Builder && codex` starts its selected CLI. Authenticate inside that
scope. No token or password belongs in the repository or a chat message.

For browser access, use IAP SSH forwarding of loopback ports 4180 and 4181.
Open the workspace at `http://agent-pios.localhost:4180` and native PIOS at
`http://native-pios.localhost:4181`. These distinct hostnames keep browser
cookies separate; wrong-host requests are refused before Ovis. Use the native
entry from the owner’s own device/browser, never a workspace-owned desktop or
profile. Do not forward the internal backend ports 4280/4281.

Each Ovis service has a different token in its root-only file beneath
`/etc/pios-combined`. Retrieve it only through the owner's administrative
session, never via shared workspace state. No public application route is
enabled by this recipe. Publication is limited to the workspace's `Published`
directory on loopback 8080. Its Caddy process runs in a minimal filesystem jail;
links cannot reach host home directories or host process files.

For optional direct private HTTPS access, follow the
[Tailscale browser entry and later transfer procedure](private-browser-and-transfer.md).
That procedure still requires fresh instance enrollment and actual qualification;
a documented route is not an active browser address.

## Recovery and current limits

Keep the three disks and private instance records. Reconcile partial installation
before continuing; there is no automatic destructive rollback. Back up Core
data, its separately protected keys, PIOS working/pending state and workspace
state with their declared identities and ownership. Preserve a quiescent
checkpoint and verify hashes in an isolated restore before source disposal.

A reboot is shared by both packages. Herdr service restart does not by itself
prove that a model session resumed correctly; verify native CLI session identity
and pending work independently. No autonomous agent schedule, automatic software
upgrade job, native acceptance or golden-image readiness is asserted.


## Recorded first-instance evidence

December 6, 2026: the fresh Ubuntu 26.04 host passed installation, 12 upstream
Core primitive tests and 44 installed-workspace/empty-Core checks both before
and after reboot. The reboot preserved 17 selected files. An isolated empty-Core
restore on a separate owner VM passed health and 14 exact file hashes.
Independent source-boundary review passed after cookie-host, listener and
publication-confinement corrections.

Installed versions: Herdr 0.9.5, Ovis 0.5.15 at its pinned source revision,
Bun 1.4.5, Codex CLI 0.174.0, Python 3.14.3, Node 22.22.1, Playwright 1.65.3,
Chromium headless shell 159.0.8154.6, Chrome 158.0.8127.107,
Chrome Remote Desktop 159.0.8154.7, XFCE 4.20.1, Syncthing 1.29.5 and Caddy 2.6.2.
These are installed-component results; model use, desktop/mobile pairing,
selected-folder sync, governed Core integration, native handoff and recovery
of accepted owner information remain pending.

## Optional shared email qualification — December 8, 2026

The first reference has the [shared email addon](shared-agentmail.md) installed.
Its on-demand CLI, protected dedicated credential, own-inbox read connectivity,
workspace/native isolation and restart checks passed after independent review.
The shared skill is discoverable under both CLI skill conventions. Fifteen
synthetic tests passed; no actual model session, email delivery or Gmail rendering
is claimed. Automatic replies are off and the native handoff checkpoint is
unchanged. Inbox addresses, key identifiers, account/custody and live verification
receipts remain in private instance records rather than this public recipe.
