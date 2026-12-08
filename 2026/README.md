# Advent of Code 2026

> [!NOTE]
> Each day's `FEEDBACK.md` is review written by an AI agent (Claude), and only after I've solved that day's puzzle myself. The solutions are mine; the feedback reviews them afterwards.

## Setup

Session cookie lives in `~/.adventofcode.session` (read by `aoc`), with `~/.config/aocd/token` symlinked to it (read by `aocd`).

Dependencies are managed with uv from `pyproject.toml`. Add a library when a puzzle needs it: `uv add numpy`.

## Daily flow

Replace `01`/`1` with the day.

```bash
cp -r 00 01 && cd 01
aoc download --puzzle-file README.md --input-file input.txt -o -y ${PWD:h:t} -d ${PWD:t}
uv run pytest -s puzzle_test.py   # examples
uv run puzzle.py                  # real input, submits unanswered parts
```

After solving part A, re-download to get part B into `README.md` (same `aoc download` command).
