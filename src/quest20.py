"""
Quest 20
"""


import collections
import heapq
import math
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


def dijkstra(source, sink, graph):
    distance = collections.defaultdict(lambda: math.inf)
    distance[source] = 0
    # (dist, row, col)
    queue = []
    heapq.heappush(queue, (0, source[0], source[1]))
    while queue:
        d, r, c = heapq.heappop(queue)
        if d > distance[(r, c)]:
            continue
        for r0, c0 in graph[(r, c)]:
            if distance[(r, c)] + 1 < distance[(r0, c0)]:
                distance[(r0, c0)] = distance[(r, c)] + 1
                heapq.heappush(queue, (distance[(r0, c0)], r0, c0))
    return distance[sink]


def solve2(input_path: str) -> int:
    grid = read_input(input_path)

    # Build graph
    source = sink = None
    graph = collections.defaultdict(set)
    for r, row in enumerate(grid):
        for c, _ in enumerate(row):
            # Source and sink
            if grid[r][c] == 'S':
                source = (r, c)
            if grid[r][c] == 'E':
                sink = (r, c)
            # Edges
            if grid[r][c] in 'TES':
                if c + 1 < len(grid[r]) and grid[r][c+1] in 'TES':
                    graph[(r, c)].add((r, c+1))
                    graph[(r, c+1)].add((r, c))
                if r % 2 == 0 and c % 2 == 1:
                    if r + 1 < len(grid) and grid[r+1][c] in 'TES':
                        graph[(r, c)].add((r+1, c))
                        graph[(r+1, c)].add((r, c))
                if r % 2 == 1 and c % 2 == 0:
                    if r + 1 < len(grid) and grid[r+1][c] in 'TES':
                        graph[(r, c)].add((r+1, c))
                        graph[(r+1, c)].add((r, c))

    # Shortest path
    assert source
    assert sink
    return dijkstra(source, sink, graph)


def test_solve2():
    assert solve2('data/quest20_test2.txt') == 32


def rotate_row(grid, init_column):
    new_row = collections.deque()
    r = 0
    c = init_column
    i = 0
    while r < len(grid) and c < len(grid[r]):
        if grid[r][c] == '.':
            break
        new_row.append(grid[r][c])
        if i % 2 == 0:
            c += 1
        else:
            r += 1
        i += 1
    while len(new_row) < len(grid[0]):
        new_row.appendleft('.')
        new_row.append('.')
    return ''.join(reversed(new_row))


def rotate(grid):
    new_grid = []
    width = len(grid[0])
    for c in range(0, width, 2):
        new_grid.append(rotate_row(grid, c))
    return new_grid


def test_rotate():
    grids = []
    for g in range(3):
        grids.append(read_input(f'data/quest20_test3_grid{g}.txt'))

    for g, _ in enumerate(grids):
        h = (g + 1) % len(grids)
        new_grid = rotate(grids[g])
        assert rotate(grids[g]) == grids[h]


def trineighbors(r, c, height, width):
    ns = [(r, c)]
    # Left
    if c - 1 >= 0:
        ns.append((r, c-1))
    if c + 1 < width:
        ns.append((r, c+1))

    rp = r % 2
    cp = c % 2
    # Parity matches means up
    if rp == cp:
        if r - 1 >= 0:
            ns.append((r-1, c))
    else:
        if r + 1 < height:
            ns.append((r+1, c))
    return ns


def solve3(input_path: str) -> int:
    # Read and create three grids
    grid0 = read_input(input_path)
    grid1 = rotate(grid0)
    grid2 = rotate(grid1)
    grids = [grid0, grid1, grid2]

    # Find source in graph 0
    source = None
    for r, row in enumerate(grids[0]):
        for c, val in enumerate(row):
            if val == 'S':
                source = (0, r, c)

    # BFS
    height, width = len(grids[0]), len(grids[0][0])
    visited = set()
    queue = collections.deque()
    visited.add(source)
    queue.append((0, source[0], source[1], source[2]))
    while queue:
        d, g, r, c = queue.popleft()
        if grids[g][r][c] == 'E':
            return d
        g0 = (g + 1) % len(grids)
        for r0, c0 in trineighbors(r, c, height, width):
            if (g0, r0, c0) in visited: continue
            if grids[g0][r0][c0] not in 'TES': continue
            visited.add((g0, r0, c0))
            queue.append((d + 1, g0, r0, c0))


def test_solve3():
    assert solve3('data/quest20_test3_grid0.txt') == 23


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q20_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q20_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q20_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()