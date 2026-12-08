# day 07
# part 2 solution inspired by 4HbQ on reddit

from dataclasses import dataclass
from fractions import Fraction
from itertools import chain, combinations


@dataclass(frozen=True, slots=True)
class Point:
    i: Fraction
    j: Fraction

    @classmethod
    def parse(cls, s: str) -> Point:
        return cls(*(Fraction(i) for i in s.split(',')))

    def __add__(self, right: Point) -> Point:
        return Point(self.i + right.i, self.j + right.j)

    def __sub__(self, right: Point) -> Point:
        return Point(self.i - right.i, self.j - right.j)

    def __neg__(self) -> Point:
        return Point(-self.i, -self.j)

    def __mul__(self, right: int) -> Point:
        return Point(self.i * right, self.j * right)

    def __truediv__(self, right: int) -> Point:
        return Point(self.i / right, self.j / right)

    def __str__(self) -> str:
        return f'{self.i},{self.j}'


@dataclass(slots=True)
class PointAt:
    name: str
    pos: Point


@dataclass(slots=True)
class PointOffset:
    name: str
    base: str
    delta: Point


@dataclass(slots=True)
class PointBetween:
    name: str
    a: str
    b: str

    def __eq__(self, right):
        if not isinstance(right, PointBetween):
            return False
        return (self.a == right.a and self.b == right.b) or (
            self.b == right.a and self.a == right.b
        )

    def __str__(self):
        return f'between {self.a}, {self.b}'


def parse(
    lines: list[str],
) -> tuple[list[PointAt], list[PointOffset], list[PointBetween]]:
    points = []
    offsets = []
    mids = []
    for line in lines:
        match line.split():
            case [name, 'is', 'at', pos]:
                points.append(PointAt(name, Point.parse(pos)))
            case [name, 'is', offset, 'from', base]:
                offsets.append(PointOffset(name, base, Point.parse(offset)))
            case [name, 'is', 'between', a, 'and', b]:
                mids.append(PointBetween(name, a, b))
            case _:
                raise ValueError(line)

    return points, offsets, mids


def loc_of(a: str, tree: dict) -> Point:
    node = tree[a]
    match node:
        case PointAt(_, pos):
            return pos
        case PointOffset(_, base, offset):
            return offset + loc_of(base, tree)
        case PointBetween(_, p, q):
            return (loc_of(p, tree) + loc_of(q, tree)) / 2
        case _:
            raise ValueError(node)


def part1(lines: list[str]) -> str:
    tree = {p.name: p for p in chain(*parse(lines))}
    return str(loc_of('SHOVEL', tree))


def augment(offsets: list[PointOffset], mids: list[PointBetween]):
    off = {(o.base, o.name): o.delta for o in offsets} | {
        (o.name, o.base): -o.delta for o in offsets
    }

    def link(base: str, name: str, delta: Point = Point(Fraction(0), Fraction(0))):
        offsets.append(PointOffset(name, base, delta))
        off[base, name] = delta
        off[name, base] = -delta

    for m1, m2 in combinations(mids, 2):
        if m1 == m2:
            link(m1.name, m2.name)
        if m1.name == m2.name:
            if m1.a == m2.a:
                link(m1.b, m2.b)
            if m1.b == m2.a:
                link(m1.a, m2.b)
            if m1.a == m2.b:
                link(m1.b, m2.a)
            if m1.b == m2.b:
                link(m1.a, m2.a)
        if (d := off.get((m1.a, m2.a))) is not None and d == off.get((m1.b, m2.b)):
            link(m1.name, m2.name, d)
        if (d := off.get((m1.a, m2.b))) is not None and d == off.get((m1.b, m2.a)):
            link(m1.name, m2.name, d)


def propagate(
    name: str,
    points: list[PointAt],
    offsets: list[PointOffset],
    mids: list[PointBetween],
) -> Point:
    pos = {p.name: p.pos for p in points}
    while name not in pos:
        nknown = len(pos)
        for o in offsets:
            if o.base in pos:
                pos[o.name] = pos[o.base] + o.delta
            if o.name in pos:
                pos[o.base] = pos[o.name] - o.delta
        for m in mids:
            if m.a in pos and m.b in pos:
                pos[m.name] = (pos[m.a] + pos[m.b]) / 2
            if m.name in pos and m.a in pos:
                pos[m.b] = pos[m.name] * 2 - pos[m.a]
            if m.name in pos and m.b in pos:
                pos[m.a] = pos[m.name] * 2 - pos[m.b]
        if len(pos) == nknown:
            raise ValueError(name)
    return pos[name]


def part2(lines: list[str]) -> str:
    points, offsets, mids = parse(lines)
    augment(offsets, mids)
    return str(propagate('X', points, offsets, mids))


EXAMPLES = [
    (
        """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""",
        '10185,13797',
        None,
    )
]
