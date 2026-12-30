import argparse
import hashlib
import json
import re
from itertools import groupby
from pathlib import Path

STEPS = ('sound', 'timing', 'coverage', 'assembled', 'reviewed')
KINDS = ('station', 'local', 'private')
PLAN_HASH = {'sound': 'sound', 'timing': 'timeline'}
SHA = re.compile('[0-9a-f]{64}')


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


def require(condition, what):
    if not condition:
        raise ValueError(what)


def is_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def clips(plan):
    total, ranges = plan.get('frames'), plan.get('ranges')
    require(type(total) is int and total > 0, 'frames')
    require(isinstance(ranges, list), 'ranges')
    require(all(is_sha(plan.get(name)) for name in ('timeline', 'sound')), 'timeline or sound')
    following, keys = 1, set()
    for clip in ranges:
        first, last = clip.get('first'), clip.get('last')
        require(type(first) is int and type(last) is int, 'first or last')
        require(first == following and last >= first, f'gap or overlap at frame {following}')
        require(isinstance(clip.get('beat'), str) and clip['beat'].strip(), 'beat')
        require(clip.get('kind') in KINDS, 'kind')
        require(is_sha(clip.get('key')) and clip['key'] not in keys, 'key')
        require('sha256' in clip and (clip['sha256'] is None or is_sha(clip['sha256'])), 'sha256')
        keys.add(clip['key'])
        following = last + 1
    require(following == total + 1, 'ranges do not end at the last frame')
    return ranges


def order(plan, beat, kind, members):
    ranges = [{name: clip[name] for name in ('first', 'last', 'key')} for clip in members]
    source = json.dumps([plan['timeline'], plan['sound'], beat, kind, ranges], sort_keys=True)
    return {
        'id': hashlib.sha256(source.encode()).hexdigest(),
        'beat': beat,
        'kind': kind,
        'first': ranges[0]['first'],
        'last': ranges[-1]['last'],
        'ranges': ranges,
    }


def orders(plan, claimed):
    def group(clip):
        eligible = clip['sha256'] is None and clip['key'] not in claimed
        return eligible, clip['beat'], clip['kind']

    return [
        order(plan, beat, kind, list(members))
        for (eligible, beat, kind), members in groupby(clips(plan), group)
        if eligible
    ]


def dispatch(plan, state):
    require(isinstance(state.get('paused'), bool), 'paused')
    require(isinstance(state.get('editorial_hold'), bool), 'editorial_hold')
    claimed = identifiers(state, 'claims')
    requests = orders(plan, claimed)
    if state['paused']:
        return {'action': 'paused'}
    result = {'editorial_hold': state['editorial_hold']}
    for step in PLAN_HASH:
        if state.get(step) != plan[PLAN_HASH[step]]:
            return {**result, 'action': step}
    if requests:
        return {**result, 'action': 'dispatch', 'orders': requests}
    waiting = sorted(clip['key'] for clip in plan['ranges'] if clip['sha256'] is None)
    if waiting:
        return {**result, 'action': 'receive', 'missing': waiting}
    return {**result, 'action': 'assemble'}


def main():
    parser = argparse.ArgumentParser(prog='studio.handoff')
    parser.add_argument('state', type=Path)
    parser.add_argument('--plan', type=Path, help='private clip plan; plan render orders')
    given = parser.parse_args()
    try:
        state = json.loads(given.state.read_text())
        if given.plan:
            result = dispatch(json.loads(given.plan.read_text()), state)
        else:
            result = decide(state)
    except (OSError, KeyError, TypeError, AttributeError, ValueError) as error:
        parser.error(f'unusable input, correct it as docs/handoff.md shows: {error}')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
