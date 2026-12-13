# QGF3 · Working with the second edition

[Article](QGF3.pdf) · [Word](QGF3.docx) · [Typesetting source](QGF3.paper) · [Changes and verification](QGF3-v2-editorial-record.pdf) · [Reference checks](references-v2.csv)

Francisco Angulo de Lafuente · [ORCID 0009-0001-1634-7063](https://orcid.org/0009-0001-1634-7063)

## Verify a fresh copy

Keep the original files together. Run the following in a fresh Python environment from the directory above `paper`. The integrity check covers the paper, its sources, the verification record, figures and rights statements. The verification key is self-issued for this edition. Compare its SHA-256 fingerprint with a copy retained separately. The signatures certify file consistency only.

```console
python -m pip install "cryptography>=41"
python paper/verify-v2.py
```

[Audit details](audit-v2.json) include the previously released GitLab commit, QGF4 file hashes and check results. [The checklist](CHECKLIST-v2.md) describes the scope of each signed item. Consult the [log](CHANGELOG-v2.md) and [line-by-line source comparison](changes-v2.diff) before making a revision.

## Editing the article

Word can edit `QGF3.docx` directly. Its tables and text are editable. It uses the high-resolution PNG figures. The source of record for the typeset PDF is `QGF3.paper`, a UTF-8 text file. Changes in Word must be transferred to that file if the PDF is to be rebuilt. Work on a copy. Rebuilding replaces the respective output and sets a new creation timestamp.

The first five lines specify the short name, field, title, keywords and abstract. Double at signs separate pages. A hash introduces a heading, a tilde a subheading and an equals sign a displayed expression. An exclamation mark introduces a vector figure and caption. A percent sign introduces a table note. A leading vertical bar marks a table with rows separated by `/ /`. An at sign introduces a citation and its HTTPS target. The DISC marker inserts the preserved disclosure from the renderer.

The print build uses Windows, CPython 3.13, installed Georgia and Calibri fonts and the packages in requirements-figures.txt. Node.js with docx 9.16.2 is needed only to regenerate Word. The document script accepts the same source, disclosure and figure stems as the print renderer.

```console
python -m pip install -r requirements-figures.txt
python paper/render.py
npm install --no-save docx@9.16.2
node paper/editable.cjs
```

## Reproducing the numerical results

The standalone source archive contains the manuscript inputs. The complete [public research repository](https://gitlab.com/lareliquia.angulo/qgf3) contains the data and numerical scripts. For an immutable copy of the input records used here, run the following in a separate directory with CPython 3.13 and assertions enabled.

```console
git clone --branch v1.0.0 --depth 1 https://gitlab.com/lareliquia.angulo/qgf3.git qgf3-inputs
cd qgf3-inputs
python analysis/analyse.py
python analysis/replay.py
```

The first command after changing directories checks source hashes and recalculates the archived summaries. The second runs five numerical controls and compares each output with both recorded series. A replay of the timing traces does not rerun the original host services. The adjacent [QGF4 experiment](https://gitlab.com/lareliquia.angulo/quantum-ghost/-/tree/v1.0.0/history/Quantum-Ghost-QGF4) has its own control and data. Its results are reported as context only.

[MIT](../LICENSE) applies to the software and associated technical documentation. See [NOTICE.md](../NOTICE.md) for the rights in the manuscript and figures and for earlier notices.
