import argparse
import json
from pathlib import Path

STEPS = ('sound', 'timing', 'coverage', 'assembled', 'reviewed')


def identifiers(state, key):
    values = state[key]
    if not isinstance(values, list) or not all(isinstance(v, str) and v.strip() for v in values):
        raise ValueError(key)
    if len(set(values)) != len(values):
        raise ValueError(key)
    return set(values)


def receipts(state):
    expected, verified, failed = (identifiers(state, key) for key in ('expected', 'verified', 'failed'))
    if not expected or verified & failed or (verified | failed) - expected:
        raise ValueError('conflicting receipts')
    return sorted(expected - verified), failed


def decide(state):
    missing, failed = receipts(state)
    if not all(isinstance(state[key], bool) for key in ('paused', *STEPS)):
        raise ValueError('expected boolean evidence')
    if state['paused']:
        return {'action': 'paused'}
    if failed:
        return {'action': 'repair', 'failed': sorted(failed)}
    if missing:
        return {'action': 'receive', 'missing': missing}
    return {'action': next((step for step in STEPS if not state[step]), 'hold')}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('state', type=Path)
    print(json.dumps(decide(json.loads(parser.parse_args().state.read_text())), sort_keys=True))


if __name__ == '__main__':
    main()
