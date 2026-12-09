# day 09

from dataclasses import dataclass

type Point = tuple[int, int]

U, R, D, L = 1, 2, 4, 8
ALL = U | R | D | L
EACH = (U, R, D, L)
OPP = {U: D, R: L, D: U, L: R}
SHAPES = {'|': U | D, '-': L | R, 'F': R | D, '7': L | D, 'L': U | R, 'J': U | L}
TO_SHAPE = {v: k for (k, v) in SHAPES.items()}
COSTS = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


@dataclass
class Board:
    on: dict[Point, int]
    off: dict[Point, int]

    @classmethod
    def parse(cls, lines: list[str]) -> Board:
        cells = {
            (i, j): c
            for i, line in enumerate(lines)
            for j, c in enumerate(line)
            if c != '#'
        }
        on = {p: SHAPES.get(c, 0) for p, c in cells.items()}
        off = {p: 0 if c == '.' else ALL & ~on[p] for p, c in cells.items()}
        return cls(on, off)

    def update(self, p: Point):
        on, off = self.on[p], self.off[p]
        for d in EACH:
            q = shift(p, d)
            if q not in self.on:
                off |= d
            else:
                if self.off[q] & OPP[d]:
                    off |= d
                if self.on[q] & OPP[d]:
                    on |= d
            del q

        if on.bit_count() == 2:
            off |= ALL & ~on
        if off.bit_count() == 2:
            on |= ALL & ~off

        if (on & off) or on.bit_count() > 2 or (ALL & ~off).bit_count() < 2:
            raise ValueError(p)

        changed = (on != self.on[p]) or (off != self.off[p])
        self.on[p] = on
        self.off[p] = off
        return changed

    def score(self):
        tot = 0
        for p, v in self.on.items():
            if v.bit_count() == 2:
                tot += COSTS[TO_SHAPE[v]] * (1 + p[0] + 1000 * p[1])
        return tot

    def check_loops(self) -> set[Point]:
        # Walk chains from beginning to end.
        # If the beginning and end are adjacent, then need to turn the edge between them off.
        seen = set()
        changed = set()
        for head, v in self.on.items():
            if v.bit_count() != 1 or head in seen:  # an open-ended start
                continue
            seen.add(head)

            tail, n = self.walk(head, seen)

            if n <= 2:
                continue

            for d in EACH:
                if shift(head, d) == tail and not self.off[head] & d:
                    self.off[head] |= d
                    changed |= {head, tail}

        return changed

    def walk(self, head: Point, seen: set[Point]) -> tuple[Point, int]:
        d = self.on[head]
        p = head
        n = 1
        while True:
            p = shift(p, d)
            seen.add(p)
            n += 1
            d = self.on[p] & ~OPP[d]  # turn off the way we came from
            if not d:
                break
        return p, n


def shift(p: Point, dir: int) -> Point:
    if dir == U:
        return p[0] - 1, p[1]
    if dir == R:
        return p[0], p[1] + 1
    if dir == D:
        return p[0] + 1, p[1]
    if dir == L:
        return p[0], p[1] - 1
    raise ValueError(dir)


def resolve(board: Board, queue: list[Point]):
    while queue:
        p = queue.pop()
        if board.update(p):
            queue.extend(q for d in EACH if (q := shift(p, d)) in board.on)


def part1(lines: list[str]) -> int:
    board = Board.parse(lines)

    queue = list(board.on)
    resolve(board, queue)

    return board.score()


def part2(lines: list[str]) -> int:
    board = Board.parse(lines)

    queue = list(board.on)
    while queue:
        resolve(board, queue)
        queue.extend(board.check_loops())

    assert all(v.bit_count() == 2 for v in board.on.values())
    return board.score()


EXAMPLES = [
    (
        """\
...#..
......
F...F.
L..7..
......
...#..
""",
        290521,
        662985,
    ),
    (
        """\
F-7
|#|
L-J
""",
        50104,
        None,
    ),
    (
        """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""",
        1853455,
        2663193,
    ),
]
