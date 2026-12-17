from fractions import Fraction as F
from math import comb
from random import Random
from unittest import TestCase

from series_reversion import revert, scaled_revert


def compose(outer, inner):
    size = len(inner)
    w = [0] * (size + 1)
    for c in reversed(outer):
        w[0] += c
        w = [0] + [sum(w[j-i] * inner[i-1] for i in range(1, j+1))
                   for j in range(1, size+1)]
    return tuple(w[1:])


class TestInverse(TestCase):
    def test_identity(self):
        self.assertEqual(revert([1] + [0]*9), (1,) + (0,)*9)
        self.assertEqual(revert([-3]), (F(-1, 3),))

    def test_examples(self):
        self.assertEqual(revert([2, 3, 4]), (F(1, 2), F(-3, 8), F(5, 16)))
        self.assertEqual(scaled_revert([2, 3, 4]), (1, -3, 10))
        self.assertEqual(revert([2, 1, 1])[2], 0)

    def test_signed_quadratic(self):
        for c in (1, -3, 10**30):
            expected = tuple((-c)**j * comb(2*j, j) // (j+1) for j in range(21))
            self.assertEqual(scaled_revert([1, c] + [0]*19), expected)

    def test_round_trip(self):
        rng = Random(2371)
        for _ in range(160):
            n = rng.randint(1, 11)
            a = [rng.choice([-5, -1, 2, 4])] + [rng.randint(-4, 4) for _ in range(n-1)]
            r = revert(iter(a))
            for direction in (compose(r, a), compose(a, r)):
                self.assertEqual(direction, (1,) + (0,)*(n-1))

    def test_large(self):
        a = [-2**601, 2**701, -3**401, 3, 0, -1]
        self.assertEqual(compose(revert(a), a), (1, 0, 0, 0, 0, 0))

    def test_invalid(self):
        for a in ([], [0], [0, 1]):
            with self.assertRaises(ValueError):
                revert(a)
        for a in ([True], [1, 2.0], [F(1)]):
            with self.assertRaises(TypeError):
                scaled_revert(a)
