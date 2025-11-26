"""
Quest 17
"""


import collections
import math
import heapq
from typing import List


def read_input(input_path: str)-> List[List[int]]:
    grid = []
    with open(input_path, 'r') as infile:
        grid = [
            [0 if n in 'S@' else int(n) for n in line.strip()]
            for line in infile
        ]
    return grid


def solve1(input_path: str, radius: int = 10) -> int:
    grid = read_input(input_path)
    height = len(grid)
    mid = height // 2
    Xv, Yv, R, soln = mid, mid, radius, 0
    assert grid[mid][mid] == 0
    for Xc in range(mid-radius, mid+radius+1):
        for Yc in range(mid-radius, mid+radius+1):
            if (Xv - Xc) * (Xv - Xc) + (Yv - Yc) * (Yv - Yc) <= R * R:
                soln += grid[Yc][Xc]
    return soln


def test_solve1():
    assert solve1('data/quest17_test1.txt') == 1573


def solve2(input_path: str) -> int:
    """
    (Xv - Xc) * (Xv - Xc) + (Yv - Yc) * (Yv - Yc) <= R * R
    SQRT((Xv - Xc) * (Xv - Xc) + (Yv - Yc) * (Yv - Yc)) <= R
    """
    grid = read_input(input_path)
    Yv, Xv = len(grid) // 2, len(grid[0]) // 2
    destruction_by_radius = collections.defaultdict(int)
    assert grid[Yv][Xv] == 0
    for Yc, row in enumerate(grid):
        for Xc, val in enumerate(row):
            rad = math.ceil(math.sqrt((Xv - Xc) * (Xv - Xc) + (Yv - Yc) * (Yv - Yc)))
            destruction_by_radius[rad] += val

    lava, rad = max((v, k) for k, v in destruction_by_radius.items())
    return lava * rad


def test_solve2():
    assert solve2('data/quest17_test2.txt') == 1090


def solve3(input_path):
    grid = read_input(input_path)
    Yv, Xv = len(grid) // 2, len(grid[0]) // 2
    assert grid[Yv][Xv] == 0
    grid[Yv][Xv] == math.inf

    def find_start():
        for y, row in enumerate(grid):
            for x, val in enumerate(row):
                if val == 0:
                    return x, y

    Xs, Ys = find_start()
    assert grid[Ys][Xs] == 0

    def inbounds(x, y):
        return 0 <= y < len(grid) and 0 <= x < len(grid[y])

    def neighbors(x, y):
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            x0, y0 = x + dx, y + dy
            if inbounds(x0, y0):
                yield(x0, y0)


    def bfs_left(grid_, dist):
        wall = [(x, Yv) for x in range(Xv, len(grid[0]))]
        dist[(Xs, Ys)] = 0
        queue = collections.deque()
        queue.append((Xs, Ys))
        while queue:
            x, y = queue.popleft()
            d = dist[(x, y)]
            for x0, y0 in neighbors(x, y):
                d0 = grid_[y0][x0]
                if (x0, y0) not in wall and d + d0 < dist[(x0, y0)]:
                    dist[(x0, y0)] = d + d0
                    queue.append((x0, y0))

    def bfs_right(grid_, dist):
        wall = [(x, Yv) for x in range(0, Xv+1)]
        dist[(Xs, Ys)] = 0
        queue = collections.deque()
        queue.append((Xs, Ys))
        while queue:
            x, y = queue.popleft()
            d = dist[(x, y)]
            for x0, y0 in neighbors(x, y):
                d0 = grid_[y0][x0]
                if (x0, y0) not in wall and d + d0 < dist[(x0, y0)]:
                    dist[(x0, y0)] = d + d0
                    queue.append((x0, y0))

    soln = (math.inf, math.inf)
    for R in range(1, max(len(grid), len(grid[0]))):
        # Burn
        for Yc in range(len(grid)):
            for Xc in range(len(grid[Yc])):
                if (Xv - Xc) * (Xv - Xc) + (Yv - Yc) * (Yv - Yc) <= R * R:
                    grid[Yc][Xc] = math.inf

        # See what the shortest route is
        round_min = math.inf
        left_dist = collections.defaultdict(lambda: math.inf)
        right_dist = collections.defaultdict(lambda: math.inf)
        bfs_left(grid, left_dist)
        bfs_right(grid, right_dist)
        for y in range(Yv+1, len(grid)):
                d = left_dist[(Xs, y)] + right_dist[(Xs, y)] - grid[y][Xs]
                if d <= 30 * (R+1):
                    print(R, d, R * d, (30 * (R+1)))
                    round_min = min(d, round_min)
        soln = min(soln, (round_min, R))

    return soln[0] * soln[1]


def test_solve3():
    assert solve3('data/quest17_test3_1.txt') == 592
    assert solve3('data/quest17_test3_2.txt') == 330
    assert solve3('data/quest17_test3_3.txt') == 3180


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q17_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q17_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q17_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()