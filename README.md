# A logarithmic bound at the last Johnson refinement

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.1.0](https://github.com/Kohze/kleitman-west-logarithmic-refinement/releases/tag/v1.1.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-logarithmic-refinement/releases/download/v1.1.0/A-Logarithmic-Bound-at-the-Last-Johnson-Refinement.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.1.0/A-Logarithmic-Bound-at-the-Last-Johnson-Refinement.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.1.0/A-Logarithmic-Bound-at-the-Last-Johnson-Refinement.bib) · [Download all files](https://github.com/Kohze/kleitman-west-logarithmic-refinement/releases/download/v1.1.0/A-Logarithmic-Bound-at-the-Last-Johnson-Refinement-source.zip)

At the last refinement the new cells above one minimal missing tuple are covered by logarithmically many coordinate lines.

The local theorem requires a one-letter interval, a nested optimum and the clipping conditions. The resulting exact search has an ineffective starting dimension.

## Changes in v1.1.0

Clarifies the signed deletion offset and includes direct comparisons of additions and deletions at matched sizes. [Previous edition](https://github.com/Kohze/kleitman-west-logarithmic-refinement/releases/tag/v1.0.0).

## Formal checks

The checks cover the displacement identities, triangle bound, projection inequalities and geometric decrease. The exchanges and limiting arguments are on paper.

[LastLines.lean](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.1.0/lean/LastLines.lean) (14)

The [Lean log](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.1.0/evidence/lean.txt) records 14 axiom reports, module source hashes and the kernel replay. The formalized declarations cover selected steps.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The original numerical checks use only the standard library.

```text
python -B checks/last_lines.py
```

The program tests 597 finite regions in three through five specified positions. The checks concern the geometry and weight sums and do not assume the regions are optimal.

To repeat the kernel replay, use Lean 4.34.1 with a [built Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) including dependencies in .lake/packages. The optional argument `--prefix` accepts the Lean installation directory containing bin.

```text
python -B checks/replay.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Additional checks in v1.1.0

Run from the [audit directory](https://github.com/Kohze/kleitman-west-logarithmic-refinement/tree/v1.1.0/audit) of a fresh source copy using Python 3.11 with assertions enabled. The output files are supplied. Some commands regenerate them.

The extra calculations use the versions in [requirements.txt](https://github.com/Kohze/kleitman-west-logarithmic-refinement/blob/v1.1.0/requirements.txt). The finite comparisons test centered scores by direct incidence counts. They do not prove the asymptotic statements.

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
