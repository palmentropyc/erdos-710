# Research Notes and Prior-Art Log — Erdős Problem #710

## 1. Candidate Screening (2026-12-29)

Assigned candidates: `#710`, `#18`, `#647`, `#47`. None appear in `problemas.json["cerrados"]`.

- **#18** (`$250`, practical numbers / $h(n!)$): open for partials, 7 counted partials (including `vb0xaj` on 2026-12-29 and Hexagon `2612.05754v1` proving $h(n!) \asymp (\log n)^2$ on 2026-12-22). Heavily saturated.
- **#647** (`£25`, $\max_{m<n}(m+\tau(m)) \le n+2$): open, 7 counted partials (`d2q668`, `ta3eyp`, `euzxdc`, `7ejnes`, `jpc7g9`, `y4sjxb`, `2bkgwj`, `mrws44`, `f5ccss`), mostly massive GPU sieves to $2 \cdot 10^{23}$ and congruence-barrier analyses. The variant `erdos_647.variants.infinite` at $k = 3$ reduces to Sophie Germain primes.
- **#47** (`$100`, unit fractions / $\lambda(N)$): 0 counted partials on MathMining, solved by Bloom (`arXiv:2112.03726`), sharpened by Liu–Sawhney (`arXiv:2404.07113`) to $(\log N)^{4/5+o(1)}$ and by Li–Zhang (`arXiv:2612.04037`, 2 Dec 2026) to $\exp\sqrt{\log\log N(\log_3 N - \log_4 N + C)}$. Bitmatico deposited exact $\lambda(N)$ for $N \le 142$ on Zenodo (`10.5281/zenodo.25725894`, 28 Dec 2026). Explored improving Pomerance's lower bound $\lambda(N) \gg (\log\log N)^2$: replacing $\{1,\dots,\log p\}$ by divisors of $D_p$ with $\sigma(D_p) < p$ improves the constant from $1/2$ to $e^\gamma/2$ (too weak — constant tweak only), and any dilation-bounded zero-sum-free set mod $p$ is bounded by $e^\gamma \log\log p + O(1)$.
- **#710** (`₹2000`, distinct multiples in $(n, n+f(n))$): open for partials (5 counted partials: `607tpy`, `n6w7b8`, `tdabj8`, `hc3578`, `h23572`).
  - `607tpy` (2026-12-28): minimal Hall violator size table for $n \le 10^4$.
  - `tdabj8`, `hc3578`, `h23572`: exact tables of $f(n)$ up to $10^8$, $2\cdot 10^5$, $2\cdot 10^4$.
  - `n6w7b8` (2026-12-28, Bitmatico, Zenodo `10.5281/zenodo.25701578`): proved unconditionally $\limsup g_\kappa(n)/(n\sqrt{\log n}) \le c_\kappa := \sqrt{\kappa}\, e^{-2\kappa/(2+\kappa)}$ for $0 < \kappa \le 2$, explicitly wrote in §12 Remark 1 *"We do not claim that $c_\kappa$ is optimal for this method, nor that it is the true value of $\limsup g_\kappa(n)/(n\sqrt{\log n})$, nor that this limit exists"*, and stated Corollary C ($f_0(n) < f(n)$ for all large $n$) only conditionally on the unverified lower bound of Howe–Huffman–Kohlmeyer–Kruer (`hexagon:2611.00754v1`).
  - **Highest-ROI target selected**: prove the matching lower bound $\liminf g_\kappa(n)/(n\sqrt{\log n}) \ge c_\kappa$ ($0 < \kappa \le 2$) and $\ge \sqrt{2}/e$ ($\kappa > 2$) completely self-containedly, thereby (a) establishing the exact asymptotic $g_\kappa(n) \sim c_\kappa n\sqrt{\log n}$ for all $0 < \kappa \le 2$ (including $f_0(n) \sim e^{-2/3} n\sqrt{\log n}$ and $g_2(n) \sim (\sqrt{2}/e) n\sqrt{\log n}$), and (b) making Bitmatico's Corollary C completely unconditional!

## 2. Prior-Art Search Log (Section 1 & Section 4)

All queries executed on 2026-12-29 / 2026-12-30 UTC:

1. `python3 ops/mm.py 710`
   - Output: `710 | open for partials | counted partials: 5 | set aside: 0`.
2. `python3 ops/status.py 710`
   - Output: `710 | status: solved | claim: answered | updated 2026-12-22 | claims 5: 2026_11_03_howe_huffman_kohlmeyer_kruer, ...`.
3. `COUNTED.md` + `python3 -I ops/rev.py` on all 5 counted submissions (`607tpy`, `n6w7b8`, `tdabj8`, `hc3578`, `h23572`):
   - None proves a lower bound on $g_\kappa(n)$ or $f_0(n)$.
4. `erdosproblemaday.com/problem/710` and `erdosproblemaday.com/report/710`:
   - Problem listed OPEN in DB (2025-08-31), note dated 28 Dec 2026 summarizes HHKK and Bitmatico's upper bound `n6w7b8`. Working report was SKIPPED (July 2026).
