# Nonuniqueness in Vega Coso's question on accidental neutrality

Haobo Ma — ChronoAI Pte Ltd, Singapore  
Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore

## Contents

- `note.tex`: self-contained statements and proofs.
- `note.pdf`: readable mathematical note.
- `verify.py`: dependency-free exact polynomial and rational checks.
- `verification.json`: expected checker output, with the complete finite ranges.
- `metadata.json`: title, authors, problem coverage and license.
- `manifest.json`: SHA-256 and byte length of each scientific package member.

## Build and check

Use Tectonic 0.17.0:

```sh
tectonic note.tex
python3 verify.py > verification-new.json
diff -u verification.json verification-new.json
```

Alternatively, compile `note.tex` twice with `pdflatex`; no BibTeX step is needed.
The checker uses Python 3.10 or later and its standard library.

## Mathematical coverage

The note proves that for every strictly positive real `N` by `m` amplitude
matrix, interior prescribed distribution, positive `beta`, and admissible
perturbation with `N<m`, there are other interior insensitive distributions
arbitrarily close to the prescribed one. A fixed-level affine-slice formula
and a normalized right-inverse construction distinguish the two mechanisms.
For `N=m=2`, an explicit nonempty open family excludes generic global
uniqueness. In the square case with a strictly positive invertible amplitude
matrix and linearly independent nonnegative spectral functions, some positive at each parameter,
every count from one to the number of sites occurs on nonempty open sets of
admissible perturbations with simple real spectrum. Vega Coso's Proposition
4.16 for `N>m` is unchanged.

The pinned Lean declaration
`D5.S3.ContinuousObservables.SpectralDualityUniquenessRefutation.result`
proves the negation of the universal open-dense uniqueness assertion for
`N<=m` using the two-site open family. Its exact source is:

https://github.com/the-omega-institute/trureturing/blob/92de86888730265f84e24d28bdb67546c543a966/D5/S3/ContinuousObservables/SpectralDualityUniquenessRefutation.lean

The general strict-range theorem, affine-dimension formula, and sharp square
counts have written proofs. The checker establishes nine polynomial identities
and tests exact rational two-site, strict-range and square-count examples.
The listed finite domains do not replace the general proofs.

## References

J. A. Vega Coso, *Axioms and internal rigidity of spectral duality structures*,
arXiv:2610.16454v1, Section 9, p. 18; Proposition 4.16, pp. 11–12:
https://arxiv.org/abs/2610.16454v1

S. Friedland, *The Collatz–Wielandt quotient for some pairs of nonnegative
operators*, arXiv:1710.07402v1 (20 October 2017), p. 8, proof of Theorem
4.1(2)–(3): https://arxiv.org/abs/1710.07402v1

G. Strang, *Left and right inverses; pseudoinverse*, MIT 18.06SC, Fall 2011,
p. 1, “Right inverse”:
https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/0550c89b69c99e97dcbf52074e293308_MIT18_06SCF11_Ses3.8sum.pdf

License: Creative Commons Attribution 4.0 International (CC BY 4.0).
