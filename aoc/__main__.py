import argparse
import importlib
from importlib.resources import files

import aoc

parser = argparse.ArgumentParser()
parser.add_argument('day', type=int)
parser.add_argument('--test', '-t', action='store_true')

args = parser.parse_args()

aoc.TEST = args.test

day_name = f'day{args.day:02d}'
day_module = importlib.import_module('.' + day_name, __package__)

if args.test:
    for example, p1, p2 in day_module.EXAMPLES:
        if p1 is not None:
            p1ours = day_module.part1(example.splitlines())
            print(p1ours)
            assert p1ours == p1, (p1ours, p1)

        if p2 is not None:
            p2ours = day_module.part2(example.splitlines())
            print(p2ours)
            assert p2ours == p2, (p2ours, p2)
else:
    puzzle_input = (
        (files(__package__) / day_name / 'input.txt').read_text().splitlines()
    )

    print(day_module.part1(puzzle_input))
    print(day_module.part2(puzzle_input))
