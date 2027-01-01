import pytest
from py04_control_flow import can, classify_status, code_lines, first_pair, poll


@pytest.mark.parametrize("code,label", [
    (200, "success"), (204, "success"), (301, "redirect"), (404, "client error"),
    (429, "rate limited"), (499, "client error"), (500, "server error"), (503, "server error"),
])
def test_classify_status(code, label):
    assert classify_status(code) == label


@pytest.mark.parametrize("code", [99, 100, 199, 600, -1])
def test_classify_status_invalid(code):
    with pytest.raises(ValueError):
        classify_status(code)


def user(role, active=True, banned=False):
    return {"role": role, "active": active, "banned": banned}


def test_can():
    assert can(user("admin"), "delete") is True
    assert can(user("editor"), "write") is True
    assert can(user("editor"), "delete") is False
    assert can(user("viewer"), "read") is True
    assert can(user("viewer"), "write") is False
    assert can(user("admin", active=False), "read") is False
    assert can(user("admin", banned=True), "read") is False
    with pytest.raises(ValueError):
        can(user("admin"), "launch")


def test_first_pair():
    assert first_pair([3, 1, 4, 2, 5], 6) == (1, 4)
    assert first_pair([2, 7, 11, 15], 9) == (0, 1)
    assert first_pair([5, 5], 10) == (0, 1)
    assert first_pair([1, 2, 3], 100) is None
    assert first_pair([], 0) is None


def test_poll_counts_attempts():
    answers = iter([False, False, True, True])
    assert poll(lambda: next(answers), 5) == 3


def test_poll_runs_out():
    calls = []
    assert poll(lambda: calls.append(1) or False, 4) is None
    assert len(calls) == 4


def test_poll_always_calls_once_and_validates():
    calls = []
    assert poll(lambda: calls.append(1) or True, 1) == 1 and calls == [1]
    with pytest.raises(ValueError):
        poll(lambda: True, 0)


def test_code_lines():
    src = ["import os", "", "  # setup", "x = 1  ", "__END__", "y = 2"]
    assert code_lines(src) == ["import os", "x = 1"]
    assert code_lines(["#only", "   "]) == []
