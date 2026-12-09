# day 09

import heapq
from dataclasses import dataclass, field

type Point = tuple[int, int]
type Board = dict[Point, str]


def parse(lines: list[str]) -> Board:
    return {(i, j): c for i, line in enumerate(lines) for j, c in enumerate(line)}


def neighbor_points(p: Point) -> list[Point]:
    return [(p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0] + 1, p[1]), (p[0], p[1] - 1)]


def neighbor_vals(p: Point, board: Board) -> list[str]:
    return [board.get(np, '#') for np in neighbor_points(p)]


compat = {
    '|': ['F7|', '|FL#', '|LJ', '|7J#'],
    '-': ['-LJ#', '-7J', '-F7#', '-FL'],
    'F': ['-LJ#', '-7J', '|LJ', '|7J#'],
    '7': ['-LJ#', '|FL#', '|LJ', '-FL'],
    'L': ['F7|', '-7J', '-F7#', '|7J#'],
    'J': ['F7|', '|FL#', '-F7#', '-FL'],
}


def transitions(board: Board, nmax: int = 1):
    for p in board:
        for s in solve(p, board, nmax=nmax):
            yield (p, s)


def solve(p: Point, board: Board, nmax: int = 1) -> list[str]:
    c = board.get(p)
    if c != '.':
        return []
    neigh = neighbor_vals(p, board)
    traces = set(compat)
    for t in set(compat):
        for n, pat in zip(neigh, compat[t]):
            if n != '.' and n not in pat:
                traces.remove(t)
                break

    if 0 < len(traces) <= nmax:
        return list(traces)
    return []


def score(board: Board) -> int:
    costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }
    return sum(costs.get(c, 0) * (1 + p[0] + 1000 * p[1]) for p, c in board.items())


def display(board: Board) -> None:
    extents = max(p[0] for p in board), max(p[1] for p in board)

    for i in range(extents[0] + 1):
        for j in range(extents[1] + 1):
            print(board.get((i, j), '?'), end='')
        print()


def part1_board(lines: list[str]) -> Board:
    board = parse(lines)
    queue = list(transitions(board))
    while len(queue):
        cur = queue.pop()
        if board[cur[0]] == cur[1]:
            continue
        assert board[cur[0]] == '.'
        board[cur[0]] = cur[1]
        queue.extend(
            (np, v) for np in neighbor_points(cur[0]) for v in solve(np, board)
        )

    return board


def part1(lines: list[str]) -> int:
    return score(part1_board(lines))


@dataclass(order=True)
class HeapItem:
    nleft: int
    board: Board = field(compare=False)


def part2(lines: list[str]) -> int:
    board_ = part1_board(lines)
    nleft_ = sum(v == '.' for v in board_.values())

    queue = [
        HeapItem(nleft_ - 1, board_ | {t[0]: t[1]}) for t in transitions(board_, nmax=2)
    ]
    while len(queue):
        cur = heapq.heappop(queue)
        if cur.nleft == 0:
            return score(cur.board)
        for t in transitions(cur.board, nmax=2):
            heapq.heappush(queue, HeapItem(cur.nleft - 1, cur.board | {t[0]: t[1]}))
    raise ValueError()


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
