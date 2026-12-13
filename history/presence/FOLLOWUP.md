# Follow-up plan | shifted bound

Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT

This is an exploratory response to P1's low acceptance in the 1–3 m shell. It leaves the signed P1 profile unchanged. Freeze before testing the new inequality. Use new seeds 830701 and 830702. Compare both exact admission rules on the same 10,000 independent radial draws per seed per stratum with uniform directions. Use 0–1 m, 1–3 m, 3.000001–3.1 m and 3.1–50 m. Apply the same honest jitter as in PLAN.md. Run one faulty reading per point both at the shortest plausible extreme and with a randomly substituted near-center reading. Require no exterior admits and no baseline regressions. A useful extension must improve the honest shell admission rate by at least 10 percentage points under both seeds. No change of acceptance criterion after seeing results.

For each receipt use the existing upper bound u_i. Compute an arbitrary integer candidate y by rounding the least-squares squared-range contrast along each axis. Let m be the integer ceiling of its norm. Use y only if m < R. For any consistent position x, put w = x - y. At least one honest anchor satisfies -a_i dot w >= L ||w|| / sqrt(3). Thus

    max_i [u_i^2 - ||a_i - y||^2] >= ||w||^2 + 2 (L / sqrt(3) - m) ||w||.

Reject the shifted certificate unless the left side is at most the right side evaluated at R - m. The right side increases for nonnegative distances since m < R < L / sqrt(3). Hence ||x|| <= ||y|| + ||w|| <= R. Require consistency and either the original or shifted certificate. Test with integer comparisons. A bad estimate may hurt availability. The proof does not assume the candidate is correct. The common-responder assumption still applies. Distinct signed policy enrollment would be required to use this extension for release.
