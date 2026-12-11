#!/usr/bin/env python3

import subprocess
from pathlib import Path

import numpy as np
from aocd import data, puzzle


def calc_a(input):
    result = 0
    return result


def solve_a(input):
    # print(f"\n{input}")
    result = 0
    forest = np.array([list(line) for line in input.splitlines()])
    rows, cols = forest.shape
    for r in range(rows - 1):
        for c in range(cols - 1):
            # print(f"{r},{c}: {forest[r, c]}")
            if forest[r, c] == "#": # tree found, look for pattern
                for a in range(c + 1, cols): # from one ahead to end of line
                    if forest[r, a] == "#": # another tree, so look for trees in two southern corners
                        dist = a - c
                        if r + dist < rows: # ensure the southern corners are within bounds
                            sw = (r + dist, c)
                            se = (r + dist, a)
                            if forest[sw] == "#" and forest[se] == "#":
                                result += 1
    return result


def calc_b(input):
    result = 0
    return result


def solve_b(input):
    result = 0
    for line in input.splitlines():
        result += calc_b(line)
    return result


def refresh_readme():
    subprocess.run(['/opt/homebrew/bin/aoc', 'download', '--puzzle-only', '--puzzle-file',
                    str(Path(__file__).with_name('README.md')), '-o',
                    '-y', str(puzzle.year), '-d', str(puzzle.day)])


def main():
    result_a = solve_a(data)
    print(f'Answer A: {result_a}')
    if not puzzle.answered_a:
        puzzle.answer_a = result_a
        if puzzle.answered_a:
            refresh_readme()
        return

    result_b = solve_b(data)
    print(f'Answer B: {result_b}')
    if not puzzle.answered_b:
        puzzle.answer_b = result_b
        if puzzle.answered_b:
            refresh_readme()


if __name__ == '__main__':
    main()
