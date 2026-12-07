#!/usr/bin/env python3
"""Prepare the fresh combined instance for browser-only Tailscale enrollment.

Does not enroll, configure Serve, change Ovis credentials or initialize PIOS.
Requires root and an installed Tailscale daemon in NeedsLogin state. Keeps IAP.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess

RULES = """add table inet combined_tailnet_boundary
flush table inet combined_tailnet_boundary
table inet combined_tailnet_boundary {
 chain incoming {
  type filter hook input priority -50; policy accept;
  iifname "tailscale0" tcp dport 443 counter accept
  iifname "tailscale0" counter drop
 }
 chain outgoing {
  type filter hook output priority -50; policy accept;
  oifname "tailscale0" ct state established,related counter accept
  oifname "tailscale0" counter drop
 }
 chain forwarded {
  type filter hook forward priority -50; policy accept;
  iifname "tailscale0" counter drop
  oifname "tailscale0" counter drop
 }
}
"""
UNIT = """[Unit]
Description=Combined VM browser-only tailnet boundary
Before=tailscaled.service
After=network-pre.target
[Service]
Type=oneshot
ExecStartPre=/usr/sbin/nft --check -f /etc/pios-combined/tailnet-boundary.nft
ExecStart=/usr/sbin/nft -f /etc/pios-combined/tailnet-boundary.nft
RemainAfterExit=yes
[Install]
WantedBy=multi-user.target
"""
DROPIN = """[Unit]
Requires=combined-tailnet-boundary.service
After=combined-tailnet-boundary.service
[Service]
RuntimeDirectoryMode=0700
Environment=TS_DISABLE_TAILDROP=true
Environment=TS_DISABLE_SSH_SERVER=true
ExecStartPre=/usr/sbin/nft --check -f /etc/pios-combined/tailnet-boundary.nft
ExecStartPre=/usr/sbin/nft -f /etc/pios-combined/tailnet-boundary.nft
"""

def run(*args):
    return subprocess.check_output(args, text=True).strip()

def main():
    if os.geteuid() != 0:
        raise SystemExit("Run as the owner administrator through sudo")
    state = Path("/var/lib/pios-combined")
    status = json.loads((state / "public-status.json").read_text())
    assert status["profile"] == "combined-development"
    assert (state / "phase").read_text().strip() == "setup-quiescent-awaiting-native"
    assert json.loads(run("tailscale", "status", "--json"))["BackendState"] == "NeedsLogin"
    config = Path("/etc/pios-combined/tailnet-boundary.nft")
    unit = Path("/etc/systemd/system/combined-tailnet-boundary.service")
    dropin = Path("/etc/systemd/system/tailscaled.service.d/combined-boundary.conf")
    for path in (config, unit, dropin):
        assert not path.exists(), f"Existing {path}; reconcile before continuing"
    receipt = state / "browser-access" / "boundary-preparation.json"
    assert not receipt.exists(), "Preparation already recorded; inspect it"
    assert not receipt.parent.is_symlink(), "Receipt directory must not be a symlink"
    receipt.parent.mkdir(parents=True, exist_ok=True)
    receipt.parent.chmod(0o700)
    assert receipt.parent.stat().st_uid == 0, "Receipt directory must be root-owned"
    (receipt.parent / "boundary-preparation-started.json").write_text(json.dumps({"status": "preparing", "planned_files": [str(x) for x in (config, unit, dropin)], "rollback": "keep IAP; stop tailscaled before changing tailnet rules"}) + "\n")
    for path, content in ((config, RULES), (unit, UNIT), (dropin, DROPIN)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
        path.chmod(0o644)
    run("nft", "--check", "-f", str(config))
    run("systemctl", "daemon-reload")
    run("systemctl", "enable", "--now", "combined-tailnet-boundary.service")
    run("systemctl", "restart", "tailscaled.service")
    assert run("systemctl", "is-active", "tailscaled") == "active"
    assert (Path("/run/tailscale").stat().st_mode & 0o777) == 0o700
    for user in ("agent", "pios"):
        result = subprocess.run(["runuser", "-u", user, "--", "tailscale", "status", "--json"], capture_output=True)
        assert result.returncode != 0, f"{user} can access Tailscale LocalAPI"
    assert json.loads(run("tailscale", "status", "--json"))["BackendState"] == "NeedsLogin"
    output = {"state": "prepared-awaiting-owner-enrollment", "network": "kernel host-service ingress only HTTPS; no new kernel outbound peer connections or forwarding", "daemon_features": "Taildrop and Tailscale SSH disabled; built-in Tailscale protocol endpoints are separate from host firewall", "local_api": "root-only", "files": {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in (config, unit, dropin)}, "tailscale_version": run("tailscale", "version"), "native_handoff": "unchanged"}
    receipt.write_text(json.dumps(output, indent=2) + "\n")
    receipt.chmod(0o600)
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
