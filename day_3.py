from aocd import get_data

test_data = """#.#.#
.....
#.#.#
.....
#.#.#
"""


def part_one() -> int:
    data_raw = get_data(day=3, year=2026)
    total = 0
    data_grid = [list(line) for line in data_raw.splitlines()]

    for i, line in enumerate(data_grid):
        for j, char in enumerate(line):
            if char == "#":
                for side in range(1, min(len(data_grid) - i, len(line) - j)):
                    if (
                        line[j + side] == "#"
                        and data_grid[i + side][j] == "#"
                        and data_grid[i + side][j + side] == "#"
                    ):
                        total += 1

    return total


def part_two() -> int:
    data_raw = get_data(day=3, year=2026)


if __name__ == "__main__":
    print(f"First part answer: {part_one()}")
    print(f"Second part answer: {part_two()}")
