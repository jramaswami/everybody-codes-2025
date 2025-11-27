"""
Quest 5
"""


import dataclasses
import functools
from typing import Optional


@dataclasses.dataclass
class Fishbone:
    spine: int
    right: Optional[int]
    left: Optional[int]
    next: Optional['Fishbone']

    def __str__(self):
        return(f'({self.left}<-{self.spine}->{self.right})\n{str(self.next)}')

    def to_int(self):
        left_s = '' if self.left is None else str(self.left)
        spine_s = str(self.spine)
        right_s = '' if self.right is None else str(self.right)
        return int(f'{left_s}{spine_s}{right_s}')


@dataclasses.dataclass
class Sword:
    id: int
    fishbone: Fishbone


def add(fishbone: Fishbone, value: int) -> Fishbone:
    if fishbone is None:
        fishbone = Fishbone(value, None, None, None)
    elif value < fishbone.spine and fishbone.left is None:
        fishbone.left = value
    elif fishbone.spine < value and fishbone.right is None:
        fishbone.right = value
    else:
        fishbone.next = add(fishbone.next, value)
    return fishbone


def parse_fishbone(input_string):
    tokens = input_string.split(':')
    id = int(tokens[0])
    values = [int(x) for x in tokens[1].split(',')]
    fishbone = None
    for value in values:
        fishbone = add(fishbone, value)
    return Sword(id, fishbone)


def compute_quality(fishbone: Fishbone) -> int:
    curr = fishbone
    soln = []
    while curr:
        soln.append(curr.spine)
        curr = curr.next
    return int(''.join(str(x) for x in soln))


def solve1(input_path) -> int:
    with open(input_path, 'r') as infile:
        input_string = infile.read().strip()
    sword = parse_fishbone(input_string)
    return compute_quality(sword.fishbone)


def test_solve1():
    assert solve1('data/quest05_test1.txt') == 581078


def solve2(input_path):
    qualities = []
    with open(input_path, 'r') as infile:
        for line in infile:
            line = line.strip()
            sword = parse_fishbone(line)
            quality = compute_quality(sword.fishbone)
            qualities.append(quality)
    return max(qualities) - min(qualities)


def test_solve2():
    assert solve2('data/quest05_test2.txt') == 77053


def compare_swords(a, b) -> int:
    quality_a = compute_quality(a.fishbone)
    quality_b = compute_quality(b.fishbone)
    if quality_a == quality_b:
        curr_a = a.fishbone
        curr_b = b.fishbone
        while curr_a:
            number_a = curr_a.to_int()
            number_b = curr_b.to_int()
            if number_a != number_b:
                return number_b - number_a
            curr_a = curr_a.next
            curr_b = curr_b.next
        return b.id - a.id
    return quality_b - quality_a


def solve3(input_path):
    swords = []
    with open(input_path, 'r') as infile:
        for line in infile:
            line = line.strip()
            swords.append(parse_fishbone(line))

    swords.sort(key=functools.cmp_to_key(compare_swords))
    return sum([i*sword.id for i, sword in enumerate(swords, start=1)])


def test_solve3():
    assert solve3('data/quest05_test3.txt') == 260


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q05_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q05_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q05_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()