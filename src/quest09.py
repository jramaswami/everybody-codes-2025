"""
Quest 9
"""


import collections
import dataclasses
import itertools


@dataclasses.dataclass(frozen = True)
class DragonDuck:
    id: int
    dna: str

    def similarity_to(self, other: 'DragonDuck') -> int:
        result = 0
        for a, b in zip(self.dna, other.dna):
            if a == b:
                result += 1
        return result


def read_data(input_path):
    data = []
    with open(input_path, 'r') as infile:
        for line in infile:
            line = line.strip()
            id, dna = line.split(':')
            data.append(DragonDuck(int(id), dna))
        return data



def are_parents_of(p1: DragonDuck, p2: DragonDuck, c: DragonDuck) -> bool:
    for x, y, z in zip(p1.dna, p2.dna, c.dna):
        if z not in (x, y):
            return False
    return True


def solve1(input_path: str) -> int:
    ducks = read_data(input_path)
    parent1 = parent2 = child = None
    for p1, p2, c in itertools.permutations(ducks, 3):
        # Can p1 and p2 be parents of c?
        if are_parents_of(p1, p2, c):
            parent1, parent2, child = p1, p2, c
            break
    return c.similarity_to(p1) * c.similarity_to(p2)


def test_solve1():
    assert solve1('data/quest09_test1.txt') == 414


def solve2(input_path: str) -> int:
    ducks = read_data(input_path)
    families = dict()
    for p1, p2, c in itertools.permutations(ducks, 3):
        # Can p1 and p2 be parents of c?
        if are_parents_of(p1, p2, c):
            assert c.id not in families
            families[c] = (p1, p2)

    soln = 0
    for c, (p1, p2) in families.items():
        soln += (c.similarity_to(p1) * c.similarity_to(p2))
    return soln


def test_solve2():
    assert solve2('data/quest09_test2.txt') == 1245


def solve3(input_path):
    ducks = read_data(input_path)
    graph = collections.defaultdict(list)

    for p1, p2, c in itertools.permutations(ducks, 3):
        # Can p1 and p2 be parents of c?
        if are_parents_of(p1, p2, c):
            graph[c.id].append(p1.id)
            graph[c.id].append(p2.id)
            graph[p1.id].append(c.id)
            graph[p1.id].append(p2.id)
            graph[p2.id].append(c.id)
            graph[p2.id].append(p1.id)

    largest_family = 0
    largest_family_score = 0
    visited = set()
    for root in graph:
        if root not in visited:
            score = 0
            size = 0
            visited.add(root)
            queue = collections.deque()
            queue.append(root)
            while queue:
                u = queue.popleft()
                score += u
                size += 1
                for v in graph[u]:
                    if v not in visited:
                        visited.add(v)
                        queue.append(v)
            if size > largest_family:
                largest_family = size
                largest_family_score = score
    return largest_family_score


def test_solve3():
    assert solve3('data/quest09_test3_1.txt') == 12
    assert solve3('data/quest09_test3_2.txt') == 36


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q09_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q09_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q09_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()