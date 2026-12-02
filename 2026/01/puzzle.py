#!/usr/bin/env python3

import math
from collections import Counter

from aocd import data, puzzle


def calc_a(input):
    result = 0
    return result


def solve_a_org(input):
    hits = {}
    for id_string in input.splitlines():
        id = int(id_string)
        hits[id] = hits.get(id, 0) + 1
        # or:
        # if id not in hits:
        #     hits[id] = 0
        # hits[id] += 1

    sorted_hits = sorted(hits, key=lambda k: hits[k], reverse=True)
    top_hits = sorted_hits[:3]
    result = math.prod(top_hits)
    return result


def solve_a(input):
    hits = Counter(map(int, input.split()))
    result = math.prod(id for id, _ in hits.most_common(3))
    return result


def calc_b(input):
    result = 0
    return result


def solve_b(input):
    hits = Counter(map(int, input.split()))
    least_common = [id for id, _ in hits.most_common()[-3:]]
    result = math.prod(least_common)
    return result


def main():
    result_a = solve_a(data)
    print(f'Answer A: {result_a}')
    if not puzzle.answered_a:
        puzzle.answer_a = result_a
        return

    result_b = solve_b(data)
    print(f'Answer B: {result_b}')
    if not puzzle.answered_b:
        puzzle.answer_b = result_b


if __name__ == '__main__':
    main()
