#!/usr/bin/env python3
"""Check published bytes and report structure only, not private-source execution."""
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
folder = root / 'publications' / 'accelerator-formation'
manifest = json.loads((folder / 'manifest.json').read_text())
for name, expected in manifest['files'].items():
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != expected:
        raise SystemExit(f'Integrity mismatch: {name}')
record = json.loads((folder / 'receipt.json').read_text())
assert record['source_archive_sha256'] == manifest['examined_v06_archive_sha256']
assert record['case_count'] == len(record['cases']) == record['verified_replays'] == 7
assert [x['id'] for x in record['cases']] == ['A01','A02','A03','A04','N01','N02','N03']
assert len({x['receipt_digest'] for x in record['cases']}) == 7
for case in record['cases']:
    assert case['expected'] == case['gate']
    assert case['replay'] == 'VERIFIED' and case['physical_output'] is False
    assert all(re.fullmatch(r'[0-9a-f]{64}', case[key]) for key in ('child_source_sha256','receipt_digest'))
assert manifest['private_source_published'] is False
assert manifest['independent_reproduction'] is False
print('Public publication integrity and record structure verified; owner-held source not executed.')
