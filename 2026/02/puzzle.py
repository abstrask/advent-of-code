#!/usr/bin/env python3

from aocd import data, puzzle

waypoints=list("roygbv")

def calc_a(start, end):
    diff = waypoints.index(end) - waypoints.index(start)
    if diff <= 0:
        dist = diff + (len(waypoints))
    else:
        dist = diff
    # print(f"\n{start} ({waypoints.index(start)}) -> {end} ({waypoints.index(end)}) = {diff} -> {dist}")
    return dist


def solve_a(input):
    result = 0
    program = list(input)

    # print(f"\n{input} ({len(input)})")
    for i in range(len(program)):
        if i == 0:
            start = "r"
        else:
            start = program[i-1]
        end = program[i]
        dist = calc_a(start, end)
        # print(f"{start} -> {end}: {dist}")
        result += dist
    return result


def furthest_from(here):
    result = ''
    furthest = here
    for i in range(len(waypoints)):
        fi = waypoints.index(furthest)
        result += furthest
        furthest = waypoints[fi - 1]
    return result


def calc_b(input):
    result = ""
    program = list(input)
    here = 'r'
    while program:
        for w in list(furthest_from(here)):
            # print(f"here: {here}, w: {w}, program: {program}, result: {result}")
            if w in program:
                result += w
                here = w
                idx = program.index(here)
                program.pop(idx)
                break
    return result


def solve_b(input):
    optimal = calc_b(input)
    result = solve_a(optimal)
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
