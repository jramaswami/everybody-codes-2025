"""
Quest 10
"""


import collections
import dataclasses
import functools


@dataclasses.dataclass(frozen = True)
class Posn:
    row: int
    col: int

    def __add__(self, other: 'Posn') -> 'Posn':
        return Posn(self.row + other.row, self.col + other.col)


class Board:

    dragon_offsets = (
        Posn(2, 1), Posn(-2, 1), Posn(2, -1), Posn(-2, -1),
        Posn(1, 2), Posn(-1, 2), Posn(1, -2), Posn(-1, -2)
    )

    def __init__(self, grid):
        self.height = len(grid)
        self.width = len(grid[0])
        self.dragon = None
        self.sheep = set()
        self.hideouts = set()

        for r, row in enumerate(grid):
            for c, val in enumerate(row):
                if val == 'D':
                    self.dragon = Posn(r, c)
                elif val == 'S':
                    self.sheep.add(Posn(r, c))
                elif val == '#':
                    self.hideouts.add(Posn(r, c))

    def inbounds(self, p: Posn) -> bool:
        return (
            p.row >= 0 and p.row < self.height and
            p.col >= 0 and p.col < self.width
        )

    def dragon_neighbors(self, p: Posn):
        """Generator for valid neighbors for the dragons' move
        """
        for off in Board.dragon_offsets:
            q = p + off
            if self.inbounds(q):
                yield q


def read_board(input_path: str) -> Board:
    with open(input_path, 'r') as infile:
        grid = [line.strip() for line in infile]
    return Board(grid)


def solve1(input_path: str, rounds = 4) -> int:
    board = read_board(input_path)
    visited = set()
    visited.add(board.dragon)
    queue = collections.deque()
    queue.append((board.dragon, 0))
    while queue:
        dragon, tick = queue.popleft()
        for dragon0 in board.dragon_neighbors(dragon):
            if tick + 1 <= rounds and dragon0 not in visited:
                visited.add(dragon0)
                queue.append((dragon0, tick + 1))

    return len(visited & board.sheep)


def test_solve1():
    assert solve1('data/quest10_test1.txt', 3) == 27


def print_board(board: Board, dragon, sheep):
    for r in range(board.height):
        for c in range(board.width):
            p = Posn(r, c)
            has_sheep = p in sheep
            has_dragon = p == dragon
            has_hideout = p in board.hideouts
            if has_sheep:
                if has_dragon:
                    if has_hideout:
                        print('\033[32@\033[0m', end='')
                    else:
                        print('\033[31mX\033[0m', end='')
                else:
                    if has_hideout:
                        print('\033[32mS\033[0m', end='')
                    else:
                        print('S', end='')
            elif has_dragon:
                if has_hideout:
                    print('\033[32mX\033[0m', end='')
                else:
                    print('X', end='')
            else:
                print('.', end='')
        print()


def solve2(input_path: str, rounds: int = 20) -> int:
    sheeps_move = Posn(1, 0)
    board = read_board(input_path)
    curr_dragons = set()
    curr_dragons.add(board.dragon)
    curr_sheep = set(board.sheep)
    next_dragons = set()
    next_sheep = set()
    casualties = 0
    for tick in range(rounds):
        # dragon turn
        for dragon in curr_dragons:
            next_dragons.update(board.dragon_neighbors(dragon))

        eaten_sheep = set()
        for sheep in curr_sheep:
            if sheep in next_dragons and sheep not in board.hideouts:
                # Sheep eaten before moving
                eaten_sheep.add(sheep)
        casualties += len(eaten_sheep)
        curr_sheep.difference_update(eaten_sheep)

        # Sheep turn
        # Move
        next_sheep = set(sheep + sheeps_move for sheep in curr_sheep)

        eaten_sheep = set()
        for sheep in next_sheep:
            if sheep in next_dragons and sheep not in board.hideouts:
                # Sheep eaten after moving
                eaten_sheep.add(sheep)
        casualties += len(eaten_sheep)
        next_sheep.difference_update(eaten_sheep)

        curr_dragons, next_dragons = next_dragons, set()
        curr_sheep, next_sheep = next_sheep, curr_sheep

    return casualties


def test_solve2():
    assert solve2('data/quest10_test2.txt', rounds=3) == 27


def solve3(input_path):
    board = read_board(input_path)
    sheep_move = Posn(1, 0)

    @functools.cache
    def sheep_turn(dragon, sheep):
        # Base case: all sheep are dead
        if not sheep:
            return 1

        result = 0
        my_sheep = list(sheep)
        did_move = False
        for i, sh in enumerate(my_sheep):
            sheep0 = sh + sheep_move
            if sheep0 == dragon and sheep0 not in board.hideouts:
                # Illegal move
                continue
            if not board.inbounds(sheep0):
                # Escaped
                did_move = True
                continue
            my_sheep[i] = sheep0
            did_move = True
            result += dragon_turn(dragon, frozenset(my_sheep))
            my_sheep[i] = sh
        if not did_move:
            result = dragon_turn(dragon, sheep)
        return result

    @functools.cache
    def dragon_turn(dragon, sheep):
        result = 0
        for dragon0 in board.dragon_neighbors(dragon):
            eaten = None
            for sh in sheep:
                if sh == dragon0 and sh not in board.hideouts:
                    eaten = sh
            sheep0 = frozenset({sh for sh in sheep if sh != eaten})
            result += sheep_turn(dragon0, sheep0)
        return result

    return sheep_turn(board.dragon, frozenset(board.sheep))


def test_solve3():
    assert solve3('data/quest10_test3_1.txt') == 15
    assert solve3('data/quest10_test3_2.txt') == 8
    assert solve3('data/quest10_test3_3.txt') == 44
    assert solve3('data/quest10_test3_4.txt') == 4406
    assert solve3('data/quest10_test3_5.txt') == 13033988838


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q10_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q10_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q10_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()