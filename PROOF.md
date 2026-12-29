# Exact Asymptotics for the Smooth-Divisor Variant of Erdős Problem #710 and Unconditional Resolution of the Erdős–Pomerance $f_0$ Question

**Status and scope.** Problem #710 asks for an asymptotic formula for $f(n)$ (matching all integers $1, \dots, n$ to distinct multiples in $(n, n+f(n))$). An asymptotic formula $f(n) \sim (\sqrt{2}/e)\, n\sqrt{\log n}$ has been announced by David Turturean (September 2026) and formalized in Lean 4 in an unrefereed manuscript by Howe, Huffman, Kohlmeyer, and Kruer [HHKK, November 2026]. This paper does **not** re-prove the upper bound for the full function $f(n)$; it establishes a **completely self-contained matching lower bound** for the entire smooth-divisor family $g_\kappa(n)$ ($\kappa > 0$) introduced by Erdős and Pomerance [EP, 1980, p. 160] and generalized by Bitmatico [Bit26, December 2026].

Combining our Theorem 1 (lower bound for every $\kappa > 0$) with Bitmatico's verified unconditional upper bound [Bit26, Theorem A] for $0 < \kappa \le 2$:
1. We determine the **exact asymptotic formula** $g_\kappa(n) = (c_\kappa + o(1)) n\sqrt{\log n}$ for every $0 < \kappa \le 2$, where $c_\kappa = \sqrt{\kappa}\, e^{-2\kappa/(2+\kappa)}$ — answering in the affirmative the existence and exact value of the limit left open in [Bit26, §12 Remark 1]. In particular, for Erdős and Pomerance's original function $f_0(n) = g_1(n)$,
   $$f_0(n) = \left(e^{-2/3} + o(1)\right) n\sqrt{\log n} \qquad (e^{-2/3} = 0.5134171190\dots),$$
   and at the critical threshold $\kappa = 2$,
   $$g_2(n) = \left(\frac{\sqrt{2}}{e} + o(1)\right) n\sqrt{\log n} \qquad (\sqrt{2}/e = 0.5202600950\dots).$$
2. Taking $\kappa' \uparrow 2$ in Theorem 1 yields a completely self-contained proof of $\liminf_{n\to\infty} g(n)/(n\sqrt{\log n}) \ge \sqrt{2}/e$ (and likewise for $f(n) = g(n)-n+1$). Combined with Bitmatico's verified unconditional upper bound [Bit26, Theorem A] for $0 < \kappa < 2$, this removes the unverified external dependency from [Bit26, Corollary C] and **unconditionally** resolves Erdős and Pomerance's 1980 question: $f_0(n) < g(n)$ (equivalently $f_{0,\mathrm{open}}(n) < f_{\mathrm{open}}(n)$) for all sufficiently large $n$, so $\{n \ge 3 : f_0(n) = g(n)\}$ is finite (both alternatives of their question have a negative answer).
3. We establish a sharp phase transition at $\kappa = 2$ (equivalently logarithm base $\beta = \sqrt{e}$): $g_\kappa(n) < g(n)$ eventually for every $0 < \kappa < 2$, whereas for every $\kappa \ge 2$ we have $\liminf_{n\to\infty} g_\kappa(n)/(n\sqrt{\log n}) \ge \sqrt{2}/e$.

**Attribution.** The weighted-obstruction method, the $2^a 3^b$ lattice convolution with geometric random variables, and the $(1-d)e^d \le 1$ profile-inequality device for the full function $f(n)$ are due to Turturean (2026) and [HHKK, §§2–6]. Simply restricting the weight of [HHKK] to primes $p \le y$ with $y < \kappa \log n$ yields only the strictly weaker lower bound $(\sqrt{\kappa}/e)\, n\sqrt{\log n}$ (e.g., $e^{-1} \approx 0.3679$ at $\kappa = 1$, well below $e^{-2/3} \approx 0.5134$). What is new here is:
- decoupling the weight scale $y = \gamma \log n$ from the smoothness cutoff $z = \kappa \log n$ by taking $\gamma \in (\kappa, (2+\kappa)^2/(4\kappa))$ strictly above $\kappa$ (for $0 < \kappa < 2$), truncating the completely multiplicative weight $\rho_{y,z}$ at $p \le z$, and truncating the source support to $i > T/z$ so that every divisibility quotient $q = m/i < z < y$ avoids the prime truncation;
- introducing the $\eta$-deformed inverse-exponential profiles $u_\eta(t) e^{u_\eta(t)-\eta} = t/\eta$ ($t \in [0, \eta^2]$) and $v_\eta(r) e^{\eta - v_\eta(r)} = \eta r$ ($r \in [0, 1]$) with $\eta = \sqrt{\kappa/\gamma} \in (0, 1)$, whose exact profile losses $\eta + \eta^2/2$ and $\eta - \eta^2/2$ sum to exactly $2\eta$ (cancelling the quadratic $\pm \eta^2/2$ terms identically) and achieve the sharp constant $c_\kappa = \sqrt{\kappa}\, e^{-2\kappa/(2+\kappa)}$ as $\gamma \uparrow (2+\kappa)^2/(4\kappa)$.

All claims in Theorems 1–3 are **proved by hand**; the accompanying Python scripts provide independent numerical and finite-instance checks of the lemmas and inequalities, and are not used as part of the proofs.

---

## §1. Notation, Definitions, and Main Results

Throughout, $\log$ denotes the natural logarithm, $p$ denotes a prime, $\nu_p(m)$ is the exponent of $p$ in the prime factorization of $m \ge 1$, and $\vartheta(x) = \sum_{p \le x} \log p$ is Chebyshev's first function. For $n \ge 3$ put $L = \log n > 1$ and $S = n\sqrt{L}$.

For a finite set $A \subseteq \{1, \dots, n\}$ and an integer $T \ge n$, an *$A$-matching into $(n, T]$* is an injective map $a : A \to (n, T] \cap \mathbb{Z}$ such that $i \mid a(i)$ for every $i \in A$. For any $\kappa > 0$ define:
$$A_\kappa(n) := \{ 1 \le i \le n : \text{every prime } p \mid i \text{ satisfies } p \le \kappa \log n \} \qquad (1 \in A_\kappa(n)),$$
$$g_\kappa(n) := \min \{ T \ge n : \text{there exists an } A_\kappa(n)\text{-matching into } (n, T] \},$$
$$g(n) := \min \{ T \ge n : \text{there exists a } \{1, \dots, n\}\text{-matching into } (n, T] \}.$$
Both minima exist for every $n \ge 3$ because $a(i) = (n+1)i$ gives a matching into $(n, n(n+1)]$.

**Convention dictionary.**
- In Erdős and Pomerance [EP], $f_{\mathrm{EP}}(n) = g(n)$ (p. 147, half-open interval $(n, g(n)]$) and $f_0(n) = g_1(n)$ (p. 160). They ask: *"Is it true that $f_0(n) = f(n)$ for all sufficiently large $n$, or for almost all $n$?"*
- In Problem #710, Formal Conjectures (`ErdosProblems/710.lean`), and [HHKK], $f_{\mathrm{open}}(n)$ is the least $h$ such that the open interval $(n, n+h)$ contains distinct multiples $a_1, \dots, a_n$ with $i \mid a_i$. For every $n \ge 1$, the integers in $(n, T]$ are precisely those in $(n, n + (T - n + 1))$, so
  $$f_{\mathrm{open}}(n) = g(n) - n + 1.$$
  Likewise $f_{0,\mathrm{open}}(n) = g_1(n) - n + 1$. Since $(n-1)/(n\sqrt{\log n}) \to 0$, both conventions have identical leading asymptotics on the scale $n\sqrt{\log n}$, and $g_\kappa(n) < g(n)$ is equivalent to $f_{\kappa,\mathrm{open}}(n) < f_{\mathrm{open}}(n)$.

