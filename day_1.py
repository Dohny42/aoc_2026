from collections import Counter

from aocd import get_data

test_data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def part_one() -> int:
    data_raw = get_data(day=1, year=2026)
    data_counter = Counter(data_raw.splitlines())

    total = 1
    for id_str, _ in data_counter.most_common(3):
        total *= int(id_str)

    return total


def part_two() -> int:
    data_raw = get_data(day=1, year=2026)
    data_counter = Counter(data_raw.splitlines())
    total = 1
    for id_str, _ in data_counter.most_common()[-3:]:
        total *= int(id_str)

    return total


if __name__ == "__main__":
    print(f"First part answer: {part_one()}")
    print(f"Second part answer: {part_two()}")
