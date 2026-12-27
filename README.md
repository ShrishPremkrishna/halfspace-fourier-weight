# The Fourier weight of halfspaces with small coefficients

Shrish Premkrishna · December 25, 2026

[Paper (PDF, 16 pages)](paper/halfspaces.pdf) · [LaTeX source](paper/halfspaces.tex) · [Lean proof](lean/README.md) · [Each statement and its Lean theorem](claims.md)

A halfspace is a function f(x) = sgn(a·x − s) on the cube {−1, 1}ⁿ. A conjecture usually attributed to Benjamini, Kalai and Schramm (1999) says that its Fourier weight on degrees 0 and 1, that is (E f)² + ∑ (E f xᵢ)², is always at least 2/π. Majority functions show that this would be best possible.

**Theorem 1.** There are absolute constants δ, c > 0 such that for every unit vector a with max |aᵢ| ≤ δ and a·x ≠ 0 on the cube, sgn(a·x) has weight at least 2/π + c ∑ aᵢ⁴ on degree 1.

**Theorem 2.** There is an absolute constant δ > 0 such that the conjecture is true for sgn(a·x − s) for every unit vector a with max |aᵢ| ≤ δ, every real s, and one fixed sign, 1 or −1, on all ties.

The proof gives no values for δ and c. **For halfspaces with large coefficients the conjecture was open when this paper was written. [A later paper](https://github.com/ShrishPremkrishna/halfspace-two-over-pi) proves it in general.**

**What was known.** For all halfspaces: 1/2 (Gotsman and Linial 1994), 1/2 + c (De, Diakonikolas and Servedio, [arXiv:1207.2229](https://arxiv.org/abs/1207.2229)), 0.55100929 (Fang and Wang, [arXiv:2608.27908](https://arxiv.org/abs/2608.27908)), 625/1024 (Eriksson, [ARR-2026-3VQD8RRE3H8E6925](https://airr.science/papers/ARR-2026-3VQD8RRE3H8E6925/)). For small coefficients: 2/π minus an error that tends to 0 (O'Donnell's book, Theorem 5.16; Matulef, O'Donnell, Rubinfeld and Servedio 2010; Gopi 2013). The error is at most a constant times ∑ aᵢ⁴ by results of Yu ([arXiv:2504.02593](https://arxiv.org/abs/2504.02593)) and, with the sharp constant for the first moment, of Xie ([arXiv:2610.07526](https://arxiv.org/abs/2610.07526)), Ky and Dang ([arXiv:2612.30196](https://arxiv.org/abs/2612.30196)) and Eriksson ([ARR-2026-4ZVY9CP8YS9YK90A](https://airr.science/papers/ARR-2026-4ZVY9CP8YS9YK90A/), [ARR-2026-7EPP6ZKBDB9N7TKZ](https://airr.science/papers/ARR-2026-7EPP6ZKBDB9N7TKZ/)).

**The proof.** The weight in the direction of a is (E|a·x|)². It can be a little smaller than 2/π, but only if a is close to a multiple of an integer vector k: a = ρ(k + w). This part, with the exact first-order term, is due to Ky and Dang (technical supplement, Section III.4) and to Eriksson (ARR-2026-7EPP6ZKBDB9N7TKZ). We show that what is lost comes back in the direction of w. The rate of exchange is the constant 1/2 of Szarek's inequality (E|w·x|)² ≥ |w|²/2, and an inequality for the rounding errors of w·x covers all cases. Where the two directions only balance, k + w has ties, and breaking them gives a third direction.

**What is formal.** Both theorems are proved in Lean 4 with mathlib ([statements](lean/audit.txt)). Only the three standard axioms are used, and nothing from the literature is assumed. The check takes about a minute. Two more proof checkers, con-leche and nanoda, accept both theorems. The remarks on majority and the example in the paper are proved as well, checked by Lean itself only. The comparison with the results of others and a numerical remark are not formal; [claims.md](claims.md) lists them.

**Provenance.** AI systems found the proofs, wrote the Lean formalization and the programs, searched the literature and wrote the paper (Anthropic Claude), and reviewed it (OpenAI Codex). No person has checked the arguments. The literature search was not exhaustive.

`make pdf` builds the paper, under [CC BY 4.0](LICENSE-PAPER.txt). `python3 check.py` (with numpy) tests numbers, examples and the names of the Lean theorems. The code in `lean` and `check.py` are under the [MIT license](lean/LICENSE).
