from collections import Counter

from aocd import get_data


def part_one():
    data_raw = get_data(day=1, year=2026)
    data_counter = Counter(data_raw.splitlines())

    total = 1
    for id_str, _ in data_counter.most_common(3):
        total *= int(id_str)

    print(total)


if __name__ == "__main__":
    part_one()
