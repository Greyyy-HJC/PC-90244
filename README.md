# PC-90244 · The bulk speed limit for quantum state transfer

**Proposed full solution, awaiting independent review.** Repeating one fixed packet shift can approach the best long-distance cost as closely as desired. The proof gives

$$
\ell=W=L,\qquad d_n\ge nL,\qquad
1.13030701345699353125<L<1.13030701345699353126 .
$$

The equality is between infima. The [finite-width supplement](finite-width.md) ([three-page PDF](finite-width.pdf)) addresses the question left open in [v1](https://github.com/Greyyy-HJC/PC-90244/blob/v1/proof.md). Under the same profile estimates, the minimum shift cost $W_m$ exists at every fixed width and satisfies $W_m>L$, with $W_m\downarrow L$. It also follows that $d_m>mL$ for each finite $m\ge1$.

[Read the eight-page proof](PC-90244.pdf) or start with the [main argument](proof.md), [interval calculation](verification.md) and [tail estimates](tails.md). The central idea is to use a translating solution to assign weights to cumulative probability cuts. An inequality for three neighboring cuts bounds the speed of every trajectory. Merging the two tails of the infinite solution and rotating the outer pairs gives finite protocols with the required exact endpoints.

## Reproduction

From this directory on Linux or macOS, run

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -I verify.py
```

Tested with CPython 3.12.3 and 3.14.6 and Python-FLINT 0.9.0. The verifier reads [17 decimal inputs](seed.txt), checks the polynomial defects, bounds a finite inverse with real balls, and checks the differential inequalities over 5,120 closed time intervals. Its last line should read `PASS - all finite interval tests succeeded`. See [captured output](check_output.txt).

The [catalog entry](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90244) calls for expert review. This is our own reproducibility check. The infinite-dimensional argument, the extension to both tails and the global bound still require mathematical review. The PDF is a typeset copy of the three Markdown sections.

An optional numerical reconstruction starts with the rounded initial guess in [reproduce_seed.py](reproduce_seed.py). Run `.venv/bin/python reproduce_seed.py` to compare its result with the supplied seed. The certificate uses no assumptions about this search or its convergence.

## Sources and scope

* [Zhang and Cui, Physics Commons proposal 2414](https://github.com/OpenRSI-Foundation/physics-commons/issues/2414) gives the exact question, a [strict lower estimate](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/1cd4e7fffbd685a5e8689a9b19197b2961f45b8e/shellwave/speed.md) and a [finite shift construction](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/1cd4e7fffbd685a5e8689a9b19197b2961f45b8e/shellwave/pulse.md). Their [packet coefficients](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/1cd4e7fffbd685a5e8689a9b19197b2961f45b8e/shellwave/pulse.json) informed the exploratory calculations.
* [Stepanenko, Chernova and Gorlach, arXiv:2501.11933](https://arxiv.org/abs/2501.11933), Eq. (18), gives a finite-array fit.
* [Stepanenko et al., arXiv:2511.11508](https://arxiv.org/abs/2511.11508), Fig. 3 and supplemental material, motivates the translating solution and the two real sequences in the proof.
* [Román-Cortés et al., arXiv:2612.22884](https://arxiv.org/abs/2612.22884), Supplement II.B, gives the cumulative-cut lower bound $\pi/(2\sqrt2)$ and compares it with a numerical ring result near 1.13031. The new argument derives a common bound for both open-chain infima.

See [log.md](log.md) for the research record and [issue.md](issue.md) for the Physics Commons submission text.
