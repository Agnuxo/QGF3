"""Verify the frozen publication before editing. Requires cryptography>=41."""
from pathlib import Path
import base64
import hashlib
import json
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

p = Path(__file__).resolve().parent
record = json.loads((p/'signatures-v2.json').read_bytes())
decode = lambda val: base64.b64decode(val, validate=True)
raw = decode(record['public_key'])
key = Ed25519PublicKey.from_public_bytes(raw)
print('Public key SHA-256', hashlib.sha256(raw).hexdigest())
manifest = record['manifest']
encode = lambda obj: json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
key.verify(decode(record['manifest_signature']), encode(manifest))
for name, digest in manifest['files'].items():
    path = (p/name).resolve()
    if not path.is_relative_to(p.parent) or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('File mismatch ' + name)
print('Verified', len(manifest['files']), 'files')
text = (p/'CHECKLIST-v2.md').read_text(encoding='utf-8')
items = text.split('\n## ')[1:]
if len(record['items']) != 7 or len(items) != 7:
    raise ValueError('Expected seven statements')
for i, (item, sig) in enumerate(zip(items, record['items']), start=1):
    content = item.split('\n\nTechnical sign-off')[0]
    key.verify(decode(sig), encode({'manifest': manifest, 'id': i, 'statement': content}))
    print('PASS', content.splitlines()[0])
print('Compare the public key fingerprint with a separately retained copy.')
