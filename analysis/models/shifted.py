# Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT
"""Exploratory shifted certificate. No authority calls this module in P1."""
import json
import sys
import math
from random import Random
from pathlib import Path
from math import isqrt, ceil, cos, sin, tau, sqrt
from ranging import (
    L,
    R,
    CORNERS,
    inside,
    upper_mm,
    synthetic_times,
    PPM,
    EARLY_PS,
    certify,
)

SEPARATIONS = [
    (i, j, sum((x - y) ** 2 for x, y in zip(a, CORNERS[j])))
    for i, a in enumerate(CORNERS)
    for j in range(i)
]
SIGNS = list(zip(*(tuple(v // L for v in corner) for corner in CORNERS)))


def shifted(u):
    """Integer-only sufficient condition, independent of how y is estimated."""
    squares = [v * v for v in u]
    # Signed nearest integer. Exact half ties go toward positive infinity.
    y = tuple(
        (8 * L - sum(a * b for a, b in zip(s, squares))) // (16 * L) for s in SIGNS
    )
    norm2 = sum(v * v for v in y)
    if norm2 >= R**2:
        return False
    m = isqrt(norm2) + int(isqrt(norm2) ** 2 != norm2)
    if m >= R:
        return False
    gap = R - m
    dif = max(
        d - sum((j - k) ** 2 for j, k in zip(y, pt)) for d, pt in zip(squares, CORNERS)
    )
    left = dif - gap**2 + 2 * m * gap
    return left <= 0 or 3 * left**2 <= 4 * L**2 * gap**2


def both(intervals):
    if len(intervals) != 8:
        return (False, False)
    u = tuple(map(upper_mm, intervals))
    if any((u[i] + u[j]) ** 2 < d2 for i, j, d2 in SEPARATIONS):
        return (False, False)
    initial = inside(max(u))
    return initial, initial or shifted(u)


def sweep(seed):
    rng = Random(seed)
    rows = []
    for label, lo, hi in (
        ("inner", 0, 1000),
        ("shell", 1000, 3000),
        ("near", 3000.001, 3100),
        ("far", 3100, 50000),
    ):
        pairs = {k: [0, 0] for k in ("honest", "shortest", "substitution")}
        for j in range(10_000):
            radius = rng.uniform(lo, hi)
            z = rng.uniform(-1, 1)
            phi = rng.uniform(0, tau)
            r = radius * sqrt(1 - z * z)
            xyz = (r * cos(phi), r * sin(phi), radius * z)
            truth = synthetic_times(xyz)
            obs = [
                ceil(
                    t * (1 + rng.uniform(-PPM, PPM) / 1e6)
                    + rng.uniform(-EARLY_PS, EARLY_PS)
                    + rng.uniform(0, 2000)
                )
                for t in truth
            ]
            # Choose one arbitrary reading. Use the smallest positive interval that
            # is pairwise consistent with the other seven and a near-center substitute.
            i = rng.randrange(8)
            small = obs.copy()
            other = obs.copy()
            other[i] = rng.randint(115000, 116000)

            def sep(a, b):
                d2 = sum((v - w) ** 2 for v, w in zip(a, b))
                return isqrt(d2 - 1) + 1

            floor = max(
                sep(CORNERS[i], p) - upper_mm(obs[k])
                for k, p in enumerate(CORNERS)
                if i != k
            )
            left, right = 0, obs[i]
            while left + 1 < right:
                mid = (left + right) // 2
                if upper_mm(mid) >= floor:
                    right = mid
                else:
                    left = mid
            small[i] = right
            for key, intervals in zip(pairs, (obs, small, other)):
                before, after = both(intervals)
                if (before and not after) or (lo > R and after):
                    raise AssertionError((seed, label, j, key))
                if j < 100 and before != certify(intervals):
                    raise AssertionError("baseline changed")
                pairs[key][0] += before
                pairs[key][1] += after
        rows.append(dict(stratum=label, n=10_000, accepted=pairs))
    return dict(
        seed=seed,
        rows=rows,
        shell_gain_pp=(
            rows[1]["accepted"]["honest"][1] - rows[1]["accepted"]["honest"][0]
        )
        / 100,
    )


if __name__ == "__main__":
    data = [sweep(seed) for seed in (830701, 830702)]
    with Path(sys.argv[1]).open("x", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
    print("shell gain in percentage points", [d["shell_gain_pp"] for d in data])
