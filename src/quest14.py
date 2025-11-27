"""
Quest 14
"""


def read_input(input_path):
    grid = []
    with open(input_path, 'r') as infile:
        grid = tuple(line.strip() for line in infile)
    return grid


def inbounds(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[r])


def diagonal_neighbors(grid, r, c):
    for dr, dc in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        r0, c0 = r + dr, c + dc
        if inbounds(grid, r0, c0):
            yield r0, c0


def next_state(grid, r, c):
    live_neighbors = sum(grid[r0][c0] == '#' for r0, c0 in diagonal_neighbors(grid, r, c))
    if grid[r][c] == '#':
        if live_neighbors % 2 == 1:
            return '#'
        return '.'
    else:
        if live_neighbors % 2 == 0:
            return '#'
        return '.'


def tick(grid):
    return tuple(''.join(next_state(grid, r, c) for c, _ in enumerate(row)) for r, row in enumerate(grid))


def solve1(input_path, rounds=10):
    grid = read_input(input_path)
    soln = 0
    for _ in range(rounds):
        grid = tick(grid)
        soln += sum(sum(t == '#' for t in row) for row in grid)
    return soln


def test_solve1():
    assert solve1('data/quest14_test1.txt') == 200


def pattern_matches(pattern, grid):
    r = c = 13
    for r0, row in enumerate(pattern):
        for c0, val in enumerate(row):
            if not inbounds(grid, r+r0, c+c0):
                return False
            if grid[r+r0][c+c0] != val:
                return False
    return True


def solve3(input_path):
    pattern = read_input(input_path)
    visited = dict()
    all_grids = []
    grid = tuple('.' * 34 for _ in range(34))
    visited[grid] = 0
    all_grids.append(grid)
    for i in range(1000000000):
        grid = tick(grid)
        if grid in visited:
            cycle = i
            break
        all_grids.append(grid)
        visited[grid] = i


    limit = 1000000000
    soln = 0
    for i, grid in enumerate(all_grids):
        if pattern_matches(pattern, grid):
            active_tiles = sum(sum(t == '#' for t in row) for row in grid)
            # Not the most efficient way, but fast enough.
            x = i
            while x < limit:
                soln += active_tiles
                x += cycle
    return soln


def test_solve3():
    assert solve3('data/quest14_test3.txt') == 278388552


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q14_p1.txt')
    print('Solution 1 is', soln)
    soln = solve1('data/everybody_codes_e2025_q14_p2.txt', rounds=2025)
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q14_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()