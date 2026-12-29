import datetime
import io

import pytest
from py03_io_formatting import clean_tags, format_receipt, read_int, write_log


def fake_keyboard(*answers):
    it = iter(answers)
    return lambda prompt: next(it)


def test_read_int_first_try():
    shown = []
    assert read_int("Qty? ", 1, 10, fake_keyboard(" 7 "), shown.append) == 7
    assert shown == []


def test_read_int_retries_with_messages():
    shown = []
    assert read_int("Qty? ", 1, 10, fake_keyboard("two", "42", "3"), shown.append) == 3
    assert shown == ["'two' is not a whole number.", "Enter a number from 1 to 10."]


def test_read_int_gives_up():
    with pytest.raises(ValueError, match="too many"):
        read_int("Qty? ", 1, 10, fake_keyboard("a", "b", "c", "4"), lambda m: None)


def test_read_int_rejects_decimals():
    shown = []
    assert read_int("Qty? ", 1, 10, fake_keyboard("2.5", "2"), shown.append) == 2
    assert shown == ["'2.5' is not a whole number."]


def test_clean_tags():
    assert clean_tags(" #Python, ##AI , ,python,  ") == ["python", "ai"]
    assert clean_tags("") == []


def test_write_log():
    buf = io.StringIO()
    write_log(buf, "2026-12-22", "INFO", 200)
    write_log(buf, "done")
    assert buf.getvalue() == "2026-12-22 | INFO | 200\ndone\n"


EXPECTED = """RECEIPT                  22 Dec 2026
------------------------------------
Item                 Qty      Amount
Masala dosa            2      240.00
Filter coffee          3      150.00
Noise-cancelling he…   1    1,250.50
------------------------------------
Subtotal                    1,640.50
Tax 18.0%                     295.29
Total                       1,935.79"""


def test_format_receipt():
    items = [("Masala dosa", 2, 120.0), ("Filter coffee", 3, 50.0), ("Noise-cancelling headphones", 1, 1250.5)]
    assert format_receipt(items, 0.18, datetime.date(2026, 12, 22)) == EXPECTED


def test_receipt_lines_are_36_wide():
    out = format_receipt([("Tea", 1, 10.0)], 0.05, datetime.date(2027, 1, 2))
    assert all(len(line) == 36 for line in out.splitlines())
    assert "Tax 5.0%" in out and "02 Jan 2027" in out
