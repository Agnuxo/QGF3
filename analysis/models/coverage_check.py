# Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT
"""Balance the one-fault vertex cross-check across all eight anchor indices."""
from vertices_test import separate
from vertex import contained, certify
from ranging import upper_mm, synthetic_times
from pathlib import Path
from random import Random
import sys, json, math


def coverage():
    rng = Random(555111)
    counts = []
    for bad in range(8):
        admitted = 0
        first = 0
        for j in range(200):
            radius = rng.uniform(3000.0001, 5000) if j % 2 else rng.uniform(0, 3000)
            z = rng.uniform(-1, 1)
            phi = rng.uniform(0, 2 * math.pi)
            r = radius * math.sqrt(1 - z * z)
            xyz = (r * math.cos(phi), r * math.sin(phi), radius * z)
            times = [math.ceil(v * 0.999980 - 1000) for v in synthetic_times(xyz)]
            times[bad] = rng.randint(95000, 137000)
            bounds = [upper_mm(v) for v in times]
            if separate(bounds) != contained(bounds):
                raise AssertionError((bad, j, "vertex discrepancy"))
            ok = certify(times)
            admitted += int(ok and j % 2)
            first += int(ok and not j % 2)
        if admitted or first == 0:
            raise AssertionError((bad, "one fault"))
        counts.append([bad, first, admitted])
    return dict(
        seed=555111,
        columns=["faulty_index", "inner_admits_of_100", "outer_admits_of_100"],
        counts=counts,
    )


if __name__ == "__main__":
    result = coverage()
    with Path(sys.argv[1]).open("x", encoding="utf-8") as file:
        json.dump(result, file, indent=2)
    print(result)
