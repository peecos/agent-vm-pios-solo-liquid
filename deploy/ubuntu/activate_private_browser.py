#!/usr/bin/env python3
"""Activate the enrolled owner's private workspace HTTPS entry; native stays separate."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time
import urllib.request
import urllib.error


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def status(port, host, user=None, token=None):
    headers = {"Host": host}
    if user is not None:
        headers["Tailscale-User-Login"] = user
    if token is not None:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(f"http://127.0.0.1:{port}/api/session", headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--owner-login", required=True)
    args = parser.parse_args()
    assert os.geteuid() == 0
    assert re.fullmatch(r"[A-Za-z0-9_.+@-]+", args.owner_login)
    state = Path("/var/lib/pios-combined")
    assert (state/"phase").read_text().strip() == "setup-quiescent-awaiting-native"
    prep = state/"browser-access"
    assert json.loads((prep/"installed-boundary-test.json").read_text())["passed"] == 12
    assert not (prep/"https-activation.json").exists(), "Already activated: reconcile current state"
    node = json.loads(run("tailscale", "status", "--json"))
    assert node["BackendState"] == "Running"
    me = node["Self"]
    assert node["User"][str(me["UserID"])]["LoginName"] == args.owner_login
    hostname = me["DNSName"].rstrip(".")
    assert re.fullmatch(r"[a-z0-9-]+\.[a-z0-9-]+\.ts\.net", hostname)
    prefs = json.loads(run("tailscale", "debug", "prefs"))
    assert not any(prefs.get(k) for k in ["RunSSH", "RunWebClient", "RemoteConfig", "DriveShares", "RouteAll", "CorpDNS", "AdvertiseRoutes", "AdvertiseTags", "ExitNodeID"])
    assert json.loads(run("tailscale", "serve", "status", "--json")) == {}, "Existing Serve configuration: reconcile first"
    run("nft", "list", "table", "inet", "combined_tailnet_boundary")
    current = Path("/etc/caddy/agent.Caddyfile")
    original = current.read_bytes()
    assert "@allowed host agent-pios.localhost" in original.decode()
    backup = prep/"agent.Caddyfile.before-https"
    assert not backup.exists(), "Prior activation attempt: reconcile its backup first"
    backup.write_bytes(original)
    backup.chmod(0o600)
    candidate = prep/"agent.Caddyfile.candidate"
    candidate.write_text("""{
 admin off
 auto_https off
}
http://:4180 {
 bind 127.0.0.1
 @local host agent-pios.localhost
 handle @local {
  reverse_proxy 127.0.0.1:4280
 }
 handle {
  respond "Unknown host" 421
 }
}
http://:4182 {
 bind 127.0.0.1
 @owner {
  host HOSTNAME
  header Tailscale-User-Login OWNER
 }
 handle @owner {
  reverse_proxy 127.0.0.1:4280 {
   header_up X-Forwarded-Proto https
   header_up X-Forwarded-Host HOSTNAME
   header_up X-Forwarded-For {http.request.header.X-Forwarded-For}
  }
 }
 @tailnet host HOSTNAME
 handle @tailnet {
  respond "Owner Tailscale identity required" 403
 }
 handle {
  respond "Unknown host" 421
 }
}
""".replace("HOSTNAME", hostname).replace("OWNER", args.owner_login))
    run("caddy", "validate", "--config", str(candidate), "--adapter", "caddyfile")
    try:
        current.write_bytes(candidate.read_bytes());current.chmod(0o644)
        run("systemctl", "restart", "combined-entry-agent")
        for attempt in range(50):
            try:
                assert status(4180, "agent-pios.localhost") in (401,403)
                break
            except urllib.error.URLError:
                if attempt == 49:
                    raise
                time.sleep(0.1)
        assert status(4182, hostname) == 403
        assert status(4182, hostname, "other-user@example.invalid") == 403
        assert status(4182, hostname, args.owner_login) == 401
        workspace_token = next(line.split("=",1)[1] for line in Path("/etc/pios-combined/agent.env").read_text().splitlines() if line.startswith("OVIS_TOKEN="))
        assert status(4182, hostname, args.owner_login, workspace_token) == 200
        assert status(4180, "wrong.invalid") == 421
        assert status(4182, "agent-pios.localhost", args.owner_login) == 421
        assert status(4182, "native-pios.localhost", args.owner_login) == 421
        assert status(4181, "native-pios.localhost") in (401,403)
        # Serve only; never invoke Funnel or approve bundled grants.
        result = subprocess.run(["tailscale","serve","--bg","--https=443","http://127.0.0.1:4182"],text=True,capture_output=True,timeout=30)
        assert result.returncode == 0, result.stderr
        serve = json.loads(run("tailscale","serve","status","--json"))
        assert not serve.get("AllowFunnel"), "Unexpected public Funnel configuration"
        assert serve["TCP"]["443"]["HTTPS"] is True
        assert serve["Web"][hostname+":443"]["Handlers"]["/"]["Proxy"] == "http://127.0.0.1:4182"
    except BaseException as activation_error:
        # Restore the frontend independently: removing port 4182 first closes
        # the private app route even if Serve cleanup subsequently times out.
        rollback_errors = []
        try:
            current.write_bytes(original);current.chmod(0o644)
            subprocess.run(["systemctl","restart","combined-entry-agent"],check=True,timeout=15,capture_output=True)
        except BaseException as error:
            rollback_errors.append("frontend restoration: " + str(error))
        try:
            subprocess.run(["tailscale","serve","--https=443","off"],check=True,capture_output=True,timeout=15)
            remaining = json.loads(run("tailscale","serve","status","--json"))
            if "443" in remaining.get("TCP", {}):
                rollback_errors.append("Serve port 443 remains configured")
        except BaseException as error:
            rollback_errors.append("Serve cleanup: " + str(error))
        try:
            if current.read_bytes() != original:
                rollback_errors.append("frontend bytes differ from backup")
            if status(4180, "agent-pios.localhost") not in (401,403):
                rollback_errors.append("original workspace entry not healthy")
        except BaseException as error:
            rollback_errors.append("frontend verification: " + str(error))
        rollback = {"activation_error":str(activation_error),"rollback_complete":not rollback_errors,"rollback_errors":rollback_errors}
        (prep/"https-activation-rollback.json").write_text(json.dumps(rollback,indent=2)+"\n")
        if rollback_errors:
            raise RuntimeError("Activation failed with incomplete rollback; inspect https-activation-rollback.json") from activation_error
        raise
    result = {"state":"private-https-configured-awaiting-client-qualification", "url":"https://"+hostname+"/", "owner_login":args.owner_login, "native_entry":"unchanged; separate IAP hostname", "funnel":False, "previous_config_sha256":hashlib.sha256(original).hexdigest(), "current_config_sha256":hashlib.sha256(current.read_bytes()).hexdigest(), "serve":serve}
    (prep/"https-activation.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))

if __name__ == "__main__":
    main()
