"""Exact squared fidelity for a dense polynomial family in lifetime units."""

from sympy import Poly, symbols, Rational, conjugate, expand, I

x = symbols("x", real=True)


def poly(f):
    return Poly(f, x, domain="QQ_I")


one = poly(1)
X = poly(x)


def bar(P):
    return poly(conjugate(P.as_expr()))


def total(P):
    V = P.integrate()
    return V.eval(1) - V.eval(0)


def squared(P):
    return expand(total(bar(P) * P))


def from_one(P):
    V = P.integrate()
    return V - poly(V.eval(1))


def fidelity(N, P, Q):
    """Input sqrt(x)*P, target sqrt(x)*Q, x=exp(-r), normalized here."""
    if not (isinstance(N, int) and N >= 2 and P.eval(0) == 0):
        raise ValueError("integer N >= 2 and input polynomial divisible by x required")
    d, e = squared(P), squared(Q)
    if not (d > 0 and e > 0):
        raise ValueError("zero pulse")
    z = total(bar(Q) * P)
    A = one
    amplitude = 0
    weight = 1
    for j in range(N):
        B = -from_one(bar(Q) * A)
        amplitude += weight * z ** (N - 1 - j) * B.eval(0)
        A = N * from_one(P.exquo(X) * B)
        weight *= Rational(N - 1 - j, N)
    answer = expand(N * amplitude * conjugate(amplitude)) / (d ** (N - 1) * e**N)
    assert answer.is_Rational and 0 <= answer <= 1
    return answer


def best_two(Q):
    Y = bar(Q).integrate()
    T = Y.eval(1)
    L = poly(T) * bar(Q) - Y.exquo(X) * (poly(T) - Y)
    P = bar(L)
    answer = 2 * squared(L) / squared(Q) ** 2
    assert answer == fidelity(2, P, Q)
    return P, answer


if __name__ == "__main__":
    Q = poly(
        1000
        + 2550 * x
        + 2377 * x**2
        + 2287 * x**3
        + 1134 * x**4
        - 655 * x**5
        - 2626 * x**6
    )
    P, y = best_two(Q)
    print("real trial", y, float(y))
    assert y > Rational(99657, 100000)
    assert y < Rational(99658, 100000)
    assert fidelity(2, X, poly(1 - Rational(3, 2) * x)) == Rational(1, 150)
    for n in [2, 3, 4]:
        U, V = poly(x + I * x**2), poly(1 + I * x)
        f = fidelity(n, U, V)
        print("complex test", n, f)
        assert f == fidelity(n, bar(U), bar(V)) == fidelity(n, poly(I) * U, V)
    best_two(V)
    for U in [one, poly(0)]:
        try:
            fidelity(2, U, Q)
        except ValueError:
            continue
        raise AssertionError("unsupported input accepted")
    print("zero overlap checked; excluded zero and nondivisible inputs")
