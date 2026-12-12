#!/usr/bin/env python3
"""Install pinned BeamNG repository mods and render a secret-free source config."""
import hashlib
import json
import os
import pathlib
import sys
import urllib.request
import zipfile

ROOT = pathlib.Path(os.environ.get('BEAMMP_DATA_DIR', '/server'))
MODS = json.loads(pathlib.Path(os.environ.get('BEAMMP_MOD_MANIFEST', '/app/mods.json')).read_text())

def setting(name, default):
    return os.environ.get(name, default)

def boolean(name, default):
    value = setting(name, default).lower()
    if value not in ('true', 'false'):
        raise ValueError(f'{name} must be true or false')
    return value

def number(name, default, low, high):
    value = int(setting(name, default))
    if not low <= value <= high:
        raise ValueError(f'{name} must be between {low} and {high}')
    return value

def file_hash(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()

def fetch_mod(mod, folder):
    target = folder / mod['filename']
    if target.exists() and file_hash(target) == mod['sha256']:
        print(f"Ready: {mod['filename']}", flush=True)
        return
    temp = target.with_suffix('.part')
    temp.unlink(missing_ok=True)
    request = urllib.request.Request(mod['url'], headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(request, timeout=120) as source, temp.open('wb') as output:
            for chunk in iter(lambda: source.read(1024 * 1024), b''):
                output.write(chunk)
        if file_hash(temp) != mod['sha256']:
            raise ValueError(f"SHA-256 mismatch: {mod['filename']}")
        with zipfile.ZipFile(temp) as archive:
            if archive.testzip() is not None:
                raise ValueError(f"Damaged ZIP: {mod['filename']}")
        temp.replace(target)
        print(f"Downloaded: {mod['filename']}", flush=True)
    finally:
        temp.unlink(missing_ok=True)

def main():
    auth = setting('BEAMMP_AUTH_KEY', '')
    if not auth or auth == 'replace-with-your-keymaster-key':
        raise ValueError('Set BEAMMP_AUTH_KEY in .env')
    port = number('BEAMMP_PORT', '30814', 1, 65535)
    players = number('BEAMMP_MAX_PLAYERS', '8', 1, 32)
    cars = number('BEAMMP_MAX_CARS', '2', 1, 20)
    private = boolean('BEAMMP_PRIVATE', 'true')
    folder = ROOT / 'Resources' / 'Client'
    folder.mkdir(parents=True, exist_ok=True)
    for mod in MODS:
        fetch_mod(mod, folder)
    source = pathlib.Path(os.environ.get('BEAMMP_LOCAL_MOD_SOURCE', '/app/mods/config_order_badges'))
    if not (source / 'ui/ui-vue/mods/config_order_badges/index.js').is_file():
        raise ValueError('Config order badge source is missing')
    own_mod = folder / 'config_order_badges.zip'
    with zipfile.ZipFile(own_mod.with_suffix('.part'), 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for file in sorted(source.rglob('*')):
            if file.is_file():
                archive.write(file, file.relative_to(source))
    own_mod.with_suffix('.part').replace(own_mod)
    config = ('[General]\n'
        f'Port = {port}\n'
        f'AuthKey = {json.dumps(auth)}\n'
        'AllowGuests = true\n'
        'LogChat = true\n'
        'Debug = false\n'
        'IP = "::"\n'
        f'Private = {private}\n'
        f'Name = {json.dumps(setting("BEAMMP_NAME", "BeamMP Lore Server"))}\n'
        f'Description = {json.dumps(setting("BEAMMP_DESCRIPTION", "Lore-friendly freeroam"))}\n'
        f'MaxCars = {cars}\n'
        f'MaxPlayers = {players}\n'
        f'Map = {json.dumps(setting("BEAMMP_MAP", "/levels/west_coast_usa/info.json"))}\n'
        'ResourceFolder = "Resources"\n')
    path = ROOT / 'ServerConfig.toml'
    path.write_text(config)
    path.chmod(0o600)
    print(f'Ready: {len(MODS)} repository mods plus config order badges, port {port}', flush=True)

if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Setup failed: {error}', file=sys.stderr)
        sys.exit(1)
