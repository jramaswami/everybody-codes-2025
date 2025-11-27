"""
Quest 6
"""


import collections
import dataclasses
from typing import List, Dict



@dataclasses.dataclass
class Notes:
    words: List[str]
    rules: Dict[str, List[str]]


def read_input(input_path: str) -> Notes:
    with open(input_path, 'r') as infile:
        words = infile.readline().strip().split(',')
        infile.readline()
        rules = collections.defaultdict(list)
        for line in infile:
            line = line.strip()
            u, vs = line.split(' > ')
            for v in vs.split(','):
                rules[u].append(v)
    return Notes(words, rules)


def is_possible(word, rules):
    for a, b in zip(word[:-1], word[1:]):
        if b not in rules[a]:
            return False
    return True


def solve1(input_path: str) -> str:
    notes = read_input(input_path)
    soln = []
    for word in notes.words:
        if is_possible(word, notes.rules):
            soln.append(word)
    assert len(soln) == 1
    return soln[0]


def test_solve1():
    assert solve1('data/quest07_test1.txt') == 'Oroneth'


def solve2(input_path: str) -> int:
    notes = read_input(input_path)
    soln = 0
    for i, word in enumerate(notes.words, start=1):
        if is_possible(word, notes.rules):
            soln += i
    return soln


def test_solve2():
    assert solve2('data/quest07_test2.txt') == 23


def solve3(input_path):
    notes = read_input(input_path)
    prefixes = tuple(wd for wd in notes.words if is_possible(wd, notes.rules))
    queue = collections.deque(prefixes)
    visited = set(prefixes)
    soln = 0
    while queue:
        word = queue.popleft()
        if len(word) >= 7:
            soln += 1
        if len(word) < 11:
            u = word[-1]
            for v in notes.rules[u]:
                word0 = word+v
                if word0 not in visited:
                    queue.append(word0)
                    visited.add(word0)
    return soln


def test_solve3():
    assert solve3('data/quest07_test3_1.txt') == 25
    assert solve3('data/quest07_test3_2.txt') == 1154

def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q07_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q07_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q07_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()