# Mixed-state extensions and a proof of the Cheng–Milne–Hall–Wiseman (2016) conjecture in Sec. III C, Eq. (36)

**Authors:** Haobo Ma, Wenlin Zhang

We extend the pure-state volume-monogamy theorem of Cheng, Milne, Hall and Wiseman (2016) to mixed states by proving their four-qubit correlation conjecture (arXiv:1606.02390v2, Sec. III C, Eq. (36)) for arbitrary density matrices. The twenty-seven two-body Pauli observables incident on one qubit split into three anticommuting families. Correlation complementarity bounds the squared expectations in each family by one. Local filtering and the arithmetic–geometric mean inequality then give the conjectured steering-volume bound. The same argument strengthens their many-receiver bounds and gives a sharp lower bound on complementary three-body correlations in pure states.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24405779](https://doi.org/10.5281/zenodo.24405779)
- Concept DOI: [https://doi.org/10.5281/zenodo.24405778](https://doi.org/10.5281/zenodo.24405778)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy](https://mathesis-omega-research.apps.chrono-ai.fun/papers/cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Mixed-state extensions and a proof of the Cheng–Milne–Hall–Wiseman (2016) conjecture in Sec. III C, Eq. (36). Mathesis, version 2. https://doi.org/10.5281/zenodo.24405779

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a155fd74fe22ae43db3ccfb267df468c8c45377/D5/S3/QuantumStates/FourQubitCorrelationMonogamy.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a155fd74fe22ae43db3ccfb267df468c8c45377/D5/S3/QuantumStates/FourQubitCorrelationMonogamy.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a155fd74fe22ae43db3ccfb267df468c8c45377/D5/S3/QuantumStates/FourQubitCorrelationMonogamy.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a155fd74fe22ae43db3ccfb267df468c8c45377/D5/S3/QuantumStates/FourQubitCorrelationMonogamy.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a155fd74fe22ae43db3ccfb267df468c8c45377/D5/S3/QuantumStates/FourQubitCorrelationMonogamy.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a155fd74fe22ae43db3ccfb267df468c8c45377/D5/S3/QuantumStates/FourQubitCorrelationMonogamy.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.

<!-- Mathesis generated repository guide; refresh with paper.py front. -->

## Reading and materials

[Paper site](https://papers.trureturing.org/10.5281-zenodo.24405778-mixed-state-extensions-and-a-proof-of-the-cheng-milne-hall-wiseman-2016/) · [Frozen PDF](paper.pdf) · [Citation](CITATION.cff)

[中文阅读](https://papers.trureturing.org/10.5281-zenodo.24405778-mixed-state-extensions-and-a-proof-of-the-cheng-milne-hall-wiseman-2016/cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy/zh/) · [Read in English](https://papers.trureturing.org/10.5281-zenodo.24405778-mixed-state-extensions-and-a-proof-of-the-cheng-milne-hall-wiseman-2016/cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy/en/)

[Proof contributions · 证明贡献](docs/layer-mathesis/CONTRIBUTE.md) · [Mathesis task pool · 总任务榜](https://mathesis-omega-research.apps.chrono-ai.fun/formalizations?view=list)

[Slides](https://papers.trureturing.org/10.5281-zenodo.24405778-mixed-state-extensions-and-a-proof-of-the-cheng-milne-hall-wiseman-2016/cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy/slides/) ([sources](books/cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy/slides/)) · [Videos](https://papers.trureturing.org/10.5281-zenodo.24405778-mixed-state-extensions-and-a-proof-of-the-cheng-milne-hall-wiseman-2016/cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy/films/) ([sources](books/cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy/films/))

These are publication routes; available built materials are inventoried in [mathesis-materials.json](https://papers.trureturing.org/10.5281-zenodo.24405778-mixed-state-extensions-and-a-proof-of-the-cheng-milne-hall-wiseman-2016/mathesis-materials.json).

## Book and formalization

Catalog formalization status above is separate from the statement comparisons below. A nearby declaration does not verify the complete written result.

| Book result | Comparison with formal base | Compared declaration |
|---|---|---|
| `complementarity` | none | — |
| `complementary-correlation` | variant | `D5/S3/QuantumStates/FourQubitCorrelationMonogamy.result` |
| `correlation-budget` | special case | `D5/S3/QuantumStates/FourQubitCorrelationMonogamy.result` |
| `local-noise` | none | — |
| `many-receivers` | special case | `D5/S3/QuantumStates/FourQubitCorrelationMonogamy.result` |
| `steering-volume` | none | — |

Book stage: **complete**; 0 pending claims. [Statement comparisons](.mathesis/review.json).

## Repository map

| Zone | Location |
|---|---|
| Paper record | `paper.json`, `CITATION.cff`, `paper.pdf`, `manuscript/`, `formalization/nodes.json`, `LICENSES/`, `.mathesis/` |
| Content | `books/cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy/`: Chinese/English text, figures, visualizations, videos, slides, assets |
| Machinery | Upstream and layer managed paths; update with `tbook template update` |
| Repository front | This README, changelog, contribution guide, licence, project/site/pin configuration, `template.d/` |

See [the enforced layout](docs/layer-mathesis/LAYOUT.md). Preparation run records and built outputs stay outside the committed tree.
