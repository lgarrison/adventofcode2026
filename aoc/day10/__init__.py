# day 10

import heapq
from collections import deque
from dataclasses import dataclass, field
from itertools import chain
from math import prod

type Point = tuple[int, int]


@dataclass(order=True, slots=True)
class _State:
    heuristic: int
    moves: int
    robots: frozenset[Point] = field(compare=False)


@dataclass(slots=True)
class Region:
    initial_robots: frozenset[Point]
    crystals: frozenset[Point]
    shelters: frozenset[Point]
    shelter_dists: dict[Point, tuple[int, int, int, int]]

    @classmethod
    def parse(cls, lines: list[str]):
        robots = set()
        crystals = set()
        shelters = set()
        clear = set()
        for i, line in enumerate(lines):
            for j, c in enumerate(line):
                match c:
                    case '#':
                        crystals.add((i, j))
                    case '@':
                        robots.add((i, j))
                    case 'S':
                        shelters.add((i, j))
                    case '.':
                        clear.add((i, j))
                    case _:
                        raise ValueError(c)
        new = cls(frozenset(robots), frozenset(crystals), frozenset(shelters), {})
        new.flood_dists(clear)
        return new

    def flood_dists(self, clear):
        # TODO: this should be a reverse flood from the shelters,
        # but I already had nearest_shelter_dist written...
        for p in chain(clear, self.initial_robots, self.shelters):
            self.shelter_dists[p] = self.nearest_shelter_dist(p)

    def part2(self) -> int:
        queue = [self.make_state(0, self.initial_robots)]
        seen = set()
        while queue:
            state = heapq.heappop(queue)
            if self.done(state.robots):
                print(state.moves)
                return state.moves
            if state.robots in seen:
                continue
            seen.add(state.robots)
            for r in self.transitions(state.robots):
                heapq.heappush(queue, self.make_state(state.moves + 1, r))

        raise ValueError('no solution found')

    def transitions(self, robots: frozenset[Point]):
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            yield frozenset(
                p if (p := (r[0] + dy, r[1] + dx)) not in self.crystals else r
                for r in robots
            )

    def done(self, robots: frozenset[Point]) -> bool:
        return all(r in self.shelters for r in robots)

    def make_state(self, moves: int, robots: frozenset[Point]) -> _State:
        return _State(self.heuristic(robots) + moves, moves, robots)

    def heuristic(self, robots: frozenset[Point]) -> int:
        rinputs = [self.shelter_dists[r] for r in robots]
        return sum(max(r[i] for r in rinputs) for i in range(4))

    def nearest_shelter_dist(self, p: Point) -> tuple[int, int, int, int]:
        # ignoring robots
        queue = deque([((0, 0, 0, 0), p)])
        seen = set()
        while queue:
            inputs, cur = queue.popleft()
            if cur in self.shelters:
                return inputs
            if cur in seen or cur in self.crystals:
                continue
            seen.add(cur)
            queue.extend(
                (
                    (
                        inputs[0] + (dx == 1),
                        inputs[1] + (dy == 1),
                        inputs[2] + (dx == -1),
                        inputs[3] + (dy == -1),
                    ),
                    (cur[0] + dy, cur[1] + dx),
                )
                for (dx, dy) in ((-1, 0), (1, 0), (0, -1), (0, 1))
            )
        raise ValueError(f'no reachable shelter from {p}?')

    def part1(self) -> int:
        return sum(sum(self.shelter_dists[r]) for r in self.initial_robots)


def parse(lines: list[str]) -> list[Region]:
    return [Region.parse(r.split('\n')) for r in '\n'.join(lines).split('\n\n')]


def part1(lines: list[str]) -> int:
    regions = parse(lines)
    return prod(r.part1() for r in regions)


def part2(lines: list[str]) -> int:
    regions = parse(lines)
    return prod(r.part2() for r in regions)


EXAMPLES = [
    (
        """\
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
""",
        48384,
        21 * 16 * 34,
    )
]
