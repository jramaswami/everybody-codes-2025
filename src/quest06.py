"""
Quest 6
"""


import collections
import dataclasses


def read_input(input_path: str) -> str:
    with open(input_path, 'r') as infile:
        data = infile.read().strip()
    return data


def solve1(input_path):
    people = read_input(input_path)
    mentors = 0
    soln = 0
    for person in people:
        if person == 'A':
            mentors += 1
        elif person == 'a':
            soln += mentors
    return soln


def test_1():
    assert solve1('data/quest06_test1.txt') == 5


def solve2(input_path):
    people = read_input(input_path)
    mentors = collections.defaultdict(int)
    soln = 0
    for person in people:
        if person.isupper():
            mentors[person] += 1
        else:
            soln += mentors[person.upper()]
    return soln


def test_solve2():
    assert solve2('data/quest06_test2.txt') == 11


@dataclasses.dataclass(frozen=True)
class WItem:
    index: int
    person: str

    def __repr__(self):
        return f'({self.index}, {self.person})'


def solve3(input_path, distance=1000, repeat=1000):
    soln = 0
    people = read_input(input_path)
    N = len(people)
    total_length = N * repeat
    mentors = collections.defaultdict(int)
    window = collections.deque()
    for i in range(total_length):
        # Make sure window is set
        j = window[-1].index + 1 if window else 0
        while j < total_length and j <= i + distance:
            person = people[j%N]
            window.append(WItem(j, person))
            if person.isupper():
                mentors[person] += 1
            j += 1

        while window[0].index + distance < i:
            item = window.popleft()
            person = item.person
            if person.isupper():
                mentors[person] -= 1

        person = people[i % N]
        if person.islower():
            # print(window, i, i%N, person, mentors[person.upper()])
            soln += mentors[person.upper()]
    return soln


def test_solve3():
    assert solve3('data/quest06_test3.txt', distance=10, repeat=1) == 34
    assert solve3('data/quest06_test3.txt', distance=10, repeat=2) == 72
    assert solve3('data/quest06_test3.txt', distance=1000, repeat=1000) == 3442321


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q06_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q06_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3('data/everybody_codes_e2025_q06_p3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()