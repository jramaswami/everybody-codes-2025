"""
Quest 8
"""


from typing import List


def read_input(input_path: str) -> List[int]:
    with open(input_path, 'r') as infile:
        data = [int(i) for i in infile.read().strip().split(',')]
    return data


def solve1(input_path: str) -> int:
    nail_sequence = read_input(input_path)
    nail_count = max(nail_sequence)
    assert nail_count % 2 == 0
    t = nail_count // 2
    soln = 0
    for a, b in zip(nail_sequence[:-1], nail_sequence[1:]):
        if abs(b - a) == t:
            soln += 1
    return soln


def test_solve1():
    assert solve1('data/quest08_test1.txt') == 4


def solve2(input_path: str) -> int:
    nail_sequence = read_input(input_path)
    nail_count = max(nail_sequence)
    previous_strings = []
    soln = 0
    for a, b in zip(nail_sequence[:-1], nail_sequence[1:]):
        if a > b:
            a, b = b, a
        for x, y in previous_strings:
            # x and y must be on opposite sides
            if (a < x < b) and (y < a or b < y):
                soln += 1
            if (a < y < b) and (x < a or b < x):
                soln += 1

        previous_strings.append((a, b))

    return soln


def test_solve2():
    assert solve2('data/quest08_test2.txt') == 21


def solve3(input_path: str) -> int:
    nail_sequence = read_input(input_path)
    N = max(nail_sequence)
    strings = tuple(
        (min(a, b), max(a,b))
        for a, b in zip(nail_sequence[:-1], nail_sequence[1:])
    )

    soln = 0
    for a in range(1, N+1):
        for b in range(a+1, N+1):
            crosses = 0
            for x, y in strings:
                if (a < x < b) and (y < a or b < y):
                    crosses += 1
                if (a < y < b) and (x < a or b < x):
                    crosses += 1
                if a == x and b == y:
                    crosses += 1
            soln = max(soln, crosses)
    return soln


def test_solve3():
    assert solve3('data/quest08_test3.txt') == 7


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q08_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q08_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q08_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()