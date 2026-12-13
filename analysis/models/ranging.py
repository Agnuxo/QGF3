# Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT
"""Conservative 3D bounding for a surveyed cube. All security comparisons use integers."""
from itertools import product
from math import ceil, dist

C = 299_792_458
L = 10_000  # mm
R = 3_000
EARLY_PS = 1_000
PPM = 20
SURVEY_MM = 50
SPAN_NS = 10_000_000
UTC_NS = 1_000_000
SPEED_MM_S = 1_000
MOTION_MM = (SPEED_MM_S * (SPAN_NS + 2 * UTC_NS) + 999_999_999) // 1_000_000_000
CORNERS = tuple(product((-L, L), repeat=3))


def upper_mm(ps):
    """Bound distance to the nominal anchor at the common reference time."""
    if type(ps) is not int or not 1 <= ps <= 10**12:
        raise ValueError("invalid flight interval")
    # ps -> mm at vacuum light speed. No processing delay subtraction.
    den = 2 * 10**9 * (1_000_000 - PPM)
    return ((ps + EARLY_PS) * C * 1_000_000 + den - 1) // den + SURVEY_MM + MOTION_MM


def inside(upper):
    """Eight accepted receipts, up to one faulty. See CONTRACT.md for the proof."""
    if type(upper) is not int or upper <= 0:
        return False
    d = upper**2 - 3 * L**2 - R**2
    return d <= 0 or 3 * d * d <= 4 * L**2 * R**2


def certify(intervals):
    if len(intervals) != 8:
        return False
    bounds = tuple(map(upper_mm, intervals))
    # Reject mutually impossible spheres too (a lying anchor can cause denial).
    for i, a in enumerate(CORNERS):
        for j in range(i):
            if (bounds[i] + bounds[j]) ** 2 < sum(
                (x - y) ** 2 for x, y in zip(a, CORNERS[j])
            ):
                return False
    return inside(max(bounds))


def synthetic_times(point):
    """Idealized intervals in ps. Lab fixture only."""
    return tuple(ceil(2 * dist(point, a) * 10**9 / C) for a in CORNERS)
