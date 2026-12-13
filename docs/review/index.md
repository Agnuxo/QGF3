# Reproducing the research edition

From the repository root, with CPython 3.13 (reference build 3.13.7 on Windows x64), run the following without optimization. These checks do not install packages or call a service.

```sh
python -B analysis/analyse.py
python -B analysis/replay.py
```

**Analysis** verifies the 117 SHA-256 digests, paired schedules, archived summary estimates, causal order, amendment outcomes and selected spatial, continuity and quantum controls. It compares all three regenerated result files with the checked-in copies. Successful output names `summary.json`, `blocks.csv` and `geometry.csv`. The optional `--write` flag replaces only these derived tables. The direct table check is strict about float serialization.

**Replay** uses a temporary directory, comparing generated JSON to both archived series. The five entry points cover the original spatial rule, shifted bounds, joint spatial checks and vertex enumeration, coverage and quantum calculations. Floating comparisons use relative and absolute tolerances of 1e-12. The two sets of matching deterministic outputs do not double the sample size. Historical timing pairs, software transactions, symbolic proofs and pilot traces remain input observations.

## Publication graphics

An isolated environment is recommended for the optional build. Run `python -m pip install -r requirements-figures.txt`, then

```sh
python -B analysis/visuals.py
python -B paper/render.py
```

The first command replaces the GIF, PNG and vector PDF plates. It reads the checked summary and uses fixed labels for the documented experimental design. The second renders [the manuscript source](../../paper/QGF3.paper) with the vector plates and clickable references. The reference typesetting system uses Windows Georgia and Calibri and Matplotlib's DejaVu fonts. No proprietary fonts are distributed as installable files. Re-rendering may change file hashes because fonts, PDF object identifiers and native renderers vary.

## Validation checklist

1. Confirm the three *PASS* results and five replay comparisons.
2. Follow the [evidence map](../evidence.md) to inspect raw counts, both versions of the deadline check, the two-fault exception and pilot denominators.
3. Inspect the eight [still figures](../../figures/README.md) with motion disabled. Compare axes, intervals and labels to the tables.
4. Read the limitations in §§5–9 before interpreting the results. A software repeat is distinct from an independent field experiment.

The two MP4 explainers use the visual plates, a Hyperframes opening and synthetic narration. Each film runs 1 min 44 s at 1920 × 1080 (24 fps) and has a timed caption track and a separate SRT. The films are presentations of the evidence. They are unnecessary for reproduction.
