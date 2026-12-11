#!/usr/bin/env python3

import math
import subprocess
import time
from itertools import combinations
from pathlib import Path

import numpy as np
from alive_progress import alive_it
from aocd import data, puzzle

SHOW = False     # draw the grid for each pair
DURATION = 10   # seconds for the whole animation
MAX_DELAY = 0.3  # seconds per frame, upper limit for small inputs
MIN_DELAY = 0.05  # seconds per frame, lower limit for large inputs
MATCH_HOLD = 0  # seconds to hold a frame where a pattern is found


COLOURS = [196, 208, 46, 39]  # tree 1-4: red, orange, green, blue


def draw(lines, corners=(), footer="", redraw=True):
    def paint(r, c, ch):
        for corner, colour in zip(corners, COLOURS):
            if (r, c) == corner:
                return f"\x1b[1;38;5;{colour}m{ch}\x1b[0m"
        return ch

    if redraw:
        print(f"\x1b[{len(lines) + 1}F", end="")  # cursor up to the grid's first line
    else:
        print()  # blank line before each new grid
    print("\n".join(
        "".join(paint(r, c, ch) for c, ch in enumerate(line))
        for r, line in enumerate(lines)
    ))
    print(f"{footer}\x1b[K", flush=True)  # \x1b[K clears leftovers of a longer previous footer


def calc_a(input):
    result = 0
    return result


def solve_a(input):
    # print(f"\n{input}")
    result = 0
    forest = np.array([list(line) for line in input.splitlines()])
    rows, cols = forest.shape
    for r in alive_it(range(rows - 1)):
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


def solve_b_alive(input):
    result = 0
    forest = np.array([list(line) for line in input.splitlines()])
    trees = np.argwhere(forest == "#")
    pairs = combinations(trees, 2)
    total = math.comb(len(trees), 2)
    print(f"\n{len(trees)} trees, {total} pairs")
    # enrich_print=False?
    for (r1, c1), (r2, c2) in alive_it(pairs, total=total): # pyright: ignore[reportArgumentType]
        rd = r2 - r1
        cd = c2 - c1
        (r3, c3) = r1 + cd, c1 - rd
        (r4, c4) = r2 + cd, c2 - rd
        # print(f"({r1}, {c1}) ({r2}, {c2}) ({r3}, {c3}) ({r4}, {c4})")
    return result


def solve_b(input):
    result = 0
    forest = np.array([list(line) for line in input.splitlines()])
    trees = np.argwhere(forest == "#")
    tree_set = {(r, c) for r, c in trees}
    pairs = combinations(trees, 2)
    total = math.comb(len(trees), 2)
    print(f"\n{len(trees)} trees, {total} pairs")
    lines = input.splitlines()
    delay = min(MAX_DELAY, max(MIN_DELAY, DURATION / max(total, 1)))
    if SHOW:
        draw(lines, redraw=False)
    # enrich_print=False?
    for (r1, c1), (r2, c2) in alive_it(pairs, total=total, disable=SHOW): # pyright: ignore[reportArgumentType]
        rd = r2 - r1
        cd = c2 - c1
        (r3, c3) = r2 + cd, c2 - rd
        (r4, c4) = r3 - rd, c3 - cd
        corners = [(r1, c1), (r2, c2), (r3, c3), (r4, c4)]
        found = (r1, c1) == min(corners) and (r3, c3) in tree_set and (r4, c4) in tree_set # min(corners) ensure top-, then left-most starting corner to avoid counting double
        if found:
            result += 1
        if SHOW:
            draw(lines, corners, footer=f"Match #{result}" if found else "")
            time.sleep(MATCH_HOLD if found else delay)
            if found:
                draw(lines, redraw=False)  # leave the match frozen, continue on a fresh grid below
        # else:
        #     print(f"({rd}, {cd}) / ({r1}, {c1}) ({r2}, {c2}) ({r3}, {c3}) ({r4}, {c4}]): {found}")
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
