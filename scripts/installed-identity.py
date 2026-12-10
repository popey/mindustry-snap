#!/usr/bin/env python3
"""Verify the installed JAR against the reviewed recipe and embedded release."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile
import yaml

parser = argparse.ArgumentParser()
parser.add_argument('--jar', type=Path, default=Path('/snap/mindustry/current/Mindustry.jar'))
parser.add_argument('--recipe', type=Path, default=Path('snap/snapcraft.yaml'))
parser.add_argument('--trust-report', type=Path, help='Also check the installed Java trust store and retain keytool output')
args = parser.parse_args()
recipe = yaml.safe_load(args.recipe.read_text())
part = recipe['parts']['mindustry']
version = str(recipe['version'])
assert part['source'] == f'https://github.com/Anuken/Mindustry/releases/download/{version}/Mindustry.jar'
assert part['source-type'] == 'file'
with args.jar.open('rb') as f:
    digest = hashlib.file_digest(f, 'sha256').hexdigest()
assert part['source-checksum'] == 'sha256/'+digest, 'Installed JAR differs from pinned release'
with zipfile.ZipFile(args.jar) as jar:
    properties = dict(line.split('=', 1) for line in jar.read('version.properties').decode().splitlines() if '=' in line and not line.startswith('#'))
assert properties['build'] == version.removeprefix('v'), properties
assert properties['type'] == 'official' and properties['modifier'] == 'release', properties
if args.trust_report:
    # Invoke the shell inside the guest with a real argv boundary; ghvmctl's
    # command string forwarding cannot preserve a multiline -c argument.
    check = subprocess.run(['snap', 'run', '--shell', 'mindustry', '-c', '''
store="$SNAP/usr/lib/jvm/java-25-openjdk-amd64/lib/security/cacerts"
test -s "$store" && test ! -L "$store" || exit 1
"$SNAP/usr/lib/jvm/java-25-openjdk-amd64/bin/keytool" -list -keystore "$store" -storepass changeit
'''], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    args.trust_report.write_text(check.stdout)
    assert check.returncode == 0 and 'trustedCertEntry' in check.stdout, check.stdout
print(json.dumps({'jar_sha256': digest, 'version': version, 'properties': properties}, indent=2))
