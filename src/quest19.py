"""
Quest 19
"""


import collections
import dataclasses
import math
from typing import Tuple


@dataclasses.dataclass(frozen=True)
class Wall:
    x: int
    min_y: int
    max_y: int


def read_input(input_path: str) -> Tuple[Wall]:
    walls = []
    with open(input_path, 'r') as infile:
        for line in infile:
            line = line.strip()
            x, min_y, height = (int(t) for t in line.split(','))
            wall = Wall(x, min_y, min_y + height)
            walls.append(wall)
    return walls


def solve1(input_path: str) -> int:
    walls = read_input(input_path)
    wall_lookup = {wall.x: wall for wall in walls}

    def is_wall(x, y):
        if x in wall_lookup:
            wall = wall_lookup[x]
            if wall.min_y <= y <= wall.max_y:
                return False
            return True
        return False

    max_x = max(wall.x for wall in walls)
    dp = [[math.inf for _ in range(max_x+1)] for _ in range(max_x+1)]
    dp[0][0] = 0
    for x in range(max_x):
        for y in range(max_x):
            if dp[y][x] < math.inf:
                if not is_wall(x+1, y+1):
                    dp[y+1][x+1] = min(dp[y+1][x+1], dp[y][x] + 1)
                if y-1 >= 0 and not is_wall(x+1, y-1):
                    dp[y-1][x+1] = min(dp[y-1][x+1], dp[y][x])

    return min(row[-1] for row in dp)


def test_solve1():
    assert solve1('data/quest19_test1.txt') == 24


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q19_p1.txt')
    print('Solution 1 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()