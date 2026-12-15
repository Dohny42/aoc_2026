import itertools

from aocd import get_data

test_data = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def append(display: str, value: str) -> str:
    return value if display == "0" else display + value


def multiply(display: str, value: str) -> str:
    return f"{int(display) * int(value)}"


def divide(display: str, value: str) -> str:
    return f"{int(display) // int(value)}"


def replace(display: str, old: str, new: str) -> str:
    return display.replace(old, new)


def to_oct(display: str) -> str:
    return oct(int(display))[2:]


def bksp(display: str) -> str:
    return "0" if len(display) == 1 else display[:-1]


str_to_op = {
    "append": append,
    "multiply": multiply,
    "divide": divide,
    "replace": replace,
    "oct": to_oct,
    "bksp": bksp,
}


def part_one() -> int:
    data_raw = get_data(day=5, year=2026)

    data_split = data_raw.split()
    total = 0
    seen_displays: set[str] = set()

    # we need to create a list of operations combinations with at most three
    ops_combs = [
        combination
        for length in range(1, 4)
        for combination in itertools.product(data_split, repeat=length)
    ]

    for comb in ops_combs:
        display = "0"  # reset display for each combination
        for item in comb:
            item_stripped = item.strip("[]")
            if len(item_stripped) == 1:
                display = append(display, item_stripped)
            else:
                if item_stripped.startswith("*"):
                    display = multiply(display, item_stripped[1:])
                elif item_stripped.startswith("/"):
                    display = divide(display, item_stripped[1:])
                elif item_stripped[1] == "-":
                    display = replace(display, item_stripped[0], item_stripped[3:])
                elif item_stripped == "oct":
                    display = to_oct(display)
                elif item_stripped == "bksp":
                    display = bksp(display)

        if display not in seen_displays:
            seen_displays.add(display)
            total += int(display)

    return total


def part_two() -> int:
    data_raw = get_data(day=5, year=2026)

    data_split = data_raw.split()
    total = 0
    seen_displays: set[str] = set()

    # we need to create a list of operations combinations with at most three
    ops_combs = [
        combination
        for length in range(1, len(data_split) + 1)
        for combination in itertools.product(data_split, repeat=length)
    ]

    for comb in ops_combs:
        display = "0"  # reset display for each combination
        for item in comb:
            item_stripped = item.strip("[]")
            old_display = display
            new_display = display
            if len(item_stripped) == 1:
                new_display = append(display, item_stripped)
            else:
                if item_stripped.startswith("*"):
                    new_display = multiply(display, item_stripped[1:])
                elif item_stripped.startswith("/"):
                    new_display = divide(display, item_stripped[1:])
                elif item_stripped[1] == "-":
                    new_display = replace(display, item_stripped[0], item_stripped[3:])
                elif item_stripped == "oct":
                    new_display = to_oct(display)
                elif item_stripped == "bksp":
                    new_display = bksp(display)

            if len(new_display) > 4:
                new_display = old_display
            display = new_display

        if display not in seen_displays:
            seen_displays.add(display)
            total += int(display)

    return total


if __name__ == "__main__":
    print(f"First part answer: {part_one()}")
    print(f"Second part answer: {part_two()}")
