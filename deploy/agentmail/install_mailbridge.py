#!/usr/bin/env python3
"""Install the reviewed optional addon once; preserve the combined/native state.
Credential arrives on stdin, never argv. No email is sent. SPDX-License-Identifier: Apache-2.0
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import pwd
import re
import shutil
import stat
import subprocess
import sys


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def write(path, value, mode=0o600):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    with os.fdopen(fd, 'w') as f: f.write(value); f.flush(); os.fsync(f.fileno())
    os.chmod(path, mode)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir', required=True); parser.add_argument('--source-revision', required=True)
    parser.add_argument('--inbox', required=True); parser.add_argument('--recipient', action='append', required=True)
    args = parser.parse_args()
    assert os.geteuid() == 0
    assert re.fullmatch(r'[0-9a-f]{40}', args.source_revision)
    assert re.fullmatch(r'[A-Za-z0-9._+-]+@[A-Za-z0-9.-]+', args.inbox)
    assert all(re.fullmatch(r'[A-Za-z0-9._+-]+@[A-Za-z0-9.-]+', r) for r in args.recipient)
    source = Path(args.source_dir).resolve()
    assert (source / 'mailbridge.py').is_file() and (source / 'SKILL.md').is_file()
    state = Path('/var/lib/pios-combined')
    retained = {str(p): p.read_bytes() for p in [state / 'phase', state / 'handoff.json']}
    assert retained[str(state / 'phase')].strip() == b'setup-quiescent-awaiting-native'
    key = sys.stdin.read(4096).strip()
    assert re.fullmatch(r'am_us_inbox_[A-Za-z0-9_-]+', key)
    targets = ['/etc/pios-combined/agentmail.env', '/etc/pios-combined/agentmail-policy.json',
               '/usr/local/libexec/pios-mailbridge.py', '/usr/local/bin/pios-mail',
               '/etc/systemd/system/pios-agentmail.socket', '/etc/systemd/system/pios-agentmail.service',
               '/srv/agent/home/.agents/skills/shared-agentmail/SKILL.md',
               '/srv/agent/home/AGENTMAIL.md', '/var/lib/pios-combined/agentmail-install.json',
               '/srv/agent/home/.claude/skills/shared-agentmail']
    assert all(not Path(p).exists() and not Path(p).is_symlink() for p in targets), 'Existing addon: reconcile instead of replaying installer'
    try: pwd.getpwnam('agent-mail')
    except KeyError: run('useradd', '--system', '--home-dir', '/srv/agent/mailbridge', '--shell', '/usr/sbin/nologin', 'agent-mail')
    service = pwd.getpwnam('agent-mail'); workspace = pwd.getpwnam('agent')
    assert service.pw_shell == '/usr/sbin/nologin'
    home = Path('/srv/agent/mailbridge'); home.mkdir(mode=0o700, exist_ok=False)
    os.chown(home, service.pw_uid, service.pw_gid)
    private_state = home / 'state'; private_state.mkdir(mode=0o700); os.chown(private_state, service.pw_uid, service.pw_gid)
    policy = {'schema': 1, 'inbox': args.inbox, 'allowed_users': ['agent'],
              'allowed_recipients': sorted(set(args.recipient)), 'sending_enabled': True,
              'adopted_positions': {}, 'owner_direction': 'Manual operation only; every send needs a specific current owner request.',
              'native_grants': [], 'automatic_replies': False}
    write(targets[0], 'AGENTMAIL_API_KEY=' + key + '\nAGENTMAIL_INBOX_ID=' + args.inbox + '\n')
    del key
    write(targets[1], json.dumps(policy, indent=2) + '\n')
    write(targets[2], (source / 'mailbridge.py').read_text(), 0o755)
    Path(targets[3]).symlink_to(targets[2])
    write(targets[4], '''[Unit]
Description=Private on-demand shared AgentMail entry
[Socket]
ListenStream=/run/pios-agentmail.sock
SocketUser=root
SocketGroup=agent
SocketMode=0660
RemoveOnStop=yes
[Install]
WantedBy=sockets.target
''', 0o644)
    write(targets[5], '''[Unit]
Description=Shared AgentMail connector, no automatic agent or replies
Requires=pios-agentmail.socket
After=network-online.target
[Service]
Type=simple
User=agent-mail
Group=agent-mail
ExecStart=/usr/bin/python3 /usr/local/libexec/pios-mailbridge.py --serve
LoadCredential=agentmail.env:/etc/pios-combined/agentmail.env
LoadCredential=policy.json:/etc/pios-combined/agentmail-policy.json
UMask=0077
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ProtectHome=yes
ReadWritePaths=/srv/agent/mailbridge/state
RestrictSUIDSGID=yes
LockPersonality=yes
RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6
CapabilityBoundingSet=
MemoryMax=128M
TasksMax=16
CPUQuota=25%
Restart=on-failure
RestartSec=5
StandardOutput=null
StandardError=journal
''', 0o644)
    guide = '# Shared AgentMail\n\nInbox: ' + args.inbox + '\n\nRun `pios-mail status` and read `.agents/skills/shared-agentmail/SKILL.md`.\n' \
          '\nOn-demand workspace transport is configured. Automatic replies and native PIOS access are off.\n'
    guide += '\nAllowed initial correspondents: ' + ', '.join(policy['allowed_recipients']) + '.\n' \
             '\nPosition definitions/adoption and actual model execution remain separate. No live email has been sent by this installation.\n'
    agents_path = Path('/srv/agent/home/AGENTS.md')
    fd = os.open(agents_path, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, 'r') as f:
        info = os.fstat(f.fileno())
        assert stat.S_ISREG(info.st_mode) and info.st_uid == workspace.pw_uid
        original_agents = f.read(200001)
        assert len(original_agents) <= 200000
    write('/var/lib/pios-combined/agentmail-workspace-AGENTS.before', original_agents)
    pointer = '\n## Shared agent email\n\nUse `pios-mail` and `.agents/skills/shared-agentmail/SKILL.md` for owner-requested\nemail. Read `AGENTMAIL.md` for this instance. Never read/copy the provider credential.\nNo automatic replies, native mailbox grant or owner impersonation is authorized.\n'
    # User-controlled home paths are written with the user's rights, never root's.
    user_writer = '''from pathlib import Path
import json,os,sys
data=json.load(sys.stdin);os.umask(0o077)
for name,content in data['files'].items():
 p=Path(name);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:f.write(content)
p=Path(data['claude_link']);p.parent.mkdir(parents=True,exist_ok=True);p.symlink_to(data['skill_dir'])
p=Path(data['agents_path']);assert p.read_text()==data['original_agents'];p.write_text(data['original_agents']+data['pointer'])
'''
    subprocess.run(['runuser', '-u', 'agent', '--', '/usr/bin/python3', '-c', user_writer],
                   input=json.dumps({'files': {targets[6]: (source / 'SKILL.md').read_text(), targets[7]: guide},
                                     'claude_link': targets[9], 'skill_dir': str(Path(targets[6]).parent),
                                     'agents_path': str(agents_path), 'original_agents': original_agents, 'pointer': pointer}),
                   check=True, capture_output=True, text=True)
    assert all(Path(p).read_bytes() == before for p, before in retained.items())
    receipt = {'source_revision': args.source_revision, 'inbox': args.inbox,
               'script_sha256': hashlib.sha256(Path(targets[2]).read_bytes()).hexdigest(),
               'targets': targets, 'phase_and_handoff_unchanged': True,
               'installed': True, 'activated': False, 'mail_sent': False,
               'rollback': 'Stop/disable pios-agentmail.socket and pios-agentmail.service together; retain private state and credentials. Do not replay the installer.'}
    write(targets[8], json.dumps(receipt, indent=2) + '\n')
    run('systemd-analyze', 'verify', targets[4], targets[5])
    run('systemctl', 'daemon-reload')
    run('systemctl', 'enable', '--now', 'pios-agentmail.socket')
    receipt['activated'] = True
    Path(targets[8]).write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({'installed': True, 'socket_active': True, 'mail_sent': False, 'phase_and_handoff_unchanged': True}))


if __name__ == '__main__':
    try: main()
    except Exception as e:
        # Provider credentials and subprocess environment/output never enter errors.
        print(json.dumps({'installed': False, 'error_type': type(e).__name__,
                          'next_action': 'Inspect partial addon metadata; do not rerun or erase retained state.'}), file=sys.stderr)
        sys.exit(1)
