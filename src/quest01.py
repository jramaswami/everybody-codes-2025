"""
Everybody Codes
The Song of Ducks and Dragons [ 2025 ]
Quest 01
"""


import dataclasses
from typing import Tuple

import pyperclip


DATA_FILE = r'../data/everybody_codes_e2025_q01_p1.txt'


@dataclasses.dataclass(frozen = True)
class PuzzleData:
    names: Tuple[str]
    directions: Tuple[str]


def solve1(puzzle_data):
    i = 0
    for direction in puzzle_data.directions:
        dirn = direction[:1]
        delta = int(direction[1:])
        if dirn == 'L':
            delta *= -1
        i += delta
        i = min(i, len(puzzle_data.names) - 1)
        i = max(i, 0)
    return puzzle_data.names[i]


def test_solve1():
    puzzle_data = PuzzleData(
        ('Vyrdax','Drakzyph','Fyrryn','Elarzris'),
        ('R3','L2','R3','L1')
    )
    assert solve1(puzzle_data) == 'Fyrryn'


def solve2(puzzle_data):
    i = 0
    for direction in puzzle_data.directions:
        dirn = direction[:1]
        delta = int(direction[1:])
        if dirn == 'L':
            delta *= -1
        i += delta
        i %= len(puzzle_data.names)
    return puzzle_data.names[i]


def test_solve2():
    puzzle_data = PuzzleData(
        ('Vyrdax','Drakzyph','Fyrryn','Elarzris'),
        ('R3','L2','R3','L1')
    )
    assert solve2(puzzle_data) == 'Elarzris'


def solve3(puzzle_data):
    names = list(puzzle_data.names)
    for direction in puzzle_data.directions:
        dirn = direction[:1]
        delta = int(direction[1:])
        if dirn == 'L':
            delta *= -1
        delta %= len(names)
        names[0], names[delta] = names[delta], names[0]
    return names[0]


def test_solve3():
    puzzle_data = PuzzleData(
        ('Vyrdax','Drakzyph','Fyrryn','Elarzris'),
        ('R3','L2','R3','L3')
    )
    assert solve3(puzzle_data) == 'Drakzyph'


def read_input(input_path):
    with open(input_path, 'r') as infile:
        names = tuple(t.strip() for t in infile.readline().split(','))
        infile.readline()
        directions = tuple(t.strip() for t in infile.readline().split(','))
    puzzle_data = PuzzleData(names, directions)
    return puzzle_data


def main():
    """Main program"""
    puzzle_data1 = read_input(r'../data/everybody_codes_e2025_q01_p1.txt')
    soln1 = solve1(puzzle_data1)
    print('The solution to part 1 is', soln1)
    puzzle_data2 = read_input(r'../data/everybody_codes_e2025_q01_p2.txt')
    soln2 = solve2(puzzle_data2)
    print('The solution to part 2 is', soln2)
    puzzle_data3 = read_input(r'../data/everybody_codes_e2025_q01_p3.txt')
    soln3 = solve3(puzzle_data3)
    print('The solution to part 3 is', soln3)
    pyperclip.copy(soln3)


if __name__ == '__main__':
    main()