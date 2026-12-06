#!/usr/bin/env python3
"""Configure installed packages without authenticating agents or committing handoff.
SPDX-License-Identifier: Apache-2.0
"""
import argparse,json,os,pathlib,pwd,re,secrets,shutil,subprocess,uuid
P=pathlib.Path;ROOT=P("/opt/pios-combined");STATE=P("/var/lib/pios-combined")
def run(*args,**kw):
 print("+",*args,flush=True);return subprocess.run(args,check=True,text=True,**kw)
def write(p,s,mode=0o644):
 p=P(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s);p.chmod(mode)
def main():
 a=argparse.ArgumentParser();a.add_argument("--owner-id",required=True);a.add_argument("--owner-slug",required=True);args=a.parse_args()
 assert os.geteuid()==0
 assert (STATE/"phase").read_text().strip()=="packages-installed"
 assert (ROOT/"spec/foundations/pios-solo-liquid/skills/pios-liquid-builder/SKILL.md").is_file()
 config=P("/etc/pios-combined");config.mkdir(mode=0o700)
 for user,home,port in (("agent","/srv/agent/home",4180),("pios","/srv/pios/home",4181)):
  for directory in ("Projects","Tasks","Results","Wiki","Shared","Published",".config/herdr",".config/gtk-3.0",".config/ovis"):
   (P(home)/directory).mkdir(parents=True,exist_ok=True)
  write(P(home)/".config/herdr/config.toml",'onboarding = false\n[theme]\nname = "catppuccin-latte"\n[update]\nversion_check = false\nmanifest_check = false\n')
  write(P(home)/".config/gtk-3.0/settings.ini","[Settings]\ngtk-theme-name=Adwaita\ngtk-application-prefer-dark-theme=false\n")
  write(P(home)/".chrome-remote-desktop-session","exec /usr/bin/dbus-run-session -- /usr/bin/startxfce4\n",0o700)
  write(P(home)/".profile",'export PLAYWRIGHT_BROWSERS_PATH=/opt/pios-combined/browsers\nexport PATH=/opt/pios-combined/browser/bin:/usr/local/bin:$PATH\n')
  write(P(home)/".config/ovis/preferences.json",json.dumps({"settings":{"theme":"light"}})+"\n",0o600)
  write(config/(user+".env"),"OVIS_STATE_DIR="+home+"/.config/ovis\nHOST=127.0.0.1\nPORT="+str(port+100)+"\nOVIS_TELEMETRY=0\nOVIS_TOKEN="+secrets.token_urlsafe(36)+"\n",0o600)
  run("chown","-R",user+":"+user,home)
  write("/etc/systemd/system/combined-"+user+".slice",f"[Unit]\nDescription=Combined {user} resource budget\n[Slice]\nCPUAccounting=yes\nMemoryAccounting=yes\nCPUQuota={'200%' if user=='agent' else '150%'}\nMemoryHigh={'6G' if user=='agent' else '4G'}\nMemoryMax={'8G' if user=='agent' else '6G'}\nTasksMax=1024\n")
  common=f"User={user}\nGroup={user}\nWorkingDirectory={home}\nEnvironment=HOME={home}\nEnvironment=PATH=/opt/pios-combined/browser/bin:/usr/local/bin:/usr/bin:/bin\nEnvironment=PLAYWRIGHT_BROWSERS_PATH=/opt/pios-combined/browsers\nUMask=0077\nNoNewPrivileges=yes\nSlice=combined-{user}.slice\nRestart=on-failure\nRestartSec=5\n"
  write("/etc/systemd/system/combined-herdr-"+user+".service","[Unit]\nDescription=Persistent "+user+" terminal sessions\nAfter=local-fs.target\nRequiresMountsFor="+home+"\n[Service]\n"+common+"ExecStart=/usr/local/bin/herdr server\n[Install]\nWantedBy=multi-user.target\n")
  write("/etc/systemd/system/combined-ovis-"+user+".service","[Unit]\nDescription=Private "+user+" Ovis entry\nAfter=combined-herdr-"+user+".service\nRequires=combined-herdr-"+user+".service\n[Service]\n"+common+"EnvironmentFile=/etc/pios-combined/"+user+".env\nExecStart=/usr/local/bin/bun /opt/pios-combined/ovis/server/index.ts\n[Install]\nWantedBy=multi-user.target\n")
  hostname="agent-pios.localhost" if user=="agent" else "native-pios.localhost"
  write("/etc/caddy/"+user+".Caddyfile",f"{{\n admin off\n auto_https off\n}}\nhttp://:{port} {{\n bind 127.0.0.1\n @allowed host {hostname}\n handle @allowed {{\n  reverse_proxy 127.0.0.1:{port+100}\n }}\n handle {{\n  respond \"Unknown host\" 421\n }}\n}}\n")
  write("/etc/systemd/system/combined-entry-"+user+".service","[Unit]\nDescription=Host-isolated "+user+" browser entry\nAfter=combined-ovis-"+user+".service\nRequires=combined-ovis-"+user+".service\n[Service]\n"+common+"ExecStart=/usr/bin/caddy run --config /etc/caddy/"+user+".Caddyfile --adapter caddyfile\n[Install]\nWantedBy=multi-user.target\n")
 # A separate core service identity owns the empty upstream Core, not either agent.
 manifest=json.loads((ROOT/"core-source/self-hosted-provisioning-manifest.example.json").read_text())
 manifest["core_instance"].update(owner_id=args.owner_id,owner_slug=args.owner_slug,env_name="combined-development")
 manifest["self_hosted"].update(core_root="/srv/pios/core-service/core",key_store_path="/srv/pios/core-service/keys")
 manifestpath=P("/srv/pios/core-service/manifest.json");write(manifestpath,json.dumps(manifest,indent=2)+"\n",0o600)
 run("chown","pios-core:pios-core",str(manifestpath))
 run("runuser","-u","pios-core","--","python3",str(ROOT/"core-source/scripts/pios_core_init.py"),"--manifest",str(manifestpath))
 builder=P("/srv/pios/home/Builder");builder.mkdir()
 write(builder/"AGENTS.md",'''# Native PIOS Builder — combined development instance
This is the native PIOS working directory, under the pios runtime identity.
Read /opt/pios-combined/spec/index.html, its docs/bootstrap-and-handoff.md,
and .agents/skills/pios-liquid-builder/SKILL.md before work.
The shared PIOS framework and exact pinned Liquid foundation govern meaning.
Core source is pinned at /opt/pios-combined/core-source. Core is under the
separate pios-core identity. Do not seek sudo, raw canonical writes, workspace
credentials or administrative access.
This new instance is a development environment with an empty Core and local
development keys. Personal-data adoption and a governed cross-identity Core
adapter are not yet enabled. Upstream synthetic harnesses are not a live API.
Check /var/lib/pios-combined/public-status.json and the owner's handoff record.
No native mutating proof is authorized until setup is quiesced, exclusive native
responsibility is recorded, and the selected Core interface is qualified.
Model login alone does not complete this handoff. After acceptance the external
installer is standby only; it may check or recover only at the owner's request.
Any capable agent may qualify; Codex CLI and Claude Code CLI are recommended.
Use ordinary CLI permission controls. No autonomous scheduler is enabled.
''')
 skill=builder/".agents/skills/pios-liquid-builder";skill.mkdir(parents=True)
 shutil.copy2(ROOT/"spec/foundations/pios-solo-liquid/skills/pios-liquid-builder/SKILL.md",skill/"SKILL.md")
 for item in ("docs","index.html"):
  (builder/".agents"/item).symlink_to(ROOT/"spec/foundations/pios-solo-liquid"/item)
 write(P("/srv/agent/home/AGENTS.md"),'''# General agent workspace
Use Projects, Tasks, Results and Wiki for independently useful work.
PIOS native work belongs to the separate pios identity and Builder directory.
Do not read or control its sessions, credentials or canonical state.
The combined specification is /opt/pios-combined/spec/index.html.
Cross-identity intake is pending qualification; do not substitute raw file writes.
Any capable agent may qualify. Codex CLI and Claude Code CLI are recommended.
No provider account is inherited. Use standard CLI permissions and owner-selected
credentials. This workspace has no routine sudo or cloud service-account access.
''')
 run("chown","-R","pios:pios",str(builder))
 run("chown","agent:agent","/srv/agent/home/AGENTS.md")
 # Publication has no host home, /srv or /proc namespace. Only its selected
 # directory and public executable/configuration are visible inside this jail.
 jail=P("/var/lib/combined-publication-root");jail.mkdir(mode=0o755)
 libraries=subprocess.check_output(["ldd","/usr/bin/caddy"],text=True)
 paths={"/usr/bin/caddy",*re.findall(r"(/[^\s()]+)",libraries)}
 for original in paths:
  dest=jail/original.lstrip("/");dest.parent.mkdir(parents=True,exist_ok=True)
  shutil.copy2(original,dest)
 (jail/"published").mkdir()
 write(jail/"Caddyfile",'''{
 admin off
 auto_https off
}
http://127.0.0.1:8080 {
 bind 127.0.0.1
 root * /published
 file_server
}
''')
 write("/etc/systemd/system/combined-publication.service","[Unit]\nDescription=Confined workspace publication\nRequiresMountsFor=/srv/agent/home\n[Service]\nUser=agent\nGroup=agent\nRootDirectory=/var/lib/combined-publication-root\nMountAPIVFS=no\nBindReadOnlyPaths=/srv/agent/home/Published:/published\nExecStart=/usr/bin/caddy run --config /Caddyfile --adapter caddyfile\nNoNewPrivileges=yes\nProtectSystem=strict\nProtectHome=yes\nSlice=combined-agent.slice\n[Install]\nWantedBy=multi-user.target\n")
 write("/srv/agent/home/Published/index.html",'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Combined workspace</title><body style="background:#faf9f6;color:#25303b;font:18px system-ui;max-width:760px;margin:4rem auto;padding:1rem"><h1>Agent VM + PIOS Solo Liquid</h1><p>The new workspace is installed. Use the separate workspace and PIOS Builder sessions through private access.</p><p>Agent authentication, remote-desktop pairing, governed Core intake and native handoff still require qualification.</p></body></html>\n')
 run("chown","agent:agent","/srv/agent/home/Published/index.html")
 status={"instance_id":str(uuid.uuid4()),"profile":"combined-development","workspace":"installed","pios_core":"empty-upstream-initialized-development-keys","native_builder":"instructions-installed-awaiting-cli-sign-in","governed_cross_identity_intake":"not-enabled","handoff":"setup-in-progress","golden_image":"not-built"}
 # Public status contains no credential or private owner data.
 write(STATE/"public-status.json",json.dumps(status,indent=2)+"\n")
 STATE.chmod(0o755)
 write(STATE/"handoff.json",json.dumps({"phase":"setup-in-progress","installer":"codex-primary-mac","native_session":None,"acceptance":None},indent=2)+"\n",0o600)
 os.chown(STATE/"handoff.json",0,pwd.getpwnam("pios").pw_gid)
 (STATE/"handoff.json").chmod(0o640)
 write("/usr/local/bin/pios-builder",'#!/bin/sh\ncd /srv/pios/home/Builder || exit 1\nexec codex "$@"\n',0o755)
 run("systemctl","daemon-reload")
 for user in ("agent","pios"):
  run("systemctl","enable","--now","combined-herdr-"+user+".service","combined-ovis-"+user+".service","combined-entry-"+user+".service")
 run("systemctl","enable","--now","combined-publication.service")
 write(STATE/"phase","services-configured\n",0o600)
 print("SERVICES_CONFIGURED; native handoff and owner pairing remain pending")
if __name__=="__main__":main()
