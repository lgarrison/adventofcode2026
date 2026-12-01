# day 01

from collections import Counter
from math import prod


def part1(lines: list[str]) -> int:
    c = Counter(int(line) for line in lines)
    return prod(v for v, _ in c.most_common(3))


def part2(lines: list[str]) -> int:
    c = Counter(int(line) for line in lines)
    return prod(v for v, _ in c.most_common()[-3:])


EXAMPLES = [
    (
        """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""",
        186276,
        193050,
    ),
]
