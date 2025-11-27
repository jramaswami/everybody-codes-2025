"""
Quest 15
"""


import collections
import heapq
import math


def print_grid(walls):
    R, C = 0, 1
    for r in range(min(t[R] for t in walls), max(t[R] for t in walls) + 1):
        row = []
        for c in range(min(t[C] for t in walls), max(t[C] for t in walls) + 1):
            if (r, c) == (0, 0):
                row.append('S')
            elif (r, c) in walls:
                row.append('#')
            else:
                row.append('.')
        print(''.join(row))


def solve1(input_path):
    data = []
    with open(input_path, 'r') as infile:
        line = infile.read().strip()
        data = [(t[0], int(t[1:])) for t in line.split(',')]

    walls = set()
    offsets = ((0, 1), (1, 0), (0, -1), (-1, 0))
    E, S, W, N = 0, 1, 2, 3
    R, C = 0, 1

    curr_position = (0, 0)
    walls.add(curr_position)
    curr_direction = N
    for turn, length in data:
        if turn == 'L':
            curr_direction -= 1
            if curr_direction < 0:
                curr_direction += len(offsets)
        else:
            curr_direction += 1
        curr_direction %= len(offsets)
        dr, dc = offsets[curr_direction]
        for _ in range(length):
            curr_position = (curr_position[R] + dr, curr_position[C] + dc)
            walls.add(curr_position)

    target = curr_position
    queue = collections.deque()
    visited = set()
    queue.append((0, 0, 0))
    visited.add((0, 0))
    while queue:
        r, c, dist = queue.popleft()
        for dr, dc in offsets:
            r0, c0 = r + dr, c + dc
            if (r0, c0) == target:
                return dist + 1
            if (r0, c0) in walls:
                continue
            if (r0, c0) not in visited:
                queue.append((r0, c0, dist+1))
                visited.add((r0, c0))


def test_solve1():
    assert solve1('data/quest15_test1_1.txt') == 6
    assert solve1('data/quest15_test1_2.txt') == 16


def solve3(input_path):
    data = []
    with open(input_path, 'r') as infile:
        line = infile.read().strip()
        data = [(t[0], int(t[1:])) for t in line.split(',')]

    horizontal_walls = collections.defaultdict(list)  # by row
    vertical_walls = collections.defaultdict(list)  # by col
    row_points = set()
    col_points = set()
    offsets = ((0, 1), (1, 0), (0, -1), (-1, 0))
    E, S, W, N = 0, 1, 2, 3
    R, C = 0, 1
    curr_position = (0, 0)
    curr_direction = N
    for turn, length in data:
        if turn == 'L':
            curr_direction -= 1
            if curr_direction < 0:
                curr_direction += len(offsets)
        else:
            curr_direction += 1
        curr_direction %= len(offsets)

        if curr_direction in (E, W):
            # Horizontal line
            sign = offsets[curr_direction][C]
            length *= sign
            r1, c1 = curr_position
            r2, c2 = r1, c1 + length
            curr_position = (r2, c2)
            if c1 > c2:
                c1, c2 = c2, c1
            col_points.update((c1-1, c1, c1+1))
            col_points.update((c2-1, c2, c2+1))
            row_points.add(r1)
            horizontal_walls[r1].append((r1, c1, r2, c2))
        else:
            # Vertical line
            sign = offsets[curr_direction][R]
            length *= sign
            r1, c1 = curr_position
            r2, c2 = r1 + length, c1
            curr_position = (r2, c2)
            if r1 > r2:
                r1, r2 = r2, r1
            row_points.update((r1-1, r1, r1+1))
            row_points.update((r2-1, r2, r2+1))
            col_points.add(c1)
            vertical_walls[c1].append((r1, c1, r2, c2))

    row_points = list(sorted(row_points))
    col_points = list(sorted(col_points))

    def is_wall(r_, c_):
        r = row_points[r_]
        c = col_points[c_]
        # Are there any horizontal walls in my row that I collide with?
        for r1, c1, r2, c2 in horizontal_walls[r]:
            if c1 <= c <= c2:
                return True
        # Are there any vertical walls in my column that I collide with?
        for r1, c1, r2, c2 in vertical_walls[c]:
            if r1 <= r <= r2:
                return True
        return False

    def manhattan_distance(r_1, c_1, r_2, c_2):
        r1, c1 = row_points[r_1], col_points[c_1]
        r2, c2 = row_points[r_2], col_points[c_2]
        result = abs(r1-r2) + abs(c1-c2)
        return result

    def inbounds(r_, c_):
        return 0 <= r_ < len(row_points) and 0 <= c_ < len(col_points)

    target = (row_points.index(curr_position[R]), col_points.index(curr_position[C]))
    queue = collections.deque()
    visited = set()
    queue.append((0, row_points.index(0), col_points.index(0)))
    visited.add((0, 0))
    soln = math.inf
    while queue:
        dist, r, c = queue.popleft()
        for dr, dc in offsets:
            r0, c0 = r + dr, c + dc
            if not inbounds(r0, c0):
                continue
            elif (r0, c0) == target:
                soln = min(soln, dist + manhattan_distance(r, c, r0, c0))
            elif is_wall(r0, c0):
                continue
            elif (r0, c0) not in visited:
                dist0 = dist + manhattan_distance(r, c, r0, c0)
                queue.append((dist0, r0, c0))
                visited.add((r0, c0))
    return soln


def test_solve3():
    assert solve3('data/quest15_test1_1.txt') == 6
    assert solve3('data/quest15_test1_2.txt') == 16
    assert solve3('data/everybody_codes_e2025_q15_p1.txt') == 107
    assert solve3('data/everybody_codes_e2025_q15_p2.txt') == 3836


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q15_p1.txt')
    print('Solution 1 is', soln)
    soln = solve1('data/everybody_codes_e2025_q15_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q15_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()