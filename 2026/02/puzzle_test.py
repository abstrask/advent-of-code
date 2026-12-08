import pytest
from aocd import puzzle as p
from puzzle import calc_a, calc_b, furthest_from, solve_a, solve_b

# Setup

test_a = []
test_b = []
for e in p.examples:
    if e.answer_a:
        test_a.append((e.input_data, e.answer_a))
    if e.answer_b:
        test_b.append((e.input_data, e.answer_b))

if test_a:
    for t in test_a:
        print(f'\nInput A:\n{t[0]}')
        print(f'Expected A: {t[1]}')
if test_b:
    for t in test_b:
        print(f'\nInput B:\n{t[0]}')
        print(f'Expected B: {t[1]}')



# PART A

# Intermediate tests

calc_a_testdata = [
    (['r','o'], 1),
    (['o','b'], 3),
    (['b','b'], 6),
    (['b','v'], 1),
    (['v','b'], 5)
]
@pytest.mark.parametrize('test_input,expected', calc_a_testdata)
def test_calc_a(test_input, expected):
    assert calc_a(test_input[0], test_input[1]) == expected


# Solution tests

# aocd does not parse the examples for this part correctly
solve_a_testdata = [
    ('obbvb', 16),
    ('roygbv', 11),
    ('vbgyor', 30),
    ('vvvvvv', 35)
]
@pytest.mark.parametrize('test_input,expected', solve_a_testdata, ids=range(len(solve_a_testdata)))
def test_solve_a(test_input, expected):
    assert solve_a(test_input) == expected


# PART B

if p.answered_a:

    # Intermediate tests

    furthest_testdata = [
        ('r', 'rvbgyo'),
        ('y', 'yorvbg'),
        ('b', 'bgyorv')
    ]
    @pytest.mark.parametrize('test_input,expected', furthest_testdata)
    def test_furthest_b(test_input, expected):
        assert furthest_from(test_input) == expected

    # aocd does not parse the examples for this part correctly
    calc_b_testdata = [
        ('rybryb', 'rrbbyy'),
        ('vrvbvg', 'rvvvbg')
    ]
    @pytest.mark.parametrize('test_input,expected', calc_b_testdata)
    def test_calc_b(test_input, expected):
        assert calc_b(test_input) == expected


    # Solution tests

    # aocd does not parse the examples for this part correctly
    solve_b_testdata = [
        ('rybryb', 32),
        ('vrvbvg', 33),
        ('groovyyoyo', 55),
        ('roygbvroygbvroygbv', 103)
    ]
    @pytest.mark.parametrize('test_input,expected', solve_b_testdata, ids=range(len(solve_b_testdata)))
    def test_solve_b(test_input, expected):
        assert solve_b(test_input) == expected

    # EXAMPLE NOT UPDATED!
    # example_b = """0
    # 0
    # 0"""
    # def test_solve_b():
    #     assert solve_b(example_b) == 0
