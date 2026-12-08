# Day 02 feedback

## Parts A and B

Both parts are correct and well tested: you split each part into a step function and a solver, checked each step against the examples, and worked around aocd's misparsed examples with your own data. `solve_b` as `solve_a(calc_b(input))` reads exactly like the puzzle. The points below are mostly idioms for things written out by hand.

### Strings already behave like lists

`waypoints=list("roygbv")` (line 5), `program = list(input)` (lines 19 and 46) and `list(furthest_from(here))` (line 49) all convert strings that already support `.index()`, indexing, slicing and iteration. Only `calc_b`'s `program` needs to be a list, because you remove items from it. A module constant also reads clearer in UPPER_CASE:

```python
WAYPOINTS = "roygbv"
```

### Wrap-around distance with `%` (`calc_a`)

The `if diff <= 0` branch is wrap-around arithmetic, which `%` does directly. The one wrinkle is that the same colour means a full lap, not 0:

```python
diff = WAYPOINTS.index(end) - WAYPOINTS.index(start)
return diff % len(WAYPOINTS) or len(WAYPOINTS)
```

`x or y` returns `y` when `x` is 0. Your explicit `if` is easier to read for someone who doesn't know that trick, so this one is a matter of taste.

### Consecutive pairs with `itertools.pairwise` (`solve_a`)

The index loop with an `i == 0` special case is the classic "walk pairs of neighbours" pattern. Prepend the start and let `pairwise` produce the pairs:

```python
from itertools import pairwise

def solve_a(input):
    return sum(calc_a(start, end) for start, end in pairwise('r' + input))
```

`pairwise('r' + 'obb')` gives `('r','o'), ('o','b'), ('b','b')`. This is the change I'd make first: it removes the special case and the manual indexing.

### Rotating a string with slices (`furthest_from`)

The loop steps backwards one colour at a time, and its `i` is never used. The same result is a rotation of the reversed string:

```python
def furthest_from(here):
    order = WAYPOINTS[::-1]
    i = order.index(here)
    return order[i:] + order[:i]
```

`s[i:] + s[:i]` is the standard way to rotate a sequence so it starts at index `i`. I checked it against your three test cases and the other three colours.

### `list.remove` (`calc_b`)

`idx = program.index(here)` followed by `program.pop(idx)` is what `program.remove(w)` does in one call. Setting `here = w` before removing then reads as two separate steps:

```python
if w in program:
    result += w
    program.remove(w)
    here = w
    break
```

### Edge case: unexpected characters

If `program` ever holds a character that isn't a colour, such as a newline from unstripped input, no `w` matches and `while program:` never ends. aocd strips the input, so it can't happen today. Reading `input.txt` yourself without `.strip()` would hang rather than fail.

### Tests

`test_calc_a` packs two values into a list and unpacks them again. Naming them in the parametrize reads more directly:

```python
@pytest.mark.parametrize('start,end,expected', [('r', 'o', 1), ('o', 'b', 3)])
def test_calc_a(start, end, expected):
    assert calc_a(start, end) == expected
```

### Leftovers

- Commented-out debug `print`s in `calc_a`, `solve_a` and `calc_b`. Fine while working, noise afterwards.
- The commented `EXAMPLE NOT UPDATED!` block at the end of `puzzle_test.py` comes from the template, as on day 01.

Performance isn't a concern: `solve_b` runs on the 1,002-character input in about 2 ms.
