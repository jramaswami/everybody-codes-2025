"""
Quest 3
"""


import collections
import itertools
from typing import List


def read_input(input_path: str) -> List[int]:
    data = []
    with open(input_path, 'r') as infile:
        data = [int(n) for n in infile.read().split(',')]
    return data


def solve1(input_path):
    data = read_input(input_path)
    return sum(set(data))


def test_solve1():
    assert solve1('data/quest03_test1.txt') == 29


def solve2(input_path):
    data = read_input(input_path)
    return sum(itertools.islice(sorted(set(data)), 0, 20))


def test_solve2():
    assert solve2('data/quest03_test2.txt') == 781


def solve3(input_path):
    data = read_input(input_path)
    freqs = collections.Counter(data)
    return max(freqs.values())


def test_solve3():
    assert solve3('data/quest03_test3.txt') == 3


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q03_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q03_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q03_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()