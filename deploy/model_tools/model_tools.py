#!/usr/bin/env python3
"""Explicit, on-demand media/search tools for the existing CLI agent."""
import argparse
import base64
import datetime
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import urllib.error
import urllib.request
import uuid

CONFIG = Path('/opt/pios-workspace-model-tools/config.json')


def secret(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, 'r') as handle:
        info = os.fstat(handle.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) != 0o600:
            raise ValueError('Credential must be an own-user regular file with mode 0600')
        value = handle.read().strip()
    if not value or '\n' in value:
        raise ValueError('Credential unavailable or invalid')
    return value


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def exclusive(path, data):
    with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), 'wb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def write_receipt(path, value):
    # The request record was created exclusively by this operation.
    fd = os.open(path, os.O_WRONLY | os.O_TRUNC | os.O_NOFOLLOW)
    with os.fdopen(fd, 'w') as handle:
        json.dump(value, handle, indent=2)
        handle.write('\n')
        handle.flush()
        os.fsync(handle.fileno())


def google_args(args, cfg, prompt):
    provider = cfg['google']
    body = {'store':False, 'background':False}
    if args.command == 'google-search':
        model = provider['search_model']
        body['tools'] = [{'type':'google_search'}]
    elif args.command == 'google-image':
        model = provider['image_model']
        body['response_format'] = {'type':'image', 'image_size':'1K', 'mime_type':'image/png'}
    else:
        model = provider['video_model']
        body['response_format'] = {'type':'video', 'resolution':'720p', 'duration':'3s'}
    # The media convenience commands normalize/overwrite paths and video polls
    # even a completed synchronous response. Keep exact output custody here.
    return [provider['binary'], 'generate', prompt, '--model', model,
            '--stream=false', '--auto-continue=false', '--no-retries',
            '--no-interactive', '--body', json.dumps(body),
            '--output-format', 'json'] + (['--dry-run'] if args.dry_run else [])


def inline_media(data, kind):
    parts = [part for step in data.get('steps',[]) if step.get('type') == 'model_output'
             for part in step.get('content',[]) if part.get('type') == kind]
    mime = 'image/png' if kind == 'image' else 'video/mp4'
    if len(parts) != 1 or parts[0].get('mime_type') != mime or not parts[0].get('data'):
        raise RuntimeError('Expected one inline '+mime+' result; inspect recorded provider operation')
    raw = base64.b64decode(parts[0]['data'],validate=True)
    valid = raw.startswith(b'\x89PNG\r\n\x1a\n') if kind == 'image' else raw[4:8] == b'ftyp'
    if not valid or len(raw)>32*1024*1024:
        raise RuntimeError('Invalid or oversized media result')
    return raw


