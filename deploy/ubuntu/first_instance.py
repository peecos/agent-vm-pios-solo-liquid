#!/usr/bin/env python3
"""First-instance Ubuntu recipe. Run only on a newly created, explicitly marked VM.
SPDX-License-Identifier: Apache-2.0
"""
import argparse, hashlib, json, os, pathlib, pwd, shutil, subprocess, urllib.request
P = pathlib.Path
ROOT = P("/opt/pios-combined")
STATE = P("/var/lib/pios-combined")
CORE_REV = "b364da88c5848961fb3678c78a04d5a6fdca139f"
OVIS_REV = "5728d1949b79244f44209ec546b3003b7efc907a"
def run(*args, **kw):
    print("+", *args, flush=True)
    return subprocess.run(args, check=True, text=True, **kw)
def write(path, body, mode=0o644):
    path=P(path);path.parent.mkdir(parents=True,exist_ok=True);path.write_text(body);path.chmod(mode)
def download(url, path, digest=None):
    with urllib.request.urlopen(url,timeout=90) as r, open(path,"wb") as f: shutil.copyfileobj(r,f)
    actual=hashlib.sha256(P(path).read_bytes()).hexdigest()
    if digest and actual != digest: raise RuntimeError("Artifact checksum mismatch: "+url)
    return actual
def userrun(user,*args,**kw):
    return run("runuser","-u",user,"--",*args,**kw)
def clone(url,rev,dest):
    run("git","clone","--no-checkout",url,str(dest))
    run("git","-C",str(dest),"checkout","--detach",rev)
    assert subprocess.check_output(["git","-C",str(dest),"rev-parse","HEAD"],text=True).strip()==rev
def main():
    a=argparse.ArgumentParser();a.add_argument("--owner-slug",required=True);a.add_argument("--owner-id",required=True);args=a.parse_args()
    if os.geteuid()!=0: raise SystemExit("Run as the owner administrator")
    req=urllib.request.Request("http://metadata.google.internal/computeMetadata/v1/instance/attributes/pios-combined-instance",headers={"Metadata-Flavor":"Google"})
    assert urllib.request.urlopen(req,timeout=5).read()==b"fresh-v1"
    assert 'VERSION_ID="26.04"' in P("/etc/os-release").read_text()
    assert not STATE.exists(), "Existing installation state: reconcile before continuing; never replay this script"
    STATE.mkdir(mode=0o700);write(STATE/"phase","installing\n",0o600)
    for name in ("workspace","pios"):
        device="/dev/disk/by-id/google-"+name
        # Never reformat existing signatures or partitions, even on this marked VM.
        assert P(device).exists()
        signatures=json.loads(subprocess.check_output(["wipefs","--json",device],text=True))
        assert not signatures.get("signatures"), "Disk already contains a signature"
        assert len(json.loads(subprocess.check_output(["lsblk","--json",device],text=True))["blockdevices"])==1
        assert not json.loads(subprocess.check_output(["lsblk","--json",device],text=True))["blockdevices"][0].get("children")
        mount="/srv/agent" if name=="workspace" else "/srv/pios"
        P(mount).mkdir()
        run("mkfs.ext4","-L","combined-"+name,device)
        uuid=subprocess.check_output(["blkid","-s","UUID","-o","value",device],text=True).strip()
        with open("/etc/fstab","a") as f:f.write(f"UUID={uuid} {mount} ext4 defaults,nodev,nosuid 0 2\n")
        run("mount",mount)
    for name,home in (("agent","/srv/agent/home"),("pios","/srv/pios/home"),("pios-core","/srv/pios/core-service")):
        run("useradd","--create-home","--home-dir",home,"--shell","/usr/sbin/nologin" if name=="pios-core" else "/bin/bash",name)
        P(home).chmod(0o700)
    # Package managers may create services; cloud ingress remains SSH/IAP-only.
    os.environ["DEBIAN_FRONTEND"]="noninteractive"
    run("apt-get","update")
    run("apt-get","install","-y","ca-certificates","curl","git","python3","python3-venv","python3-pip","nodejs","npm","build-essential","unzip","jq","rsync","sqlite3","ripgrep","tmux","xfce4","xfce4-terminal","dbus-x11","xvfb","xauth","xserver-xorg-video-dummy","syncthing","caddy","fonts-liberation")
    run("systemctl","disable","--now","caddy")
    ROOT.mkdir(parents=True)
    artifacts=STATE/"artifacts";artifacts.mkdir()
    inventory={}
    specs=[
      ("herdr","https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-linux-x86_64","14d9e8bc8b4a9e0118d77c32266f76d461f09b40342eb23752960bd89f59929d"),
      ("bun.zip","https://github.com/oven-sh/bun/releases/download/bun-v1.4.5/bun-linux-x64-baseline.zip","dcb23a18a1c2fff12d57bcef696dbbb42eb67fde29f43816ecb595459a24c463"),
      ("chrome-remote-desktop.deb","https://dl.google.com/linux/direct/chrome-remote-desktop_current_amd64.deb","2b883528d5605bbb0cc01731444f83ad919d5301efdcca6d5512225c3b3c47ea"),
      ("google-chrome.deb","https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb",None)]
    for name,url,digest in specs: inventory[name]={"url":url,"sha256":download(url,artifacts/name,digest)}
    run("install","-m","755",str(artifacts/"herdr"),"/usr/local/bin/herdr")
    run("unzip","-q",str(artifacts/"bun.zip"),"-d",str(artifacts/"bun"))
    run("install","-m","755",str(artifacts/"bun/bun-linux-x64-baseline/bun"),"/usr/local/bin/bun")
    run("apt-get","install","-y",str(artifacts/"chrome-remote-desktop.deb"),str(artifacts/"google-chrome.deb"))
    run("npm","install","--global","@openai/codex@0.174.0")
    run("python3","-m","venv",str(ROOT/"browser"))
    run(str(ROOT/"browser/bin/pip"),"install","playwright==1.65.3")
    os.environ["PLAYWRIGHT_BROWSERS_PATH"]=str(ROOT/"browsers")
    run(str(ROOT/"browser/bin/playwright"),"install","--with-deps","chromium")
    clone("https://github.com/devswha/ovis.git",OVIS_REV,ROOT/"ovis")
    # Build as an unprivileged actor, then freeze shared program ownership before starting sessions.
    run("chown","-R","agent:agent",str(ROOT/"ovis"))
    userrun("agent","bun","install","--frozen-lockfile",cwd=ROOT/"ovis")
    userrun("agent","bun","run","build",cwd=ROOT/"ovis")
    run("chown","-R","root:root",str(ROOT/"ovis"))
    clone("https://github.com/peecos/pios-core-self-hosted.git",CORE_REV,ROOT/"core-source")
    write(STATE/"artifact-inventory.json",json.dumps(inventory,indent=2)+"\n",0o600)
    write(STATE/"phase","packages-installed\n",0o600)
    print("PACKAGES_INSTALLED; configure services and native environment next",flush=True)
if __name__=="__main__":main()
