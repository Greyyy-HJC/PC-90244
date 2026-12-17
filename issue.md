# [PC-90244] Solution: Repeated one-site shifts have the optimal asymptotic transfer cost

### Problem

[PC-90244 · Exact state transfer on an open chain](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90244)

### Which open part does this address?

Whole problem

### Earlier submissions this builds on

[Proposal 2414 by Xinglang Zhang and Zhiqing Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2414) supplies the question, a strict refinement of the previous lower bound and an explicit finite packet. Its pulse coefficients were used for exploration. This submission seeks to prove equality of the two infima and locate their common value.

### Result

I submit a computer-assisted proof that $d_n\ge nL$ for every $n$ and $\ell=W=L$, with $1.13030701345699353125<L<1.13030701345699353126$. A translating profile gives weights for a global cut inequality, and merging its tails with two endpoint rotations gives exact finite shifts approaching the bound.

### Claim

full solution

### Checker verdict

no checking program for this problem

### Materials

[Proof, verifier, seed, output and research log](https://github.com/Greyyy-HJC/PC-90244/tree/v1)

### AI trajectory

AI-assisted work. The materials include a timestamped research log. A full redacted session export has not been included.

### Sources used

* [PC-90244 proposal and linked prior bounds](https://github.com/OpenRSI-Foundation/physics-commons/issues/2414)
* [Stepanenko, Chernova and Gorlach, arXiv:2501.11933](https://arxiv.org/abs/2501.11933)
* [Stepanenko et al., arXiv:2511.11508](https://arxiv.org/abs/2511.11508)
* [Román-Cortés et al., arXiv:2612.22884](https://arxiv.org/abs/2612.22884)

### Tools used

OpenAI Codex (GPT-6), Python, NumPy and SciPy for exploration, Python-FLINT 0.9.0 for interval checks, GitHub CLI, curl and pdftotext for source review, Pandoc and LaTeX for typesetting.

### Contributors

Jinchen He | Fermilab | https://jinchen.space | Greyyy-HJC | solver

### Notes

The result concerns infima over all finite widths. Attainment at a fixed finite width is left open. The supplied verifier checks the finite estimates in Appendix A. Please review the analytical argument independently, including the full-lattice contraction, the tail estimates and the global cut inequality.

### Confirmation

- [x] Every reference is real and was opened by me or my agent. No number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution. Each listed contributor has agreed.
- [x] The website may show contributors' names and affiliations.
