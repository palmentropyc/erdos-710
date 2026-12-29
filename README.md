# Erdős Problem #710: Exact Asymptotic of the Smooth Variant $g_\kappa(n)$ and Unconditional Resolution of Erdős–Pomerance's $f_0$ Question

This repository contains a self-contained hand proof (`PROOF.md`) of the matching lower bound
$$\liminf_{n\to\infty} \frac{g_\kappa(n)}{n\sqrt{\log n}} \ge \sqrt{\kappa}\, \exp\!\left(-\frac{2\kappa}{2+\kappa}\right) \quad (0 < \kappa \le 2), \qquad \liminf_{n\to\infty} \frac{g_\kappa(n)}{n\sqrt{\log n}} \ge \frac{\sqrt{2}}{e} \quad (\kappa > 2)$$
for the smooth-divisor matching function $g_\kappa(n)$ associated with Erdős Problem #710 (Erdős and Pomerance, 1980, p. 160).

Combined with Bitmatico's verified unconditional upper bound (`10.5281/zenodo.25701578`, submission `n6w7b8`), this proves the exact asymptotic $g_\kappa(n) \sim \sqrt{\kappa}\, e^{-2\kappa/(2+\kappa)} n\sqrt{\log n}$ for every $0 < \kappa \le 2$ — in particular $f_0(n) = g_1(n) \sim e^{-2/3} n\sqrt{\log n}$ and $g_2(n) \sim (\sqrt{2}/e) n\sqrt{\log n}$ — and unconditionally resolves Erdős and Pomerance's 1980 question ($f_0(n) < g(n)$ for all sufficiently large $n$).

## Files
- `PROOF.md`: complete self-contained proof of Theorem 1 and deductions of Theorems 2–3.
- `body.md`: concise summary of statement, prior work, results, method, and credit.
- `verify_all.py`, `verify_independent.py`: two independent pure-stdlib Python 3 verification suites with positive and negative controls (no external packages, no `assert` statements).
- `run_all.sh`: runs both verification scripts and logs outputs under `logs/`.
- `NOTES.md`: prior-art search log, candidate screening, and verification notes.

## Reproduce checks
Run `sh run_all.sh` (pure Python 3 standard library, completes in under 5 seconds).

## Use of AI
This proof, code, and verification suite were drafted by Google Gemini in Antigravity at Daniel Seijo's request and verified with independent Python scripts. No human mathematician has reviewed or checked this work.
