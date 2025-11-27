import math
from typing import List, Tuple, Optional


def read_data(input_path) -> List[int]:
    with open(input_path, 'r') as infile:
        data = [int(line.strip()) for line in infile]
    return data


def solve1(input_path: str) -> int:
    data = read_data(input_path)
    soln = 2025.0
    for a, b in zip(data[:-1], data[1:]):
        soln *= (a / b)
    return int(soln)


def test_solve1():
    assert solve1('data/quest04_test1_1.txt') == 32400
    assert solve1('data/quest04_test1_2.txt') == 15888


def solve2(input_path):
    data = read_data(input_path)
    M = 1
    for a, b in zip(data[:-1], data[1:]):
        M *= (a / b)
    LIMIT = 10000000000000
    # soln * M >= LIMIT
    # soln >= LIMIT / M
    soln = math.ceil(LIMIT / M)
    return soln


def test_solve2():
    assert solve2('data/quest04_test2_1.txt') == 625000000000
    assert solve2('data/quest04_test2_2.txt') == 1274509803922



def read_data3(input_path: str) -> List[Tuple[Optional[int], Optional[int]]]:
    data = []
    with open(input_path, 'r') as infile:
        for i, line in enumerate(infile):
            line = line.strip()
            if i == 0:
                data.append((None, int(line)))
            elif '|' in line:
                data.append(tuple(int(x) for x in line.split('|')))
            else:
                data.append((int(line), None))
    return data


def solve3(input_path):
    data = read_data3(input_path)
    prev = 100
    for a, b in zip(data[:-1], data[1:]):
        # a[1] -> b[0]
        turns = prev * (a[1] / b[0])
        prev = turns
    return int(prev)


def test_solve3():
    assert solve3('data/quest04_test3_1.txt') == 400
    assert solve3('data/quest04_test3_2.txt') == 6818


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q04_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q04_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q04_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()