**Monotonicity.** If $0 < \kappa_1 \le \kappa_2$, then $A_{\kappa_1}(n) \subseteq A_{\kappa_2}(n) \subseteq \{1, \dots, n\}$, so any $\{1,\dots,n\}$-matching restricts to an $A_{\kappa_2}(n)$-matching and any $A_{\kappa_2}(n)$-matching restricts to an $A_{\kappa_1}(n)$-matching. Hence for every $n \ge 3$,
$$g_{\kappa_1}(n) \le g_{\kappa_2}(n) \le g(n).$$

For $0 < \kappa \le 2$, define
$$c_\kappa := \sqrt{\kappa}\, \exp\!\left(-\frac{2\kappa}{2+\kappa}\right), \qquad c_* := c_2 = \frac{\sqrt{2}}{e}.$$
In particular $c_1 = e^{-2/3} = 0.5134171190\dots$ and $c_2 = \sqrt{2}/e = 0.5202600950\dots$.

### Theorem 1 (Matching Lower Bound for All $\kappa > 0$; proved self-containedly in §§2–7)
For every real $\kappa > 0$,
$$\liminf_{n \to \infty} \frac{g_\kappa(n)}{n\sqrt{\log n}} \ge \begin{cases} c_\kappa = \sqrt{\kappa}\, \exp\!\left(-\dfrac{2\kappa}{2+\kappa}\right), & 0 < \kappa \le 2, \\[10pt] \dfrac{\sqrt{2}}{e}, & \kappa > 2. \end{cases}$$
Consequently, since $g(n) \ge g_2(n)$ and $f_{\mathrm{open}}(n) = g(n) - n + 1$,
$$\liminf_{n \to \infty} \frac{g(n)}{n\sqrt{\log n}} = \liminf_{n \to \infty} \frac{f_{\mathrm{open}}(n)}{n\sqrt{\log n}} \ge \frac{\sqrt{2}}{e}.$$

### Theorem 2 (Exact Asymptotic of $g_\kappa(n)$ and $f_0(n)$ for $0 < \kappa \le 2$)
Combining Theorem 1 with the unconditional upper bound $\limsup_{n\to\infty} g_\kappa(n)/(n\sqrt{\log n}) \le c_\kappa$ for $0 < \kappa \le 2$ proved in [Bit26, Theorem A], for every $0 < \kappa \le 2$ the limit exists and equals
$$\lim_{n \to \infty} \frac{g_\kappa(n)}{n\sqrt{\log n}} = \sqrt{\kappa}\, \exp\!\left(-\frac{2\kappa}{2+\kappa}\right).$$
In particular, for Erdős and Pomerance's $f_0(n) = g_1(n)$ and at the critical threshold $\kappa = 2$:
$$\lim_{n \to \infty} \frac{f_0(n)}{n\sqrt{\log n}} = e^{-2/3}, \qquad \lim_{n \to \infty} \frac{g_2(n)}{n\sqrt{\log n}} = \frac{\sqrt{2}}{e}.$$

### Theorem 3 (Unconditional Separation, Negative Answer to Erdős–Pomerance, and Phase Transition at $\kappa = 2$)
Combining Theorem 1 with [Bit26, Theorem A] (and without invoking any external unverified lower-bound manuscript):
1. The function $\kappa \mapsto c_\kappa$ is strictly increasing on $(0, 2]$, with $c_\kappa < c_2 = \sqrt{2}/e$ for every $0 < \kappa < 2$.
2. For every $0 < \kappa < 2$, $g_\kappa(n) < g(n)$ for all sufficiently large $n$, and
   $$\limsup_{n \to \infty} \frac{g_\kappa(n)}{g(n)} \le \frac{e}{\sqrt{2}}\, c_\kappa < 1.$$
3. In particular ($\kappa = 1$), $f_0(n) < g(n)$ (equivalently $f_{0,\mathrm{open}}(n) < f_{\mathrm{open}}(n)$) for all sufficiently large $n$, so $\{n \ge 3 : f_0(n) = g(n)\}$ is finite. Both parts of Erdős and Pomerance's 1980 question have a negative answer.
4. **General logarithm base $\beta > 1$.** Let $f_{0,\beta}(n) := g_{1/\log\beta}(n)$ be the smooth-divisor minimum with prime cutoff $\log_\beta n = (\log\beta)^{-1} \log n$. There is a sharp phase transition at $\beta = \sqrt{e} = 1.648721\dots$:
   - For every $\beta > \sqrt{e}$ (including $\beta = e$ and $\beta = 2$, where $\kappa = 1/\log 2 = 1.442695\dots$ and $c_{1/\log 2} = 0.519513\dots < 0.520260\dots$), $\lim_{n\to\infty} f_{0,\beta}(n)/(n\sqrt{\log n}) = c_{1/\log\beta} < \sqrt{2}/e$, and $f_{0,\beta}(n) < g(n)$ for all sufficiently large $n$.
   - For every $1 < \beta \le \sqrt{e}$, $\liminf_{n\to\infty} f_{0,\beta}(n)/(n\sqrt{\log n}) \ge \sqrt{2}/e$ (and at $\beta = \sqrt{e}$, $f_{0,\sqrt{e}}(n) = g_2(n) \sim (\sqrt{2}/e)\, n\sqrt{\log n}$ unconditionally).

---

## §2. Weighted Obstruction and Truncated Multiplicative Weights

### Lemma 1 (Weighted obstruction)
Let $A \subseteq \{1, \dots, n\}$ and let $T \ge n$ be an integer. Suppose $U_i \ge 0$ for $i \in A$ and $V_m \ge 0$ for $n < m \le T$ satisfy $U_i \le V_m$ whenever $i \in A$, $n < m \le T$, and $i \mid m$. If there exists an $A$-matching into $(n, T]$, then
$$\sum_{i \in A} U_i \le \sum_{n < m \le T} V_m.$$

*Proof.* Let $a : A \to (n, T] \cap \mathbb{Z}$ be an $A$-matching. Since $i \mid a(i)$ for each $i \in A$, we have $U_i \le V_{a(i)}$. Summing over $i \in A$ and using injectivity of $a$ together with $V_m \ge 0$ gives $\sum_{i \in A} U_i \le \sum_{i \in A} V_{a(i)} \le \sum_{n < m \le T} V_m$. $\square$

### Lemma 2 (Truncated multiplicative weight and quotient lower bound)
Fix real numbers $0 < z < y$. Define $b_{y,z}(p)$ on primes $p$ by
$$b_{y,z}(p) := \begin{cases} 1, & p \in \{2, 3\}, \\[4pt] \dfrac{1 - \sqrt{p/y}}{1 + \sqrt{p/y}}, & 3 < p \le z, \\[8pt] 0, & p > z, \end{cases}$$
and extend completely multiplicatively to all integers $m \ge 1$:
$$\rho_{y,z}(m) := \prod_{p^a \,\|\, m} b_{y,z}(p)^a, \qquad \rho_{y,z}(1) := 1.$$
Then:
1. $0 \le \rho_{y,z}(m) \le 1$ for all $m \ge 1$, and $\rho_{y,z}(m) = 0$ whenever $m$ has a prime divisor $p > z$.
2. For every integer $1 \le q \le z$,
   $$\rho_{y,z}(q) \ge \frac{1 - \sqrt{q/y}}{1 + \sqrt{q/y}}.$$

*Proof.* Part (1) is immediate because $0 < \sqrt{p/y} \le \sqrt{z/y} < 1$ for all $3 < p \le z$, so $b_{y,z}(p) \in (0, 1)$ on $(3, z]$ and $b_{y,z}(p) = 0$ for $p > z$.

