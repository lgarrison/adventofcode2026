# day 08

from itertools import count


def T(n: int) -> int:
    return sum(range(1, n + 1))


# oops, this is actually analytic
def triangle_divmod(n: int) -> tuple[int, int]:
    t = 0
    for i in count(1):
        t += i
        if t >= n:
            return i, n - (t - i)
    raise ValueError(n)


def step(seed: str, n: int) -> str:
    return seed + seed[n - 1 : 2 * n - 1][::-1]


def part1(lines: list[str]) -> str:
    seed, start, N = (L.split()[-1] for L in lines)
    start, N = int(start), int(N)

    n = 1
    while len(seed) < start + N:
        seed = step(seed, n)
        n += 1

    return seed[start - 1 : start + N - 1]


def resolve_char(p: int, seed: str):
    S = len(seed)

    while p > S:
        t, offset = triangle_divmod(p - S)
        p = 2 * t - offset

    return seed[p - 1]


def part2(lines: list[str]) -> str:
    seed, start, N = (L.split()[-1] for L in lines)
    start, N = int(start), int(N)

    return ''.join(
        resolve_char(100000000000000 + i, seed) for i in range(start, start + N)
    )


EXAMPLES = [
    (
        """\
Seed: abcde
Password start: 60
Password length: 8
""",
        'dceacbed',
        'edebcaac',
    )
]
