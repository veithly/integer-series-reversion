# Integer series reversion

Find the compositional inverse of a truncated integer power series with
zero constant term and nonzero slope. Python 3.9+, standard library only.

The input [2, 3, 4] means 2x + 3x² + 4x³, modulo x⁴. Both functions
omit the zero constant term and preserve the number of degrees.

    >>> from series_reversion import revert, scaled_revert
    >>> revert([2, 3, 4])
    (Fraction(1, 2), Fraction(-3, 8), Fraction(5, 16))
    >>> scaled_revert([2, 3, 4])
    (1, -3, 10)

Coefficient j of the scaled result is the rational result times the
original slope to the power 2j−1. The implementation uses the derivative
recurrence for powers in the Lagrange inversion formula. Its working
space is linear in the order, with cubic arithmetic operation count.
Integer sizes can grow substantially. The input is an iterable of Python
integers, not booleans, floats or symbolic expressions.

Run the examples with `python -m doctest README.md` and the tests with
`python -m unittest -q`. The tests check both orders of composition on
160 reproducible random inputs, large integers and signed slopes.

MIT license.
