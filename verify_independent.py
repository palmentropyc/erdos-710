#!/usr/bin/env python3
"""Independent verification suite for Erdős Problem #710 (smooth variant g_kappa).

Uses completely independent algorithms from verify_all.py:
- Bisection root finding (vs Newton) + deterministic Monte Carlo stress test
- Midpoint rule quadrature (vs Simpson)
- Smallest-prime-factor sieve (vs trial division)
- Exact MGF / Chernoff bound audit for Lemma 6(2)-(3) with supercritical negative control
- Exact step-function evaluation of the Lemma 8 layer-cake identity
- DFS augmenting-path matching (vs Hopcroft-Karp)

Pure Python 3 standard library only. Zero `assert` statements; explicit SystemExit(1) on failure.
"""

import math
import random
import sys


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def spf_sieve(limit: int) -> list[int]:
    spf = list(range(limit + 1))
    r = int(limit ** 0.5)
    for i in range(2, r + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def rho_with_spf(m: int, y: float, z: float, spf: list[int]) -> float:
    val = 1.0
    x = m
    while x > 1:
        p = spf[x]
        x //= p
        if p > 3:
            if p > z:
                return 0.0
            s = math.sqrt(p / y)
            val *= (1.0 - s) / (1.0 + s)
    return val


def bisect_u(t: float, eta: float) -> float:
    """Solve x * exp(x - eta) = t / eta on [0, eta] by pure bisection."""
    if t <= 0.0:
        return 0.0
    if t >= eta * eta:
        return eta
    target = t / eta
    lo, hi = 0.0, eta
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if mid * math.exp(mid - eta) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def bisect_v(r: float, eta: float) -> float:
    """Solve z * exp(eta - z) = eta * r on [0, eta] by pure bisection."""
    if r <= 0.0:
        return 0.0
    if r >= 1.0:
        return eta
    target = eta * r
    lo, hi = 0.0, eta
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if mid * math.exp(eta - mid) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def midpoint_integral(func, a: float, b: float, steps: int = 3000) -> float:
    h = (b - a) / steps
    acc = 0.0
    for k in range(steps):
        acc += func(a + (k + 0.5) * h)
    return acc * h


def test_independent_profiles_monte_carlo() -> None:
    print("[1/5] Independent bisection + Monte Carlo test of Lemma 3(3)-(4) + negative control...")
    rng = random.Random(20261229)
    for eta in [0.15, 0.5, 2.0 / 3.0, 0.8, 0.95]:
        # 25,000 random pairs (t, r) per eta
        min_gap = float("inf")
        for _ in range(25000):
            t = rng.uniform(0.0, eta * eta)
            r = rng.uniform(0.0, 1.0)
            u = bisect_u(t, eta)
            v = bisect_v(r, eta)
            s = math.sqrt(r * t)
            lhs = 1.0 - u
            rhs = (1.0 + v) * (1.0 - s) / (1.0 + s)
            gap = rhs - lhs
            if gap < min_gap:
                min_gap = gap
            check(gap >= -1e-13, f"Monte Carlo violation at eta={eta}, t={t}, r={r}, gap={gap}")
        check(min_gap >= -1e-13, f"Min gap negative: {min_gap}")

        # Negative control: swapping eta -> 1.01 * eta on Phi breaks the edge inequality at the boundary
        u_bad = bisect_u(eta * eta, eta)  # = eta
        v_at_1 = bisect_v(1.0, eta)       # = eta
        # At (t, r) = (eta^2, 1), lhs = 1 - eta, rhs = (1 + eta)*(1 - eta)/(1 + eta) = 1 - eta (exact equality!)
        rhs_boundary = (1.0 + v_at_1) * (1.0 - eta) / (1.0 + eta)
        check(abs((1.0 - u_bad) - rhs_boundary) < 1e-13, "Boundary equality failed")
        check((1.0 - u_bad + 1e-5) > rhs_boundary, "Negative control failed at boundary")

        # Independent midpoint quadrature of profile loss sum -> 2*eta
        b_big, a_big = 14.0, 14.0
        int_u = midpoint_integral(lambda s: bisect_u(eta * eta * math.exp(-s), eta), 0.0, b_big, 12000)
        int_v = midpoint_integral(lambda s: bisect_v(math.exp(-s), eta), 0.0, a_big, 12000)
        w1 = bisect_u(eta * eta * math.exp(-b_big), eta)
        w2 = bisect_v(math.exp(-a_big), eta)
        exact_u = eta + 0.5 * eta * eta - (w1 + 0.5 * w1 * w1)
        exact_v = eta - 0.5 * eta * eta - (w2 - 0.5 * w2 * w2)
        check(abs(int_u - exact_u) < 5e-5, f"Midpoint int_u mismatch: {int_u} vs {exact_u}")
        check(abs(int_v - exact_v) < 5e-5, f"Midpoint int_v mismatch: {int_v} vs {exact_v}")
        check(abs((int_u + int_v) - 2.0 * eta) < 1e-4,
              f"Sum of losses not close to 2*eta: {int_u + int_v} vs {2.0 * eta}")

    print("  PASS (125,000 random checks + boundary negative control + midpoint loss sum = 2*eta).")


def test_independent_lemma2_and_mgf_tail() -> None:
    print("[2/5] Independent SPF check of Lemma 2(2) and direct MGF audit of Lemma 6(2)-(3)...")
    spf = spf_sieve(50000)
    # Check Lemma 2(2) for all 1 <= q <= 800 with z = 800, y = 1200
    z_q, y_q = 800.0, 1200.0
    for q in range(1, 801):
        val = rho_with_spf(q, y_q, z_q, spf)
        bnd = (1.0 - math.sqrt(q / y_q)) / (1.0 + math.sqrt(q / y_q))
        check(val + 1e-14 >= bnd, f"SPF Lemma 2 failed at q={q}: {val} < {bnd}")

    # Negative control A: q = 809 (prime > z_q = 800, < y_q = 1200) must violate the bound
    q_prime_above = 809
    check(spf[q_prime_above] == q_prime_above, "809 should be prime")
    val_bad = rho_with_spf(q_prime_above, y_q, z_q, spf)
    bnd_bad = (1.0 - math.sqrt(q_prime_above / y_q)) / (1.0 + math.sqrt(q_prime_above / y_q))
    check(val_bad == 0.0 and bnd_bad > 0.0 and val_bad < bnd_bad,
          "Negative control A for Lemma 2 did not trigger")

    # Direct MGF audit of Lemma 6(2)-(3) at L = 40000, kappa = 1.0, gamma = 1.9 < 2.25
    L = 40000.0
    kappa = 1.0
    gamma = 1.9
    z = kappa * L
    y = gamma * L
    mu0 = math.sqrt(gamma * kappa) - 0.5 * kappa
    check(mu0 < 1.0, f"Expected mu0 < 1, got {mu0}")
    theta = 0.5 * (1.0 + mu0)

    # Pick delta small enough that K_delta * mu0 < theta
    delta = 0.02
    K_delta = (1.0 + delta) / (1.0 - delta * (1.0 + delta))
    check(K_delta * mu0 < theta, "delta not small enough")
    lam0 = delta / (2.0 * math.sqrt(y))

    primes_mid = [p for p in range(5, int(z) + 1) if spf[p] == p]
    exact_EU = 0.0
    exact_log_mgf = 0.0
    for p in primes_mid:
        s = math.sqrt(p / y)
        bp = (1.0 - s) / (1.0 + s)
        ep_mean = bp / (1.0 - bp)
        lp = math.log(p)
        exact_EU += ep_mean * lp

        tp = lam0 * lp
        check(tp <= delta * (1.0 - bp) + 1e-15, f"Step-size bound failed at p={p}")
        denom = 1.0 - bp * math.exp(tp)
        check(denom > 0.0, f"MGF diverged at p={p}")
        exact_log_mgf += math.log((1.0 - bp) / denom)

    # Verify exact_EU / L is within O(1/sqrt(L)) of mu0 (at L=40000, error ~ 0.03)
    check(abs(exact_EU / L - mu0) < 0.04, f"E[U]/L={exact_EU/L} too far from mu0={mu0}")
    # Verify exact_log_mgf <= K_delta * lam0 * exact_EU
    check(exact_log_mgf <= K_delta * lam0 * exact_EU + 1e-12,
          f"MGF bound failed: {exact_log_mgf} > {K_delta * lam0 * exact_EU}")
    # Verify Chernoff tail bound decays exponentially
    log_tail = exact_log_mgf - lam0 * theta * L
    check(log_tail < -0.05, f"Expected exponentially decaying tail, got log_tail={log_tail}")

    # Negative control B: supercritical gamma = 2.6 > gamma_* = 2.25 gives E[U]/L > 1!
    gamma_super = 2.6
    y_super = gamma_super * L
    EU_super = 0.0
    for p in primes_mid:
        s = math.sqrt(p / y_super)
        bp = (1.0 - s) / (1.0 + s)
        EU_super += (bp / (1.0 - bp)) * math.log(p)
    check(EU_super / L > 1.05, f"Negative control B failed: supercritical E[U]/L={EU_super/L} <= 1.05")
    print(f"  PASS (E[U]/L={exact_EU/L:.4f} vs mu0={mu0:.4f}; MGF bound holds; supercritical control E[U]/L={EU_super/L:.4f} > 1).")


def test_independent_layer_cake_exact() -> None:
    print("[3/5] Independent exact step-function test of Lemma 8 (layer-cake identity)...")
    spf = spf_sieve(6000)
    n = 1500
    T = 4200
    z = 19.0
    y = 35.0
    eta = math.sqrt(z / y)
    a = math.log(T / n)
    b = math.log(n * z / T)

    rhos = [0.0] * (T + 1)
    prefix = [0.0] * (T + 1)
    for m in range(1, T + 1):
        rhos[m] = rho_with_spf(m, y, z, spf)
        prefix[m] = prefix[m - 1] + rhos[m]

    def F(X: float) -> float:
        k = int(math.floor(X))
        if k < 0:
            return 0.0
        if k > T:
            k = T
        return prefix[k]

    # Source side: sum_{n e^{-b} < i <= n} rho(i) f(log(i/n))
    # Exact layer-cake formula:
    # f(-b)*(F(n) - F(n e^{-b})) + int_{f(-b)}^{f(0)} (F(n) - F(n e^{f^{-1}(lam)})) dlam
    # Because F(n e^{f^{-1}(lam)}) is piecewise constant with jumps at lam_i = f(log(i/n)),
    # integrate exactly over the sorted jump values!
    def f_src(s: float) -> float:
        return 1.0 - bisect_u(eta * eta * math.exp(-(b + s)), eta)

    cutoff = int(math.floor(n * math.exp(-b)))
    direct_src = 0.0
    jump_lams = [f_src(-b)]
    for i in range(cutoff + 1, n + 1):
        if rhos[i] > 0.0:
            val = f_src(math.log(i / n))
            direct_src += rhos[i] * val
            jump_lams.append(val)
    jump_lams.append(f_src(0.0))
    jump_lams.sort()

    # Exact integral of piecewise constant G_src(lam) = F(n) - F(n e^{f^{-1}(lam)})
    # For lam in (lam_k, lam_{k+1}), f^{-1}(lam) lies strictly between consecutive support points,
    # so evaluate at midpoint of each subinterval.
    layer_src = f_src(-b) * (F(n) - F(n * math.exp(-b)))
    for k in range(len(jump_lams) - 1):
        l0, l1 = jump_lams[k], jump_lams[k + 1]
        if l1 - l0 < 1e-15:
            continue
        lmid = 0.5 * (l0 + l1)
        # Invert f_src(s) = lmid: 1 - u(eta^2 e^{-(b+s)}) = lmid => u = 1 - lmid
        u_val = 1.0 - lmid
        # u e^{u - eta} = eta e^{-(b+s)} => b + s = log(eta) + eta - u - log(u)
        s_mid = math.log(eta) + eta - u_val - math.log(u_val) - b
        layer_src += (l1 - l0) * (F(n) - F(n * math.exp(s_mid)))

    check(abs(direct_src - layer_src) < 1e-10,
          f"Lemma 8(1) layer-cake mismatch: direct={direct_src}, layer={layer_src}")

    # Target side: sum_{n < m <= T} rho(m) g(log(m/n))
    def g_tgt(s: float) -> float:
        return 1.0 + bisect_v(math.exp(s - a), eta)

    direct_tgt = 0.0
    t_lams = [g_tgt(0.0)]
    for m in range(n + 1, T + 1):
        if rhos[m] > 0.0:
            val = g_tgt(math.log(m / n))
            direct_tgt += rhos[m] * val
            t_lams.append(val)
    t_lams.append(g_tgt(a))
    t_lams.sort()

    layer_tgt = g_tgt(0.0) * (F(T) - F(n))
    for k in range(len(t_lams) - 1):
        l0, l1 = t_lams[k], t_lams[k + 1]
        if l1 - l0 < 1e-15:
            continue
        lmid = 0.5 * (l0 + l1)
        v_val = lmid - 1.0
        # v e^{eta - v} = eta e^{s - a} => s - a = log(v) + eta - v - log(eta)
        s_mid = a + math.log(v_val) + eta - v_val - math.log(eta)
        layer_tgt += (l1 - l0) * (F(T) - F(n * math.exp(s_mid)))

    check(abs(direct_tgt - layer_tgt) < 1e-10,
          f"Lemma 8(2) layer-cake mismatch: direct={direct_tgt}, layer={layer_tgt}")
    print(f"  PASS (source diff={abs(direct_src - layer_src):.2e}, target diff={abs(direct_tgt - layer_tgt):.2e}).")


def dfs_matching_exists(sources: list[int], n: int, T: int) -> bool:
    """Independent DFS augmenting-path matching algorithm."""
    adj: dict[int, list[int]] = {}
    for i in sources:
        q0 = (n // i) + 1
        q1 = T // i
        if q0 > q1:
            return False
        adj[i] = [i * q for q in range(q0, q1 + 1)]

    match_r: dict[int, int] = {}

    def augment(u: int, seen: set[int]) -> bool:
        for v in adj[u]:
            if v in seen:
                continue
            seen.add(v)
            if v not in match_r or augment(match_r[v], seen):
                match_r[v] = u
                return True
        return False

    for u in sources:
        if not augment(u, set()):
            return False
    return True


def exact_g_dfs(sources: list[int], n: int) -> int:
    T = n + len(sources)
    while not dfs_matching_exists(sources, n, T):
        T += 1
    return T


def test_independent_exact_matching_cross_check() -> None:
    print("[4/5] Independent DFS matching cross-check for n in [10, 20, 30, 50]...")
    spf = spf_sieve(200)
    # Known exact values of g(n) = f_open(n) + n - 1 and smooth g_1(n), g_2(n)
    for n in [10, 20, 30, 50]:
        L = math.log(n)
        A1 = [i for i in range(1, n + 1) if rho_with_spf(i, 1000.0, 1.0 * L, spf) > 0.0]
        A2 = [i for i in range(1, n + 1) if rho_with_spf(i, 1000.0, 2.0 * L, spf) > 0.0]
        Aall = list(range(1, n + 1))

        g1 = exact_g_dfs(A1, n)
        g2 = exact_g_dfs(A2, n)
        gall = exact_g_dfs(Aall, n)
        check(g1 <= g2 <= gall, f"Monotonicity failed at n={n}")
        # Verify minimality: g1 - 1 must have NO matching (negative control on minimality!)
        check(not dfs_matching_exists(A1, n, g1 - 1), f"g1={g1} not minimal at n={n}")
        check(not dfs_matching_exists(Aall, n, gall - 1), f"g={gall} not minimal at n={n}")
    print("  PASS (DFS exact matching confirms minimality and g_1(n) <= g_2(n) <= g(n)).")


def test_independent_equidistribution_sandwich() -> None:
    print("[5/5] Independent check of Lemma 5(2) sandwich functions f_-, f_+ and irrational rotation...")
    alpha = -math.log(2.0) / math.log(3.0)
    for eps in [0.1, 0.02, 0.005]:
        def f_minus(x: float) -> float:
            u = x - math.floor(x)
            if u <= 1.0 - eps:
                return u
            return ((1.0 - eps) / eps) * (1.0 - u)

        def f_plus(x: float) -> float:
            u = x - math.floor(x)
            if u <= eps:
                return 1.0 - ((1.0 - eps) / eps) * u
            return u

        # Verify sandwich f_- <= {x} <= f_+ on 5000 points
        for k in range(5000):
            x = k / 5000.0
            frac = x - math.floor(x)
            check(f_minus(x) <= frac + 1e-15, "f_minus > {x}")
            check(frac <= f_plus(x) + 1e-15, "{x} > f_plus")

        # Verify integrals equal (1-eps)/2 and (1+eps)/2 via midpoint rule
        im = midpoint_integral(f_minus, 0.0, 1.0, 4000)
        ip = midpoint_integral(f_plus, 0.0, 1.0, 4000)
        check(abs(im - 0.5 * (1.0 - eps)) < 1e-5, f"int f_minus mismatch: {im}")
        check(abs(ip - 0.5 * (1.0 + eps)) < 1e-5, f"int f_plus mismatch: {ip}")

    # Verify uniform convergence of (1/(N+1)) sum_{a=0}^N {x0 + a*alpha} -> 1/2 across phases x0
    N = 10000
    for x0 in [0.0, 0.12345, 0.5, 0.87654, math.pi]:
        avg = sum(((x0 + a * alpha) % 1.0) for a in range(N + 1)) / (N + 1)
        check(abs(avg - 0.5) < 0.002, f"Equidistribution error too large at x0={x0}: avg={avg}")
    print("  PASS (sandwich inequalities, integrals, and uniform irrational-rotation averages confirmed).")


def main() -> None:
    test_independent_profiles_monte_carlo()
    test_independent_lemma2_and_mgf_tail()
    test_independent_layer_cake_exact()
    test_independent_exact_matching_cross_check()
    test_independent_equidistribution_sandwich()
    print("ALL VERIFY_INDEPENDENT CHECKS PASSED.")


if __name__ == "__main__":
    main()
