"""Algebraic checks; see the note for integration and limit arguments."""

import sympy as s

x, H, b = s.symbols("x H b", positive=True)
r = s.sqrt(x)
G = s.sin(H * r) / r


def d(f, n):
    return s.diff(f, x, n).subs(x, 1).subs({s.cos(H): 0, s.sin(H): 1})


def L(f):
    return s.expand(d(f, 1) + d(f, 2) / 2)


R = s.expand(d(G, 4) / 8 + 5 * d(G, 3) / 6 + d(G, 2))
K = H**2 / 4 - s.Rational(1, 4)
A = -(H**2 + 1) / 8
Ap = H**2 / 8 - s.Rational(1, 16)
G1 = -G / 4 + H * (b - s.Rational(1, 2)) * s.cos(r * H)
C = s.expand(-2 * (Ap + A**2 / 2 - b**2 * H**2 / 2 - L(G1) + K * L(G) / 2 + R))
print(R, L(G), L(G1), C, C.subs(b, s.Rational(3, 8)))
assert (
    s.expand(C - H**2 * (b - s.Rational(3, 8)) ** 2 - s.Rational(1, 8) + H**2 / 32) == 0
)
assert L(G) == A
p = s.symbols("p")


def fall(n):
    return s.prod(p - i for i in range(n))


assert (
    s.expand(
        fall(4) / 8
        + 5 * fall(3) / 6
        + fall(2)
        - ((p * (p + 1) / 2) ** 2 - p * (p + 1) * (2 * p + 1) / 6) / 2
    )
    == 0
)
t, u, a, z = s.symbols("t u a z", real=True)
D = (1 + (z**2 - 1) * a * u - a * z) ** 2 + (z + a - 2 * a * z * u) ** 2
assert (
    s.expand(
        D - (1 + z**2) * (1 + a**2 - 2 * a * u * (1 + a * z) + a**2 * u**2 * (1 + z**2))
    )
    == 0
)
V = (6 * a**2 - 1) - 2 * (2 * a**2) + (1 - 2 * a**2) ** 2 + a**2
assert (
    s.simplify((V / (2 * (2 * a) ** 4)).subs(a, 1 / H) - C.subs(b, s.Rational(3, 8)))
    == 0
)
print("factorial weights and two-channel variance passed")
