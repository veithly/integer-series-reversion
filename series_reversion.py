"""Compositional inverses of integer series, exact to the requested order.

Inputs and outputs omit the forced zero constant term, so the first slot
is always the slope. Use exact Python integers; no third-party libraries.
"""
from fractions import Fraction


def _read(values):
    a = tuple(values)
    if not a:
        raise ValueError("at least the slope is required")
    if any(type(c) is not int for c in a):
        raise TypeError("expected integer coefficients")
    if a[0] == 0:
        raise ValueError("the slope cannot be zero")
    return a


def _lagrange(a):
    # Revert H(a1*x)/a1**2. Its unit slope makes the resulting
    # coefficients integers, including when the original slope is negative.
    g = [1] + [c * a[0]**j for j, c in enumerate(a[1:])]
    result = []
    for m in range(1, len(a) + 1):
        # U = G**(-m) satisfies G*U' = -m*G'*U, with U(0) = 1.
        u = [1]
        for ell in range(1, m):
            top = sum((ell + (m - 1) * j) * g[j] * u[ell - j]
                      for j in range(1, ell + 1))
            value, remainder = divmod(-top, ell)
            if remainder:
                raise ArithmeticError("inexact derivative recurrence")
            u.append(value)
        value, remainder = divmod(u[-1], m)
        if remainder:
            raise ArithmeticError("inexact coefficient extraction")
        result.append(value)
    return tuple(result)


def scaled_revert(coefficients):
    """Return integers B_j = a1**(2*j - 1) times inverse coefficient j."""
    return _lagrange(_read(coefficients))


def revert(coefficients):
    """Return the compositional inverse as fractions, truncated to input length."""
    a = _read(coefficients)
    return tuple(Fraction(x, a[0]**(2*j + 1)) for j, x in enumerate(_lagrange(a)))