5. `FormalConjectures/ErdosProblems/710.lean`:
   - Defines open-interval $f(n)$ via `Erdos711.HasDivisibleDistinctTuple n n L`; open PR #8427 proposes marking solved via HHKK.
6. `python3 ops/ghtree.py 710`:
   - Hits: `grandchallenge/MATH-PROGRAMME` (`editorial/0710.md`), `lefttosolve2/open-math-agents` (12 Lean files for `erdos_710`), `rjwalters/lean-genius` (`Erdos710Problem.lean`). None addresses $g_\kappa(n)$ or $f_0(n)$.
7. `python3 -I ops/ztitle.py 710`:
   - 56 total hits. Relevant: Bitmatico Zenodo `25701578`/`25701520`/`25701521` (upper bound on $f_0$ and $g_\kappa$), Bitmatico `25701341`/`25701340` (exact $f(n) \le 10^8$), Yi Yu `24733601`/`24733550`/`24703632` (truncated denominator deficits for $81/200 \le \alpha < 1$). None gives a lower bound on $g_\kappa(n)$ or $f_0(n)$.
8. `python3 -I ops/hexagrep.py '710' 'distinct multiples' 'Howe' 'Huffman' 'Pomerance'`:
   - 0 matches in local cache; opened `hexagonmath.org/2611.00754v1` directly (after checking `hexagonmath.org/robots.txt`, which allows `/`) and read `hhkk.pdf` pages 1–6. HHKK addresses only full $f(n)$ (using $b_y(p)$ with $y = \beta L < 2L$ and un-deformed profiles $u e^{u-1} = t$, $v e^{1-v} = r$), not $g_\kappa(n)$ or $f_0(n)$.
9. `grep -iE '710|pomerance|distinct multiple' ops/nistal.txt`:
   - 0 matches.
10. `sh ops/ghprior.sh 710`:
    - Repos: `davidbp87-droid/erdos-710-minimal-hall-violator`, `alextorres94/erdos-710`, `IronCodeTrade/erdos-18-710-711-lean`, `jaredwilder/erdos710-descent-and-1044` (finite table to $n \le 114$), `Ghuffy1/erdos710-lean` (branch `main` only), `AItoBit/erdos710-palomar`, `vibemathing/problem-erdosproblems-710`. Code: `lefttosolve2/open-math-agents`, `oneski/left-to-solve-dossiers`, `umpolungfish/p4rakernel`. None proves a lower bound on $g_\kappa(n)$.
11. `python3 -I ops/prior.py 'Erdős Problem 710' 'distinct multiples smooth' 'Erdős Pomerance f_0'`:
    - DataCite: 9 hits for `'Erdős Problem 710'` (Bitmatico, Yi Yu, Steven Tolbert `18749475`), 0 hits for `'Erdős Pomerance f_0'`. OpenAlex returned HTTP 429.
12. `sh ops/ghname.sh 'Erdos Pomerance' 'distinct multiples' 'Turturean 710' 'smooth multiples' 'Bitmatico 710' 'f_0 Erdos'`:
    - Checked `lean4human/L4H-20261217-105741-8EA3-ErdosPomeranceSmoothMatchingEndpointDensityOne`: 0 open PRs (open conjecture registration only). No matching lower bound on $g_\kappa(n)$ or $f_0(n)$.
