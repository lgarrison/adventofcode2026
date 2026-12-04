# day 04


def can_fold(s: str, n: int) -> bool:
    s: list[str] = list(s)
    for i in range(n, len(s)):
        c = s[i]
        fi = i % n
        if s[fi] == '?':
            s[fi] = s[i]
        if s[fi] != c and '?' not in (s[i], s[fi]):
            return False
    return True


def part1(lines: list[str]) -> int:
    return sum(
        next(i for i in range(1, len(line) + 1) if can_fold(line, i)) for line in lines
    )


def part2(lines: list[str]) -> int:
    return part1([''.join(lines)])


EXAMPLES = [
    ('rgbrgbrgbr\n', 3, None),
    ('?rv\n', 2, None),
    ('o??v???y\n', 5, None),
    ('??bg?v??\n', 4, None),
    ('??b?????\n', 1, None),
    ('???\n', 1, None),
    # p2
    (
        """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
""",
        None,
        16,
    ),
]
