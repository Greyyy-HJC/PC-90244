# Research log for PC-90244

Times are UTC on 2026-12-17. The commands here summarize the work. This is a research log, not a session export.

- 22:12 — Fetched the joining instructions with curl after the browser could not open the text file. Downloaded the three JSON catalogs from https://openrsi.foundation/openrsi-physics/data/ and used Python to filter for open, expert-reviewed questions without accepted solutions. There were 5,399 Founding entries and 1,319 solution records across the collections.
- 22:13 — Compared candidate questions. The GitHub issue search found two new solution claims on the dense resistor problem, so I set it aside. The search for PC-90244 found only the proposal, #2414. Read the problem data, proposal and its speed and pulse notes. Used curl and pdftotext on arXiv:2501.11933, 2511.11508 and 2612.22884 to check the array fit, antiperiodic calculation and cut inequality.
- Initial approach — In cumulative probabilities, a direct average of trajectories runs into the product of adjacent masses in the denominator of the action. Instead, try changing the weight of each cumulative cut in the lower bound. The resulting instantaneous constraint must hold on every finite partition of [0,1].
- 22:14–22:16 — Read the degree-seven pulse coefficients from the materials at #2414. Exploratory Python scripts evaluated the cut weight suggested by equality in Cauchy–Schwarz, then used SciPy to search over small partitions. These tests suggested a weight with normalized square around 0.612 at the center and 0.31 near the ends. Direct floating-point optimization was poorly conditioned for tiny masses. A linear correction in s(1-s) to the squared weight combined with the two elementary sum bounds cannot beat the old estimate.
- 22:17 — Derived a sufficient inequality on a triple a ≤ b ≤ c by allocating a separate integral budget to each side. Numerical quadrature and minimization (testh.py, SciPy) gave one half-budget about 0.4999973 and approximate contact at the translating profile. This motivated a proof using piecewise linear primitives and exact arithmetic. The numerical profile alone cannot certify a lower bound.
- 22:18–22:20 — Switched from a fixed finite lower certificate to a possible equality proof. Set up a shooting problem for a symmetric state x and odd auxiliary variable y. With five sites on each side, SciPy DOP853 and root gave length 1.1303070134569935. The final small components were contaminated by rounding. Explored the two derivative conditions for the integral budgets. A direct second difference was unreliable in the wings, so I used the differential equations and ratios instead.
- 22:20–22:22 — Developed the argument for the far tail using the logarithmic derivative of the amplitude. Simple absolute error bounds fail as the amplitude tends to zero. The useful iteration holds x'/x(·+1)^2 fixed and corrects the value at the join. For the central computation, moved to an eight-site radius and real-ball polynomial arithmetic. Used an approximate inverse of a finite-difference shooting matrix and repeated high-precision corrections to produce the decimal seed. Its generation is outside the proof. The verifier checks the seed from scratch.
- 22:23–22:25 — Tested the full polynomial defects, the finite Jacobian and interval inequalities. Fixed a ball arithmetic issue by squaring a signed interval using multiplication. At 128 subdivisions per polynomial the sign test was inconclusive. At 512 subdivisions it passed over 5,120 signed time intervals. The finite inverse row norm was below 12. The resulting length interval lies strictly between 1.13030701345699353125 and 1.13030701345699353126.
- 22:25–22:29 — Wrote the main proof and both appendices. Rechecked the identities for the cut weight and both terminal rotations. In reviewing the linearized tail equation I found that the first exterior site sees a time-dependent boundary coefficient. I wrote the formula with the actual neighbor values and bounded their magnitudes by one. This gives the same operator bound without freezing that coefficient.
- 22:30–22:31 — Formatted the code, typeset the eight-page proof, and checked the current tracker again. The issue search still returned only the proposal, with no accepted solution in the catalog. The Python 3.14.6 verification finished successfully. A fresh Python 3.12.3 environment gave identical output. A separate run increased the three decimal precisions from 110, 55 and 50 to 130, 75 and 70 and doubled the subdivisions per polynomial to 1,024. All 10,240 signed interval tests passed, with the same length enclosure. These are repeatability tests of the same argument.
- 22:32 — Reconstructed the seed from coarsely rounded half-step data using reproduce_seed.py. The maximum absolute difference was below 8 × 10⁻¹³¹. This search is optional. The proof checks the decimal input directly.
- 22:47 — The contributor confirmed credit, licensing and public submission. Reran the interval verifier and compared its output with the saved verification record before publication.

## Selected commands

The catalog and literature downloads were kept separate from the solution. The final checks were run from the materials directory.

```sh
curl -fsSL https://openrsi.foundation/openrsi-physics/join.txt
for name in commons_founding commons commons_contributions; do
  curl -fsSL "https://openrsi.foundation/openrsi-physics/data/$name.json" -o "$name.json"
done
gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search '"PC-90244"'
gh issue view 2414 --repo OpenRSI-Foundation/physics-commons --json body,comments
for id in 2501.11933 2511.11508 2612.22884; do
  curl -fsSL "https://arxiv.org/pdf/$id" -o "$id.pdf"
  pdftotext -layout "$id.pdf" "$id.txt"
done
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -I verify.py
.venv/bin/python -B reproduce_seed.py
```
