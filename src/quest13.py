"""
Quest 13
"""


import itertools
from typing import List


def solve1(input_path):
    numbers = []
    with open(input_path, 'r') as infile:
        numbers.extend(int(line) for line in infile)
    dial = [1] + [0 for _ in numbers]
    left, right = 1, len(numbers)
    for i, n in enumerate(numbers):
        if i % 2:
            dial[right] = n
            right -= 1
        else:
            dial[left] = n
            left += 1

    return dial[2025 % len(dial)]


def test_solve1():
    assert solve1('data/quest13_test1.txt') == 67


def solve2(input_path, ticks=20252025):
    numbers = []
    with open(input_path, 'r') as infile:
        for line in infile:
            line = line.strip()
            numbers.append(tuple(int(n) for n in line.split('-')))

    # Arrange the number ranges
    numbers0 = [(1,1,1)]
    numbers0.extend(tuple((r[0], r[1], 1) for i, r in enumerate(numbers) if i % 2 == 0))
    numbers0.extend(list((r[0], r[1], -1) for i, r in enumerate(numbers) if i % 2 == 1)[::-1])
    total_length = sum(y - x + 1 for x, y, _ in numbers0)
    i = ticks % total_length

    # Find the range where ticks falls
    selected_range = None
    prev = -1
    prev_length = 0
    for x, y, dirn in numbers0:
        left = prev + 1
        right = left + (y - x)
        if left <= i <= right:
            selected_range = (x, y, dirn)
            break
        prev_length += (y - x + 1)
        prev = right

    # Index into the selected range
    j = i - prev_length

    # Build selected range
    x, y, dirn = selected_range
    range_numbers = list(range(x, y+1))
    if dirn == -1:
        range_numbers = range_numbers[::-1]

    # Return solution
    return range_numbers[j]



def test_solve2():
    assert solve2('data/quest13_test2.txt') == 30


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q13_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q13_p2.txt')
    print('Solution 2 is', soln)
    soln = solve2('data/everybody_codes_e2025_q13_p3.txt', 202520252025)
    print('Solution 2 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()