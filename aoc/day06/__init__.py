# day 06

from collections import defaultdict
from itertools import combinations, count, product

from .. import TEST


def parse(lines: list[str]) -> dict[int, set[int]]:
    wires = defaultdict(set)
    for line in lines:
        a, rest = line.split('-')
        for b in map(int, rest.split(',')):
            wires[int(a)].add(b)
            wires[b].add(int(a))
    return dict(wires)


def part1(lines: list[str]) -> int:
    wires = parse(lines)

    while len(wires) > 1:
        wires = {a: b for (a, b) in wires.items() if len(b) > 3}
        wires = {a: {bb for bb in b if bb in wires} for (a, b) in wires.items()}
    return next(iter(wires))


def mdist(a: int, b: int, wires: dict[int, set[int]]) -> int:
    todo = {a}
    seen = set()

    for m in count():
        newtodo = set()
        for i in todo:
            if i == b:
                return m
            seen.add(i)
            newtodo |= wires[i]
        todo = newtodo - seen
    raise ValueError()


def find_corners_on_same_edge(
    wires: dict[int, set[int]],
) -> tuple[tuple[int, int], int]:
    corners = [a for (a, b) in wires.items() if len(b) == 2]
    return min(
        ((cpair, mdist(*cpair, wires)) for cpair in combinations(corners, 2)),
        key=lambda t: t[1],
    )


def get_dij_from_baseline(a: int, c1: int, c2: int, dc: int, wires) -> tuple[int, int]:
    d1 = mdist(a, c1, wires)
    d2 = mdist(a, c2, wires)
    return (d1 + d2 - dc) // 2, (d1 - d2 + dc) // 2


def part2(lines: list[str]) -> tuple[int, int]:
    wires = parse(lines)

    if TEST:
        id1 = (11, 20)
        id2 = (10, 22)
        id3 = (12, 20)
        goal = 7
    else:
        id1 = (47, 30)
        id2 = (29, 59)
        id3 = (56, 35)
        goal = 2026

    # need to avoid overlapping diamonds
    (c1, c2), dc = find_corners_on_same_edge(wires)

    dij1 = get_dij_from_baseline(1, c1, c2, dc, wires)
    dij2 = get_dij_from_baseline(2, c1, c2, dc, wires)
    dij3 = get_dij_from_baseline(3, c1, c2, dc, wires)

    # Now find the compatible flip and rotation
    for fx, fy, trans in product((-1, 1), (-1, 1), (False, True)):
        F = lambda c, fx=fx, fy=fy: (c[0] * fx, c[1] * fy)
        T = lambda c, trans=trans: (c[1], c[0]) if trans else c
        add = lambda a, b: (a[0] + b[0], a[1] + b[1])

        t1 = F(T(dij1))
        t1 = (id1[0] - t1[0], id1[1] - t1[1])

        if add(t1, F(T(dij2))) == id2 and add(t1, F(T(dij3))) == id3:
            break
    else:
        raise ValueError()

    dijgoal = get_dij_from_baseline(goal, c1, c2, dc, wires)

    return add(t1, F(T(dijgoal)))


EXAMPLES = [
    (
        """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""",
        6,
        (12, 22),
    ),
]
