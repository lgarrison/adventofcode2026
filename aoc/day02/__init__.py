# day 02

from itertools import pairwise

cycle = {v: k for (k, v) in enumerate('roygbv')}


def dist(a: str, b: str) -> int:
    return (cycle[a] - cycle[b] - 1) % len(cycle) + 1


def part1(lines: list[str]) -> int:
    prog = lines[0]
    return sum(dist(b, a) for (a, b) in pairwise('r' + prog))


def part2(lines: list[str]) -> int:
    prog = lines[0]
    prog = ''.join(sorted(prog, key=lambda c: -dist(c, 'r')))
    return part1([prog])


EXAMPLES = [
    ('obbvb', 16, None),
    ('roygbv', 11, None),
    ('vbgyor', 30, None),
    ('vvvvvv', 35, None),
    ('rybryb', None, 32),
    ('vrvbvg', None, 33),
    ('groovyyoyo', None, 55),
    ('roygbvroygbvroygbv', None, 103),
]