For part (2), let $h(t) := (1-t)/(1+t)$ for $t \ge 0$. For all $a, b \ge 0$, expanding both products in the numerator gives
$$(1-a)(1-b)(1+a+b) - (1-a-b)(1+a)(1+b) = \big(1 - (a+b)^2 + ab + ab(a+b)\big) - \big(1 - (a+b)^2 + ab - ab(a+b)\big) = 2ab(a+b) \ge 0,$$
and since $(1+a)(1+b)(1+a+b) > 0$, it follows that
$$h(a + b) \le h(a)\, h(b) \qquad (\forall\, a, b \ge 0).$$
Now let $1 \le q \le z$, and let $p_1, \dots, p_r$ list with multiplicity all prime factors of $q$ exceeding $3$. Since every $p_j$ divides $q \le z$, we have $3 < p_j \le z < y$, so $b_{y,z}(p_j) = h(t_j)$ where $t_j := \sqrt{p_j/y} \in (0, 1)$.
- If $r = 0$, then $\rho_{y,z}(q) = 1 \ge h(\sqrt{q/y})$ because $\sqrt{q/y} > 0$.
- If $r \ge 1$, every $p_j \ge 5$ satisfies $\sqrt{p_j} > 2$. Since $x + w \le xw$ for all real $x, w \ge 2$ (as $xw - x - w = (x-1)(w-1) - 1 \ge 0$), induction on $r \ge 1$ gives
  $$\sum_{j=1}^r \sqrt{p_j} \le \prod_{j=1}^r \sqrt{p_j} \le \sqrt{q}.$$
  Dividing by $\sqrt{y}$ gives $\sum_{j=1}^r t_j \le \sqrt{q/y} \le \sqrt{z/y} < 1$. Since $h$ is strictly decreasing on $[0, 1]$ ($h'(t) = -2/(1+t)^2 < 0$), induction on $r$ using $h(a+b) \le h(a)h(b)$ yields
  $$\rho_{y,z}(q) = \prod_{j=1}^r h(t_j) \ge h\!\left(\sum_{j=1}^r t_j\right) \ge h\!\left(\sqrt{q/y}\right) = \frac{1 - \sqrt{q/y}}{1 + \sqrt{q/y}}. \qquad \square$$

---

## §3. The $\eta$-Deformed Inverse-Exponential Profiles and Edge Verification

### Lemma 3 ($\eta$-deformed profiles, edge inequality, and exact integrals)
Fix $\eta \in (0, 1]$.
1. The map $\phi_\eta(x) := x e^{x - \eta}$ is strictly increasing on $[0, \eta]$ with $\phi_\eta(0) = 0$ and $\phi_\eta(\eta) = \eta$. Thus for each $t \in [0, \eta^2]$ there is a unique $u_\eta(t) \in [0, \eta]$ solving
   $$u_\eta(t)\, e^{u_\eta(t) - \eta} = \frac{t}{\eta}.$$
   The function $u_\eta : [0, \eta^2] \to [0, \eta]$ is continuous and strictly increasing, with $u_\eta(0) = 0$ and $u_\eta(\eta^2) = \eta$.
2. The map $\psi_\eta(z) := z e^{\eta - z}$ has derivative $(1 - z)e^{\eta - z} > 0$ on $[0, \eta)$ (as $\eta \le 1$), so it is strictly increasing on $[0, \eta]$ with $\psi_\eta(0) = 0$ and $\psi_\eta(\eta) = \eta$. Thus for each $r \in [0, 1]$ there is a unique $v_\eta(r) \in [0, \eta]$ solving
   $$v_\eta(r)\, e^{\eta - v_\eta(r)} = \eta r.$$
   The function $v_\eta : [0, 1] \to [0, \eta]$ is continuous and strictly increasing, with $v_\eta(0) = 0$ and $v_\eta(1) = \eta$.
3. Define $\Phi_\eta(t) := 1 - u_\eta(t)$ on $[0, \eta^2]$ and $H_\eta(r) := 1 + v_\eta(r)$ on $[0, 1]$. Then for all $t \in [0, \eta^2]$ and $r \in [0, 1]$,
   $$\Phi_\eta(t) \le H_\eta(r)\, \frac{1 - \sqrt{r t}}{1 + \sqrt{r t}}.$$
4. For every $b > 0$ and $a > 0$, putting $w_1 := u_\eta(\eta^2 e^{-b}) \in (0, \eta)$ and $w_2 := v_\eta(e^{-a}) \in (0, \eta)$,
   $$\int_0^b u_\eta(\eta^2 e^{-s})\, ds = \left(\eta + \frac{\eta^2}{2}\right) - \left(w_1 + \frac{w_1^2}{2}\right) \le \eta + \frac{\eta^2}{2},$$
   $$\int_0^a v_\eta(e^{-s})\, ds = \left(\eta - \frac{\eta^2}{2}\right) - \left(w_2 - \frac{w_2^2}{2}\right) \le \eta - \frac{\eta^2}{2}.$$

*Proof.* Parts (1) and (2) follow immediately from $\phi_\eta'(x) = (1+x)e^{x-\eta} > 0$, $\psi_\eta'(z) = (1-z)e^{\eta-z} > 0$ on $[0, \eta)$, and the intermediate value theorem for strictly monotone continuous functions on compact intervals.

For part (3): if $t = 0$, then $\Phi_\eta(0) = 1 \le 1 + v_\eta(r) = H_\eta(r)$; if $r = 0$, then $\Phi_\eta(t) = 1 - u_\eta(t) \le 1 = H_\eta(0)$. Suppose now $t \in (0, \eta^2]$ and $r \in (0, 1]$, and put $x = u_\eta(t) \in (0, \eta]$, $z = v_\eta(r) \in (0, \eta]$. Multiplying the defining equations gives
$$x z\, e^{x - z} = \frac{t}{\eta} \cdot (\eta r) = r t, \qquad \text{hence } \sqrt{r t} = \sqrt{x z}\, e^{(x - z)/2}.$$
The elementary inequality $1 - d \le e^{-d}$ (valid for all $d \in \mathbb{R}$) applied to $d = (x - z)/2$ yields
$$\left(1 - \frac{x - z}{2}\right) e^{(x - z)/2} \le 1 \implies (2 + z - x)\, e^{(x - z)/2} \le 2.$$
Multiplying by $\sqrt{x z} > 0$ and applying AM–GM ($2\sqrt{x z} \le x + z$) gives
$$(2 + z - x)\sqrt{r t} = (2 + z - x)\sqrt{x z}\, e^{(x - z)/2} \le 2\sqrt{x z} \le x + z.$$
Rearranging yields
$$(1 - x)(1 + \sqrt{r t}) - (1 + z)(1 - \sqrt{r t}) = (2 + z - x)\sqrt{r t} - (x + z) \le 0,$$
and dividing by $1 + \sqrt{r t} > 0$ gives $\Phi_\eta(t) \le H_\eta(r)\,(1 - \sqrt{r t})/(1 + \sqrt{r t})$.

For part (4), first consider $w = u_\eta(\eta^2 e^{-s})$ for $s \in [0, b]$. Taking logarithms in $w e^{w-\eta} = \eta e^{-s}$ yields $s(w) = \log\eta + \eta - w - \log w$, which is $C^1$ and strictly decreasing on $[w_1, \eta]$ with $s(\eta) = 0$, $s(w_1) = b$, and $s'(w) = -1 - 1/w$. Changing variables $s = s(w)$ gives
$$\int_0^b u_\eta(\eta^2 e^{-s})\, ds = \int_{\eta}^{w_1} w\left(-1 - \frac{1}{w}\right) dw = \int_{w_1}^{\eta} (w + 1)\, dw = \left(\eta + \frac{\eta^2}{2}\right) - \left(w_1 + \frac{w_1^2}{2}\right) \le \eta + \frac{\eta^2}{2},$$
since $w_1 > 0$. Next consider $w = v_\eta(e^{-s})$ for $s \in [0, a]$. Taking logarithms in $w e^{\eta-w} = \eta e^{-s}$ yields $s(w) = \log\eta - \eta + w - \log w$, which is $C^1$ and strictly decreasing on $[w_2, \eta]$ (as $s \in C^1([w_2, \eta])$ with $s'(w) = 1 - 1/w < 0$ on $[w_2, \eta)$ and $s'(1) = 0$ if $\eta = 1$) with $s(\eta) = 0$ and $s(w_2) = a$. Changing variables $s = s(w)$ gives
$$\int_0^a v_\eta(e^{-s})\, ds = \int_{\eta}^{w_2} w\left(1 - \frac{1}{w}\right) dw = \int_{w_2}^{\eta} (1 - w)\, dw = \left(\eta - \frac{\eta^2}{2}\right) - \left(w_2 - \frac{w_2^2}{2}\right) \le \eta - \frac{\eta^2}{2},$$
since $0 < w_2 < \eta \le 1$ implies $w_2 - w_2^2/2 = w_2(1 - w_2/2) > 0$. $\square$

### Lemma 4 (Verification of the edge inequality on the smooth divisibility graph)
Let $n \ge 3$, $L = \log n$, $\kappa > 0$, $\gamma > \kappa$, $z = \kappa L$, $y = \gamma L$, and $\eta = \sqrt{\kappa/\gamma} = \sqrt{z/y} \in (0, 1)$. For any integer $T > n$, define
$$U_i := \rho_{y,z}(i)\, \Phi_\eta\!\left(\frac{T}{y i}\right) \mathbf{1}_{i > T/z} \quad (1 \le i \le n), \qquad V_m := \rho_{y,z}(m)\, H_\eta\!\left(\frac{m}{T}\right) \quad (n < m \le T).$$
Then:
1. $U_i \ge 0$ for all $1 \le i \le n$, $V_m \ge 0$ for all $n < m \le T$, and $U_i = 0$ for every $i \in \{1, \dots, n\} \setminus A_\kappa(n)$ (so $\sum_{i \in A_\kappa(n)} U_i = \sum_{i=1}^n U_i$).
2. Whenever $i \in A_\kappa(n)$, $n < m \le T$, and $i \mid m$, we have $U_i \le V_m$.

*Proof.* For (1): if $i > T/z$ then $T/(yi) < z/y = \eta^2$, so $\Phi_\eta(T/(yi)) \in (1-\eta, 1)$ is well-defined and positive; if $i \notin A_\kappa(n)$ then $i$ has a prime factor $p > \kappa L = z$, so $\rho_{y,z}(i) = 0$ by Lemma 2(1) and hence $U_i = 0$.

For (2): if $i \le T/z$, then $U_i = 0 \le V_m$. If $i > T/z$ and $i \mid m$ with $n < m \le T$, write $m = i q$ with $q \in \mathbb{Z}_{\ge 1}$. Then
$$1 \le q = \frac{m}{i} < \frac{T}{T/z} = z.$$
Setting $t := T/(yi) \in (0, \eta^2)$ and $r := m/T \in (0, 1]$, we have $r t = m/(yi) = q/y$. By Lemma 3(3) and Lemma 2(2) (which applies since $1 \le q < z$),
$$\Phi_\eta(t) \le H_\eta(r)\, \frac{1 - \sqrt{q/y}}{1 + \sqrt{q/y}} \le H_\eta(r)\, \rho_{y,z}(q).$$
Multiplying by $\rho_{y,z}(i) \ge 0$ and using complete multiplicativity $\rho_{y,z}(i)\rho_{y,z}(q) = \rho_{y,z}(m)$ yields $U_i \le V_m$. $\square$

---

## §4. Counting Powers of $2$ and $3$

Put $A = \log 2$, $D = \log 3$, and for $t \in \mathbb{R}$ define
$$\Psi(t) := \#\{(a, b) \in \mathbb{Z}_{\ge 0}^2 : A a + D b \le t\},$$
with $\Psi(t) = 0$ for $t < 0$.

### Lemma 5 (Lattice count of powers of $2$ and $3$)
1. For all $t \ge 0$, $0 \le \Psi(t) \le (1 + t/A)(1 + t/D)$.
2. As $t \to \infty$,
   $$\Psi(t) = \frac{t^2}{2AD} + \frac{A + D}{2AD}\, t + o(t).$$
3. For any fixed $0 < c_1 < c_2$ and $C > 0$, uniformly for $c_1 L \le t \le c_2 L$ and $|s| \le C \log L$,
   $$\Psi(t + s) - \Psi(t) = \frac{t s}{AD} + o(L) \qquad (L \to \infty).$$

*Proof.* (1) Every $(a, b) \in \mathbb{Z}_{\ge 0}^2$ with $Aa + Db \le t$ satisfies $0 \le a \le \lfloor t/A \rfloor$ and $0 \le b \le \lfloor t/D \rfloor$, giving at most $(1 + t/A)(1 + t/D)$ pairs.

(2) For $t \ge 0$, put $N = \lfloor t/A \rfloor$ and $\tau = \{t/A\} \in [0, 1)$, so $t = A(N + \tau)$. Summing over $a = 0, 1, \dots, N$ gives
$$\Psi(t) = \sum_{a=0}^{N} \left(\left\lfloor \frac{t - Aa}{D} \right\rfloor + 1\right) = (N+1)\left(\frac{t}{D} + 1\right) - \frac{A}{2D} N(N+1) - \sum_{a=0}^{N} \left\{\frac{t}{D} - a\frac{A}{D}\right\}.$$
We show that for $\alpha := -A/D$, as $N \to \infty$ we have
$$\frac{1}{N+1} \sum_{a=0}^N \{x_0 + a\alpha\} \longrightarrow \frac{1}{2} \qquad \text{uniformly in } x_0 \in \mathbb{R}.$$
First, $\alpha$ is irrational (if $A/D = p/q$ with $p, q \in \mathbb{Z}_{\ge 1}$, then $2^q = 3^p$, impossible by unique factorization). Thus for every integer $k \neq 0$, $e^{2\pi i k \alpha} \neq 1$, and the geometric series formula gives
$$\left|\frac{1}{N+1} \sum_{a=0}^N e^{2\pi i k (x_0 + a\alpha)}\right| = \frac{|e^{2\pi i k (N+1)\alpha} - 1|}{(N+1)|e^{2\pi i k \alpha} - 1|} \le \frac{2}{(N+1)|e^{2\pi i k \alpha} - 1|} \longrightarrow 0$$
uniformly in $x_0 \in \mathbb{R}$. By linearity, the same uniform convergence to $\int_0^1 P(x)\, dx$ holds for every trigonometric polynomial $P$, and hence by Weierstrass's trigonometric approximation theorem for every continuous $1$-periodic function $f : \mathbb{R} \to \mathbb{R}$. Given any $\varepsilon \in (0, 1/4)$, define continuous $1$-periodic functions $f_-, f_+ : \mathbb{R} \to [0, 1]$ on $[0, 1]$ by
$$f_-(x) = \begin{cases} x, & 0 \le x \le 1 - \varepsilon, \\ \frac{1-\varepsilon}{\varepsilon}(1 - x), & 1 - \varepsilon \le x \le 1, \end{cases} \qquad f_+(x) = \begin{cases} 1 - \frac{1-\varepsilon}{\varepsilon} x, & 0 \le x \le \varepsilon, \\ x, & \varepsilon \le x \le 1. \end{cases}$$
Then $f_-(x) \le \{x\} \le f_+(x)$ for all $x \in \mathbb{R}$, with $\int_0^1 f_- = (1-\varepsilon)/2$ and $\int_0^1 f_+ = (1+\varepsilon)/2$. Applying uniform convergence to $f_-$ and $f_+$ shows that for all sufficiently large $N$ and all $x_0 \in \mathbb{R}$, $\frac{1}{N+1}\sum_{a=0}^N \{x_0 + a\alpha\} \in [\frac{1}{2}-\varepsilon, \frac{1}{2}+\varepsilon]$.

Thus the fractional-part sum equals $\frac{N+1}{2} + o(N) = \frac{N+1}{2} + o(t)$. Substituting $t = A(N+\tau)$ into the main terms yields
$$(N+1)\left(\frac{A(N+\tau)}{D} + 1\right) - \frac{A}{2D}N(N+1) - \frac{N+1}{2} = \frac{A}{2D}N^2 + \left(\frac{A(\tau + \frac{1}{2})}{D} + \frac{1}{2}\right) N + O(1).$$
Meanwhile,
$$\frac{t^2}{2AD} + \frac{A+D}{2AD}t = \frac{A(N+\tau)^2}{2D} + \frac{A+D}{2D}(N+\tau) = \frac{A}{2D}N^2 + \left(\frac{A(\tau + \frac{1}{2})}{D} + \frac{1}{2}\right) N + O(1).$$
The two quadratic polynomials in $N$ agree up to $O(1)$, establishing (2).

(3) For $L$ large enough that $C\log L \le \frac{c_1}{2} L$, both $t$ and $t+s$ lie in $[\frac{c_1}{2} L, 2 c_2 L]$. Hence the $o(t)$ and $o(t+s)$ remainders in (2) are uniformly $o(L)$, while $\frac{s^2 + (A+D)s}{2AD} = O((\log L)^2) = o(L)$. Subtracting the expansions of $\Psi(t+s)$ and $\Psi(t)$ gives (3). $\square$

---

## §5. Exact Probabilistic Convolution and Uniform Weighted Counting

Fix $0 < \kappa < 2$ and $\gamma \in \left(\kappa, \frac{(2+\kappa)^2}{4\kappa}\right)$. Note that this interval is nonempty because
$$\frac{(2+\kappa)^2}{4\kappa} - \kappa = \frac{(2-\kappa)(2+3\kappa)}{4\kappa} > 0.$$
Define
$$\mu_0 := \sqrt{\gamma \kappa} - \frac{\kappa}{2}.$$
Since $\gamma < (2+\kappa)^2/(4\kappa)$, we have $\sqrt{\gamma \kappa} < (2+\kappa)/2 = 1 + \kappa/2$, so $\mu_0 < 1$ (and $\mu_0 > \kappa - \kappa/2 = \kappa/2 > 0$).

For $L = \log n$ large enough that $z := \kappa L \ge 5$, put $y := \gamma L > z$ and
$$F_{y,z}(X) := \sum_{1 \le m \le X} \rho_{y,z}(m) \qquad (X > 0).$$
For each prime $3 < p \le z$, let $E_p$ be an independent geometric random variable with distribution
$$\Pr(E_p = k) = \big(1 - b_{y,z}(p)\big)\, b_{y,z}(p)^k \qquad (k = 0, 1, 2, \dots),$$
and set
$$U := \sum_{3 < p \le z} E_p \log p, \qquad Z_{y,z} := \prod_{3 < p \le z} \big(1 - b_{y,z}(p)\big)^{-1}.$$

### Lemma 6 (Exact convolution identity, mean, and exponential tail bound)
1. For every $t \in \mathbb{R}$,
   $$F_{y,z}(e^t) = Z_{y,z}\, \mathbb{E}\!\left[\Psi(t - U)\right].$$
2. As $L \to \infty$,
   $$\mathbb{E}[U] = \mu_0 L + o(L) = \left(\sqrt{\gamma\kappa} - \frac{\kappa}{2}\right) L + o(L).$$
3. For any fixed $\theta \in (\mu_0, 1)$, there exists a constant $c' = c'(\kappa, \gamma, \theta) > 0$ such that
   $$\Pr(U > \theta L) \le e^{-c' \sqrt{L}}$$
   for all sufficiently large $L$.

*Proof.* (1) Every positive integer $m$ has a unique factorization $m = 2^a 3^b r$ with $a, b \in \mathbb{Z}_{\ge 0}$ and $\gcd(r, 6) = 1$. Since $b_{y,z}(2) = b_{y,z}(3) = 1$ and $b_{y,z}(p) = 0$ for $p > z$, we have $\rho_{y,z}(m) = \rho_{y,z}(r)$ (which vanishes unless every prime factor of $r$ lies in $(3, z]$). Summing over $(a, b)$ with $Aa + Db \le t - \log r$ gives
$$F_{y,z}(e^t) = \sum_{\substack{r \ge 1,\ (r,6)=1 \\ P^+(r) \le z}} \rho_{y,z}(r)\, \Psi(t - \log r).$$
On the other hand, the random integer $R := \prod_{3 < p \le z} p^{E_p}$ takes every value $r \ge 1$ with $(r, 6) = 1$ and $P^+(r) \le z$ with probability $\rho_{y,z}(r)/Z_{y,z}$, and $\log R = U$. Since $\Psi(t - \log r) = 0$ for $r > e^t$, the expectation is a finite sum and equals $F_{y,z}(e^t)/Z_{y,z}$.

(2) For each prime $3 < p \le z$,
$$\mathbb{E}[E_p] = \frac{b_{y,z}(p)}{1 - b_{y,z}(p)} = \frac{1 - \sqrt{p/y}}{2\sqrt{p/y}} = \frac{\sqrt{y/p} - 1}{2}.$$
By the Prime Number Theorem, $\vartheta(x) = \sum_{p \le x} \log p = x + o(x)$ as $x \to \infty$. By Abel summation,
$$\sum_{p \le x} \frac{\log p}{\sqrt{p}} = \frac{\vartheta(x)}{\sqrt{x}} + \frac{1}{2} \int_2^x \frac{\vartheta(t)}{t^{3/2}}\, dt.$$
Given any $\varepsilon > 0$, choose $x_0 \ge 2$ so that $|\vartheta(t) - t| \le \varepsilon t$ for all $t \ge x_0$. Then for $x \ge x_0$,
$$\left|\sum_{p \le x} \frac{\log p}{\sqrt{p}} - 2\sqrt{x}\right| \le \varepsilon\sqrt{x} + \frac{1}{2}\int_{x_0}^x \varepsilon t^{-1/2}\, dt + O_{x_0}(1) \le 2\varepsilon\sqrt{x} + O_{x_0}(1),$$
so $\sum_{p \le x} \frac{\log p}{\sqrt{p}} = 2\sqrt{x} + o(\sqrt{x})$. Omitting $p \in \{2, 3\}$ changes $\sum_{p \le z} \frac{\sqrt{y/p}-1}{2}\log p$ by $O(\sqrt{y}) = O(\sqrt{L}) = o(L)$, hence
$$\mathbb{E}[U] = \frac{\sqrt{\gamma L}}{2}\big(2\sqrt{\kappa L} + o(\sqrt{L})\big) - \frac{1}{2}\big(\kappa L + o(L)\big) = \left(\sqrt{\gamma\kappa} - \frac{\kappa}{2}\right) L + o(L).$$

(3) For $\delta \in (0, 1/2)$, define $K_\delta := \frac{1+\delta}{1 - \delta(1+\delta)}$. Since $\delta(1+\delta) < 3/4 < 1$ and $K_\delta \to 1$ as $\delta \downarrow 0$, we may fix $\delta \in (0, 1/2)$ so small that $K_\delta \mu_0 < \theta$. Set $\lambda_0 := \delta / (2\sqrt{y})$.
For every prime $3 < p \le z < y$:
- We have $\log p \le 2\sqrt{p}$ (as $f(x) = 2\sqrt{x} - \log x$ has minimum $f(1) = 2 > 0$ on $(0, \infty)$) and $1 - b_{y,z}(p) = \frac{2\sqrt{p/y}}{1 + \sqrt{p/y}} \ge \sqrt{p/y}$. Therefore
  $$t_p := \lambda_0 \log p \le \frac{\delta}{2\sqrt{y}} \cdot 2\sqrt{p} = \delta\sqrt{p/y} \le \delta\big(1 - b_{y,z}(p)\big) \le \delta < \frac{1}{2}.$$
- For every $t \in [0, \delta] \subseteq [0, 1]$, $e^t - 1 = t + t^2\sum_{k=2}^\infty t^{k-2}/k! \le t + (e-2)t^2 \le (1 + t)t \le (1+\delta)t$.
- Putting $x_p := \frac{b_{y,z}(p)}{1 - b_{y,z}(p)}(e^{t_p} - 1)$, we have
  $$0 \le x_p \le \frac{b_{y,z}(p)}{1 - b_{y,z}(p)}(1+\delta) t_p \le b_{y,z}(p)\,\delta(1+\delta) < \delta(1+\delta) < 1.$$
  In particular $b_{y,z}(p) e^{t_p} = b_{y,z}(p) + (1 - b_{y,z}(p)) x_p < 1$, so the moment generating function converges:
  $$\mathbb{E}[e^{\lambda_0 E_p \log p}] = \frac{1 - b_{y,z}(p)}{1 - b_{y,z}(p)e^{t_p}} = \frac{1}{1 - x_p}.$$
- Using $-\log(1 - x) \le \frac{x}{1-x}$ for $0 \le x < 1$ (check: $\frac{d}{dx}(\frac{x}{1-x} + \log(1-x)) = \frac{x}{(1-x)^2} \ge 0$), we obtain
  $$\log \mathbb{E}[e^{\lambda_0 E_p \log p}] = -\log(1 - x_p) \le \frac{x_p}{1 - \delta(1+\delta)} \le K_\delta \lambda_0 \frac{b_{y,z}(p)}{1 - b_{y,z}(p)} \log p = K_\delta \lambda_0\, \mathbb{E}[E_p \log p].$$
Summing over independent variables $3 < p \le z$ gives $\log \mathbb{E}[e^{\lambda_0 U}] \le K_\delta \lambda_0\, \mathbb{E}[U]$. By Markov's inequality and part (2),
$$\Pr(U > \theta L) \le \exp\!\big(-\lambda_0(\theta L - K_\delta \mathbb{E}[U])\big) = \exp\!\left(-\frac{\delta}{2\sqrt{\gamma}}\big(\theta - K_\delta \mu_0 - o(1)\big)\sqrt{L}\right) \le e^{-c'\sqrt{L}}$$
for all sufficiently large $L$, with any fixed $0 < c' < \frac{\delta(\theta - K_\delta \mu_0)}{2\sqrt{\gamma}}$. $\square$

### Proposition 7 (Uniform weighted counting)
Fix $0 < \kappa < 2$, $\gamma \in \left(\kappa, \frac{(2+\kappa)^2}{4\kappa}\right)$, $\theta \in (\mu_0, 1)$, and $C > 0$. With $z = \kappa L$ and $y = \gamma L$, define
$$W := \frac{Z_{y,z}}{AD}\, \mathbb{E}\!\left[(L - U)\,\mathbf{1}_{U \le \theta L}\right].$$
Then for all sufficiently large $L$:
1. $(1 - \theta)(1 - e^{-c'\sqrt{L}})\frac{Z_{y,z} L}{AD} \le W \le \frac{Z_{y,z} L}{AD}$; in particular $W > 0$ and $W \asymp Z_{y,z} L$.
2. Uniformly for all $s \in [-C\log L, C\log L]$,
   $$F_{y,z}(e^{L+s}) - F_{y,z}(e^L) = s W + o(W) \qquad (L \to \infty).$$

*Proof.* (1) On $\{U \le \theta L\}$ we have $(1 - \theta)L \le L - U \le L$, and by Lemma 6(3), $\Pr(U \le \theta L) \ge 1 - e^{-c'\sqrt{L}}$ for all large $L$. Taking expectations yields (1).

(2) By Lemma 6(1),
$$F_{y,z}(e^{L+s}) - F_{y,z}(e^L) = Z_{y,z}\, \mathbb{E}\!\left[\big(\Psi(L + s - U) - \Psi(L - U)\big)\mathbf{1}_{U \le \theta L}\right] + Z_{y,z}\, \mathbb{E}\!\left[\big(\Psi(L + s - U) - \Psi(L - U)\big)\mathbf{1}_{U > \theta L}\right].$$
- On $\{U \le \theta L\}$, the variable $t := L - U$ lies in $[(1-\theta)L, L]$. Applying Lemma 5(3) with $c_1 = 1 - \theta$ and $c_2 = 1$ gives $\Psi(t+s) - \Psi(t) = \frac{t s}{AD} + o(L)$ uniformly in $t$ and $|s| \le C\log L$. Taking expectations and multiplying by $Z_{y,z}$ yields $s W + o(Z_{y,z} L)$.
- On $\{U > \theta L\}$, both $L - U$ and $L + s - U$ are at most $(1-\theta)L + C\log L \le L$ (for large $L$), so by Lemma 5(1) both $\Psi(L - U)$ and $\Psi(L + s - U)$ lie in $[0, (1+L/A)(1+L/D)] = [0, O(L^2)]$. By Lemma 6(3), the second expectation is bounded in absolute value by $O(L^2 e^{-c'\sqrt{L}}) = o(L)$, so multiplying by $Z_{y,z}$ gives $o(Z_{y,z} L)$.

Combining both parts and using $Z_{y,z} L \asymp W$ from (1) establishes (2). $\square$

---

## §6. Layer-Cake Transfer

### Lemma 8 (Integration by layers for weighted sums)
Let $n \ge 3$, $A, B, W, \varepsilon > 0$, and suppose $G(s) := F_{y,z}(n e^s) - F_{y,z}(n)$ satisfies $|G(s) - s W| \le \varepsilon W$ for all $s \in [-B, A]$.
1. If $f : [-B, 0] \to [0, \infty)$ is continuous and strictly increasing with $f(0) \le M_f$, then
   $$\left| \sum_{n e^{-B} < i \le n} \rho_{y,z}(i)\, f(\log(i/n)) - W \int_{-B}^0 f(s)\, ds \right| \le M_f\, \varepsilon W.$$
2. If $g : [0, A] \to [0, \infty)$ is continuous and strictly increasing with $g(A) \le M_g$, then
   $$\left| \sum_{n < m \le n e^A} \rho_{y,z}(m)\, g(\log(m/n)) - W \int_0^A g(s)\, ds \right| \le 2 M_g\, \varepsilon W.$$

*Proof.* (1) For every $x \in (-B, 0]$, since $f$ is continuous and strictly increasing,
$$f(x) = f(-B) + \int_{f(-B)}^{f(0)} \mathbf{1}_{x > f^{-1}(\lambda)}\, d\lambda.$$
Evaluating at $x = \log(i/n)$ and summing with weight $\rho_{y,z}(i)$ over $n e^{-B} < i \le n$ gives
$$\sum_{n e^{-B} < i \le n} \rho_{y,z}(i)\, f(\log(i/n)) = f(-B)\big(F_{y,z}(n) - F_{y,z}(n e^{-B})\big) + \int_{f(-B)}^{f(0)} \big(F_{y,z}(n) - F_{y,z}(n e^{f^{-1}(\lambda)})\big)\, d\lambda.$$
Note that for every $s \in [-B, 0]$, $F_{y,z}(n) - F_{y,z}(n e^s) = -G(s)$, which differs from $(-s) W$ by at most $\varepsilon W$. Meanwhile, by Fubini's theorem on $[-B, 0] \times [f(-B), f(0)]$,
$$W \int_{-B}^0 f(s)\, ds = W \left( B\, f(-B) + \int_{f(-B)}^{f(0)} \big(-f^{-1}(\lambda)\big)\, d\lambda \right).$$
Subtracting and using the triangle inequality gives an error of at most
$$f(-B)\,\varepsilon W + \big(f(0) - f(-B)\big)\,\varepsilon W = f(0)\,\varepsilon W \le M_f\,\varepsilon W.$$

(2) Similarly, for every $x \in (0, A]$, $g(x) = g(0) + \int_{g(0)}^{g(A)} \mathbf{1}_{x > g^{-1}(\lambda)}\, d\lambda$. Summing with weight $\rho_{y,z}(m)$ over $n < m \le n e^A$ gives
$$\sum_{n < m \le n e^A} \rho_{y,z}(m)\, g(\log(m/n)) = g(0)\, G(A) + \int_{g(0)}^{g(A)} \big(G(A) - G(g^{-1}(\lambda))\big)\, d\lambda.$$
By Fubini's theorem,
$$W \int_0^A g(s)\, ds = W \left( A\, g(0) + \int_{g(0)}^{g(A)} \big(A - g^{-1}(\lambda)\big)\, d\lambda \right).$$
Since $|G(A) - A W| \le \varepsilon W$ and $|(G(A) - G(s)) - (A - s)W| \le 2\varepsilon W$ for all $s \in [0, A]$, the difference is at most
$$\big(g(0) + 2(g(A) - g(0))\big)\varepsilon W \le 2 g(A)\, \varepsilon W \le 2 M_g\, \varepsilon W. \qquad \square$$

---

## §7. Proof of Theorems 1, 2, and 3

### Proof of Theorem 1
**Case 1: $0 < \kappa < 2$.**
Fix any $0 < c < c_\kappa = \sqrt{\kappa}\, e^{-2\kappa/(2+\kappa)}$. Put $\gamma_* := \frac{(2+\kappa)^2}{4\kappa} > \kappa$. As $\gamma \uparrow \gamma_*$, we have $\eta(\gamma) := \sqrt{\kappa/\gamma} \downarrow \frac{2\kappa}{2+\kappa}$, so $\sqrt{\kappa}\, e^{-\eta(\gamma)} \uparrow c_\kappa$. Choose $\gamma \in (\kappa, \gamma_*)$ close enough to $\gamma_*$ that
$$c < \sqrt{\kappa}\, e^{-\eta}, \qquad \eta := \sqrt{\kappa/\gamma} \in (0, 1).$$
Define
$$\Delta := \log\!\left(\frac{\kappa}{c^2}\right) - 2\eta > 0, \qquad \mu_0 := \sqrt{\gamma\kappa} - \frac{\kappa}{2} < 1, \qquad \theta := \frac{1 + \mu_0}{2} \in (\mu_0, 1).$$

For $n \ge 3$ with $L = \log n$, set $z = \kappa L$, $y = \gamma L$, $T = \lfloor c n \sqrt{L} \rfloor$, and for $n$ large enough that $T > n$ and $z \ge 5$, put
$$a := \log\!\left(\frac{T}{n}\right), \qquad b := \log\!\left(\frac{n z}{T}\right).$$
Then $n e^a = T$ and $n e^{-b} = T/z$. As $n \to \infty$, $T/n = c\sqrt{L}(1 + o(1))$, so $a = \frac{1}{2}\log L + \log c + o(1)$ and $b = \frac{1}{2}\log L + \log(\kappa/c) + o(1)$. Hence for all sufficiently large $n$ we have $0 < a \le \log L$ and $0 < b \le \log L$. Moreover, because $T \le c n \sqrt{L}$,
$$b - a = \log\!\left(\frac{n^2 \kappa L}{T^2}\right) \ge \log\!\left(\frac{\kappa}{c^2}\right) = 2\eta + \Delta.$$

Apply Proposition 7 with $C = 1$: for all sufficiently large $n$, $W > 0$ and $|G(s) - s W| \le \varepsilon W$ holds for all $s \in [-b, a]$ with $\varepsilon := \Delta / 6 > 0$.

Define $U_i$ and $V_m$ as in Lemma 4. On $[-b, 0]$, put $f(s) := \Phi_\eta(\eta^2 e^{-(b+s)}) = 1 - u_\eta(\eta^2 e^{-(b+s)})$; since $u_\eta$ is continuous and strictly increasing, $f$ is continuous and strictly increasing with $0 < f(s) \le 1$ ($M_f = 1$). Notice that for $i \in (T/z, n] = (n e^{-b}, n]$, setting $s = \log(i/n) \in (-b, 0]$ gives $\frac{T}{yi} = \frac{z}{y}\cdot\frac{T}{zn} e^{-s} = \eta^2 e^{-(b+s)}$, so $U_i = \rho_{y,z}(i)\, f(\log(i/n))$. By Lemma 4(1), Lemma 8(1), and Lemma 3(4) (substituting $u = b + s \in [0, b]$):
$$\sum_{i \in A_\kappa(n)} U_i = \sum_{n e^{-b} < i \le n} \rho_{y,z}(i)\, f(\log(i/n)) \ge W\left(\int_{-b}^0 f(s)\, ds - \varepsilon\right) = W\left(b - \int_0^b u_\eta(\eta^2 e^{-u})\, du - \varepsilon\right) \ge W\left(b - \eta - \frac{\eta^2}{2} - \varepsilon\right).$$

On $[0, a]$, put $g(s) := H_\eta(e^{s-a}) = 1 + v_\eta(e^{s-a})$; then $g$ is continuous and strictly increasing with $1 \le g(s) \le 1 + \eta < 2$ ($M_g = 2$). For $m \in (n, T] = (n, n e^a]$, setting $s = \log(m/n) \in (0, a]$ gives $m/T = e^{s-a}$, so $V_m = \rho_{y,z}(m)\, g(\log(m/n))$. By Lemma 8(2) and Lemma 3(4) (substituting $u = a - s \in [0, a]$):
$$\sum_{n < m \le T} V_m = \sum_{n < m \le n e^a} \rho_{y,z}(m)\, g(\log(m/n)) \le W\left(\int_0^a g(s)\, ds + 4\varepsilon\right) = W\left(a + \int_0^a v_\eta(e^{-u})\, du + 4\varepsilon\right) \le W\left(a + \eta - \frac{\eta^2}{2} + 4\varepsilon\right).$$

Subtracting the two bounds, the $\pm \eta^2/2$ terms cancel identically:
$$\sum_{i \in A_\kappa(n)} U_i - \sum_{n < m \le T} V_m \ge W\big((b - a) - 2\eta - 5\varepsilon\big) \ge W\big(\Delta - 5\varepsilon\big) = \frac{\Delta}{6}\, W > 0.$$
By Lemma 1 and Lemma 4(2), no $A_\kappa(n)$-matching into $(n, T]$ exists. Therefore $g_\kappa(n) > T = \lfloor c n \sqrt{L} \rfloor$, and since $g_\kappa(n)$ is an integer, $g_\kappa(n) \ge T + 1 > c n \sqrt{L}$ for all sufficiently large $n$. Letting $c \uparrow c_\kappa$ proves $\liminf_{n\to\infty} g_\kappa(n)/(n\sqrt{\log n}) \ge c_\kappa$.

**Case 2: $\kappa \ge 2$ and the full function $g(n)$.**
For every $\kappa' \in (0, 2)$ and every $\kappa \ge 2$, monotonicity gives $g(n) \ge g_\kappa(n) \ge g_{\kappa'}(n)$ for all $n \ge 3$. By Case 1,
$$\liminf_{n \to \infty} \frac{g(n)}{n\sqrt{\log n}} \ge \liminf_{n \to \infty} \frac{g_\kappa(n)}{n\sqrt{\log n}} \ge \liminf_{n \to \infty} \frac{g_{\kappa'}(n)}{n\sqrt{\log n}} \ge c_{\kappa'}.$$
Letting $\kappa' \uparrow 2$ gives $c_{\kappa'} \to c_2 = \sqrt{2}/e$. Finally, $f_{\mathrm{open}}(n) = g(n) - n + 1$ satisfies $(n-1)/(n\sqrt{\log n}) \to 0$, so $\liminf_{n\to\infty} f_{\mathrm{open}}(n)/(n\sqrt{\log n}) \ge \sqrt{2}/e$. $\square$

### Proof of Theorem 2
Fix $0 < \kappa \le 2$. Theorem 1 proves $\liminf_{n\to\infty} g_\kappa(n)/(n\sqrt{\log n}) \ge c_\kappa$, while [Bit26, Theorem A] proves unconditionally that $\limsup_{n\to\infty} g_\kappa(n)/(n\sqrt{\log n}) \le c_\kappa$. Hence the limit exists and equals $c_\kappa$. Setting $\kappa = 1$ gives $f_0(n) = g_1(n) = (e^{-2/3} + o(1)) n\sqrt{\log n}$, and setting $\kappa = 2$ gives $g_2(n) = (\sqrt{2}/e + o(1)) n\sqrt{\log n}$. $\square$

### Proof of Theorem 3
1. For $0 < \kappa < 2$, differentiating $\log c_\kappa = \frac{1}{2}\log\kappa - \frac{2\kappa}{2+\kappa}$ gives
   $$\frac{d}{d\kappa} \log c_\kappa = \frac{1}{2\kappa} - \frac{4}{(2+\kappa)^2} = \frac{(2-\kappa)^2}{2\kappa(2+\kappa)^2} > 0.$$
   Hence $c_\kappa$ is strictly increasing on $(0, 2]$, so $c_\kappa < c_2 = \sqrt{2}/e$ for every $0 < \kappa < 2$.
2. Fix $0 < \kappa < 2$, and choose any $c_1, c_2'$ with $c_\kappa < c_1 < c_2' < \sqrt{2}/e$. By [Bit26, Theorem A], $g_\kappa(n) \le c_1 n\sqrt{\log n}$ for all sufficiently large $n$; by Theorem 1, $g(n) \ge c_2' n\sqrt{\log n}$ for all sufficiently large $n$. Hence $g_\kappa(n) < g(n)$ for all sufficiently large $n$, and $g_\kappa(n)/g(n) \le c_1/c_2'$. Letting $c_1 \downarrow c_\kappa$ and $c_2' \uparrow \sqrt{2}/e$ gives $\limsup_{n\to\infty} g_\kappa(n)/g(n) \le \frac{e}{\sqrt{2}} c_\kappa < 1$.
3. Setting $\kappa = 1$ yields $f_0(n) < g(n)$ for all sufficiently large $n$ (and subtracting $n-1$ gives $f_{0,\mathrm{open}}(n) < f_{\mathrm{open}}(n)$). Thus $\{n \ge 3 : f_0(n) = g(n)\}$ is finite.
4. For any base $\beta > 1$, $\log_\beta n = \kappa \log n$ with $\kappa = 1/\log\beta > 0$. We have $0 < \kappa < 2 \iff \log\beta > 1/2 \iff \beta > \sqrt{e}$, and $\kappa \ge 2 \iff 1 < \beta \le \sqrt{e}$. Parts (2) and Theorem 1–2 immediately give the stated dichotomy. $\square$

---

## §8. Computational Verification and Limits

**What is computational.** Nothing in the proofs of Theorems 1–3 relies on computation. Two independent pure-stdlib Python scripts (`verify_all.py` and `verify_independent.py`) check all key analytic inequalities, identities, and finite-graph consequences, including positive and negative controls:
- Direct verification of Lemma 2(2) ($\rho_{y,z}(q) \ge (1-\sqrt{q/y})/(1+\sqrt{q/y})$) for all $1 \le q \le 1000$, and negative control verifying failure for $q > z$ with a prime factor exceeding $z$.
- Verification of Lemma 3(3)–(4) by two independent root-finders (Newton and bisection) and two independent quadratures (composite Simpson and midpoint), including equality on the diagonal $u_\eta(t) = v_\eta(r)$ and a negative control perturbing $\Phi_\eta$ upwards by $10^{-6}$ at a tight point.
- Exact finite-graph verification of Lemma 4 ($U_i \le V_m$ on every divisibility edge) and negative control removing the source cutoff $i > T/z$.
- Exact verification of the lattice count Lemma 5, the probabilistic convolution identity Lemma 6(1) on $X = 5000$, the MGF tail bound Lemma 6(3) (with a negative control at $\gamma > \gamma_*$ showing $\mathbb{E}[U]/L > 1$), and the exact layer-cake identity Lemma 8.
- Exact finite-graph computation of $g_1(n)$, $g_2(n)$, and $g(n)$ for small $n$ by two independent matching algorithms (Hopcroft–Karp and DFS augmenting paths), checking Lemma 1 on every instance.

**Limits.**
1. Like [HHKK] and [Bit26], our proof of Theorem 1 uses the Prime Number Theorem and uniform equidistribution of irrational rotations without effective error bounds, so it gives no explicit threshold $n_0(\kappa, c)$ and no second-order error term.
2. For $\kappa > 2$, Theorem 1 proves $\liminf_{n\to\infty} g_\kappa(n)/(n\sqrt{\log n}) \ge \sqrt{2}/e$; concluding that $\lim_{n\to\infty} g_\kappa(n)/(n\sqrt{\log n}) = \sqrt{2}/e$ for $\kappa > 2$ additionally requires the upper bound $\limsup_{n\to\infty} g(n)/(n\sqrt{\log n}) \le \sqrt{2}/e$ (announced by Turturean and formalized in [HHKK]), which is not re-proved here. For $0 < \kappa \le 2$ (including $\kappa = 1$ and $\kappa = 2$), Theorem 2 uses only our Theorem 1 and Bitmatico's verified unconditional Theorem A [Bit26].
3. Theorem 2 and Theorem 3 rely on [Bit26, Theorem A] for the upper bound $g_\kappa(n) \le (c_\kappa + o(1)) n\sqrt{\log n}$; Theorem 1 itself is completely self-contained.

---

## §9. References

- **[EP]** P. Erdős and C. Pomerance, *Matching the natural numbers up to $n$ with distinct multiples in another interval*, Indag. Math. (Proc.) 83 (1980), no. 2, 147–161.
- **[HHKK]** W. Howe, G. Huffman, J. Kohlmeyer, and L. Kruer, *The sharp asymptotic for distinct multiples in an interval: a Lean formalization*, manuscript, November 2026 (`hexagon:2611.00754v1`, repository `Ghuffy1/erdos710-lean`, crediting the leading asymptotic $f(n) \sim (\sqrt{2}/e)\, n\sqrt{\log n}$ to D. Turturean, September 2026).
- **[Bit26]** Bitmatico, *Erdős Problem 710, variant $f_0$: $\limsup f_0(n)/(n\sqrt{\log n}) \le e^{-2/3}$, and a conditional answer to a question of Erdős and Pomerance*, Zenodo record `10.5281/zenodo.25701578`, 28 December 2026 (verified as submission `n6w7b8` on erdosproblemaday.com).
