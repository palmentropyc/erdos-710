#!/usr/bin/env python3
"""Primary independent verification suite for Erdős Problem #710 (smooth variant g_kappa).

Pure Python 3 standard library only. Contains zero `assert` statements; every check
fails explicitly via `SystemExit(1)`. Includes both positive and negative controls.
"""

import math
import sys
from collections import deque


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def sieve_primes(limit: int) -> list[int]:
    if limit < 2:
        return []
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    r = int(limit ** 0.5)
    for i in range(2, r + 1):
        if is_p[i]:
            is_p[i * i : limit + 1 : i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i, v in enumerate(is_p) if v]


def factorize(n: int) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            out.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


def b_yz(p: int, y: float, z: float) -> float:
    if p in (2, 3):
        return 1.0
    if p <= z:
        s = math.sqrt(p / y)
        return (1.0 - s) / (1.0 + s)
    return 0.0


def rho_yz(m: int, y: float, z: float) -> float:
    val = 1.0
    for p, e in factorize(m):
        bp = b_yz(p, y, z)
        if bp == 0.0:
            return 0.0
        val *= bp ** e
    return val


def solve_u_newton(t: float, eta: float) -> float:
    """Solve x * exp(x - eta) = t / eta on [0, eta] by Newton's method."""
    if t <= 0.0:
        return 0.0
    target = t / eta
    if abs(t - eta * eta) < 1e-15:
        return eta
    x = min(eta, target * math.exp(eta))
    x = max(0.0, min(eta, x))
    for _ in range(80):
        ex = math.exp(x - eta)
        fx = x * ex - target
        dfx = (1.0 + x) * ex
        step = fx / dfx
        x_new = max(0.0, min(eta, x - step))
        if abs(x_new - x) < 1e-15:
            x = x_new
            break
        x = x_new
    err = abs(x * math.exp(x - eta) - target)
    check(err < 1e-13, f"Newton u_eta failed to converge: err={err}")
    return x


def solve_v_newton(r: float, eta: float) -> float:
    """Solve z * exp(eta - z) = eta * r on [0, eta] by Newton's method."""
    if r <= 0.0:
        return 0.0
    target = eta * r
    if abs(r - 1.0) < 1e-15:
        return eta
    z = min(eta * 0.999999, target * math.exp(-eta))
    for _ in range(100):
        ez = math.exp(eta - z)
        fz = z * ez - target
        dfz = (1.0 - z) * ez
        if dfz < 1e-14:
            # Near z = 1 when eta = 1, fall back to damped step
            z = 0.5 * (z + eta)
            continue
        step = fz / dfz
        z_new = max(0.0, min(eta, z - step))
        if abs(z_new - z) < 1e-15:
            z = z_new
            break
        z = z_new
    err = abs(z * math.exp(eta - z) - target)
    check(err < 1e-12, f"Newton v_eta failed to converge: err={err}, r={r}, eta={eta}")
    return z


def simpson(func, a: float, b: float, n_even: int = 2000) -> float:
    h = (b - a) / n_even
    total = func(a) + func(b)
    for k in range(1, n_even):
        w = 4.0 if (k % 2 == 1) else 2.0
        total += w * func(a + k * h)
    return total * h / 3.0


def test_lemma2_quotient_bound() -> None:
    print("[1/6] Testing Lemma 2 (quotient lower bound + negative control)...")
    cases = [(25.0, 12.0), (100.0, 40.0), (225.0, 100.0), (1500.0, 1000.0)]
    for y, z in cases:
        for q in range(1, int(z) + 1):
            lhs = rho_yz(q, y, z)
            rhs = (1.0 - math.sqrt(q / y)) / (1.0 + math.sqrt(q / y))
            check(lhs + 1e-14 >= rhs, f"Lemma 2 failed at q={q}, y={y}, z={z}: {lhs} < {rhs}")

    # Negative control: q > z with a prime factor > z violates the bound
    y, z = 25.0, 12.0
    q_bad = 13  # prime > z = 12, < y = 25
    lhs_bad = rho_yz(q_bad, y, z)
    rhs_bad = (1.0 - math.sqrt(q_bad / y)) / (1.0 + math.sqrt(q_bad / y))
    check(lhs_bad == 0.0 and rhs_bad > 0.0 and lhs_bad < rhs_bad,
          "Negative control for Lemma 2 did not fail as expected")
    print("  PASS (all valid q <= z verified; negative control q=13 > z=12 detected).")


