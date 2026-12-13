# Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT
"""Two-qubit and timing calculations using the standard library. No photon data."""
import math
from math import sqrt, pi, cos, sin, fsum, comb
from itertools import product
from pathlib import Path
import sys
import json
from ranging import C


def require(cond):
    if not cond:
        raise AssertionError("physics regression")


def partial_c(m):
    return [
        [sum(m[2 * a + i][2 * a + j] for a in range(2)) for j in range(2)]
        for i in range(2)
    ]


def outer(v):
    return [[a * b for b in v] for a in v]


def apply_a(state, channel):
    # Explicit Kraus sum for real-valued examples, with A the high bit.
    def val(i, j):
        return fsum(
            k[i // 2][a] * state[2 * a + i % 2][2 * b + j % 2] * k[j // 2][b]
            for k in channel
            for a, b in product(range(2), repeat=2)
        )

    return [[val(i, j) for j in range(4)] for i in range(4)]


def fidelity(state):
    return fsum(state[i][j] / 2 for i, j in product((0, 3), repeat=2))


def bell():
    h = 1 / sqrt(2)
    original = outer([h, 0, 0, h])
    zero = [[1.0, 0.0], [0.0, 0.0]]
    one = [[0.0, 0.0], [0.0, 1.0]]
    reset = [[0.0, 1.0], [0.0, 0.0]]
    models = dict(
        intact=original,
        transferred=original,
        measured_no_result=apply_a(original, [zero, one]),
        independent_replacement=apply_a(original, [zero, reset]),
        phase_flip=apply_a(original, [[[1, 0], [0, -1]]]),
        hadamard=apply_a(original, [[[h, h], [h, -h]]]),
    )
    for v in (0.0, 0.5, 0.9, 0.99):
        models["visibility_" + str(v)] = [
            [v * original[i][j] + (1 - v) * (i == j) / 4 for j in range(4)]
            for i in range(4)
        ]
    result = {}
    for label, m in models.items():
        marg = partial_c(m)
        delta = max(
            abs(marg[i][j] - 0.5 * (i == j)) for i, j in product(range(2), repeat=2)
        )
        require(delta < 1e-14)
        result[label] = dict(marginal_error=delta, bell_probability=fidelity(m))
    for label, p in (
        ("intact", 1.0),
        ("transferred", 1.0),
        ("measured_no_result", 0.5),
        ("independent_replacement", 0.25),
        ("phase_flip", 0.0),
    ):
        require(abs(result[label]["bell_probability"] - p) < 1e-14)
    # |0> and |+> yield incompatible inner products before and after a universal cloner.
    return dict(models=result, overlap=h, cloned_overlap=h * h, physical=False)


def game():
    freq = [0] * 5
    for a0, a1, b0, b1 in product((0, 1), repeat=4):
        wins = sum(
            ((a0, a1)[x] ^ (b0, b1)[y]) == (x & y) for x, y in product((0, 1), repeat=2)
        )
        freq[wins] += 1
    require(freq == [0, 8, 0, 8, 0])
    # Z,X and (Z+X)/sqrt(2),(Z-X)/sqrt(2) on Phi+.
    p = fsum(
        (1 + (-1) ** (x * y) * cos(t - u)) / 8
        for x, t in enumerate((0.0, pi / 2))
        for y, u in enumerate((pi / 4, -pi / 4))
    )
    require(abs(p - cos(pi / 8) ** 2) < 1e-14)
    n, k = 4096, 3277
    # Exact rational numerator for the classical one-sided tail.
    bound = sum(comb(n, j) * 3**j for j in range(k, n + 1)) / 4**n

    def tail(n, lo, hi, p):
        return fsum(
            math.exp(math.log(comb(n, j)) + j * math.log(p) + (n - j) * math.log1p(-p))
            for j in range(lo, hi + 1)
        )

    require(abs(bound / tail(n, k, n, 0.75) - 1) < 1e-10)
    loss = []
    for eta in (1.0, 0.98, 0.90, 0.80, 0.50):
        # Independent equal efficiencies. No detection means answer bit 0.
        win = eta * eta * p + 2 * eta * (1 - eta) * 0.5 + (1 - eta) ** 2 * 0.75
        loss.append(dict(efficiency=eta, win=win, pass_iid=tail(n, k, n, win)))
    token = []
    for vis, eff in (
        (1.0, 1.0),
        (0.99, 1.0),
        (0.9, 1.0),
        (0.9, 0.9),
        (0.9, 0.75),
        (0.5, 1.0),
        (0.0, 1.0),
    ):
        q = eff * (1 + 3 * vis) / 4
        token.append(
            dict(
                visibility=vis,
                efficiency=eff,
                per_pair=q,
                pass_220_of_256=1.0 if q == 1 else min(1.0, tail(256, 220, 256, q)),
            )
        )
    return dict(
        strategies_by_wins=freq,
        rounds=n,
        threshold=k,
        ideal=p,
        local_tail=bound,
        ideal_iid_failure=tail(n, 0, k - 1, p),
        loss=loss,
        bell_tokens=token,
        independent_replacement=tail(256, 220, 256, 0.25),
        iid_separable_upper=tail(256, 220, 256, 0.5),
        delft_control_196_of_245=tail(245, 196, 245, 0.75),
    )


def geometry(swap=False, steps=100_000):
    # Kavuri et al. arXiv:2601.16892 supplement, Tables I-III.
    d = 195.1
    s1, s2, r1, r2 = 1291.0, 1429.1, 2340.3, 2207.7
    c = C / 1e9
    ra, rb = c * (r1 - s1) / 2, c * (r2 - s2) / 2
    a1, a2 = c * (r1 - s2) / 2, c * (r2 - s1) / 2
    if swap:
        a1, a2 = a2, a1
    b1, b2 = a1 * a1 - d * d / 4, a2 * a2 - d * d / 4
    z1 = (max(-ra, d / 2 - a1), min(ra, d / 2 + a1))
    z2 = (max(d - rb, d / 2 - a2), min(d + rb, d / 2 + a2))
    length = max(z1[1], z2[1]) - min(z1[0], z2[0])
    common = min(z1[1], z2[1]) - max(z1[0], z2[0])
    require(common > 0)

    def section(x):
        a = max(0.0, min(ra * ra - x * x, b1 * (1 - ((x - d / 2) / a1) ** 2)))
        b = max(0.0, min(rb * rb - (x - d) ** 2, b2 * (1 - ((x - d / 2) / a2) ** 2)))
        return min(a, b), max(a, b)

    dx = length / steps
    q, u = zip(*(section(min(z1[0], z2[0]) + (i + 0.5) * dx) for i in range(steps)))
    a, b = (2 * dx * fsum(map(sqrt, x)) for x in (q, u))
    v, w = (pi * dx * fsum(x) for x in (q, u))
    return dict(
        cuts=steps,
        quantum=[common, a, v],
        classical_union=[length, b, w],
        ratios=[length / common, b / a, w / v],
        ideal_length_ratio=d / common,
        length_with_double_count=(length + common) / common,
    )


if __name__ == "__main__":
    result = dict(
        bell=bell(),
        chsh=game(),
        paper_main=geometry(),
        paper_swapped=geometry(True),
        coarser=geometry(steps=50_000),
        reported=[4.48, 4.02, 4.53],
    )
    a, b, c = result["paper_main"]["ratios"]
    require(abs(a - 4.48) > 0.5 and abs(b - 4.02) < 0.03 and abs(c - 4.53) < 0.05)
    with Path(sys.argv[1]).open("x", encoding="utf-8") as file:
        json.dump(result, file, indent=2)
    print(
        "PASS",
        result["paper_main"],
        result["paper_swapped"],
        result["chsh"]["local_tail"],
    )
