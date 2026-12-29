**Repository:** https://github.com/palmentropyc/erdos-710

### Statement
Let $g(n)$ be the least integer $T \ge n$ such that $(n, T]$ contains distinct $a_1, \dots, a_n$ with $i \mid a_i$ ($1 \le i \le n$); Problem #710's open-interval function is $f(n) = g(n) - n + 1$. For $\kappa > 0$, let $A_\kappa(n) = \{1 \le i \le n : \text{every prime } p \mid i \text{ has } p \le \kappa \log n\}$ and let $g_\kappa(n)$ be the least $T \ge n$ admitting an injection $a : A_\kappa(n) \to (n, T]$ with $i \mid a(i)$. Erdős and Pomerance (1980, p. 160) defined $f_0(n) := g_1(n)$ and asked whether $f_0(n) = g(n)$ for all sufficiently large $n$, or for almost all $n$.

### Known
Erdős Problem #710 asks for an asymptotic formula for $f(n)$. It remains listed as open in Formal Conjectures, while $f(n) \sim (\sqrt{2}/e)\, n\sqrt{\log n}$ has been announced by D. Turturean (Sep 2026) and formalized in Lean 4 in an unrefereed manuscript by W. Howe, G. Huffman, J. Kohlmeyer, and L. Kruer (`hexagon:2611.00754v1`, Nov 2026). On 28 Dec 2026, Bitmatico (`n6w7b8`, Zenodo `10.5281/zenodo.25701578`) proved unconditionally that for every $0 < \kappa \le 2$,
$$\limsup_{n\to\infty} \frac{g_\kappa(n)}{n\sqrt{\log n}} \le c_\kappa := \sqrt{\kappa}\, \exp\!\left(-\frac{2\kappa}{2+\kappa}\right)$$
($c_1 = e^{-2/3} = 0.513417\dots$, $c_2 = \sqrt{2}/e = 0.520260\dots$). Bitmatico did not claim $c_\kappa$ is the true constant or that the limit exists, and stated their negative answer to Erdős and Pomerance's $f_0$ question only conditionally on the unverified lower bound $\liminf g(n)/(n\sqrt{\log n}) \ge \sqrt{2}/e$ of Howe–Huffman–Kohlmeyer–Kruer.

