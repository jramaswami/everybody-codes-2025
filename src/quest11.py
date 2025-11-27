"""
Quest 11
"""


import collections
import statistics
from typing import Tuple


def read_input(input_path: str) -> Tuple[int]:
    with open(input_path, 'r') as infile:
        data = tuple(int(line) for line in infile)
    return data


def phase1_tick(ducks: Tuple[int]) -> Tuple[int]:
    ducks0 = list(ducks)
    for i, _ in enumerate(ducks0[:-1]):
        if ducks0[i] > ducks0[i+1]:
            ducks0[i] -= 1
            ducks0[i+1] += 1
    return tuple(ducks0)


def phase2_tick(ducks: Tuple[int]) -> Tuple[int]:
    ducks0 = list(ducks)
    for i, _ in enumerate(ducks0[:-1]):
        if ducks0[i] < ducks0[i+1]:
            ducks0[i] += 1
            ducks0[i+1] -= 1
    return tuple(ducks0)


def checksum(ducks: Tuple[int]) -> int:
    return sum(i * n for i, n in enumerate(ducks, start=1))


def test_phase1_tick():
    duck_groups = (
        '9 1 1 4 9 6',
        '8 1 2 4 8 7',
        '7 2 2 4 7 8',
        '6 2 3 4 7 8',
        '5 3 3 4 7 8',
        '4 3 4 4 7 8',
        '3 4 4 4 7 8'
    )
    for a, b in zip(duck_groups[:-1], duck_groups[1:]):
        ducks_a = tuple(int(t) for t in a.split())
        ducks_b = tuple(int(t) for t in b.split())
        assert phase1_tick(ducks_a) == ducks_b


def test_phase2_tick():
    duck_groups = (
        '3 4 4 4 7 8',
        '4 4 4 4 7 7',
        '4 4 4 5 7 6',
        '4 4 5 5 6 6',
        '4 5 5 5 6 5',
        '5 5 5 5 5 5',
    )
    for a, b in zip(duck_groups[:-1], duck_groups[1:]):
        ducks_a = tuple(int(t) for t in a.split())
        ducks_b = tuple(int(t) for t in b.split())
        assert phase2_tick(ducks_a) == ducks_b


def test_checksum():
    duck_groups = (
        '9 1 1 4 9 6',
        '8 1 2 4 8 7',
        '7 2 2 4 7 8',
        '6 2 3 4 7 8',
        '5 3 3 4 7 8',
        '4 3 4 4 7 8',
        '3 4 4 4 7 8',
        '4 4 4 4 7 7',
        '4 4 4 5 7 6',
        '4 4 5 5 6 6',
        '4 5 5 5 6 5',
        '5 5 5 5 5 5',
    )
    expected_checksums = (
        111, 114, 116, 118, 119, 121, 122, 117, 115, 113, 109, 105
    )
    for ducks, expected in zip(duck_groups, expected_checksums):
        assert checksum(tuple(int(t) for t in ducks.split())) == expected


def solve1(ducks: Tuple[int], rounds=10) -> int:
    curr_ducks = ducks
    next_ducks = None
    while rounds:
        next_ducks = phase1_tick(curr_ducks)
        if next_ducks == curr_ducks:
            break
        rounds -= 1
        curr_ducks, next_ducks = next_ducks, None

    while rounds:
        next_ducks = phase2_tick(curr_ducks)
        if next_ducks == curr_ducks:
            break
        rounds -= 1
        curr_ducks, next_ducks = next_ducks, None

    return checksum(curr_ducks)


def test_solve1():
    ducks = tuple(int(t) for t in '9 1 1 4 9 6'.split())
    assert solve1(ducks) == 109


def solve2(ducks: Tuple[int]) -> int:
    curr_ducks = ducks
    next_ducks = None
    rounds = 0
    while 1:
        next_ducks = phase1_tick(curr_ducks)
        if next_ducks == curr_ducks:
            break
        rounds += 1
        curr_ducks, next_ducks = next_ducks, None

    while 1:
        next_ducks = phase2_tick(curr_ducks)
        if next_ducks == curr_ducks:
            break
        rounds += 1
        curr_ducks, next_ducks = next_ducks, None

    return rounds


def test_solve2():
    ducks = tuple(int(t) for t in '9 1 1 4 9 6'.split())
    assert solve2(ducks) == 11
    ducks = tuple(int(t) for t in '805 706 179  48 158 150 232 885 598 524 423'.split())
    assert solve2(ducks) == 1579


def solve3(ducks: Tuple[int]) -> int:
    # Data is sorted!
    mean = statistics.mean(ducks)
    return sum(n - mean for n in ducks if n > mean)


def main():
    import pyperclip
    ducks = read_input('data/everybody_codes_e2025_q11_p1.txt')
    soln = solve1(ducks)
    print('Solution 1 is', soln)
    ducks = read_input('data/everybody_codes_e2025_q11_p2.txt')
    soln = solve2(ducks)
    print('Solution 2 is', soln)
    ducks = read_input('data/everybody_codes_e2025_q11_p3.txt')
    soln = solve3(ducks)
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()