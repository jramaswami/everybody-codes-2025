"""
Quest 20
"""


from typing import List


def read_input(input_path: str) -> List[str]:
    data = []
    with open(input_path, 'r') as infile:
        data = [line.strip() for line in infile]
    return data


def solve1(input_path: str) -> int:
    grid = read_input(input_path)
    soln = 0
    for r, row in enumerate(grid):
        for c, _ in enumerate(row):
            if grid[r][c] == 'T':
                if grid[r][c+1] == 'T':
                    soln += 1
                if r % 2 == 0 and c % 2 == 1:
                    if grid[r+1][c] == 'T':
                        soln += 1
                if r % 2 == 1 and c % 2 == 0:
                    if grid[r+1][c] == 'T':
                        soln += 1
    return soln


def test_solve1():
    assert solve1('data/quest20_test1.txt') == 7


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q20_p1.txt')
    print('Solution 1 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()