# Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT
"""Seeded distance controls, integer certificate and satellite-style least squares."""
from math import ceil, sqrt, dist, log, expm1, cos, sin, tau, fsum
from random import Random
from itertools import combinations
from pathlib import Path
import math
import sys
import json
from ranging import *


def check(test):
    if not test:
        raise AssertionError("geometry control")


def solve(a, b):
    # Pivoted elimination on the four-dimensional normal equations.
    m = [row[:] + [value] for row, value in zip(a, b)]
    for j in range(len(b)):
        k = max(range(j, len(b)), key=lambda i: abs(m[i][j]))
        m[j], m[k] = m[k], m[j]
        if abs(m[j][j]) < 1e-14:
            raise ValueError("unobservable geometry")
        m[j] = [v / m[j][j] for v in m[j]]
        for k in range(len(b)):
            if k != j:
                m[k] = [v - m[k][j] * w for v, w in zip(m[k], m[j])]
    return [row[-1] for row in m]


def pseudoranges():
    # Artificial satellite positions in metres, with a bias shared by the receiver.
    points = [(a * 1400, b * 1400, c * 1400) for a, b, c in CORNERS]
    target = (1_500_000.0, -3_000_000.0, 5_100_000.0)
    bias = C * 21e-6
    measured = [dist(p, target) + bias for p in points]
    est = [0.0] * 4
    for _ in range(10):
        lengths = [dist(p, est[:3]) for p in points]
        residuals = [y - d - est[3] for y, d in zip(measured, lengths)]
        design = [
            [(x - y) / d for x, y in zip(est[:3], p)] + [1.0]
            for p, d in zip(points, lengths)
        ]
        cols = list(zip(*design))
        cross = lambda x, y: fsum(a * b for a, b in zip(x, y))
        dx = solve(
            [[cross(x, y) for y in cols] for x in cols],
            [cross(x, residuals) for x in cols],
        )
        est = [x + y for x, y in zip(est, dx)]
    check(dist(est[:3], target) < 1e-6 and abs(est[3] - bias) < 1e-6)
    return dict(
        observations=len(points),
        error_m=dist(est[:3], target),
        clock_us=est[3] * 1e6 / C,
    )


def symmetry():
    plane = [(-8.0, 0.0), (7.0, 0.0)]
    space = [(-8.0, 0.0, 0.0), (7.0, 0.0, 0.0), (0.0, 6.0, 0.0)]
    output = []
    for anchors, p, q in (
        (plane, (2.0, 5.0), (2.0, -5.0)),
        (space, (2.0, 5.0, 4.0), (2.0, 5.0, -4.0)),
    ):
        lengths = [dist(p, a) for a in anchors]
        check(lengths == [dist(q, a) for a in anchors] and p != q)
        output.append(
            dict(
                anchors_m=anchors,
                original_m=p,
                mirror_m=q,
                range_m=lengths,
                separation_m=dist(p, q),
            )
        )
    return output


def limits():
    lo, hi = 1, 10**9
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if inside(upper_mm(mid)):
            lo = mid
        else:
            hi = mid
    origin = synthetic_times((0, 0, 0))[0]
    check(certify([lo] * 8) and not certify([lo + 1] * 8))
    return dict(
        max_ps=lo,
        center_ps=origin,
        slack_ps=lo - origin,
        max_theory_mm=sqrt(3 * L * L + R * R + 2 * L * R / sqrt(3)),
        max_integer_mm=upper_mm(lo),
        motion_mm=MOTION_MM,
        mm_per_ns=C / 2e6,
    )


def false_models():
    o = synthetic_times((0.0, 0.0, 0.0))
    # Exactly two equal furthest corners for direction (1,1,0).
    x = (3100 / sqrt(2), 3100 / sqrt(2), 0)
    intervals = synthetic_times(x)
    counts = []
    undelayed = []
    for n in (0, 1, 2):
        passed = raw = 0
        for bad in combinations(range(8), n):
            raw += certify(
                tuple(o[i] if i in bad else t for i, t in enumerate(intervals))
            )
            passed += certify(
                tuple(
                    o[i] if i in bad else max(t, o[i]) for i, t in enumerate(intervals)
                )
            )
        undelayed.append(raw)
        counts.append(passed)
    check(counts == [0, 0, 1] and undelayed == [0, 0, 0])
    shorter = tuple(max(o[0], t - 20_000) for t in synthetic_times((3100.0, 0.0, 0.0)))
    check(certify(shorter))
    # Eight different physical devices, all outside. Each is the reflection of
    # the origin through its own anchor, so all honest local distances equal the original.
    copies = [tuple(2 * x for x in corner) for corner in CORNERS]
    times = [synthetic_times(x)[i] for i, x in enumerate(copies)]
    check(tuple(times) == o and certify(times))
    return dict(
        undelayed_counts=undelayed,
        two_bad_counts=counts,
        total_cases=[1, 8, 28],
        outside_radius_mm=3100,
        excessive_early_ps=20_000,
        excessive_early_accepted=True,
        distributed_accepted=True,
        distributed_radius_mm=dist(copies[0], (0.0, 0.0, 0.0)),
        local_clone_accepted=certify(o),
        same_visible_data=True,
    )


def run(seed):
    rng = Random(seed)
    n = 10_000
    rows = []
    for label, lo, hi in (
        ("center", 0, 0),
        ("inner", 0, 1000),
        ("shell", 1000, 3000),
        ("boundary", 3000, 3000),
        ("just outside", 3000.001, 3100),
        ("outer", 3100, 50000),
    ):
        sums = dict(ideal=0, jitter=0, one_fault=0, worst_early=0)
        for _ in range(n):
            radius = rng.uniform(lo, hi)
            z = rng.uniform(-1, 1)
            phi = rng.uniform(0, tau)
            r = radius * sqrt(1 - z * z)
            xyz = (r * cos(phi), r * sin(phi), radius * z)
            truth = synthetic_times(xyz)
            # Generate synthetic honest observations, with bounded clock, early
            # error and a nonnegative excess delay. The rate applies to elapsed time.
            obs = [
                ceil(
                    t * (1 + rng.uniform(-PPM, PPM) / 1e6)
                    + rng.uniform(-EARLY_PS, EARLY_PS)
                    + rng.uniform(0, 2000)
                )
                for t in truth
            ]
            # One arbitrary sender suppresses the largest honest upper bound.
            bad = obs.copy()
            bad[obs.index(max(obs))] = synthetic_times((0, 0, 0))[0]
            fast = [ceil(t * (1 - PPM / 1e6) - EARLY_PS) for t in truth]
            fast[truth.index(max(truth))] = limits_center
            for key, times in zip(sums, (truth, obs, bad, fast)):
                # For this sweep test the outer certificate alone. Omitting
                # pairwise consistency is conservative for an upper bound on admission.
                sums[key] += inside(upper_mm(max(times)))
        if lo > R:
            check(max(sums.values()) == 0)
        if label == "center":
            check(min(sums.values()) == n)
        rows.append(dict(stratum=label, radius_mm=[lo, hi], n=n, accepted=sums))
    return dict(seed=seed, rows=rows, one_sided_95_if_zero=-expm1(log(0.05) / n))


limits_center = synthetic_times((0, 0, 0))[0]

if __name__ == "__main__":
    data = dict(
        bounds=limits(),
        reflections=symmetry(),
        navigation=pseudoranges(),
        weakened=false_models(),
        sweeps=[run(s) for s in (131226, 131227)],
    )
    with Path(sys.argv[1]).open("x", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
    print("PASS", data["bounds"], data["weakened"])
