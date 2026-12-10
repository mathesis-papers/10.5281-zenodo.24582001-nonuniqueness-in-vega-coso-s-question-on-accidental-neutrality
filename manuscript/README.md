# Nonuniqueness and sharp counts in Vega Coso's question on accidental neutrality

Haobo Ma - ChronoAI Pte Ltd, Singapore  
Wenlin Zhang - National University of Singapore; ChronoAI Pte Ltd, Singapore

## Build and check

Compile the single-file LaTeX source with Tectonic 0.17.0:

```sh
tectonic note.tex
python3 verify.py > verification-new.json
diff -u verification.json verification-new.json
```

Alternatively, run `pdflatex note.tex` twice. The bibliography is embedded in
`note.tex`; no BibTeX step or external figure is needed. The exact checks use
Python 3.10 or later and its standard library. `verify_head.py` supplies the
polynomial, rectangular and invertible square checks; `verify_corank.py`
supplies the corank-one and exceptional controls. `verify.py` runs both sets
and prints the combined expected output in `verification.json`.

The package contains the main source and PDF, the three checker files,
`verification.json`, scientific `metadata.json`, this README, and a
`manifest.json` giving member byte lengths and SHA-256 values.

## Mathematical coverage

Lemma 1 gives the fixed-level affine dimension. Theorem 2 proves that for
2 <= N < m every admissible perturbation has other interior insensitive
distributions arbitrarily close to the prescribed distribution. Theorem 3
gives the sharp count range 1 through r for positive square amplitude matrices
of rank r = m or r = m-1, under the spectral positivity and independence
hypotheses, on relatively open sets arbitrarily close to zero. It also gives
the finite-root bound and the corank-one determinant coefficient criterion.
Section 4 treats the segment when Dw = 0, a unique-distribution example on
the exceptional hyperplane, and the two-site simplex with varying levels.
Proposition 5 gives the open two-site obstruction with no proportional
amplitude columns. The general arguments are written proofs in the note.

The declaration
`D5.S3.ContinuousObservables.SpectralDualityUniquenessRefutation.result`
proves the negation of universal open-dense uniqueness for N <= m by the
open two-site family. Its exact source is:

https://github.com/the-omega-institute/trureturing/blob/92de86888730265f84e24d28bdb67546c543a966/D5/S3/ContinuousObservables/SpectralDualityUniquenessRefutation.lean

The other statements above have written proofs. The finite checker establishes
nine polynomial identities, 98 rational points of the two-site open family,
150 nonbase distributions in 75 rectangular examples, 27 invertible square
count witnesses and 21 corank-one count witnesses for sizes 2 through 7,
together with the exceptional controls specified in `verification.json`.
These finite checks do not replace the general proofs.

## Sources and attribution

The original question is in J. A. Vega Coso, *Axioms and internal rigidity of
spectral duality structures*, arXiv:2610.16454v1 (12 October 2026), Section 9,
p. 18, concerning Proposition 4.16, pp. 11-12:
https://arxiv.org/abs/2610.16454v1

The replacement paper is J. A. Vega Coso, *Spectral duality structures:
skeletons, axioms and the category of skeletons*, arXiv:2612.04119v1
(2 December 2026), Section 11, concerning Proposition 6.16, Section 6.6
and Appendix A. The coupling conventions are in Section 3.3:
https://arxiv.org/abs/2612.04119v1

Vega Coso identified the corank-one determinant coefficient and finite-root
bound, observed the sharp range numerically, and independently checked the
two-site counterexample.

Friedland's invertible-block continuation and kernel variations are credited
in Section 2: S. Friedland, *The Collatz-Wielandt quotient for some pairs of
nonnegative operators*, arXiv:1710.07402v1 (20 October 2017), p. 8,
proof of Theorem 4.1(2)-(3): https://arxiv.org/abs/1710.07402v1

The full-row-rank right inverse is also described in G. Strang, *Left and right
inverses; pseudoinverse*, MIT 18.06SC, Fall 2011, p. 1, "Right inverse":
https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/0550c89b69c99e97dcbf52074e293308_MIT18_06SCF11_Ses3.8sum.pdf

Copyright 2026 Haobo Ma and Wenlin Zhang. Licensed under Creative Commons
Attribution 4.0 International (CC BY 4.0).
