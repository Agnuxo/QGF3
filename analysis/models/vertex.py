# Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT
"""QGF3-P1 v2 spatial checks. Security decisions use Python integers in mm and ps."""
from math import isqrt
from itertools import product
from ranging import L, R, CORNERS, upper_mm

TETRA = (1, 2, 4, 7)
SIGNS = list(zip(*(tuple(v // L for v in corner) for corner in CORNERS)))
K = 3 * L * L + R * R
LIMIT = 16 * L * L * R * R
OTHER = [tuple(i for i in range(4) if j != i) for j in range(4)]


def contained(u):
    """Cover every possible deletion of one of eight linear constraints."""
    lo = [K - u[i] ** 2 for i in TETRA]
    hi = [u[7 - i] ** 2 - K for i in TETRA]
    # At a vertex of any one-deletion polytope, three coordinates are endpoints.
    # An inconsistent retained pair at one of those endpoints costs one deletion.
    crossed = [int(a > b) for a, b in zip(lo, hi)]
    for j, (a, b, c) in enumerate(OTHER):
        pre = crossed[a] + crossed[b] + crossed[c]
        if pre > 1:
            continue
        for x, y, z in product((lo[a], hi[a]), (lo[b], hi[b]), (lo[c], hi[c])):
            q = -x - y - z
            if pre + int(q < lo[j]) + int(q > hi[j]) > 1:
                continue
            if x * x + y * y + z * z + q * q > LIMIT:
                return False
    return True


def witness(u):
    """Find a feasible integer point, or conservatively reject. No coordinates are logged."""
    squares = [r * r for r in u]
    if min(squares) >= 3 * L * L:
        return (0, 0, 0)
    y = tuple(
        (8 * L - sum(a * b for a, b in zip(s, squares))) // (16 * L) for s in SIGNS
    )
    # Finite search budget. Every successful return is independently checked.
    for _ in range(12):
        changed = False
        for i, (a, b, c) in enumerate(CORNERS):
            x0, x1, x2 = y[0] - a, y[1] - b, y[2] - c
            d2 = x0 * x0 + x1 * x1 + x2 * x2
            if d2 > squares[i]:
                changed = True
                d = isqrt(d2 - 1) + 1

                def scale(x):
                    return (-1 if x < 0 else 1) * (abs(x) * u[i] // d)

                y = (a + scale(x0), b + scale(x1), c + scale(x2))
        if not changed:
            return y
    return None


def certify(intervals):
    if len(intervals) != 8:
        return False
    u = tuple(map(upper_mm, intervals))
    if not contained(u):
        return False
    y = witness(u)
    return y is not None and all(
        sum((c - t) ** 2 for c, t in zip(a, y)) <= r * r for a, r in zip(CORNERS, u)
    )
