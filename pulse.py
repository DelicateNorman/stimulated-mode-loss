"""Finite-pulse diagnostic. Floating point; no global certification."""

import numpy as np
from scipy.integrate import solve_ivp, quad_vec
from scipy.optimize import root


def pulse(n, beta, cap=42, order=20):
    q = 1 / n

    def coeff(t, c, a):
        C = 1 / np.cosh(t)
        S = np.tanh(t)
        f = c * C * C
        k = S * C - a * f
        D = c * C * (1 - q * beta) + q * (k * C + S / 2)
        return f, k, D

    def moments(ca):
        def rhs(t):
            f, k, D = coeff(t, *ca)
            return np.array([f * f, f * k, k * k]) / D

        return quad_vec(rhs, 0, cap, epsabs=1e-14, epsrel=2e-14)[0]

    res = root(lambda x: moments(x)[:2] - [1, 0], [4 / np.pi, 0.5], tol=1e-11)
    c, a = res.x
    ff, fk, K = moments([c, a])
    assert abs(ff - 1) + abs(fk) < 2e-14
    logz = -0.5 * np.log1p(q * q * K)
    size = min(n, order)

    def rhs(t, v):
        f, k, D = coeff(t, c, a)
        av, bv = v[:size], v[size:]
        da = -q * 0.5 * av
        da[1:] -= f * bv[:-1]
        db = (f + q * k) * av
        return np.r_[da, db] / D

    v = np.zeros(2 * size)
    v[0] = 1
    r = solve_ivp(rhs, [0, cap], v, method="DOP853", rtol=4e-14, atol=2e-16)
    assert r.success
    amp = np.exp(n * logz) * np.dot(np.cumprod(1 - np.arange(size) / n), r.y[size:, -1])
    return n * n * (1 - amp**2)


if __name__ == "__main__":
    C = 1 / 8 - np.pi**2 / 128
    print("N    beta=0    beta=3/8")
    for n in [2, 3, 5, 10, 30, 100, 300, 1000]:
        base, opt = pulse(n, 0), pulse(n, 3 / 8)
        print(n, base, opt)
        assert abs(pulse(n, 3 / 8, cap=36, order=16) - opt) < 1e-6
    assert abs(opt - C) < 2e-5
    assert abs(base - C) > 0.3
    print("unadjusted pulse fails the limiting-coefficient comparison")