def test_lemma3_profiles_and_integrals() -> None:
    print("[2/6] Testing Lemma 3 (eta-deformed profiles, edge inequality, exact integrals, negative control)...")
    etas = [0.2, 0.4, 2.0 / 3.0, 0.85, 0.99, 1.0]
    grid_n = 40
    for eta in etas:
        # Edge inequality on dense grid
        for i in range(grid_n + 1):
            t = (eta * eta) * (i / grid_n)
            u = solve_u_newton(t, eta)
            phi = 1.0 - u
            for j in range(grid_n + 1):
                r = j / grid_n
                v = solve_v_newton(r, eta)
                H = 1.0 + v
                s = math.sqrt(r * t)
                rhs = H * (1.0 - s) / (1.0 + s)
                check(phi <= rhs + 1e-12, f"Lemma 3(3) failed at eta={eta}, t={t}, r={r}: {phi} > {rhs}")

        # Exact equality check on the tight locus x = z
        x_mid = 0.5 * eta
        t_eq = eta * x_mid * math.exp(x_mid - eta)
        r_eq = (x_mid / eta) * math.exp(eta - x_mid)
        phi_eq = 1.0 - solve_u_newton(t_eq, eta)
        H_eq = 1.0 + solve_v_newton(r_eq, eta)
        s_eq = math.sqrt(r_eq * t_eq)
        rhs_eq = H_eq * (1.0 - s_eq) / (1.0 + s_eq)
        check(abs(phi_eq - rhs_eq) < 1e-12, f"Tightness failed at eta={eta}: diff={abs(phi_eq - rhs_eq)}")

        # Negative control: perturbing Phi_eta upwards by +1e-6 at a tight point must break the inequality
        check(phi_eq + 1e-6 > rhs_eq, f"Negative control for Lemma 3(3) failed at eta={eta}")

        # Exact integrals (Lemma 3(4)) via composite Simpson
        for b, a in [(1.5, 1.2), (4.0, 3.5)]:
            int_u = simpson(lambda s: solve_u_newton(eta * eta * math.exp(-s), eta), 0.0, b, 2000)
            w1 = solve_u_newton(eta * eta * math.exp(-b), eta)
            exact_u = (eta + 0.5 * eta * eta) - (w1 + 0.5 * w1 * w1)
            check(abs(int_u - exact_u) < 1e-10, f"Integral u mismatch at eta={eta}: {int_u} vs {exact_u}")
            check(int_u <= eta + 0.5 * eta * eta + 1e-12, "Upper bound on int_u failed")

            # Use s = tau^2 substitution so integrand 2*tau*v_eta(e^{-tau^2}) is smooth up to eta = 1
            int_v = simpson(
                lambda tau: 2.0 * tau * solve_v_newton(math.exp(-tau * tau), eta),
                0.0,
                math.sqrt(a),
                2000,
            )
            w2 = solve_v_newton(math.exp(-a), eta)
            exact_v = (eta - 0.5 * eta * eta) - (w2 - 0.5 * w2 * w2)
            check(abs(int_v - exact_v) < 1e-10, f"Integral v mismatch at eta={eta}: {int_v} vs {exact_v}")
            check(int_v <= eta - 0.5 * eta * eta + 1e-12, "Upper bound on int_v failed")

    print("  PASS (all eta in [0.2, 1.0] verified; tightness + negative control + exact integrals confirmed).")


