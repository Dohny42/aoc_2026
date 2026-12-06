from collections import Counter

from aocd import get_data

test_data = """roygbvroygbvroygbv"""
segment = "roygbv"


def part_one() -> int:
    data_raw = get_data(day=2, year=2026)
    curr_pos = "r"
    total = 0
    for char in data_raw:
        curr_pos_idx = segment.index(curr_pos)
        char_idx = segment.index(char)
        if char_idx > curr_pos_idx:  # cursor is behind target
            total += char_idx - curr_pos_idx
        if char_idx <= curr_pos_idx:  # target is behind cursor or at the same position
            total += 6 - (curr_pos_idx - char_idx)

        curr_pos = char

    return total


def part_two() -> int:
    data_raw = get_data(day=2, year=2026)
    curr_pos = "r"
    total = 0

    data_counter = Counter(data_raw)

    # calc which char will move the cursor the most
    while data_counter:
        (
            max_char,
            max_dist,
        ) = "", 0
        for char in data_counter:
            curr_pos_idx = segment.index(curr_pos)
            char_idx = segment.index(char)

            # calc distance to move cursor
            dist = 0
            if char_idx > curr_pos_idx:  # cursor is behind target
                dist = char_idx - curr_pos_idx
            if char_idx <= curr_pos_idx:  # target is behind cursor or at the same position
                dist = 6 - (curr_pos_idx - char_idx)

            if dist > max_dist:
                max_dist = dist
                max_char = char

        # first add the jump and then add remaining which are full jumps
        total += max_dist
        total += (data_counter[max_char] - 1) * 6

        curr_pos = max_char
        del data_counter[max_char]
    return total


if __name__ == "__main__":
    print(f"First part answer: {part_one()}")
    print(f"Second part answer: {part_two()}")
