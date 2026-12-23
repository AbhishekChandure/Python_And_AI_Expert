import keyword
import ast

def to_number(text: str) -> float | int:
    num_str = text.strip().lower()
    try:
        if num_str.startswith('0b'):
            return int(num_str, 2)    # Binary
        elif num_str.startswith('0o'):
            return int(num_str, 8)    # Octal
        elif num_str.startswith('0x'):
            return int(num_str, 16)   # Hexadecimal
        elif num_str.isdigit() :
            return int(num_str)
        else:
            try:
                return int(num_str, 0)   # signed: -5, -0x4F
            except ValueError:
                return float(num_str)
    except ValueError as error:
        raise ValueError(f"not a number: {text!r}") from error




LITERALS = {"true": True, "false": False, "null": None, "none": None}

def parse_value(text: str):
    text = text.strip()
    if text.lower() in LITERALS:
        return LITERALS[text.lower()]
    try:
        return ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return text

import keyword

def parse_env(lines: list[str]) -> dict:
    grouped = {}
    for line_no, line in enumerate(lines, start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition("=")
        key = key.strip()
        if not sep:
            raise ValueError(f"line {line_no}: missing '=' in {line!r}")
        if not key.isidentifier() or keyword.iskeyword(key):
            raise ValueError(f"line {line_no}: invalid name {key!r}")
        if key in grouped:
            raise ValueError(f"line {line_no}: duplicate name {key!r}")
        grouped[key] = parse_value(value)
    return grouped


def split_bill(total_paise: int, people: int) -> list[int]:
    try:
        if people < 1:
            raise ValueError(f"people must be at least 1, got {people}")
        if total_paise < 0:
            raise ValueError(f"total_paise cannot be negative, got {total_paise}")
        distribute = []
        base = total_paise % people
        split = int(total_paise / people)
        for i in range(people):
            if base:
                distribute.append(split+1)
                base -= 1
            else:
                distribute.append(split)
        return distribute

    except Exception as e:
        raise e


def first_configured(*values):
    try:
        if values and values[0] is not None:
            return values[0]
        elif values:
            return values[1]
        else:
            return None
    except Exception as e:
        print(e)