13. Final Section 4 searches with exact result, constant, and surnames:
    - `sh ops/ghname.sh 'Howe Huffman' 'Kohlmeyer Kruer' 'e^-2/3 710' '0.513417' 'g_kappa' 'f_0 Pomerance'`: 0 hits for `e^-2/3 710`, `0.513417`, `f_0 Pomerance`; `Howe Huffman` and `Kohlmeyer Kruer` returned verifications of other problems (#60, #156, #566, #676, #944, #1035, #1057, #1068) and none on $g_\kappa(n)$.
    - `gh api -X GET search/issues` for `'Erdos 710 f_0'`, `'repo:1337isnot1337/solved-conjectures 710'`, `'Howe Huffman 710'`, `'f_0 Pomerance'`: only `google-deepmind/formal-conjectures#8427` (marking #710 solved via HHKK) and unrelated repos; nothing on $g_\kappa(n)$ lower bounds.
    - `python3 -I ops/dcs.py 'descriptions.description:"distinct multiples"' 'descriptions.description:"Erdős Problem 710"' 'creators.name:Turturean' 'creators.name:Bitmatico'` and `'descriptions.description:"0.513417"' 'descriptions.description:"Erdős and Pomerance"' 'creators.name:"Howe, Will"'`:
      - `0.513417`: 0 hits.
      - `Erdős and Pomerance`: 14 hits (only Bitmatico `25701578` and `25701341` on #710, plus Tolbert `18749474`).
      - Checked branches of `Ghuffy1/erdos710-lean` and `jaredwilder/erdos710-descent-and-1044`: both have only `main`.
    - Checked Bitmatico's Zenodo `25701578` `PROOF.md` and `paper.md` directly: confirms they proved only the upper bound Theorem A and explicitly left the lower bound and existence of the limit open.

## 3. Mathematical Development and Dead Ends

1. **Dead end 1 — unweighted smooth Hall obstruction**: Trying $S = \{i \in A_\kappa(n) : i > n/u\}$ with $u = (\kappa/c)\sqrt{L}$ gives $|S| \sim (1 - (1+\kappa)^{-1/2})\Psi(n, \kappa L)$ and $|N(S)| \le ((1+\kappa)^{1/2} - 1)\Psi(n, \kappa L)$, which fails by a factor $\sqrt{1+\kappa} > 1$ because natural $\kappa L$-smooth integers have uniform prime-exponent density $1/\kappa$ rather than the extremal profile $m^*(v) = \frac{1}{2}((\lambda v)^{-1/2} - 1)$.
2. **Dead end 2 — naive restriction of HHKK's weight**: Setting $y = \beta L < \kappa L$ in HHKK's weight $b_y(p)$ automatically restricts support to $A_\kappa(n)$ and gives $\mathbb{E}[U] \sim (\beta/2) L < L$, but wastes $(1 - \kappa/2)L$ of the logarithmic budget, yielding only $c < \sqrt{\kappa}/e$ ($0.3679$ at $\kappa = 1$ vs $e^{-2/3} = 0.513417$).
3. **Dead end 3 — decoupling $y = \gamma L > \kappa L$ with unmodified profiles $\Phi_1, H_1$**: Truncating $\rho_{y,z}$ at $p \le z = \kappa L$ with $\gamma \in (\kappa, (2+\kappa)^2/(4\kappa))$ and source cutoff $i > T/z$ ensures every divisibility quotient $q = m/i < z < y$ escapes the prime truncation and gives $\mathbb{E}[U] \sim (\sqrt{\gamma\kappa} - \kappa/2)L < L$. However, using HHKK's unmodified profiles $u(t)e^{u(t)-1} = t$, $v(r)e^{1-v(r)} = r$ on $t \in [0, \kappa/\gamma]$ gives profile loss $\frac{1}{2} + w_0 + w_0^2/2$ where $w_0 e^{w_0-1} = \kappa/\gamma$, yielding only $c \approx 0.5113$ at $\kappa = 1$ (0.4% below $e^{-2/3}$).
4. **Resolution — $\eta$-deformed profiles**: Observing that $t = T/(yi) \in [0, \eta^2]$ with $\eta = \sqrt{\kappa/\gamma} \in (0, 1)$, we replace the profiles by $u_\eta(t) e^{u_\eta(t)-\eta} = t/\eta$ and $v_\eta(r) e^{\eta-v_\eta(r)} = \eta r$. Their product still equals $r t$ identically, so the $(1-d)e^d \le 1$ proof goes through unchanged, while the exact losses evaluate to $\eta + \eta^2/2$ and $\eta - \eta^2/2$, summing to **exactly $2\eta$**! Letting $\gamma \uparrow (2+\kappa)^2/(4\kappa)$ gives $2\eta \downarrow 4\kappa/(2+\kappa)$, matching $c_\kappa = \sqrt{\kappa}\, e^{-2\kappa/(2+\kappa)}$ to every decimal place.

## 4. Verification Notes and Doubts Checked

- Checked $\kappa = 2$: at $\kappa = 2$, $(2+\kappa)^2/(4\kappa) = 2 = \kappa$, so Case 1 requires $0 < \kappa < 2$; Case 2 ($\kappa \ge 2$ and $g(n)$) follows immediately from Case 1 by monotonicity $g(n) \ge g_\kappa(n) \ge g_{\kappa'}(n)$ as $\kappa' \uparrow 2$.
- Checked edge case $i = T/z$: using strict inequality $i > T/z$ ($n e^{-b} < i \le n$) guarantees $q = m/i < z$ strictly and $t = T/(yi) < \eta^2$ strictly, matching $F_{y,z}(n) - F_{y,z}(n e^s) = \sum_{n e^s < i \le n} \rho_{y,z}(i)$ with zero off-by-one ambiguity.
- Checked $\Psi(t)$ constant term in Lemma 5(2): writing $t = A(N+\tau)$ with $\tau = \{t/A\} \in [0, 1)$ confirms the $\tau N$ terms cancel identically between the exact sum and $\frac{t^2}{2AD} + \frac{A+D}{2AD}t$.
- Checked Lemma 8 layer-cake transfer: proved directly via Fubini's theorem on a bounded rectangle without Riemann–Stieltjes subtleties, and independently verified to $< 10^{-12}$ on atomic step functions in `verify_independent.py`.
- Both `verify_all.py` and `verify_independent.py` run cleanly in ~1.5 s total under `sh run_all.sh` using only Python 3 stdlib, with zero `assert` statements and both positive and negative controls.
