"""
Quest 12
"""


import collections


class Grid:

    OFFSETS = ((1, 0), (-1, 0), (0, 1), (0, -1))

    def __init__(self, grid):
        self.grid = tuple(tuple(row) for row in grid)

    def inbounds(self, r, c):
        return 0 <= r < len(self.grid) and 0 <= c < len(self.grid[r])

    def neighbors(self, r, c):
        for dr, dc in Grid.OFFSETS:
            r0, c0 = r + dr, c + dc
            if self.inbounds(r0, c0):
                yield r0, c0

    def __getitem__(self, key):
        return self.grid[key]

    @property
    def height(self):
        return len(self.grid)

    @property
    def width(self):
        return len(self.grid[0])


def read_input(input_path) -> Grid:
    grid = []
    with open(input_path, 'r') as infile:
        grid = [[int(t) for t in line.strip()] for line in infile]
    return Grid(grid)


def solve1(input_path):
    grid = read_input(input_path)
    visited = set()
    queue = collections.deque()
    queue.append((0, 0))
    visited.add((0, 0))
    while queue:
        r, c = queue.popleft()
        for r0, c0 in grid.neighbors(r, c):
            if (r0, c0) not in visited and grid[r][c] >= grid[r0][c0]:
                visited.add((r0, c0))
                queue.append((r0, c0))
    return len(visited)


def test_solve1():
    assert solve1('data/quest12_test1.txt') == 16


def solve2(input_path):
    grid = read_input(input_path)
    visited = set()
    queue = collections.deque()
    queue.append((0, 0))
    queue.append((grid.height-1, grid.width-1))
    visited.add((0, 0))
    visited.add((grid.height-1, grid.width-1))
    while queue:
        r, c = queue.popleft()
        for r0, c0 in grid.neighbors(r, c):
            if (r0, c0) not in visited and grid[r][c] >= grid[r0][c0]:
                visited.add((r0, c0))
                queue.append((r0, c0))
    return len(visited)


def test_solve2():
    assert solve2('data/quest12_test2.txt') == 58


def solve3(input_path):
    grid = read_input(input_path)

    soln = 0

    def bfs(init_posns, visited, prev_visited):
        queue = collections.deque(init_posns)
        visited.update(init_posns)
        while queue:
            r, c = queue.popleft()
            for r0, c0 in grid.neighbors(r, c):
                if (r0, c0) not in prev_visited and (r0, c0) not in visited and grid[r][c] >= grid[r0][c0]:
                    visited.add((r0, c0))
                    queue.append((r0, c0))

    all_visited1 = set()
    results1 = [[set() for _ in row] for row in grid.grid]
    for r in range(grid.height):
        for c in range(grid.width):
            if (r, c) not in all_visited1:
                bfs([(r, c)], results1[r][c], set())
                all_visited1.update(results1[r][c])

    max1 = max(len(t) for row in results1 for t in row)
    roots1 = []
    for r in range(grid.height):
        for c in range(grid.width):
            if len(results1[r][c]) == max1:
                roots1.append((r, c))

    for r1, c1 in roots1:
        all_visited2 = set()
        all_visited2.update(results1[r1][c1])
        results2 = [[set() for _ in row] for row in grid.grid]
        for r in range(grid.height):
            for c in range(grid.width):
                if (r, c) not in all_visited2:
                    bfs([(r, c)], results2[r][c], results1[r1][c1])
                    all_visited2.update(results2[r][c])

        max2 = max(len(t) for row in results2 for t in row)
        roots2 = []
        for r in range(grid.height):
            for c in range(grid.width):
                if len(results2[r][c]) == max2:
                    roots2.append((r, c))

        for r2, c2 in roots2:
            all_visited3 = set()
            all_visited3.update(results2[r2][c2])
            results3 = [[set() for _ in row] for row in grid.grid]
            for r in range(grid.height):
                for c in range(grid.width):
                    if (r, c) not in all_visited3:
                        bfs([(r, c)], results3[r][c], results1[r1][c1] | results2[r2][c2])
                        all_visited3.update(results3[r][c])

            max3 = max(len(t) for row in results3 for t in row)
            roots3 = []
            for r in range(grid.height):
                for c in range(grid.width):
                    if len(results3[r][c]) == max3:
                        roots3.append((r, c))

            for r3, c3 in roots3:
                visited4 = set()
                bfs([(r1, c1), (r2, c2), (r3, c3)], visited4, set())
                soln = max(len(visited4), soln)

    return soln


def test_solve3():
    assert solve3('data/quest12_test3_1.txt') == 14
    assert solve3('data/quest12_test3_2.txt') == 136


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q12_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q12_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q12_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()
