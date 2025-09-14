import pytest
from sum import max_even_sum, parse_input


@pytest.mark.parametrize("input_string, expected", [
    ("5 7 13 2 14", [5, 7, 13, 2, 14]),
    ("1 2 3 4 5", [1, 2, 3, 4, 5]),
    ("10", [10]),
])
def test_parse_input(input_string, expected):
    assert parse_input(input_string) == expected

@pytest.mark.parametrize("numbers, expected", [
    ([5, 7, 13, 2, 14], 36),
    ([3], 0),
    ([2, 4, 6], 12),
    ([1, 2, 3, 4, 5], 14),
    ([7, 7, 7], 14),
    ([10, 20, 31], 30),
    ([1, 3, 5], 8),
    ([], 0),
    ([2, 3, 5, 8], 18),
])
def test_max_even_sum(numbers, expected):
    assert max_even_sum(numbers) == expected