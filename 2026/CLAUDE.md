# Advent of Code 2026

## Helping me during a puzzle

I solve every puzzle myself. Help covers Python language features, the standard library, tooling (uv, pytest, aocd, aoc-cli, Zed) and comparing ways to do a technique in general terms. Keep every answer free of solution hints: nothing about how to approach a puzzle, what its input implies, or what an unsolved part needs.

When I ask how to do something, show the main options with a short snippet each, compare their trade-offs, and recommend one. Answer exactly what I asked.

`puzzle.py` submits unanswered parts when it runs. Ask before running it. Running `uv run pytest` is fine.

aocd's example parsing often picks the wrong example or answer. When tests look off, compare `test_a`/`test_b` with the examples in `<day>/README.md`.

## Feedback on solved days

I ask for feedback on a day (e.g. "feedback on day 02") once I've solved it. Review `<day>/puzzle.py` and `<day>/puzzle_test.py` and write the feedback to `<day>/FEEDBACK.md`, leaving my code files as I wrote them. If `FEEDBACK.md` already exists, add a new section headed with the parts reviewed (e.g. `## Part B`) below the existing ones.

Feedback covers solved parts only. A part is solved when its section in `<day>/README.md` ends with "Your puzzle answer was". If the README shows fewer than both parts solved, it may predate my last solve. Flag it and offer to re-run `aoc download --puzzle-file README.md --input-file input.txt -o -y ${PWD:h:t} -d ${PWD:t}` in the day folder.

What I want from feedback:

- Pythonic code: where my code is mechanical or spelled out, show the Pythonic way to do it, from language idioms (slicing, unpacking, comprehensions) to tools that do it for me. Prefer the standard library (e.g. `collections.Counter` over a hand-built counting dict), but suggest a widely used library (e.g. `numpy`, `more-itertools`, `networkx`) when it's clearly simpler, faster or more elegant, including the `uv add` it needs.
- Alternatives with trade-offs: when there are several ways to do something, compare them briefly and say which you'd pick and why.
- Readability first: recommend the version that reads plainly. Show clever or compact alternatives (e.g. `diff % n or n` for wrap-around) as options to learn, labelled as such, and say when my version is already the better one.
- Type-checker and linter issues (basedpyright, Ruff) the code would raise, with the fix.
- Correctness edge cases the puzzle input might not exercise (ties, missing keys, empty input).
- Efficiency: point out wasted or avoidable work and show the more efficient alternative. Back every efficiency claim by timing my version and the alternative on my real input, and report both times.

Show each suggestion as a short snippet next to the line it replaces. Keep it to the points worth changing.
