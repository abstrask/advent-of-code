# Day 01 feedback

## Parts A and B

Both solutions are idiomatic: `Counter` plus `most_common` is the standard way to answer "most/least frequent", and `math.prod` over a generator is clean. The points below are small.

### Counting is written twice

`solve_a` and `solve_b` both start with `Counter(map(int, input.split()))`. For two lines that is fine. If a day's parts share more setup, a small helper keeps them in step:

```python
def count_ids(input):
    return Counter(int(s) for s in input.split())
```

### `most_common()[-3:]` for least common

Readable and correct. It sorts every ID, which is irrelevant at this input size. The alternative that only picks three is `heapq.nsmallest(3, hits, key=hits.__getitem__)`, which reads worse. Keep yours.

### Consistency between the parts

Part A passes a generator straight into `math.prod`; part B builds a named list first. Both are fine. The named list in B is easier to `print` while debugging, so if you prefer one style, that is the one to keep.

### `id` shadows a built-in

`for id, _ in ...` (lines 32 and 43) hides Python's `id()` inside those expressions. Harmless here. `n` or `id_` avoids it if your linter starts flagging it.

### Leftovers

- `calc_a`/`calc_b` are unused placeholders, and `test_calc_a`/`test_calc_b` only test those placeholders. Delete both pairs, or leave them as a sign the day didn't need them.
- `solve_a_org` is kept for reference but not tested. Fine as a record; rename or remove it if it confuses later reading.
- The commented `EXAMPLE NOT UPDATED!` block at the end of `puzzle_test.py` comes from the template. It belongs in a template cleanup, not this day.

### Ties

If two IDs have the same count at the cut-off (third and fourth place), both versions pick by input order (`Counter` keeps first-seen order for equal counts). The example has no ties at the cut, and a tie there would make the puzzle's answer ambiguous, so the real input almost certainly avoids it.
