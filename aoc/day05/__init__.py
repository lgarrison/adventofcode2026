# day 05

import re


def parse_buttons(line: str) -> set:
    buttons = set()
    for s in line.split():
        if m := re.match(r'\[(\d)\]', s):
            buttons.add(lambda d, m=m: (d if d != '0' else '') + m[1])
        elif m := re.match(r'\[\*(\d)\]', s):
            buttons.add(lambda d, m=m: str(int(d) * int(m[1])))
        elif m := re.match(r'\[/(\d)\]', s):
            buttons.add(lambda d, m=m: str(int(d) // int(m[1])))
        elif m := re.match(r'\[(\d)->(\d)\]', s):
            buttons.add(lambda d, m=m: d.replace(m[1], m[2]))
        elif m := re.match(r'\[oct\]', s):
            buttons.add(lambda d, m=m: oct(int(d))[2:])
        elif m := re.match(r'\[bksp\]', s):
            buttons.add(lambda d, m=m: d[:-1] if len(d) > 1 else '0')
        else:
            raise ValueError(s)

    buttons = {lambda d, b=b: v if len(v := b(d)) <= 4 else d for b in buttons}

    return buttons


def visit(start: str, n: int | None, buttons: set) -> int:
    visited = set()
    queue = [(start, 0)]

    while queue:
        state, depth = queue.pop()
        visited.add((state, depth))
        if depth == n:
            continue
        for b in buttons:
            nxt = (b(state), depth + 1 if n else 0)
            if nxt not in visited:
                queue.append(nxt)
                visited.add(nxt)
    return sum({int(v[0]) for v in visited})


def part1(lines: list[str]) -> int:
    buttons = parse_buttons(lines[0])
    return visit('0', 3, buttons)


def part2(lines: list[str]) -> int:
    buttons = parse_buttons(lines[0])
    return visit('0', None, buttons)


EXAMPLES = [
    ('[9] [*9] [/2] [1->9] [oct] [bksp]', 4268, 35332647),
]
