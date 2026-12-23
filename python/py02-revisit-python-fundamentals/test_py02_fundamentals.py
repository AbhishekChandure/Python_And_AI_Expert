import pytest
from py02_fundamentals import first_configured, parse_env, split_bill, to_number


@pytest.mark.parametrize(
    "text,expected",
    [
        ("42", 42),
        ("  -7 ", -7),
        ("1_000", 1000),
        ("0x1F", 31),
        ("0b101", 5),
        ("3.5", 3.5),
        ("1e3", 1000.0),
        ("-0.25", -0.25),
    ],
)
def test_to_number_valid(text, expected):
    result = to_number(text)
    assert result == expected and type(result) is type(expected)


@pytest.mark.parametrize("text", ["", "abc", "True", "1__0", "12abc", "0x", "3.5.1"])
def test_to_number_invalid(text):
    with pytest.raises(ValueError, match="not a number"):
        to_number(text)


def test_parse_env_types():
    lines = [
        "# service settings",
        "",
        "TIMEOUT = 30",
        "RATIO=0.75",
        "DEBUG = True",
        "CACHE = false",
        "PROXY = null",
        "NAME = 'my 2027'",
        'GREETING = "hello = world"',
        "MODE = fast",
    ]
    assert parse_env(lines) == {
        "TIMEOUT": 30,
        "RATIO": 0.75,
        "DEBUG": True,
        "CACHE": False,
        "PROXY": None,
        "NAME": "my 2027",
        "GREETING": "hello = world",
        "MODE": "fast",
    }


def test_parse_env_bool_is_bool_not_int():
    assert parse_env(["ON = true"])["ON"] is True


@pytest.mark.parametrize(
    "bad,line_no",
    [
        (["A = 1", "class = 2"], 2),
        (["2FAST = 1"], 1),
        (["JUST_A_WORD"], 1),
        (["A = 1", "", "A = 2"], 3),
    ],
)
def test_parse_env_errors(bad, line_no):
    with pytest.raises(ValueError, match=f"line {line_no}"):
        parse_env(bad)


@pytest.mark.parametrize(
    "total,people,expected",
    [
        (1000, 3, [334, 333, 333]),
        (900, 3, [300, 300, 300]),
        (5, 7, [1, 1, 1, 1, 1, 0, 0]),
        (0, 2, [0, 0]),
    ],
)
def test_split_bill(total, people, expected):
    shares = split_bill(total, people)
    assert shares == expected and sum(shares) == total


@pytest.mark.parametrize("total,people", [(100, 0), (100, -2), (-5, 2)])
def test_split_bill_invalid(total, people):
    with pytest.raises(ValueError):
        split_bill(total, people)


def test_first_configured():
    assert first_configured(None, 0, 5) == 0
    assert first_configured(None, "", "x") == ""
    assert first_configured(None, False) is False
    assert first_configured(None, None) is None
    assert first_configured() is None
