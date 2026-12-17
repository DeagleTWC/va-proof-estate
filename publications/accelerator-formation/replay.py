#!/usr/bin/env python3
"""Owner-held source replay, offline finite mathematical examination only.
Requires the unchanged v0.6 archive from the research steward. No equipment,
network, drivers, hardware instructions or physical actuation are involved.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import zipfile
from fractions import Fraction

ARCHIVE_SHA256 = '0f5501db9404c07e022ef1917a5a888c48b80cf612cf77b3cf1990771193a7a1'


def node(name, cap):
    # Dimensionless exact quantities; not hardware units or telemetry.
    return {'id': name, 'convertible': '2', 'retained_heat': '1', 'capacity': cap}


def run_bank(archive):
    archive = Path(archive)
    if hashlib.sha256(archive.read_bytes()).hexdigest() != ARCHIVE_SHA256:
        raise ValueError('Owner-held source archive does not match the examined bytes')
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        with zipfile.ZipFile(archive) as z:
            for name in z.namelist():
                path = directory / name
                if not path.resolve().is_relative_to(directory.resolve()):
                    raise ValueError('Invalid archive path')
            z.extractall(directory)
        sys.path.insert(0, str(directory / 'VERITA_NATIVE_NEW_K_ONLY_v0_6'))
        try:
            from new_k_network_gen import (make_network_spec, write_network_child,
                run_network_child, replay_network_receipt)
            cases = []
            def examine(label, track, nodes, edges, conversions, expected,
                        control=None, active=False):
                spec = make_network_spec(nodes, edges, conversions)
                path = directory / (label + '.py')
                write_network_child(spec, path)
                initial = run_network_child(spec, path)
                observation = None
                if control:
                    observation = {'before': copy.deepcopy(spec['nodes']),
                        'after': copy.deepcopy(initial['decision']['result']['after'])}
                    control(observation)
                receipt = run_network_child(spec, path, observation, active=active)
                replay = replay_network_receipt(receipt)
                result = receipt['decision']
                if result['decision'] != expected or replay['decision'] != 'VERIFIED':
                    raise AssertionError(f'{label}: unexpected outcome or replay')
                if result['physical_output'] or result['external_authority_proven']:
                    raise AssertionError('Out-of-scope claim')
                # Carry only synthetic input/results and source identity, not code.
                cases.append({'id': label, 'track': track, 'expected': expected,
                    'gate': result['decision'], 'invariants': result['invariants'],
                    'computed_candidate_total_before': result['result']['total_before'],
                    'computed_candidate_total_after': result['result']['total_after'],
                    'computed_candidate_residuals': [n['residual'] for n in result['result']['after']],
                    'observed_control_net_total': None if observation is None else str(sum(
                        Fraction(n['convertible']) + Fraction(n['retained_heat'])
                        for n in observation['after'])),
                    'child_source_sha256': receipt['child_source_sha256'],
                    'receipt_digest': receipt['receipt_digest'],
                    'replay': replay['decision'], 'evidence_class': result['evidence_class'],
                    'physical_output': result['physical_output']})
            def compensated(observation):
                for n, change in zip(observation['after'], (Fraction(1,8), Fraction(-1,8), Fraction(0))):
                    n['retained_heat'] = str(Fraction(n['retained_heat']) + change)
                    n['residual'] = str(Fraction(n['capacity']) - Fraction(n['retained_heat']))
            def changed_original(observation):
                observation['before'][0]['convertible'] = '9/4'
            # Two distinct directed relationships; no tenant authentication claims.
            nodes = [node(n, '4') for n in ('A', 'B', 'C')]
            edges = [{'from':'A','to':'B','amount':'1/4'}, {'from':'B','to':'C','amount':'1/8'}]
            conversions = {'A':'1/2','B':'1/4','C':'0'}
            examine('A01','local_accounting',nodes,edges,conversions,'ALLOW')
            examine('A02','local_accounting',nodes,edges,conversions,'REFUSE',compensated)
            examine('A03','local_accounting',nodes,edges,conversions,'HALT',changed_original,True)
            alternative = [{'from':'A','to':'C','amount':'1/4'}, {'from':'C','to':'B','amount':'1/8'}]
            examine('A04','local_accounting',nodes,alternative,conversions,'ALLOW')
            # Same abstract proposal under three distinct current capacity states.
            for suffix, capacity, expected in [('01','2','ALLOW'),('02','3/2','REFUSE'),('03','5/4','REFUSE')]:
                nodes = [node('X','4'),node('Y',capacity)]
                flows = [{'from':'X','to':'Y','amount':'1/2'}]
                examine('N'+suffix,'capacity_margin',nodes,flows,{'X':'0','Y':'0'},expected)
            return {'schema':'va-accelerator-formation-examination/v1',
                'source_archive_sha256':ARCHIVE_SHA256, 'scope':'Exact dimensionless finite-network mathematics; no device output, authenticated authority, vendor implementation or hardware qualification',
                'case_count':len(cases),'verified_replays':len(cases),'cases':cases}
        finally:
            sys.path.pop(0)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('owner_held_v06_archive', type=Path)
    p.add_argument('--compare', type=Path, help='Reproduce the frozen public result exactly')
    args = p.parse_args()
    report = run_bank(args.owner_held_v06_archive)
    content = json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + '\n'
    if args.compare and content != args.compare.read_text(encoding='utf-8'):
        raise SystemExit('REPLAY DIVERGENCE')
    print(content,end='')

if __name__ == '__main__':
    main()
