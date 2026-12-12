# Day 03 feedback

## Part A

Correct, and the approach is sound: anchor on a top-left tree, find a top-right tree on the same row, and check the two bottom corners at the same distance. Using numpy and `forest.shape` keeps the indexing clean. The points below are mostly about the nesting: the corner check sits five levels deep.

### Loop over the trees, not every cell

`np.argwhere` gives the coordinates of every `True` cell, so the outer two loops and the first `if` collapse into one loop that only visits trees. A boolean mask (`forest == '#'`) also lets each corner check read as a plain truth test instead of a comparison:

```python
tree = forest == '#'
rows, cols = forest.shape
for r, c in np.argwhere(tree):
    for c2 in range(c + 1, cols):
        d = c2 - c
        if r + d >= rows:
            break
        if tree[r, c2] and tree[r + d, c] and tree[r + d, c2]:
            result += 1
```

This is the version I'd recommend. Same logic as yours, three levels shallower, and on your input it gives 340.

### `break` when the square no longer fits

Your bounds check `if r + dist <= rows - 1` skips the square, but the loop carries on through the rest of the row, where every wider square is out of bounds too. Once one doesn't fit, none further right will, so `break` ends the loop there. `r + d < rows` is also the usual way to write `r + d <= rows - 1`.

### Names

`a` for the second column reads like a counter. `c2` (or `right`) says what it is. `sw`/`se` as corner names are good.

### Option to learn: a set of coordinates

A set of tree positions removes bounds checks entirely, since a position outside the map is simply not in the set:

```python
trees = {(r, c) for r, line in enumerate(input.splitlines())
         for c, ch in enumerate(line) if ch == '#'}
for r, c in trees:
    for d in range(1, max(rows, cols)):
        if {(r, c + d), (r + d, c), (r + d, c + d)} <= trees:
            result += 1
```

`<=` between sets means "is a subset of", so the condition reads as "all three other corners are trees". It is compact and needs no numpy, but the subset trick is easy to misread, so I'd keep the numpy version above.

### Leftovers

- `calc_a` is an unused placeholder, and `test_calc_a` only tests it.
- Commented-out debug `print`s on lines 16 and 22.

Performance isn't a concern: `solve_a` runs on the 141×141 input in about 10 ms.

## Part B

Solution logic only, not the visualisation.

Correct and a good approach: treat each pair of trees as one edge of a possible square, rotate that edge 90° to derive the other two corners, and look them up in a set. Removing duplicates with `(r1, c1) == min(corners)` is a neat use of tuple ordering, and the comment explains why it's there.

### Derive both corners from the edge

`(r4, c4) = r3 - rd, c3 - cd` builds corner 4 from corner 3, so it reads as a chain of steps. Both new corners are the two ends of the edge, moved by the same rotated vector, which says that more directly:

```python
r3, c3 = r2 + cd, c2 - rd
r4, c4 = r1 + cd, c1 - rd
```

Same values as yours (checked on your input). Each corner now depends only on the edge, not on the other derived corner.

### Plain ints instead of numpy ints (efficiency)

`trees` comes from `np.argwhere`, so every `r1`, `c2`, `rd` and so on is a numpy integer. Arithmetic and tuple comparisons on numpy scalars are several times slower than on Python ints, and this loop does them about a million times. Converting once fixes that:

```python
trees = np.argwhere(forest == "#").tolist()
```

Measured on your input (core loop only, no progress bar or visualisation): **0.59 s → 0.15 s**.

### Cheap checks first (efficiency)

`and` stops at the first false condition, so put the condition that fails most often first. Almost every pair fails the set lookups, so `min()` (which builds a list and compares four tuples) only needs to run for the rare candidates:

```python
if (r3, c3) in tree_set and (r4, c4) in tree_set and (r1, c1) == min(corners):
```

Together with the plain ints and building the `corners` list only when needed: **0.15 s → 0.05 s**, about 12× faster than the original. Nothing here matters at this input size, but the habit of ordering `and` conditions by how often they fail pays off in tighter loops.

### Option to learn: complex numbers as coordinates

A common AoC idiom stores a position as a complex number, `r + c*1j`. Rotating a vector by 90° is then multiplication by `1j` or `-1j`:

```python
d = (z2 - z1) * -1j
z3, z4 = z2 + d, z1 + d
```

That replaces the hand-written `(cd, -rd)` swap with something that says "rotate". The cost: complex numbers don't sort the way tuples do, so the `min()` rule needs a sort key, and `real`/`imag` are floats. It ran in 0.06 s and gave the same 1353. Worth knowing, but your tuple version is easier to read.

### Leftovers

- `forest` and `lines` both call `input.splitlines()`; one call is enough.
- `calc_b` is an unused placeholder, and `calc_b_testdata` is empty.
