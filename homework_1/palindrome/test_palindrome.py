import pytest
from palindrome import is_palindrome

@pytest.mark.parametrize("number, expected", [
    (121, True),
    (31, False),
    (5, True),
    (1, True),
    (12321, True),
    (12345, False),
    (10, False),
    (1001, True),
    (0, True),
])
def test_is_palindrome_positive_cases(number, expected):
    assert is_palindrome(number) == expected