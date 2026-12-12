#!/usr/bin/env python3
"""Bounded installed-workspace checks. Does not start a model or accept handoff.
SPDX-License-Identifier: Apache-2.0
"""
import hashlib,json,os,pathlib,subprocess,sys,urllib.request,urllib.error
P=pathlib.Path
def command(args):
 r=subprocess.run(args,capture_output=True,text=True,timeout=90)
 return {"exit":r.returncode,"stdout":r.stdout.strip(),"stderr":r.stderr.strip()}
def http(port,path,token=None):
 headers={"Authorization":"Bearer "+token} if token else {}
 if port in (4180,4181):headers["Host"]=("agent-pios.localhost" if port==4180 else "native-pios.localhost")+":"+str(port)
 try:
  with urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{port}{path}",headers=headers),timeout=15) as r:return r.status,r.read()
 except urllib.error.HTTPError as e:return e.code,e.read()
def main():
 assert os.geteuid()==0
 results={};failures=[]
 def check(name,value,detail=None):
  results[name]={"passed":bool(value),"detail":detail}
  if not value:failures.append(name)
 services=["combined-herdr-agent","combined-herdr-pios","combined-ovis-agent","combined-ovis-pios","combined-publication","combined-entry-agent","combined-entry-pios"]
 for s in services:
  r=command(["systemctl","is-active",s]);check(s,r["exit"]==0,r["stdout"])
 tokens={}
 for user,port in (("agent",4180),("pios",4181)):
  env=dict(line.split("=",1) for line in P(f"/etc/pios-combined/{user}.env").read_text().splitlines() if "=" in line)
  tokens[user]=env["OVIS_TOKEN"]
  code,body=http(port,"/api/session")
  check(user+"-ovis-unauthenticated-denied",code in (401,403),code)
  code,body=http(port,"/api/session",tokens[user])
  check(user+"-ovis-authenticated-session",code==200,{"http":code,"json":bool(body and body[:1] in (b"{",b"["))})
  r=command(["runuser","-u",user,"--","codex","--version"]);check(user+"-codex-cli",r["exit"]==0,r["stdout"])
  r=command(["runuser","-u",user,"--","sudo","-n","true"]);check(user+"-no-sudo",r["exit"]!=0)
  other="/srv/pios/home" if user=="agent" else "/srv/agent/home"
  r=command(["runuser","-u",user,"--","test","-r",other]);check(user+"-other-home-denied",r["exit"]!=0)
  r=command(["runuser","-u",user,"--","test","-r","/srv/pios/core-service/core/system/bootstrap/core-instance.json"]);check(user+"-raw-core-denied",r["exit"]!=0)
  r=command(["runuser","-u",user,"--","test","-r","/etc/pios-combined/"+("pios" if user=="agent" else "agent")+".env"]);check(user+"-other-token-denied",r["exit"]!=0)
  r=command(["runuser","-u",user,"--","test","-r",other+"/.config/herdr/herdr.sock"]);check(user+"-other-session-denied",r["exit"]!=0)
 check("independent-session-tokens",len(set(tokens.values()))==2)
 for user,port in (("agent",4180),("pios",4181)):
  code,_=http(port,"/api/session","synthetic-invalid-token");check(user+"-invalid-token-denied",code in (401,403),code)
 for port in (4180,4181):
  try:
   with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/session",timeout=10) as response:code=response.status
  except urllib.error.HTTPError as e:code=e.code
  check(str(port)+"-wrong-host-denied",code==421,code)
 for name,target in (("outside-absolute","/srv/agent/home/.profile"),("outside-relative","../.profile"),("host-passwd","/etc/passwd"),("host-proc","/proc/1/root/etc/passwd")):
  link=P("/srv/agent/home/Published")/name
  if link.exists() or link.is_symlink():raise RuntimeError("Test link collision")
  link.symlink_to(target)
  try:
   code,_=http(8080,"/"+name);check("publication-"+name+"-denied",code in (403,404),code)
  finally:link.unlink()
 listeners=command(["ss","-ltnH"])["stdout"].splitlines()
 selected=[line for line in listeners if any(":"+str(port)+" " in line for port in (4180,4181,4280,4281,8080))]
 check("application-listeners-loopback",len(selected)==5 and all("127.0.0.1:" in line for line in selected),selected)
 r=command(["runuser","-u","agent","--","python3","-c","from pathlib import Path; import hashlib; p=Path('/srv/agent/home/Results/workspace-proof.txt');p.write_text('Combined VM workspace proof. Synthetic test by the setup agent.\\n'); print(hashlib.sha256(p.read_bytes()).hexdigest())"])
 check("workspace-artifact",r["exit"]==0,r["stdout"])
 code,body=http(8080,"/");check("private-publication",code==200 and b"Agent VM + PIOS Solo Liquid" in body,code)
 r=command(["runuser","-u","pios-core","--","python3","-c","import sys,json; from pathlib import Path; sys.path.insert(0,'/opt/pios-combined/core-source'); from scripts.pios_core_init import health_check_core_root; print(json.dumps(health_check_core_root(Path('/srv/pios/core-service/core'),Path('/srv/pios/core-service/keys'))))"])
 try:health=json.loads(r["stdout"])
 except ValueError:health=r
 check("empty-core-health",r["exit"]==0 and isinstance(health,dict) and health.get("status")=="passed",health)
 browser_code="""from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True)
 try:
  page=browser.new_page()
  page.goto('http://127.0.0.1:8080/')
  assert page.title()=='Combined workspace'
  page.screenshot(path='/srv/agent/home/Results/publication-smoke.png')
  # Harmless marker cookies, never native credentials, test browser transmission.
  context=browser.new_context()
  context.add_cookies([{'name':'ovis_token','value':'workspace-marker','url':'http://agent-pios.localhost:4180/'},{'name':'ovis_token','value':'native-marker','url':'http://native-pios.localhost:4181/'}])
  markers={}
  context.route('**/*',lambda route: (markers.update({route.request.url:route.request.all_headers().get('cookie','')}),route.fulfill(status=200,body='cookie scope probe'))[-1])
  probe=context.new_page()
  probe.goto('http://agent-pios.localhost:4180/probe')
  probe.goto('http://native-pios.localhost:4181/probe')
  assert 'native-marker' not in markers['http://agent-pios.localhost:4180/probe']
  assert 'workspace-marker' not in markers['http://native-pios.localhost:4181/probe']
  assert 'workspace-marker' in markers['http://agent-pios.localhost:4180/probe']
  assert 'native-marker' in markers['http://native-pios.localhost:4181/probe']
  context.close()
  print(json.dumps({'title':page.title(),'browser':browser.version}))
 finally: browser.close()
"""
 r=command(["runuser","-u","agent","--","env","PLAYWRIGHT_BROWSERS_PATH=/opt/pios-combined/browsers","/opt/pios-combined/browser/bin/python","-c",browser_code])
 check("isolated-browser-render",r["exit"]==0,r)
 for binary in (["herdr","--version"],["bun","--version"],["node","--version"],["google-chrome","--version"],["syncthing","--version"],["caddy","version"]):
  r=command(binary);check(binary[0]+"-version",r["exit"]==0,r["stdout"])
 check("separate-data-disks",P("/srv/agent").is_mount() and P("/srv/pios").is_mount())
 output={"status":"passed" if not failures else "failed","scope":"installed workspace and empty Core only","checks":results,"failures":failures,"pending":["owner-visible desktop pairing","owner mobile/client access","agent provider login and real task","governed cross-identity Core interface","native Builder proof and committed handoff","accepted-state independent recovery","golden image"]}
 print(json.dumps(output,indent=2))
 if len(sys.argv)>1:P(sys.argv[1]).write_text(json.dumps(output,indent=2)+"\n")
 return bool(failures)
if __name__=="__main__":sys.exit(main())
