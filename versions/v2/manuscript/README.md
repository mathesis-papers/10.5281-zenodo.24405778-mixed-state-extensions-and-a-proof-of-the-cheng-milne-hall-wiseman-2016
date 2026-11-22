# Mixed-state extensions of Cheng–Milne–Hall–Wiseman (2016), Sec. III C, Eq. (36)

Haobo Ma (ChronoAI Pte Ltd, Singapore) and Wenlin Zhang (National University
of Singapore; ChronoAI Pte Ltd, Singapore). CC BY 4.0.

## Results

For every four-qubit density matrix, the squared Frobenius norms of its
AB, AC and AD Pauli correlation matrices sum to at most three. This proves
Cheng, Milne, Hall and Wiseman's conjecture in Sec. III C, Eq. (36) of
arXiv:1606.02390v2. The written proof also establishes their Eq. (28) for
mixed states: the sum of the three normalized steering volumes to the
power 2/3 is at most one. Both constants are attained.

For m >= 3 receiving qubits, the note proves the correlation bound m,
the powered-volume bound m/3 and the average-volume bound 1/3.
For pure four-qubit states it also proves the sharp termwise inequality
L_BCD >= |a|^2 using the source's Eq. (34). The local-channel consequence
reproves Cheng et al.'s Eqs. (40)–(41) and applies them to these bounds.

The product and generalized-GHZ cases of the correlation conjecture were
proved by Cui, Huang and Zhang (2019), Sec. III,
https://doi.org/10.1007/s10773-019-04211-7 (full text:
https://arxiv.org/abs/2003.10626v1). The pure-state volume theorem is
due to Cheng et al. (2016). The complementarity method is due to
Kurzyński et al. (2011) and Wehner–Winter (2008); all references appear
in the note. The present proof covers arbitrary density matrices.

## Build

Use Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, use a standard LaTeX distribution:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

The bibliography is included in `note.tex`; BibTeX and additional inputs
are unnecessary. `note.pdf` is the readable version.

## Exact finite checks

Python 3 with its standard library suffices:

```sh
python3 verify.py > checks-reproduced.json
cmp checks.json checks-reproduced.json
```

`verify.py` uses integer basis permutations, integer phases modulo four
and rational expectations. It checks the 27 Pauli operators, the partition,
108 unordered anticommuting pairs on 16 basis vectors each, Hermiticity,
involution identities, exact equality examples, the complementary
correlation identity on five rational pure states and triple-count controls
for 3 through 12 receivers. The all-state conclusions follow from the
written complementarity and filtering arguments, not from sampling states.

## Lean statement correspondence

The note links directly to the pinned `FourQubitCorrelationMonogamy.lean`
file. In its namespace `D5.S3.QuantumStates.FourQubitCorrelationMonogamy`,
`result : claim` proves the pure-state inequality. Its private lemma
`density_bound` proves the density-matrix inequality. The private lemmas
`partition_sign`, `group_relations` and `partition_sum` prove the
partition identities, and `anticommuting_family_bound` proves the
complementarity bound. Corollaries 3–6 (volumes, complementary correlations,
many receivers, channels) have written proofs in the note. The finite
checks concern Pauli identities and stated examples.

The source archive contains `note.tex`, this README, `metadata.json`,
`verify.py` and its concise `checks.json` output.
