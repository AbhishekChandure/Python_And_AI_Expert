import datetime


def read_int(prompt, low, high, input_fn=input, print_fn=print, max_tries=3):
    for _ in range(max_tries):
        text = input_fn(prompt)
        try:
            number = int(text)
        except ValueError:
            print_fn(f"{text!r} is not a whole number.")
            continue

        if low <= number <= high:
            return number
        print_fn(f"Enter a number from {low} to {high}.")

    raise ValueError("too many invalid attempts")




def clean_tags(raw: str) -> list[str]:
    tags = []
    for part in raw.split(","):
        tag = part.strip().lstrip("#").strip().lower()
        if tag and tag not in tags:
            tags.append(tag)
    return tags


def write_log(file, *fields) -> None:
    file.write(" | ".join(str(f) for f in fields) + "\n")




def format_receipt(items: list[tuple[str, int, float]], tax_rate: float, when: datetime.date) -> str:
    rule = "-" * 36
    lines = [
        f"{'RECEIPT':<20}{when.strftime('%d %b %Y'):>16}",
        rule,
        f"{'Item':<20}{'Qty':>4}{'Amount':>12}",
    ]

    subtotal = 0
    for name, qty, price in items:
        if len(name) > 20:
            name = name[:19] + "…"
        amount = qty * price
        subtotal += amount
        lines.append(f"{name:<20}{qty:>4}{amount:>12,.2f}")

    tax = round(subtotal * tax_rate, 2)
    tax_label = f"Tax {tax_rate:.1%}"
    lines += [
        rule,
        f"{'Subtotal':<20}{subtotal:>16,.2f}",
        f"{tax_label:<20}{tax:>16,.2f}",
        f"{'Total':<20}{subtotal + tax:>16,.2f}",
    ]
    return "\n".join(lines)
