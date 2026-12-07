#!/usr/bin/env python3
"""Exercise browser-only packet rules in disposable namespaces, not live routes."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import uuid
from prepare_private_browser import RULES

SERVER = """
import socket,threading,time
for family,addr in [(socket.AF_INET,'0.0.0.0'),(socket.AF_INET6,'::')]:
 for port in [22,443]:
  s=socket.socket(family);s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
  if family==socket.AF_INET6:s.setsockopt(socket.IPPROTO_IPV6,socket.IPV6_V6ONLY,1)
  s.bind((addr,port));s.listen()
  def serve(sock=s):
   while True:
    c,_=sock.accept();c.sendall(b'combined-boundary-test');c.close()
  threading.Thread(target=serve,daemon=True).start()
print('ready',flush=True)
while True:time.sleep(30)
"""
PROBE = """
import socket,sys
try:
 with socket.create_connection((sys.argv[1],int(sys.argv[2])),timeout=0.6) as s:
  assert s.recv(64)==b'combined-boundary-test'
except (OSError,AssertionError):sys.exit(1)
"""

def run(*args, **kwargs):
    return subprocess.run(args, check=True, text=True, capture_output=True, **kwargs)

def main():
    assert os.geteuid() == 0
    suffix = uuid.uuid4().hex[:6]
    host, peer = "cbh"+suffix, "cbp"+suffix
    created, servers, checks = [], [], []
    try:
        for ns in (host, peer):
            run("ip", "netns", "add", ns); created.append(ns)
        run("ip", "link", "add", "cbv"+suffix, "type", "veth", "peer", "name", "cbw"+suffix)
        for iface, ns, name, v4, v6 in [("cbv"+suffix,host,"tailscale0","192.0.2.1/24","2001:db8::1/64"),("cbw"+suffix,peer,"eth0","192.0.2.2/24","2001:db8::2/64")]:
            run("ip","link","set",iface,"netns",ns)
            run("ip","-n",ns,"link","set",iface,"name",name)
            run("ip","-n",ns,"addr","add",v4,"dev",name)
            run("ip","-n",ns,"-6","addr","add",v6,"dev",name,"nodad")
            run("ip","-n",ns,"link","set",name,"up")
            run("ip","-n",ns,"link","set","lo","up")
            proc=subprocess.Popen(["ip","netns","exec",ns,"python3","-u","-c",SERVER],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
            servers.append(proc)
            assert proc.stdout.readline().strip()=="ready"
        def probe(ns,addr,port,expected,label):
            result=subprocess.run(["ip","netns","exec",ns,"python3","-c",PROBE,addr,str(port)],capture_output=True,timeout=3)
            actual=result.returncode==0
            assert actual==expected,(label,actual,expected,result.stderr.decode())
            checks.append(label)
        probe(peer,"192.0.2.1",22,True,"baseline incoming SSH reachable")
        probe(host,"192.0.2.2",443,True,"baseline outgoing TCP reachable")
        probe(peer,"2001:db8::1",22,True,"baseline IPv6 incoming TCP reachable")
        probe(host,"2001:db8::2",443,True,"baseline IPv6 outgoing TCP reachable")
        with tempfile.TemporaryDirectory(prefix="combined-boundary-") as tmp:
            config=Path(tmp)/"rules.nft";config.write_text(RULES)
            run("ip","netns","exec",host,"nft","--check","-f",str(config))
            run("ip","netns","exec",host,"nft","-f",str(config))
            run("ip","netns","exec",host,"nft","-f",str(config))
            checks.append("scoped rule reload is idempotent")
        for label,h,p in [("IPv4","192.0.2.1","192.0.2.2"),("IPv6","2001:db8::1","2001:db8::2")]:
            probe(peer,h,443,True,label+" incoming HTTPS and response allowed")
            probe(peer,h,22,False,label+" incoming SSH blocked")
            probe(host,p,443,False,label+" new outgoing peer TCP blocked")
        probe(host,"127.0.0.1",22,True,"loopback administration unchanged")
        print(json.dumps({"passed":len(checks),"checks":checks,"scope":"isolated temporary namespaces; no live listener or route changed"},indent=2))
    finally:
        for proc in servers:
            proc.terminate()
        for proc in servers:
            try:proc.wait(timeout=3)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        for ns in reversed(created):
            subprocess.run(["ip","netns","del",ns],check=True,capture_output=True)

if __name__ == "__main__":
    main()
