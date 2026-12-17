from aocd import get_data

test_data = """Seed: abcde
Password start: 60
Password length: 8"""


def part_one() -> str:
    data_raw = get_data(day=8, year=2026)

    seed, start, length = [line.split(": ")[1] for line in data_raw.splitlines()]
    start, length = int(start), int(length)
    password = seed
    i = 0
    chunk_size = 1
    while True:
        if len(password) >= start + length:
            break
        chunk = password[i : i + chunk_size]
        password += chunk[::-1]
        i += 1
        chunk_size += 1

    return password[start - 1 : start + length - 1]


def part_two() -> str:
    data_raw = get_data(day=8, year=2026)


if __name__ == "__main__":
    print(f"First part answer: {part_one()}")
    print(f"Second part answer: {part_two()}")
