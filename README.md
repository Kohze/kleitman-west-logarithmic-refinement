# Bounded frontiers for shifted Johnson optimizers

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.2.0](https://github.com/Kohze/kleitman-west-logarithmic-refinement/releases/tag/v1.2.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-logarithmic-refinement/releases/download/v1.2.0/A-Logarithmic-Bound-at-the-Last-Johnson-Refinement.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.2.0/A-Logarithmic-Bound-at-the-Last-Johnson-Refinement.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.2.0/A-Logarithmic-Bound-at-the-Last-Johnson-Refinement.bib) · [Download all files](https://github.com/Kohze/kleitman-west-logarithmic-refinement/releases/download/v1.2.0/A-Logarithmic-Bound-at-the-Last-Johnson-Refinement-source.zip)

For each fixed rank, the numbers of maximal members and minimal missing members of every shifted Johnson optimizer are bounded independently of ground size and family size. This gives a polynomial search at fixed rank.

The proof uses earlier localization and clique results. The explicit cutoff holds for sufficiently large dimensions with no effective starting dimension. It is not a practical search bound.

## Changes in v1.2.0

Revises A logarithmic bound at the last Johnson refinement. A finite packing argument at every refinement now gives a bound for both frontiers and an explicit, very large cutoff for the eventual polynomial search. Filenames are retained for continuity. [Previous edition](https://github.com/Kohze/kleitman-west-logarithmic-refinement/releases/tag/v1.1.0).

## Formal checks

The formal checks cover selected exchange, score, packing and growth inequalities. The construction of the incidence records, feasibility of replacements and global induction remain written arguments.

[FinitePacking.lean](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.2.0/lean/FinitePacking.lean) (6) · [LastLines.lean](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.2.0/lean/LastLines.lean) (14) · [LocalExchange.lean](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.2.0/lean/LocalExchange.lean) (10)

The [Lean log](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.2.0/evidence/lean.txt) records 30 axiom reports, module source hashes and kernel replay. The main theorems rely on the written proofs.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The original numerical checks use only the standard library.

```text
python -B checks/last_lines.py
```

The program tests 597 finite regions in three through five specified positions. The checks concern the geometry and weight sums and do not assume the regions are optimal.

### New numerical checks

These scripts check exchange encoding, packing with earlier constraints, changes of middle ground, numerical margins and the estimates for matched cells. The inequalities in bounds.py are checked coefficient by coefficient after substituting K = 12 + z. The finite diagrams need not be optimal.

Run from the top of a fresh source copy. These programs use the Python standard library. The expected JSON results are in [evidence](https://github.com/Kohze/kleitman-west-logarithmic-refinement/tree/v1.2.0/evidence).

```text
python -B checks/incidence.py
python -B checks/cap.py
python -B checks/multicap.py
python -B checks/stress.py
python -B checks/bounds.py
python -B checks/transport.py
```

### Kernel replay

To repeat the kernel replay, use Lean 4.34.1 with a [built Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) including dependencies in .lake/packages. The optional argument `--prefix` accepts the Lean installation directory containing bin.

```text
python -B checks/replay.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Earlier audit programs

Run from the [audit directory](https://github.com/Kohze/kleitman-west-logarithmic-refinement/tree/v1.2.0/audit) of a fresh source copy using Python 3.11 with assertions enabled. The output files are supplied. Some commands regenerate them.

The extra calculations use the versions in [requirements.txt](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.2.0/requirements.txt). The finite comparisons test centered scores by direct incidence counts. They do not prove the asymptotic statements.

```text
python -B residuals.py
```

## Build the paper

Run the following command three times with a TeX installation including newtx and microtype.

```text
pdflatex -interaction=nonstopmode -halt-on-error A-Logarithmic-Bound-at-the-Last-Johnson-Refinement.tex
```

## Generative AI disclosure

OpenAI Codex contributed substantially to the mathematical development, checking, literature search, writing, formalization and numerical tests. This preprint awaits independent mathematical and author review.
