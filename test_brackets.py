import pytest
from brackets import balanced


@pytest.mark.parametrize("text, expected", [
    ("()", True),
    ("([]{})", True),
    ("(]", False),
    ("((", False),
    (")(", False),
    ("", True),
    ("no brackets", True),
    ("{[()]}", True),
])
def test_balanced(text, expected):
    assert balanced(text) == expected
