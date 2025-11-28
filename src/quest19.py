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

    for y in range(len(dp)-1, -1, -1):
        row = dp[y]
        data = []
        for x, val in enumerate(row[:80]):
            if is_wall(x, y):
                data.append('###')
            elif val == math.inf:
                data.append('...')
            else:
                data.append(f'{val:03d}')

    return min(row[-1] for row in dp)


def test_solve2():
    assert solve2('data/quest19_test2.txt') == 22


def solve3(input_path: str) -> int:
    """Use the same kind of graph compression from an earlier quest.
    """
    max_x = 0
    walls = collections.defaultdict(list)
    with open(input_path, 'r') as infile:
        for line in infile:
            line = line.strip()
            x, min_y, height = (int(t) for t in line.split(','))
            max_y = min_y + height
            max_x = max(max_x, x)
            walls[x].append((min_y, max_y))

    def is_reachable(x1, y1, x2, y2):
        dx = x2 - x1
        dy = y2 - y1
        return (abs(dx) >= abs(dy)) and ((abs(dx) + abs(dy)) % 2 == 0)

    def dist(x1, y1, x2, y2):
        dx = x2 - x1
        dy = y2 - y1
        return (dx + dy) // 2

    prev = set()
    prev.add((0, 0))
    distance = dict()
    distance[(0, 0)] = 0
    curr = set()
    for x2 in sorted(walls):
        for min_y, max_y in walls[x2]:
            for y2 in range(min_y, max_y+1):
                for x1, y1 in prev:
                    if is_reachable(x1, y1, x2, y2):
                        distance[(x2, y2)] = min(
                            distance.get((x2, y2), math.inf),
                            distance[(x1, y1)] + dist(x1, y1, x2, y2)
                        )
                        curr.add((x2, y2))
        prev, curr = curr, set()

    soln = math.inf
    for min_y, max_y in walls[max_x]:
        for y in range(min_y, max_y+1):
            soln = min(soln, distance.get((max_x, y), math.inf))
    return soln


def test_solve3():
    assert solve3('data/quest19_test1.txt') == 24
    assert solve3('data/everybody_codes_e2025_q19_p1.txt') == 52
    assert solve3('data/quest19_test2.txt') == 22
    assert solve3('data/everybody_codes_e2025_q19_p2.txt') == 680


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q19_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q19_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q19_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()