### Result
We prove by hand, completely self-containedly (Theorem 1), the matching lower bound for every $\kappa > 0$:
$$\liminf_{n\to\infty} \frac{g_\kappa(n)}{n\sqrt{\log n}} \ge \begin{cases} c_\kappa = \sqrt{\kappa}\, \exp\!\left(-\dfrac{2\kappa}{2+\kappa}\right), & 0 < \kappa \le 2, \\[6pt] \dfrac{\sqrt{2}}{e}, & \kappa > 2. \end{cases}$$
Consequences (combining Theorem 1 with Bitmatico's verified unconditional upper bound `n6w7b8`, Theorem A):
1. **Exact asymptotic (Theorem 2).** For every $0 < \kappa \le 2$, $\lim_{n\to\infty} g_\kappa(n)/(n\sqrt{\log n}) = c_\kappa$. In particular, $f_0(n) = g_1(n) = (e^{-2/3} + o(1)) n\sqrt{\log n}$ and $g_2(n) = (\sqrt{2}/e + o(1)) n\sqrt{\log n}$.
2. **Unconditional resolution of Erdős–Pomerance's 1980 question (Theorem 3).** Letting $\kappa' \uparrow 2$ in Theorem 1 yields a self-contained proof of $\liminf g(n)/(n\sqrt{\log n}) \ge \sqrt{2}/e$ (and likewise for $f(n) = g(n) - n + 1$). Combined with Bitmatico's upper bound for $0 < \kappa < 2$ ($c_\kappa < \sqrt{2}/e$), this proves unconditionally that $g_\kappa(n) < g(n)$ for all sufficiently large $n$ and $\limsup g_\kappa(n)/g(n) \le \frac{e}{\sqrt{2}} c_\kappa < 1$. In particular, $f_0(n) < g(n)$ for all large $n$, so $\{n \ge 3 : f_0(n) = g(n)\}$ is finite, answering both parts of Erdős and Pomerance's question negatively without any unverified external dependency.
3. **Phase transition at $\kappa = 2$ (base $\beta = \sqrt{e}$).** For prime cutoff $\log_\beta n$ ($\kappa = 1/\log\beta$), $f_{0,\beta}(n) < g(n)$ eventually whenever $\beta > \sqrt{e}$ (including natural and base-2 logs), while $\liminf f_{0,\beta}(n)/(n\sqrt{\log n}) \ge \sqrt{2}/e$ for $1 < \beta \le \sqrt{e}$ (exact limit $\sqrt{2}/e$ at $\beta = \sqrt{e}$).

### Method
Restricting the weight of Turturean / Howe–Huffman–Kohlmeyer–Kruer to primes $p \le y < \kappa \log n$ gives only $(\sqrt{\kappa}/e)\, n\sqrt{\log n}$ ($e^{-1} \approx 0.3679$ at $\kappa = 1$). For $0 < \kappa < 2$, we decouple the weight scale $y = \gamma \log n$ from the smoothness cutoff $z = \kappa \log n$ with $\gamma \in (\kappa, (2+\kappa)^2/(4\kappa))$, define a truncated completely multiplicative weight $\rho_{y,z}$ supported on $z$-smooth integers with prime weights $(1-\sqrt{p/y})/(1+\sqrt{p/y})$ for $3 < p \le z$, and truncate sources to $i > T/z$ so every quotient $q = m/i < z < y$ escapes the truncation. We pair this with $\eta$-deformed profiles $u_\eta(t) e^{u_\eta(t)-\eta} = t/\eta$ ($t \in [0, \eta^2]$) and $v_\eta(r) e^{\eta - v_\eta(r)} = \eta r$ ($r \in [0, 1]$), where $\eta = \sqrt{\kappa/\gamma} \in (0, 1)$. Their product satisfies $u_\eta v_\eta e^{u_\eta - v_\eta} = rt$, preserving the $(1-d)e^d \le 1$ edge inequality, while their exact profile losses $\eta + \eta^2/2$ and $\eta - \eta^2/2$ sum to $2\eta$. Letting $\gamma \uparrow (2+\kappa)^2/(4\kappa)$ gives $2\eta \downarrow 4\kappa/(2+\kappa)$ and constant $c_\kappa$; letting $\kappa' \uparrow 2$ by monotonicity handles $\kappa \ge 2$ and $g(n)$.

### How to check
All theorems are proved by hand in `PROOF.md` (using only the Prime Number Theorem, irrationality of $\log 2/\log 3$, and elementary analysis). `sh run_all.sh` runs two independent pure-Python stdlib scripts (`verify_all.py`, `verify_independent.py`; zero `assert` statements; positive and negative controls) in ~1.5 s.

### What is not ours
- The weighted-obstruction method, $2^a 3^b$ lattice convolution, and $(1-d)e^d \le 1$ profile device for $f(n)$ are due to Turturean (2026) and Howe–Huffman–Kohlmeyer–Kruer (2026).
- The upper bound $\limsup g_\kappa(n)/(n\sqrt{\log n}) \le c_\kappa$ ($0 < \kappa \le 2$) used in Theorems 2–3 is Bitmatico's verified Theorem A (Zenodo `10.5281/zenodo.25701578`, `n6w7b8`).
- We do not re-prove the upper bound for $f(n)$.

### Status
Partial result on Erdős Problem #710: proves the exact asymptotic of $g_\kappa(n)$ for all $0 < \kappa \le 2$ ($f_0(n) \sim e^{-2/3} n\sqrt{\log n}$) and unconditionally resolves Erdős and Pomerance's 1980 $f_0$ vs $f$ question (with Bitmatico's Theorem A). Drafted with Google Gemini in Antigravity at Daniel Seijo's request and verified with Python scripts; not reviewed by a human mathematician.