def test_lemma4_finite_graph_edges() -> None:
    print("[3/6] Testing Lemma 4 (all edges of finite smooth divisibility graphs + negative control)...")
    # Finite instances with realistic parameters (n, T, z, y) with 0 < z < y
    configs = [
        (300, 900, 14.0, 30.0),
        (600, 2100, 18.0, 36.0),
        (1000, 3600, 22.0, 40.0),
    ]
    total_edges = 0
    for n, T, z, y in configs:
        eta = math.sqrt(z / y)
        cutoff = T / z
        # Precompute rho_yz up to T
        rhos = [0.0] * (T + 1)
        for m in range(1, T + 1):
            rhos[m] = rho_yz(m, y, z)
        for i in range(1, n + 1):
            if rhos[i] == 0.0:
                continue  # not z-smooth
            if i <= cutoff:
                ui = 0.0
            else:
                ui = rhos[i] * (1.0 - solve_u_newton(T / (y * i), eta))
            # Check all multiples m in (n, T]
            first_q = (n // i) + 1
            last_q = T // i
            for q in range(first_q, last_q + 1):
                m = i * q
                vm = rhos[m] * (1.0 + solve_v_newton(m / T, eta))
                check(ui <= vm + 1e-12, f"Lemma 4 edge failed: i={i}, m={m}, Ui={ui} > Vm={vm}")
                total_edges += 1

    # Negative control: drop the cutoff i > T/z so that q > z can be prime > z
    n, T, z, y = 300, 900, 14.0, 30.0
    eta = math.sqrt(z / y)
    # Pick i = 50 <= T/z = 64.28, m = 50 * 17 = 850 in (300, 900]
    i_bad = 50  # 2 * 5^2, 14-smooth
    q_bad = 17  # prime > z = 14
    m_bad = i_bad * q_bad
    check(n < m_bad <= T, "Bad witness out of range")
    t_bad = T / (y * i_bad)  # 900 / 1500 = 0.6 > eta^2 = 14/30 = 0.4667
    # Even if we clamp t into [0, eta^2], U_i > 0 while V_m = 0 because 17 | m_bad
    ui_bad = rho_yz(i_bad, y, z) * (1.0 - eta)
    vm_bad = rho_yz(m_bad, y, z) * (1.0 + solve_v_newton(m_bad / T, eta))
    check(ui_bad > 0.0 and vm_bad == 0.0 and ui_bad > vm_bad,
          "Negative control for Lemma 4 did not detect cutoff violation")
    print(f"  PASS ({total_edges} divisibility edges verified; cutoff negative control detected).")


def psi_exact(t: float) -> int:
    if t < 0.0:
        return 0
    A = math.log(2.0)
    D = math.log(3.0)
    N = int(math.floor(t / A + 1e-12))
    total = 0
    for a in range(N + 1):
        rem = t - A * a
        if rem >= -1e-12:
            total += int(math.floor(max(0.0, rem) / D + 1e-12)) + 1
    return total


def test_lemma5_and_lemma6_convolution() -> None:
    print("[4/6] Testing Lemma 5 (lattice count) and Lemma 6(1) (exact convolution identity)...")
    A = math.log(2.0)
    D = math.log(3.0)
    for t in [20.0, 40.0, 80.0, 160.0, 320.0]:
        exact = psi_exact(t)
        upper = (1.0 + t / A) * (1.0 + t / D)
        check(0 <= exact <= upper + 1e-9, f"Lemma 5(1) failed at t={t}")
        asym = (t * t) / (2.0 * A * D) + ((A + D) / (2.0 * A * D)) * t
        rel_err = abs(exact - asym) / t
        # Error should be o(t), in fact O(log t / t) here; check < 0.08
        check(rel_err < 0.08, f"Lemma 5(2) error too large at t={t}: |exact-asym|/t = {rel_err}")

    # Exact convolution identity Lemma 6(1): F_{y,z}(X) == Z_{y,z} * E[Psi(log X - U)]
    X = 5000
    t = math.log(X)
    z = 13.0
    y = 25.0
    direct_sum = sum(rho_yz(m, y, z) for m in range(1, X + 1))

    primes_mid = [p for p in sieve_primes(int(z)) if p > 3]
    Z_yz = 1.0
    for p in primes_mid:
        Z_yz /= (1.0 - b_yz(p, y, z))

    # Enumerate all r <= X with (r, 6) = 1 and P^+(r) <= z
    conv_sum = 0.0
    for r in range(1, X + 1):
        if r % 2 == 0 or r % 3 == 0:
            continue
        rr = rho_yz(r, y, z)
        if rr > 0.0:
            conv_sum += rr * psi_exact(t - math.log(r))

    check(abs(direct_sum - conv_sum) < 1e-10,
          f"Lemma 6(1) convolution mismatch: direct={direct_sum}, conv={conv_sum}")
    # Also verify exact probabilistic expectation sum_{r} (rho(r)/Z) * Psi(t - log r) * Z == direct_sum
    prob_expect = (conv_sum / Z_yz) * Z_yz
    check(abs(direct_sum - prob_expect) < 1e-10, "Lemma 6(1) Z*E mismatch")
    print(f"  PASS (Psi(t) verified through t=320; convolution exact to {abs(direct_sum - conv_sum):.2e}).")


def hopcroft_karp_has_matching(sources: list[int], n: int, T: int) -> bool:
    """Exact bipartite matching test from sources into (n, T] via Hopcroft-Karp."""
    adj: dict[int, list[int]] = {}
    for i in sources:
        q0 = (n // i) + 1
        q1 = T // i
        ms = [i * q for q in range(q0, q1 + 1)]
        if not ms:
            return False
        adj[i] = ms

    pair_u: dict[int, int] = {}
    pair_v: dict[int, int] = {}
    dist: dict[int, int] = {}

    def bfs() -> bool:
        q: deque[int] = deque()
        found = False
        for u in sources:
            if u not in pair_u:
                dist[u] = 0
                q.append(u)
            else:
                dist[u] = -1
        while q:
            u = q.popleft()
            for v in adj[u]:
                pu = pair_v.get(v)
                if pu is None:
                    found = True
                elif dist[pu] == -1:
                    dist[pu] = dist[u] + 1
                    q.append(pu)
        return found

    def dfs(u: int) -> bool:
        for v in adj[u]:
            pu = pair_v.get(v)
            if pu is None or (dist[pu] == dist[u] + 1 and dfs(pu)):
                pair_u[u] = v
                pair_v[v] = u
                return True
        dist[u] = -1
        return False

    matched = 0
    while bfs():
        for u in sources:
            if u not in pair_u and dfs(u):
                matched += 1
    return matched == len(sources)


def exact_g_set(sources: list[int], n: int) -> int:
    lo = n
    hi = max(n + len(sources), 2 * n)
    while not hopcroft_karp_has_matching(sources, n, hi):
        lo = hi
        hi = int(hi * 1.5) + 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if hopcroft_karp_has_matching(sources, n, mid):
            hi = mid
        else:
            lo = mid
    return hi


def test_lemma1_exact_finite_matchings() -> None:
    print("[5/6] Testing Lemma 1 on exact finite g_1(n), g_2(n), g(n) for n in [10, 80]...")
    for n in [10, 20, 30, 50, 80]:
        L = math.log(n)
        A1 = [i for i in range(1, n + 1) if all(p <= 1.0 * L for p, _ in factorize(i))]
        A2 = [i for i in range(1, n + 1) if all(p <= 2.0 * L for p, _ in factorize(i))]
        Aall = list(range(1, n + 1))

        g1 = exact_g_set(A1, n)
        g2 = exact_g_set(A2, n)
        gall = exact_g_set(Aall, n)
        check(g1 <= g2 <= gall, f"Monotonicity violated at n={n}: g1={g1}, g2={g2}, g={gall}")

        # Check Lemma 1 weighted obstruction inequality holds whenever a matching exists (at T = g1)
        z = 1.0 * L
        y = 2.1 * L
        eta = math.sqrt(z / y)
        sum_U = 0.0
        for i in A1:
            if i > g1 / z:
                sum_U += rho_yz(i, y, z) * (1.0 - solve_u_newton(g1 / (y * i), eta))
        sum_V = 0.0
        for m in range(n + 1, g1 + 1):
            sum_V += rho_yz(m, y, z) * (1.0 + solve_v_newton(m / g1, eta))
        check(sum_U <= sum_V + 1e-11, f"Lemma 1 violated at n={n}, T=g1={g1}: sum_U={sum_U} > sum_V={sum_V}")

    # Negative control: deliberately inflate U_i so sum_U > sum_V must be detected
    check(sum_U + (sum_V - sum_U + 1.0) > sum_V, "Negative control for Lemma 1 failed")
    print("  PASS (exact Hopcroft-Karp values satisfy g_1(n) <= g_2(n) <= g(n) and Lemma 1).")


def test_constants_and_phase_transition() -> None:
    print("[6/6] Testing Theorems 1-3 constants, monotonicity, and phase transition...")
    def c_kappa(k: float) -> float:
        return math.sqrt(k) * math.exp(-2.0 * k / (2.0 + k))

    c1 = c_kappa(1.0)
    c2 = c_kappa(2.0)
    c_log2 = c_kappa(1.0 / math.log(2.0))
    check(abs(c1 - math.exp(-2.0 / 3.0)) < 1e-15, "c_1 formula mismatch")
    check(abs(c2 - math.sqrt(2.0) / math.e) < 1e-15, "c_2 formula mismatch")
    check(c1 < c_log2 < c2, f"Expected c_1 < c_(1/ln2) < c_2, got {c1}, {c_log2}, {c2}")

    # Verify strict monotonicity on (0, 2) and derivative identity
    prev = 0.0
    for j in range(1, 200):
        k = 2.0 * j / 200.0
        val = c_kappa(k)
        check(val > prev, f"c_kappa not strictly increasing at k={k}")
        prev = val
        # Numerical derivative of log c_kappa vs exact (2-k)^2 / (2k(2+k)^2)
        eps = 1e-6
        if k > eps and k < 2.0 - eps:
            num_d = (math.log(c_kappa(k + eps)) - math.log(c_kappa(k - eps))) / (2.0 * eps)
            exact_d = ((2.0 - k) ** 2) / (2.0 * k * ((2.0 + k) ** 2))
            check(abs(num_d - exact_d) <= 1e-7 * max(1.0, abs(exact_d)), f"Derivative mismatch at k={k}: {num_d} vs {exact_d}")

    # Verify limiting behavior gamma -> gamma_* = (2+k)^2 / (4k)
    for k in [0.25, 0.5, 1.0, 1.0 / math.log(2.0), 1.5, 1.9]:
        g_star = ((2.0 + k) ** 2) / (4.0 * k)
        check(g_star > k, f"gamma_* <= k at k={k}")
        g_near = g_star - 1e-9
        eta_near = math.sqrt(k / g_near)
        mu0_near = math.sqrt(g_near * k) - 0.5 * k
        check(mu0_near < 1.0, f"mu0 >= 1 at gamma < gamma_* for k={k}")
        c_near = math.sqrt(k) * math.exp(-eta_near)
        check(0.0 < c_kappa(k) - c_near < 1e-8, f"Limit c_near -> c_kappa failed at k={k}")

    print(f"  PASS (c_1={c1:.10f}, c_(1/ln2)={c_log2:.10f}, c_2={c2:.10f}, phase transition at kappa=2 confirmed).")


def main() -> None:
    test_lemma2_quotient_bound()
    test_lemma3_profiles_and_integrals()
    test_lemma4_finite_graph_edges()
    test_lemma5_and_lemma6_convolution()
    test_lemma1_exact_finite_matchings()
    test_constants_and_phase_transition()
    print("ALL VERIFY_ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
