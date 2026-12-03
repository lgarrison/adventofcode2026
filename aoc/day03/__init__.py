# day 03

from collections import defaultdict

type Coord = tuple[int, int]


def parse_trees(lines: list[str]) -> tuple[dict[int, set[int]], set[Coord]]:
    rowtrees = defaultdict(set)
    alltrees = set()
    for i, line in enumerate(lines):
        for j, c in enumerate(line):
            if c == '#':
                rowtrees[i].add(j)
                alltrees.add((i, j))
    return dict(rowtrees), alltrees


def part1(lines: list[str]) -> int:
    rowtrees, alltrees = parse_trees(lines)

    count = 0
    # For each tree, walk its row to the right.
    # For each tree found, check up for the
    # matching two trees to make a square.
    for i, rowset in rowtrees.items():
        for j in rowset:
            for j2 in rowset:
                if j <= j2:
                    continue
                L = j - j2
                # up
                count += (i + L, j) in alltrees and (i + L, j2) in alltrees

    return count


def part2(lines: list[str]) -> int:
    count = 0

    _, alltrees = parse_trees(lines)
    for i, j in alltrees:
        for ii, jj in alltrees:
            if i == ii and j == jj or not (i > ii and j >= jj):
                continue
            di = i - ii
            dj = j - jj
            count += (i + dj, j - di) in alltrees and ((ii + dj, jj - di) in alltrees)
    return count


EXAMPLES = [
    (
        """\
#...#
.....
.....
.....
#...#
""",
        1,
        None,
    ),
    (
        """\
.#..#
.....
.....
.#..#
.....
""",
        1,
        None,
    ),
    (
        """\
.....
.....
.##..
.##..
.....
""",
        1,
        None,
    ),
    (
        """\
#.###
.##.#
##.##
.#.#.
.##.#
""",
        1,
        None,
    ),
    (
        """\
#..#
.##.
.##.
#..#
""",
        2,
        None,
    ),
    (
        """\
#...#
.....
..#.#
.....
#.#.#
""",
        2,
        None,
    ),
    (
        """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
        2,
        None,
    ),
    (
        """\
.##..
.##.#
.....
#.##.
..##.
""",
        2,
        None,
    ),
    (
        """\
#.#.#
.....
#.#.#
.....
#.#.#
""",
        5,
        None,
    ),
    (
        """\
#####
#####
#####
#####
#####
""",
        30,
        None,
    ),
    # p2
    (
        """\
#...#
.....
.....
.....
#...#
""",
        None,
        1,
    ),
    (
        """\
.#...
....#
.....
#....
...#.
""",
        None,
        1,
    ),
    (
        """\
..#..
.....
#...#
.....
..#..
""",
        None,
        1,
    ),
    (
        """\
....#..
.......
#......
.......
......#
.......
..#....
""",
        None,
        1,
    ),
    (
        """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
        None,
        6,
    ),
    (
        """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""",
        None,
        6,
    ),
    (
        """\
#.###
.##.#
##.##
.#.#.
.##.#
""",
        None,
        5,
    ),
    (
        """\
#######
#######
#######
#######
#######
#######
#######
""",
        None,
        196,
    ),
]
