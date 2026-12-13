# QGF3 · Request-gated release and the limits of original-observer authentication

![QGF3. Each of the three possible witness pairs, with two witnesses contributing to a release.](figures/cover.gif)

**Francisco Angulo de Lafuente** · Independent researcher, Madrid, Spain · [ORCID 0009-0001-1634-7063](https://orcid.org/0009-0001-1634-7063)  
**Research preprint** · 13 December 2026 · Edition 2.0 · No external peer review or security certification

[DOI 10.5281/zenodo.25161290](https://doi.org/10.5281/zenodo.25161290) · [Read the paper (PDF)](paper/QGF3.pdf) · [Study record](docs/evidence.md) · [Verification guide](docs/review/index.md) · [Accessible stills](figures/README.md) · [Citation](CITATION.cff)

[Editable manuscript](paper/QGF3.docx) · [Changes and signed checklist](paper/QGF3-v2-editorial-record.pdf) · [Source and integrity checks](paper/README.md) · [First edition](https://doi.org/10.5281/zenodo.25159289)

**Version 2.0** adds a comparison with TACo, Shamir secret sharing, Signal PQXDH and experimental quantum position verification. It locates QGF3 within the wider project, distinguishes the QGF4 file tests and describes what the fork controls leave unresolved. The original measurements, figures, tables and disclosure are preserved.

**Can a system wait for consent before generating a release key? Can it tell who consented?** The experiment supports the first claim for the measured path under honest sampling. A substitute that produces the same observations defeats the second claim. The study combines local software traces, a simulated positioning system, an exploratory conversation pilot and a separate mathematical quantum control.

[Academia.edu](https://www.academia.edu/183929197/QGF3_Request_Gated_Release_and_the_Limits_of_Original_Observer_Authentication) · [Download the paired tables on Hugging Face](https://huggingface.co/datasets/Agnuxo/QGF3)

[Watch in English](media/QGF3-en.mp4) · [English captions](media/QGF3-en.srt) · [Vídeo en español](media/QGF3-es.mp4) · [Subtítulos](media/QGF3-es.srt)

| Evidence | Primary | Local repeat | Interpretation |
|---|---:|---:|---|
| QGF2 split before consent | 6/6 | 6/6 | Denial can still block delivery |
| Successful QGF3 event sequences in order | 6/6 | 6/6 | Includes three equivalent endpoint cases per series |
| Authentication after altering one input | 0/6 | 0/6 | The tested calculation needs both contributions |
| Openings with a preselected witness value | 6/6 | 6/6 | A signature alone cannot establish draw time |
| Median paired time increase | 400.51 ms | 406.99 ms | 12 matched blocks per series |
| Remote substitutes opening under P1 v2 | 0/3 | 0/3 | Simulated conditions |
| Equivalent local substitutes with false positive inspection | 3/3 | 3/3 | Identity remains conditional on external evidence |

These denominators count specified fixtures. The two local records carry overlapping artifacts. They do not measure an attack rate or constitute two independent audits.

## 1 · What is created after consent?

![Order diagram. QGF2 splits C before consent. QGF3 verifies the request and permit before drawing two inputs and deriving C.](figures/order.gif)

The original object remains fixed. A is the enrolled requester and B the recipient. **C** is a request-specific contribution to release. Two of three witnesses each supply a fresh draw after a verified request and permit. A uses the resulting key to protect a factor B needs. Refusal and silence stopped the measured path before the draws. In a separate diagnostic, combined pre-request custody could already recover the fixed object for all three pairs.

[QGF2 baseline](https://gitlab.com/lareliquia.angulo/quantum-ghost-live/-/releases/v1.0.0-research.5) · [Plan](history/observer/PLAN.md) · [Control traces](evidence/observer/results/order2.json) · [QGF3 events](evidence/observer/results/causal.json)

## 2 · Two ways a test can give false assurance

![At the deadline six initial openings became zero. Six preselected inputs still passed. Altered inputs failed authentication while unaltered ones succeeded.](figures/controls.gif)

At the exact permit deadline, the original rule still admitted six cases. The amended rule admitted zero. A second result survived the correction. A modified sampler could supply a previously chosen value and the signatures still verified. The timing claim depends on honest sampling. The archive keeps the original measurements alongside the correction.

[Amendment](history/observer/AMENDMENT.md) · [Initial outcomes](evidence/observer/initial/edge.json) · [Amended outcomes](evidence/observer/results/edge.json) · [Cross-implementation cases](evidence/observer/results/interop.json)

## 3 · Where the time goes

![Median paired changes in elapsed, release and handshake times for both series, with individual observations and bootstrap intervals.](figures/timings.gif)

In all 24 paired blocks, QGF3 took longer. The median change in release time was **397.11 ms** in the primary series and **397.28 ms** in the repeat. The corresponding total-time intervals were 331.93–453.01 and 377.75–459.12 ms. Each resample preserves pairs. Marginal medians and phase medians need not add up to the same difference.

[Paired blocks](results/blocks.csv) · [Bootstrap and sensitivity estimates](results/summary.json) · [Analysis](analysis/analyse.py)

## 4 · Evidence of presence

![The remote case and the local case with a negative inspection never open. Each series has three openings with incorrect positive local inspection.](figures/presence.gif)

For any acceptance rule, the difference between acceptance probabilities is bounded by the total variation distance between the two observable transcript laws. If the laws coincide, repeated challenges cannot separate the parties. Equal decisions on a finite sample alone cannot establish equal laws.

P1 v2 holds the witness policy in place and adds simulated inspectors and distance evidence. In each series, 40 transaction scenarios yielded eight openings. The selected substitutions above illustrate the dependence on the inspector. No real person or positioning device was tested.

[P1 v2 plan](history/presence/V2-PLAN.md) · [Primary transactions](evidence/presence/results/p1-v2.json) · [Repeat](evidence/presence/replication/p1-v2.json)

## 5 · Spatial acceptance and refusal

![Joint spatial test. All 20,000 inner samples and 12,063 of 20,000 shell samples passed. No exterior sample passed.](figures/geometry.gif)

The model checks for a common point consistent with eight bounds and containment under a one-fault assumption. In the 1–3 m shell it refused **7,937 of 20,000** honest samples. None of the 40,000 sampled exterior positions passed within the one-fault model. In a separate control at 3.1 m with two faulty bounds and delay, **one of 28** configurations passed. Each stratum uses uniform radius and isotropic direction. The same seeds and positions are reused across methods. The figures describe a simulation whose timing errors have no field calibration.

[Counts by seed](results/geometry.csv) · [Spatial model](analysis/models/vertex.py) · [Independent enumeration](analysis/models/vertices_test.py)

## 6 · Can an ordered conversation bind the original observer?

![Six blocks show additional time for four turns. Median increase of 6.720 seconds end to end and 0.763 seconds at release.](figures/continuity.gif)

The S1 pilot added four ordered exchanges, two sampled sites and a displacement rule. Equivalent local endpoints continued successfully at all three midpoint tests with accepting evidence. Remote counterparts failed in all three. Samples constrain the observed times and can miss an excursion between them. The estimates use the two original files identified in the ledger. **S1 remains exploratory in this edition.**

[Plan](history/continuity/PLAN.md) · [24 scenarios](evidence/continuity/pilot/copies.json) · [Six paired blocks](evidence/continuity/pilot/paired.json)

## 7 · What a Bell measurement would detect

![Ideal Bell projection probabilities of 1 for intact and transferred pairs, one half for dephasing and one quarter for a reset of A to zero.](figures/bell.gif)

The ideal projector accepts an intact pair with probability one even if its holder changes. Complete dephasing reduces that probability to 1/2. The archived reset of A to zero yields 1/4. A maximally mixed replacement also yields 1/4, despite the different joint state. The reduced state at B remains I/2 in all these cases. These are exact calculations. The release system itself runs on classical software.

[Analytical control](analysis/models/quantum.py) · [Original output](evidence/presence/results/quantum.json) · [Exact fractions](results/summary.json)

## Reproduce the results

Run from the repository root with CPython 3.13, without optimization. Both commands use the standard library and require no network, hardware credentials or GPU.

```sh
python -B analysis/analyse.py
python -B analysis/replay.py
```

The first command verifies the 117 source checksums and recomputes the tables. The second runs five offline numerical experiments against the two archived output series. Timing logs and transaction outcomes are historical inputs. [The verification guide](docs/review/index.md) describes the limits of reproduction and the separate figure and PDF builds.

## Citation, authorship and reuse

Cite Francisco Angulo de Lafuente (2026), *QGF3: Request-Gated Release and the Limits of Original-Observer Authentication*, research preprint, version 2.0. [DOI 10.5281/zenodo.25161290](https://doi.org/10.5281/zenodo.25161290). [Related work](paper/QGF3.pdf#page=2) · [Bibliography](paper/QGF3.pdf#page=12) · [Source inventory](evidence/sources.csv) · [Historical material](history/README.md) · [Provenance and rights](NOTICE.md).

OpenAI Codex assisted with drafting, literature retrieval, analysis checks and preparation of the graphics and videos. Narration uses synthetic voices. The author’s project supplied the research questions, designs and experimental records.
