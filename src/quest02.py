"""
Quest 2
"""


from typing import Tuple


class ComplexNumber:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return ComplexNumber(self.x + other.x, self.y + other.y)

    def __mul__(self, other):
        return ComplexNumber(
            self.x * other.x - self.y * other.y,
            self.x * other.y + self.y * other.x
        )

    def __floordiv__(self, other):
        x = self.x // other.x
        if x < 0 and self.x % other.x:
            x += 1
        y = self.y // other.y
        if y < 0 and self.y % other.y:
            y += 1
        return ComplexNumber(x, y)

    def __eq__(self, other):
        if isinstance(other, ComplexNumber):
            return self.x == other.x and self.y == other.y
        return NotImplemented

    def __str__(self):
        return f'[{self.x},{self.y}]'


def test_ComplexNumber_add():
    assert ComplexNumber(1, 1) + ComplexNumber(2, 2) == ComplexNumber(3, 3)
    assert ComplexNumber(2, 5) + ComplexNumber(3, 7) == ComplexNumber(5, 12)
    assert ComplexNumber(-2, 5) + ComplexNumber(10, -1) == ComplexNumber(8, 4)
    assert ComplexNumber(-1, -2) + ComplexNumber(-3, -4) == ComplexNumber(-4, -6)


def test_ComplexNumber_mul():
    assert ComplexNumber(1, 1) * ComplexNumber(2, 2) == ComplexNumber(0, 4)
    assert ComplexNumber(2, 5) * ComplexNumber(3, 7) == ComplexNumber(-29, 29)
    assert ComplexNumber(-2, 5) * ComplexNumber(10, -1) == ComplexNumber(-15, 52)
    assert ComplexNumber(-1, -2) * ComplexNumber(-3, -4) == ComplexNumber(-5, 10)


def test_ComplexNumber_div():
    assert ComplexNumber(10, 12) // ComplexNumber(2, 2) == ComplexNumber(5, 6)
    assert ComplexNumber(11, 12) // ComplexNumber(3, 5) == ComplexNumber(3, 2)
    assert ComplexNumber(-10, -12) // ComplexNumber(2, 2) == ComplexNumber(-5, -6)
    assert ComplexNumber(-11, -12) // ComplexNumber(3, 5) == ComplexNumber(-3, -2)


def solve1(A):
    R = ComplexNumber(0, 0)
    for _ in range(3):
        R = R * R
        R = R // ComplexNumber(10, 10)
        R = R + A
    return R


def test_solve1():
    assert solve1(ComplexNumber(25, 9)) == ComplexNumber(357, 862)


def is_engraved(P: ComplexNumber) -> Tuple[ComplexNumber, int]:
    """Return R and C (number of cycles in which limit is exceeded)"""
    R = ComplexNumber(0, 0)
    for C in range(100):
        R = R * R
        R = R // ComplexNumber(100000, 100000)
        R = R + P
        if not ((-1000000 < R.x < 1000000) and (-1000000 < R.y < 1000000)):
            return (R, C+1)
    return (R, 101)


def test_is_engraved_true():
    assert is_engraved(ComplexNumber(35630,-64880)) == (ComplexNumber(-2520,-5355), 101)
    assert is_engraved(ComplexNumber(35630,-64870)) == (ComplexNumber(5021,6454), 101)
    assert is_engraved(ComplexNumber(35640,-64860)) == (ComplexNumber(-3291,-684), 101)
    assert is_engraved(ComplexNumber(36230,-64270)) == (ComplexNumber(-7266,3234), 101)
    assert is_engraved(ComplexNumber(36250,-64270)) == (ComplexNumber(162903,-679762), 101)


def test_is_engraved_false():
    assert is_engraved(ComplexNumber(35460, -64910)) == (ComplexNumber(1265017, 932533), 27)
    assert is_engraved(ComplexNumber(35470, -64910)) == (ComplexNumber(-1724836, 19302), 28)
    assert is_engraved(ComplexNumber(35480, -64910)) == (ComplexNumber(-575306, 8705296), 30)
    assert is_engraved(ComplexNumber(35680, -64850)) == (ComplexNumber(-7919169, 5303832), 95)
    assert is_engraved(ComplexNumber(35630, -64830)) == (ComplexNumber(-6387697, -1621945), 100)


def solve2(A):
    soln = 0
    data = []
    for dy in range(0, 1001, 10):
        for dx in range(0, 1001, 10):
            P = ComplexNumber(A.x+dx, A.y+dy)
            R, C = is_engraved(P)
            if C >= 101:
                soln += 1
    return soln


def test_soln2():
    assert solve2(ComplexNumber(35300,-64910)) == 4076


def solve3(A):
    soln = 0
    data = []
    for dy in range(0, 1001):
        for dx in range(0, 1001):
            P = ComplexNumber(A.x+dx, A.y+dy)
            R, C = is_engraved(P)
            if C >= 101:
                soln += 1
    return soln


def test_soln3():
    assert solve3(ComplexNumber(35300,-64910)) == 406954


def main():
    import pyperclip
    soln1 = solve1(ComplexNumber(166, 52))
    print('Solution 1 is', soln1)
    soln2 = solve2(ComplexNumber(-79755,-16616))
    print('Solution 2 is', soln2)
    soln3 = solve3(ComplexNumber(-79755,-16616))
    print('Solution 3 is', soln3)
    pyperclip.copy(soln3)


if __name__ == '__main__':
    main()