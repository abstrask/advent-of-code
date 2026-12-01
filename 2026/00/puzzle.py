#!/usr/bin/env python3

from aocd import data, puzzle


def calc_a(input):
    result = 0
    return result


def solve_a(input):
    result = 0
    for line in input.splitlines():
        result += calc_a(line)
    return result


def calc_b(input):
    result = 0
    return result


def solve_b(input):
    result = 0
    for line in input.splitlines():
        result += calc_b(line)
    return result


def main():
    result_a = solve_a(data)
    print(f'Answer A: {result_a}')
    if not puzzle.answered_a:
        puzzle.answer_a = result_a

    if puzzle.answered_a:
        result_b = solve_b(data)
        print(f'Answer B: {result_b}')
        if not puzzle.answered_b:
            puzzle.answer_b = result_b


if __name__ == '__main__':
    main()
