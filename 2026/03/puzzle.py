#!/usr/bin/env python3

import math
import os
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

GUI = True             # show attempts in a pygame window, with a count of matches
GUI_DURATION = 30       # seconds for the whole run in the window
FPS = 60                # window frame rate cap
CORNER_FADE = [0.98, 0.5, 0.5, 0.5]  # per-frame fade per corner: red keeps a long trail, others fade fast
CORNER_ALPHA = [1, 0.6, 0.5, 0.5]  # stamp strength per corner: red full, others dimmed
SHOW_TREES = False      # draw all trees permanently under the attempts
TREE_RGB = (200, 200, 200)
TEXT_RGB = (255, 255, 255)
CORNER_RGB = [(255, 0, 0), (255, 135, 0), (0, 255, 0), (0, 175, 255)]  # same as COLOURS


class Viz:
    def __init__(self, lines, total, enabled=True):
        self.enabled = enabled
        if not enabled:
            return
        os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
        import pygame
        self.pg = pygame
        pygame.display.init()
        pygame.font.init()
        self.font = pygame.font.Font(None, 36)
        self.rows, self.cols = len(lines), len(lines[0])
        info = pygame.display.Info()
        cell = max(1, min((info.current_h - 100) // self.rows, (info.current_w - 100) // self.cols))
        self.screen = pygame.display.set_mode((self.cols * cell, self.rows * cell))
        pygame.display.set_caption("Day 03")
        self.clock = pygame.time.Clock()
        self.trees = np.array([[ch == "#" for ch in line] for line in lines])
        self.try_a = np.zeros((len(CORNER_RGB), self.rows, self.cols))  # one alpha layer per corner
        self.pairs_per_frame = max(1, total // (GUI_DURATION * FPS))
        self.count = 0
        self.found = 0

    def step(self, corners, found):
        if not self.enabled:
            return
        for layer, (r, c) in enumerate(corners):
            if 0 <= r < self.rows and 0 <= c < self.cols:  # numpy would wrap negative indices
                self.try_a[layer, r, c] = CORNER_ALPHA[layer]
        self.found += found
        self.count += 1
        if self.count % self.pairs_per_frame == 0:
            self._frame()

    def close(self):
        if not self.enabled:
            return
        self._frame()
        while self.enabled:  # keep the last frame up until the window is closed
            self._events()
            self.clock.tick(30)

    def _events(self):
        for event in self.pg.event.get():
            if event.type == self.pg.QUIT or (event.type == self.pg.KEYDOWN and event.key == self.pg.K_ESCAPE):
                self.pg.display.quit()
                self.enabled = False  # solving carries on without the window

    def _frame(self):
        self._events()
        if not self.enabled:
            return
        image = np.zeros((self.rows, self.cols, 3))
        if SHOW_TREES:
            image[self.trees] = TREE_RGB
        for layer in [1, 2, 3, 0]:  # red last, so it stays on top
            a = self.try_a[layer][..., None]
            image = image * (1 - a) + np.array(CORNER_RGB[layer]) * a  # attempts blend over trees as they fade
        small = self.pg.surfarray.make_surface(image.transpose(1, 0, 2).astype(np.uint8))
        self.screen.blit(self.pg.transform.scale(small, self.screen.get_size()), (0, 0))
        text = self.font.render(f"{self.found} found", True, TEXT_RGB)
        self.screen.blit(text, (self.screen.get_width() - text.get_width() - 10, 10))
        self.pg.display.flip()
        self.try_a *= np.array(CORNER_FADE)[:, None, None]
        self.clock.tick(FPS)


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
    lines = input.splitlines()
    forest = np.array([list(line) for line in lines])
    trees = np.argwhere(forest == "#").tolist() # Python ints: much faster than numpy scalars in a Python loop
    tree_set = {(r, c) for r, c in trees}
    pairs = combinations(trees, 2)
    total = math.comb(len(trees), 2)
    print(f"\n{len(trees)} trees, {total} pairs")
    viz = Viz(lines, total, enabled=GUI)
    delay = min(MAX_DELAY, max(MIN_DELAY, DURATION / max(total, 1)))
    if SHOW:
        draw(lines, redraw=False)
    # enrich_print=False?
    for (r1, c1), (r2, c2) in alive_it(pairs, total=total, disable=SHOW): # pyright: ignore[reportArgumentType]
        rd = r2 - r1
        cd = c2 - c1
        r3, c3 = r2 + cd, c2 - rd
        r4, c4 = r1 + cd, c1 - rd
        corners = [(r1, c1), (r2, c2), (r3, c3), (r4, c4)]
        found = (r3, c3) in tree_set and (r4, c4) in tree_set and (r1, c1) == min(corners) # min(corners) ensure top-, then left-most starting corner to avoid counting double
        if found:
            result += 1
        viz.step(corners, found)
        if SHOW:
            draw(lines, corners, footer=f"Match #{result}" if found else "")
            time.sleep(MATCH_HOLD if found else delay)
            if found:
                draw(lines, redraw=False)  # leave the match frozen, continue on a fresh grid below
        # else:
        #     print(f"({rd}, {cd}) / ({r1}, {c1}) ({r2}, {c2}) ({r3}, {c3}) ({r4}, {c4}]): {found}")
    viz.close()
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
