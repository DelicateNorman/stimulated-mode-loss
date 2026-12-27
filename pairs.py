"""Compute the double-centered pair costs without the primitive formulas."""

import numpy as np
from scipy.special import roots_legendre


def cost(n):
    x, w = roots_legendre(n)
    x = (1 + x) / 2
    w = w / 2
    H = np.pi / 2
    c = 4 / np.pi

    # Condition on the first angle. Split the second integral at the diagonal.
    def distribution(t):
        return np.tan(t) / c, c * np.cos(t) ** 2

    t = x * H
    r, d = distribution(t)
    mass = w * H * d
    t = t[:, None]
    row = np.zeros((n, 2))
    raw = np.zeros_like(row)
    for left, right in [(0, t), (t, H)]:
        s, v = distribution(left + (right - left) * x)
        V = (v * (right - left) * w)[:, :, None]
        B = np.stack(
            [np.minimum(r[:, None], s) ** 2, np.abs(r[:, None] - s) / c], axis=-1
        )
        row += np.sum(V * B, axis=1)
        raw += np.sum(V * B**2, axis=1)
    return (mass @ (raw - 2 * row**2) + (mass @ row) ** 2) / 2


if __name__ == "__main__":
    for n in [64, 128, 256, 512]:
        out = cost(n)
        print(n, *out, out.sum())
    assert abs(out.sum() - (1 / 8 - np.pi**2 / 128)) < 1e-8
    assert out.max() < 0.03
    print("either channel alone misses the predicted cost")
