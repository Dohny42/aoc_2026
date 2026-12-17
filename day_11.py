from aocd import get_data

test_data = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""


op_dict = {
    "+": lambda acc, val: acc + val,
    "acc-": lambda acc, val: acc - val,
    "-acc": lambda val, acc: val - acc,
}


def calc_acc(acc: int, instruction: list[str]) -> int:
    left, operator, right = instruction

    if left == "acc" and operator == "+":
        return acc + int(right)
    if left == "acc" and operator == "-":
        return acc - int(right)
    if operator == "-" and right == "acc":
        return int(left) - acc
    else:
        raise ValueError(f"Invalid instruction: {instruction}")


def part_one() -> int:
    data_raw = get_data(day=11, year=2026)

    instructions = [line.split()[2:] for line in data_raw.splitlines()]

    acc = 2026
    for instruction in instructions:
        if len(instruction) == 3:  # no condition
            acc = calc_acc(acc, instruction)
        else:  # with condition
            condition = instruction[
                5:
            ]  # <calc statement len 3> <if> + acc <operator> <value> -> we care only about cond op and val
            if (
                condition[0] == "<"
                and acc < int(condition[1])
                or condition[0] == ">"
                and acc > int(condition[1])
            ):
                acc = calc_acc(acc, instruction[:3])
    return acc


def part_two() -> int:
    data_raw = get_data(day=11, year=2026)


if __name__ == "__main__":
    print(f"First part answer: {part_one()}")
    print(f"Second part answer: {part_two()}")
