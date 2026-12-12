# day 11

from dataclasses import dataclass
from math import inf
from typing import Self


def part1(lines: list[str]) -> int:
    acc = 2026
    for line in lines:
        acc = eval(line.split('=')[1] + (' else acc' if 'if' in line else ''))
    return acc


@dataclass(slots=True)
class Range:
    start: int | None
    stop: int | None

    def __add__(self, right: int) -> Range:
        return Range(
            self.start + right if self.start is not None else None,
            self.stop + right if self.stop is not None else None,
        )

    def __sub__(self, right: int) -> Range:
        return Range(
            self.start - right if self.start is not None else None,
            self.stop - right if self.stop is not None else None,
        )

    def __isub__(self, right: int) -> Self:
        if self.start:
            self.start -= right
        if self.stop:
            self.stop -= right
        return self

    def __len__(self) -> int:
        if self.stop is None or self.start is None:
            raise ValueError(self)
        return max(self.stop - self.start, 0)

    def _and(self, right) -> tuple[int | None, int | None]:
        return (
            max(self.start, right.start, key=lambda x: x if x is not None else -inf),
            min(self.stop, right.stop, key=lambda x: x if x is not None else inf),
        )

    def __and__(self, right) -> Range:
        return Range(*self._and(right))

    def __invert__(self) -> Range:
        if self.start is None:
            return Range(self.stop, None)
        elif self.stop is None:
            return Range(None, self.start)
        else:
            raise ValueError(self)

    def __neg__(self) -> Range:
        return Range(
            -self.stop + 1 if self.stop is not None else None,
            -self.start + 1 if self.start is not None else None,
        )

    def __or__(self, right: Range) -> Range | None:
        if (right.start is None or self.stop is None or right.start <= self.stop) and (
            right.stop is None or self.start is None or right.stop >= self.start
        ):
            return Range(
                min(
                    self.start, right.start, key=lambda x: x if x is not None else -inf
                ),
                max(self.stop, right.stop, key=lambda x: x if x is not None else inf),
            )
        else:
            # Can't be represented by a single range
            return None


def condrange(parts) -> Range:
    term = int(parts[3])
    if parts[2] == '<':
        return Range(None, term)
    else:
        return Range(term + 1, None)


def merge_ranges(ranges: list[Range]) -> list[Range]:

    i = 0
    while i < len(ranges):
        j = i + 1
        while j < len(ranges):
            merged = ranges[i] | ranges[j]
            if merged:
                del ranges[j]
                ranges[i] = merged
            else:
                j += 1
        i += 1

    return ranges


def part2(lines: list[str]) -> int:
    ranges = [Range(2026, 2027)]

    for line in lines[::-1]:
        match line.split():
            case (_, '=', _, '+', term, *cond):
                newranges = []
                for r in ranges:
                    if cond:
                        cr = condrange(cond)
                        r1 = (r - int(term)) & cr
                        r2 = r & ~cr
                        if len(r1) > 0:
                            newranges.append(r1)
                        if len(r2) > 0:
                            newranges.append(r2)
                    else:
                        r -= int(term)
                        newranges.append(r)
            case (_, '=', term, '-', 'acc', *cond):
                newranges = []
                for r in ranges:
                    if cond:
                        cr = condrange(cond)
                        r1 = (-r + int(term)) & cr
                        r2 = r & ~cr
                        if len(r1) > 0:
                            newranges.append(r1)
                        if len(r2) > 0:
                            newranges.append(r2)
                    else:
                        r = -r + int(term)
                        newranges.append(r)
            case _:
                raise ValueError(line)
        ranges = merge_ranges(newranges)
    return sum(len(r) for r in ranges)


EXAMPLES = [
    (
        """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
""",
        3545,
        40,
    ),
]
