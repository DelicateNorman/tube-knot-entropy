# Knot entropy in a lattice tube

[Read the proof](proof.pdf) · [Source](proof.md) · [Input table](cases.txt) · [Integer replay](check.py)

This is the single-ring question in [Beaton et al., Conjecture 2](https://arxiv.org/abs/2204.06186v3), with the predicted zero unknot exponent. See also [Beaton, Eng and Soteros, (8)–(9)](https://arxiv.org/abs/1811.12581v1). The target is a length asymptotic at zero force for **every fixed rectangular tube**. The note gives partial results for review: a sufficient spectral condition, its verification for all cross sections of at most 18 sites with both grid sides at least two sites, and a separate large-force corollary.

### Integer check

Run from this directory with Python 3.10+ and g++ supporting C++20. The main checks need no third-party Python libraries.

```
python3 -B check.py
```

Each input row is (short side in sites, long side in sites, numerator over 10000, number of upper steps). The checker verifies coverage; it builds the disjoint-path matrix with Python integers and compiles the degree-only upper transfer in a temporary directory. It requires exact agreement with both [lower](lower.txt) and [upper](upper.txt) output files. See §§11–13 for the integer scales, rounding and overflow checks. The upper program is for these small inputs; use the driver to enforce the complete input list. An empty or incomplete stream to the C++ executable alone is not a certificate.

Three negative controls must fail to certify: a low weight 0.32 for the lower test on 3 by 3, a high weight 0.50 for the one-step upper test on 3 by 3, and just one upper step at 0.336 on 2 by 9. Such failure says nothing against the conjecture.

### Cross-checks

```
python3 -B audit.py
python3 -B rings.py
OPENBLAS_NUM_THREADS=1 python3 -B tensor.py
```

- The first two use only the standard library. The first enumerates all transverse edge subsets with degree constraints on the four rectangles through nine sites, and independently checks every lower entry by tracking connectivity. It computes the maximal unrestricted row sum as a rational number. The second compares whole polygons with assemblies of separately generated arcs by length and number of cuts in four slabs. It includes all topologies, with one representative per whole edge set and two orientations per assembly of a ring admitting cuts. For the three-layer slab with 2 by 3 sites the counts are 7631 whole rings (including rings without cuts) and 14058 oriented rings with cuts.
- The last uses NumPy and more memory. It contracts separate eight-by-eight tensors in floating point for all 13 upper tests. It is a diagnostic only. The proof uses the integer bounds.
- The computations do not certify the topology and analytic lemmas, which require mathematical review. In particular the general tube conjecture does not follow by increasing the size of this table.

### Literature and provenance

The paper numbering in the note follows the linked arXiv versions. We checked the [journal metadata](https://doi.org/10.1016/j.dam.2025.08.042) separately. Related 2026 papers on [two spanning rings](https://arxiv.org/abs/2601.11481v2) and [off-lattice polygons](https://arxiv.org/abs/2601.04102v1) concern different ensembles. Our searches for a general proof or counterexample could miss work.

[Development excerpts](development.jsonl) contain the 29 [research checks](trace.jsonl), public progress excerpts and 15 section drafts in chronological order. These are selected records, not a full transcript; early exploratory estimates do not enter the proof. The text of the section drafts recovers the Markdown manuscript. The final source and programs control in case of differences.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers, 50% each including supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, programming, writing and verification. Text and data CC BY 4.0; code Apache-2.0.
