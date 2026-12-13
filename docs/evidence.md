# Evidence map

[Article](../paper/QGF3.pdf) · [Verification guide](review/index.md) · [Source hashes](../evidence/sources.csv) · [Archive inventory](../evidence/archive-index.csv) · [Versions](../evidence/origins.json)

## Scope and cut-off

This edition freezes the two software research deliveries and the two S1 pilot files identified by the author's 13 December 2026 [evidence ledger](../history/QGF3_Evidence_Ledger.json). It does not merge subsequent development branches. The QGF2 reference is [v1.0.0-research.5](https://gitlab.com/lareliquia.angulo/quantum-ghost-live/-/releases/v1.0.0-research.5). The original ZIP packages had 497 and 542 file entries. Of the 497 overlapping names, 496 carried identical content. The package checksum list changed.

The [source list](../evidence/sources.csv) connects 117 preserved inputs to their original names. Both original archive inventories include file sizes and SHA-256 digests. The selection retains scientific records and the seven numerical modules required for offline re-execution. The full service, installed dependencies, native executables and local operational material are outside this research edition. This package supports a complete recalculation of the reported descriptive statistics and a rerun of the selected numerical models. It is not a distributable identity service.

## Claim by claim

| Paper | Original record | How to check |
|---|---|---|
| §§1–3, order | [QGF2](../evidence/observer/results/order2.json) and [QGF3](../evidence/observer/results/causal.json) | Count split-before-consent traces, then compare event indices and monotonic timestamps. Inspect silence and denial separately. |
| §3, amendment | [Initial](../evidence/observer/initial/edge.json), [amended](../evidence/observer/results/edge.json), [repeat](../evidence/observer/replication/edge.json) | Three pairs × two endpoints at the deadline. The changed-input rows instead measure tag authentication in the causal record. |
| §3, portability | [Cross-implementation fixtures](../evidence/observer/results/interop.json) | The seven role assignments include all Python and all JavaScript. Historical shorthand “mixed” in the first ledger denotes the whole suite. Case counts do not measure a failure probability. |
| §4, local elapsed time | [Primary](../evidence/observer/results/paired.json), [repeat](../evidence/observer/replication/paired.json) | Match by block, payload and pair. Compare to [the table](../results/blocks.csv). Preserve alternating order and omit warm-ups. |
| §5, inspection | [Primary](../evidence/presence/results/p1-v2.json), [repeat](../evidence/presence/replication/p1-v2.json) | Keep the 40 transaction scenarios apart from 58 evidence checks and six timed pairs per series. |
| §6, spatial bounds | [Vertices](../evidence/presence/results/vertices.json), [loopback](../evidence/presence/results/loopback.json) | For each stratum sum the two seeds in [the table](../results/geometry.csv). The independent enumeration checks 1,200 configurations. A separate delayed two-fault case admits 1 of 28 configurations outside the one-fault model. |
| §7, continuity | [Paired records](../evidence/continuity/pilot/paired.json), [substitutions](../evidence/continuity/pilot/copies.json) | Check the two ledger hashes, six paired differences and four turns per opening. The 24 scenarios include supplementary cuts. |
| §8, ideal projectors | [Quantum model](../analysis/models/quantum.py), [predictions](../evidence/presence/results/quantum.json) | Compare exact rational calculations to all four displayed controls. A reset of A and visibility zero have different joint purities but the same projection probability. |
| §9, symbolic scope | [Release model](../history/observer/release.pv), [results](../evidence/observer/results/proof.json), [presence model](../history/presence/presence.pv), [results](../evidence/presence/results/symbolic.json) | These are archived symbolic outputs with explicit idealizations. The present analysis did not rerun the prover. |

## Interpretive limits

The total-variation statement is a conditional mathematical bound. It does not infer a transcript law from successful fixtures. There is no field estimate of person recognition or physical distance. No actual user, credential, quantum hardware or deployed service was tested here. An isolated local repetition shares hardware, design choices and some deterministic records with the primary run. S1 contributes one pilot. The order and leave-one-out summaries were additional descriptive analyses for this edition.

Francisco Angulo de Lafuente · [ORCID](https://orcid.org/0009-0001-1634-7063)
