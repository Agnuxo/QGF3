# Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT
"""Reserve-seed comparison and independent vertex enumeration for the v2 rule."""
import json
import sys
import math
from random import Random
from itertools import combinations, product
from pathlib import Path
from vertex import contained, certify, witness
from shifted import both
from ranging import L, R, CORNERS, synthetic_times, upper_mm, EARLY_PS, PPM

IMPOSSIBLE = (121869, 106658, 106658, 121869, 106658, 121869, 121869, 106658)


def separate(u):
    # Independently solve the original x,y,z halfspace triples using Cramer's rule.
    def cross(a, b):
        return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    planes = [
        (tuple(2 * x for x in a), dot(a, a) + R**2 - r * r) for a, r in zip(CORNERS, u)
    ]
    for skip in range(8):
        kept = planes[:skip] + planes[skip + 1 :]
        for (a, x), (b, y), (c, z) in combinations(kept, 3):
            bc, ca, ab = cross(b, c), cross(c, a), cross(a, b)
            det = dot(a, bc)
            if not det:
                continue
            p = tuple(
                (x * h + y * j + z * k) * (1 if det > 0 else -1)
                for h, j, k in zip(bc, ca, ab)
            )
            if dot(p, p) > (R * det) ** 2 and all(
                dot(f, p) >= g * abs(det) for f, g in kept
            ):
                return False
    return True


def invariants():
    if both(IMPOSSIBLE) != (True, True) or certify(IMPOSSIBLE):
        raise AssertionError("impossible configuration")
    points = synthetic_times((3100 / math.sqrt(2), 3100 / math.sqrt(2), 0))
    center = synthetic_times((0, 0, 0))[0]
    table = []
    for delay in (False, True):
        row = []
        for n in range(3):
            row.append(
                sum(
                    certify(
                        [
                            center if i in bad else max(t, center if delay else 0)
                            for i, t in enumerate(points)
                        ]
                    )
                    for bad in combinations(range(8), n)
                )
            )
        table.append(row)
    if table[0][:2] != [0, 0] or table[1][:2] != [0, 0]:
        raise AssertionError("exterior acceptance")
    rng = Random(62023)
    count = 0
    for i in range(1200):
        xyz = tuple(rng.uniform(-2900, 2900) for _ in range(3))
        u = [upper_mm(v + rng.randint(-1000, 2000)) for v in synthetic_times(xyz)]
        if i % 2:
            u[i % 8] = rng.randint(10000, 30000)
        if separate(u) != contained(u):
            raise AssertionError("disagreement")
        count += int(contained(u))
    return dict(
        infeasible_v1=True,
        infeasible_v2=False,
        two_fault_counts=table,
        compared=1200,
        contained=count,
        rejected=1200 - count,
    )


def sweep(seed):
    rng = Random(seed)
    rows = []
    for label, lo, hi in (
        ("inner", 0, 1000),
        ("shell", 1000, 3000),
        ("near", 3000.001, 3100),
        ("far", 3100, 50000),
    ):
        pairs = {k: [0, 0, 0] for k in ("honest", "shortest", "substitution")}
        for j in range(10000):
            radius = rng.uniform(lo, hi)
            z = rng.uniform(-1, 1)
            phi = rng.uniform(0, math.tau)
            r = radius * math.sqrt(1 - z * z)
            xyz = (r * math.cos(phi), r * math.sin(phi), radius * z)
            obs = [
                math.ceil(
                    t * (1 + rng.uniform(-PPM, PPM) / 1e6)
                    + rng.uniform(-EARLY_PS, EARLY_PS)
                    + rng.uniform(0, 2000)
                )
                for t in synthetic_times(xyz)
            ]
            i = rng.randrange(8)
            small = obs.copy()
            other = obs.copy()
            other[i] = rng.randint(115000, 116000)

            def sep(a, b):
                d2 = sum((v - w) ** 2 for v, w in zip(a, b))
                return math.isqrt(d2 - 1) + 1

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
            for key, ts in zip(pairs, (obs, small, other)):
                values = (*both(ts), certify(ts))
                if lo > R and any(values):
                    raise AssertionError((seed, label, j, key))
                for k, v in enumerate(values):
                    pairs[key][k] += v
        rows.append(dict(stratum=label, n=10000, accepted=pairs))
    return dict(seed=seed, rows=rows)


if __name__ == "__main__":
    data = dict(
        controls=invariants(), sweeps=[sweep(seed) for seed in (902711, 902712)]
    )
    with Path(sys.argv[1]).open("x", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
    print(
        data["controls"],
        [[r["accepted"]["honest"] for r in s["rows"]] for s in data["sweeps"]],
    )