def has_type(value, name):
    if isinstance(value, dict):
        return value.get('type') == name or any(has_type(v, name) for v in value.values())
    return isinstance(value, list) and any(has_type(v, name) for v in value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['status','azure-image','google-search','google-image','google-video'])
    parser.add_argument('--prompt-file', type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--model', choices=['gpt-image-2.5-flare','gpt-image-2.5-sunburst'])
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    cfg = json.loads(CONFIG.read_text())
    if args.command == 'status':
        print(json.dumps({'azure':{'models':cfg['azure']['image_models'], 'credential_present':Path(cfg['azure']['key_file']).is_file()}, 'google':{'enabled':cfg['google']['enabled'], 'credential_present':Path(cfg['google']['key_file']).is_file(), 'activation_requirement':cfg['google']['activation_requirement'], 'models':{k:v for k,v in cfg['google'].items() if k.endswith('_model')}, 'cli_version':cfg['google']['version']}}))
        return 0
    if not args.prompt_file or not args.out:
        parser.error('--prompt-file and --out are required')
    prompt = args.prompt_file.read_text()
    if not prompt.strip() or len(prompt.encode()) > 32000:
        raise ValueError('Prompt must be nonempty and at most 32000 bytes')
    args.out = args.out.absolute()
    if not args.out.parent.is_dir() or args.out.exists() or args.out.is_symlink():
        raise ValueError('Output needs an existing parent and an unused filename')
    google = args.command.startswith('google-')
    provider = cfg['google' if google else 'azure']
    if google and not args.dry_run and not provider['enabled']:
        raise ValueError('Google is prepared but inactive: verify Gemini billing and install the scoped credential before activation')
    if google and args.model:
        raise ValueError('--model is for the Azure image tool only')
    model = (args.model or provider['image_models'][0]) if not google else provider[{'google-search':'search_model','google-image':'image_model','google-video':'video_model'}[args.command]]
    if not google:
        if model not in provider['image_models']:
            raise ValueError('Model is not in the selected instance allowlist')
        body = {'model':model, 'prompt':prompt, 'n':1, 'size':'1024x1024', 'quality':'low', 'output_format':'png'}
        if args.dry_run:
            print(json.dumps({'provider':'azure','method':'POST','url':provider['endpoint']+'/openai/v1/images/generations','body':body,'output':str(args.out),'network':False}))
            return 0
    key = None if args.dry_run else secret(provider['key_file'])
    receipt = {'operation_id':str(uuid.uuid4()), 'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(), 'command':args.command, 'model':model, 'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest(), 'output':str(args.out), 'state':'started; acceptance unknown until result', 'automatic_retry':False}
    record = Path(str(args.out)+'.request.json')
    if not args.dry_run:
        exclusive(record, json.dumps(receipt,indent=2).encode())
    try:
        if google:
            env = {k:v for k,v in os.environ.items() if not k.startswith(('GEMINI_','GOOGLE_','AZURE_'))}
            if key:
                env['GEMINI_API_KEY'] = key
            proc = subprocess.run(google_args(args,cfg,prompt), env=env, text=True, capture_output=True, timeout=300)
            if key and (key in proc.stdout or key in proc.stderr):
                raise RuntimeError('Credential-bearing CLI output withheld')
            if proc.returncode:
                raise RuntimeError('Google CLI failed; no automatic retry (exit '+str(proc.returncode)+')')
            data = json.loads(proc.stdout)
            if args.dry_run:
                print(json.dumps(data))
                return 0
            receipt['provider_result'] = {k:data[k] for k in ['id','response_id','model','status','continuation_token'] if k in data}
            write_receipt(record,receipt)
            if data.get('status') != 'completed':
                raise RuntimeError('Provider operation incomplete; no automatic continuation')
            if args.command == 'google-search':
                exclusive(args.out, json.dumps(data,indent=2).encode())
                # Preserve the full response: answers, citation annotations and search suggestions.
                receipt['grounding_verified'] = has_type(data, 'google_search_result') and has_type(data, 'url_citation')
            else:
                exclusive(args.out, inline_media(data, 'image' if args.command == 'google-image' else 'video'))
        else:
            request = urllib.request.Request(provider['endpoint']+'/openai/v1/images/generations', data=json.dumps(body).encode(), headers={'api-key':key,'Content-Type':'application/json'}, method='POST')
            with urllib.request.build_opener(NoRedirect).open(request,timeout=180) as response:
                raw = response.read(32*1024*1024+1)
            if len(raw)>32*1024*1024:
                raise RuntimeError('Response exceeded configured size; inspect operation before retry')
            data = json.loads(raw)
            images = data.get('data',[])
            if len(images)!=1 or 'b64_json' not in images[0]:
                raise RuntimeError('Expected one inline image; inspect operation before retry')
            image = base64.b64decode(images[0]['b64_json'], validate=True)
            if not image.startswith(b'\x89PNG\r\n\x1a\n'):
                raise RuntimeError('Expected PNG output')
            exclusive(args.out,image)
            receipt['usage'] = data.get('usage')
        receipt.update(state='completed', sha256=hashlib.sha256(args.out.read_bytes()).hexdigest(), bytes=args.out.stat().st_size)
        write_receipt(record,receipt)
        print(json.dumps(receipt))
        return 0
    except Exception as exc:
        if not args.dry_run:
            receipt['state']='failed or uncertain; inspect original operation before another paid request'
            receipt['error_type']=type(exc).__name__
            if isinstance(exc,urllib.error.HTTPError):
                receipt['http_status']=exc.code
            write_receipt(record,receipt)
        # No provider body, headers, credential, prompt or raw subprocess error is printed.
        print(json.dumps({'ok':False,'error_type':type(exc).__name__,'operation_record':str(record),'automatic_retry':False}),file=sys.stderr)
        return 1


if __name__=='__main__':
    try:
        raise SystemExit(main())
    except (ValueError,FileNotFoundError,PermissionError) as exc:
        print(json.dumps({'ok':False,'error':str(exc)}),file=sys.stderr)
        raise SystemExit(2)
