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


def solve1(input_path: str) -> int:
    walls = []
    with open(input_path, 'r') as infile:
        for line in infile:
            line = line.strip()
            x, min_y, height = (int(t) for t in line.split(','))
            wall = Wall(x, min_y, min_y + height)
            walls.append(wall)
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


def solve2(input_path: str) -> int:
    max_x = 0
    walls = collections.defaultdict(list)
    with open(input_path, 'r') as infile:
        for line in infile:
            line = line.strip()
            x, min_y, height = (int(t) for t in line.split(','))
            max_y = min_y + height
            max_x = max(max_x, x)
            walls[x].append((min_y, max_y))

    def is_wall(x, y):
        if x not in walls:
            return False
        wall = walls[x]
        for min_y, max_y in wall:
            if min_y <= y <= max_y:
                return False
        return True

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


def test_solve2():
    assert solve2('data/quest19_test2.txt') == 22


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q19_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q19_p2.txt')
    print('Solution 2 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()