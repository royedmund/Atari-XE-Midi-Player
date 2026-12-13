"""Verify catalogued DOS XE ATR images; never modify them."""
import argparse
import hashlib
import json
from pathlib import Path
from build_disks import inspect, read_image

ROOT = Path(__file__).resolve().parents[1] / 'DISKS'

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=ROOT)
    p.add_argument('--allow-missing', action='store_true', help='Permit private images to be absent in a public clone')
    a = p.parse_args()
    if not __debug__:
        p.error('Run ordinary Python, not python -O: filesystem checks use assertions')
    manifest = json.loads((a.root / 'manifest.json').read_text(encoding='utf-8'))
    passed = missing = failed = 0
    for name, expected in manifest['images'].items():
        path = a.root / name
        if not path.is_file():
            print(f'MISSING {name}'); missing += 1; continue
        try:
            raw = read_image(path)
            files, free = inspect(raw)
            actual = dict(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                          write_protected=bool(raw[15] & 1), free_250_byte_blocks=free,
                          file_count=len(files))
            for key, val in actual.items():
                if val != expected[key]:
                    raise ValueError(f'{key}: expected {expected[key]}, got {val}')
            if 'files' in expected and {k:len(v) for k,v in files.items()} != expected['files']:
                raise ValueError('file inventory mismatch')
            print(f'PASS {name}: {len(files)} files, {free} free blocks'); passed += 1
        except (OSError, ValueError, AssertionError, IndexError, KeyError) as exc:
            print(f'FAIL {name}: {exc}'); failed += 1
    print(f'{passed} passed, {missing} missing, {failed} failed')
    return int(bool(failed or (missing and not a.allow_missing)))

if __name__ == '__main__':
    raise SystemExit(main())
