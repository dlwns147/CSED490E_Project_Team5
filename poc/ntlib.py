"""ntlib (PREREG_DIFF EUL-LIB, 2026-11-30): a small generic number-theory toolkit offered to the model in the Project Euler sandbox, written and fixed
before any never-right problem statement was read; the list is the standard competitive-programming kit for large-n summatory problems.
Every function is exact (Python ints) unless a modulus is given; each is tested against brute force by test() below.
  primes_upto(n)                  list of primes <= n (numpy sieve)
  prime_pi(n)                     number of primes <= n                      (Lucy_Hedgehog, O(n^(3/4)), numpy; practical to ~1e12)
  prime_sum(n, k=1, mod=None)     sum of p^k over primes p <= n              (k = 0, 1, 2; exact for n <= 1e10 when k = 1, else give mod)
  totient_sum(n, mod=None)        sum_{i<=n} phi(i)                          (Dirichlet hyperbola + memo, sieve to n^(2/3))
  mertens(n)                      sum_{i<=n} mu(i)
  divisor_count_sum(n)            sum_{i<=n} d(i)                            (hyperbola, O(sqrt n))
  divisor_sum_sum(n, mod=None)    sum_{i<=n} sigma(i)                        (O(sqrt n))
  berlekamp_massey(seq, p)        shortest linear recurrence mod prime p     (returns coefficients c with s_n = sum c_i s_{n-1-i})
  linear_rec_nth(seq, n, p)       n-th term (0-based) of the recurrence found from seq, mod p (Kitamasa, O(d^2 log n))
  binom_mod(n, k, p)              C(n, k) mod prime p (Lucas)
  crt(residues, moduli)           (x, M) with x = r_i mod m_i (moduli need not be coprime; None if inconsistent)"""
import math
import numpy as np
from functools import lru_cache


def primes_upto(n):
    if n < 2:
        return []
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].tolist()


def _lucy(n, k, mod):
    r = math.isqrt(n); V = [n // i for i in range(1, r + 1)]; V += list(range(V[-1] - 1, 0, -1))
    if mod is None:
        if k == 0:
            S = {v: v - 1 for v in V}
        elif k == 1:
            S = {v: v * (v + 1) // 2 - 1 for v in V}
        else:
            S = {v: v * (v + 1) * (2 * v + 1) // 6 - 1 for v in V}
    else:
        f = {0: lambda v: (v - 1) % mod, 1: lambda v: (v * (v + 1) // 2 - 1) % mod, 2: lambda v: (v * (v + 1) * (2 * v + 1) // 6 - 1) % mod}[k]
        S = {v: f(v) for v in V}
    for p in range(2, r + 1):
        if S[p] != S[p - 1]:
            sp = S[p - 1]; p2 = p * p; pk = p ** k
            for v in V:
                if v < p2:
                    break
                if mod is None:
                    S[v] -= pk * (S[v // p] - sp)
                else:
                    S[v] = (S[v] - pk * (S[v // p] - sp)) % mod
    return S[n]


def prime_pi(n):
    if n < 2:
        return 0
    r = math.isqrt(n); V = np.array([n // i for i in range(1, r + 1)] + list(range(n // r - 1, 0, -1)), dtype=np.int64)
    S = V - 1; idx = lambda v: np.where(v <= r, len(V) - v, n // np.maximum(v, 1) - 1)
    for p in range(2, r + 1):
        sp = S[len(V) - (p - 1)] if p - 1 >= 1 else 0
        if S[len(V) - p] != sp:
            m = V >= p * p
            if not m.any():
                break
            vv = V[m] // p; S[m] -= S[idx(vv)] - sp
    return int(S[0])


def prime_sum(n, k=1, mod=None):
    if n < 2:
        return 0
    if k == 0 and mod is None:
        return prime_pi(n)
    return _lucy(n, k, mod)


def _phi_mu_sieve(m):
    phi = np.arange(m + 1, dtype=np.int64); mu = np.ones(m + 1, dtype=np.int64); mu[0] = 0; isp = np.ones(m + 1, dtype=bool); isp[:2] = False
    for p in range(2, m + 1):
        if isp[p]:
            isp[2 * p::p] = False; phi[p::p] -= phi[p::p] // p; mu[p::p] *= -1; mu[p * p::p * p] = 0
    return phi, mu


def totient_sum(n, mod=None):
    if n <= 0:
        return 0
    m = min(max(10, int(n ** (2 / 3)) + 1), n, 4_000_000); phi, _ = _phi_mu_sieve(m)
    small = np.cumsum(phi); memo = {}      # int64 is exact here: Phi(4e6) < 5e12

    def F(x):
        if x <= m:
            return int(small[x]) if mod is None else int(small[x]) % mod
        if x in memo:
            return memo[x]
        res = x * (x + 1) // 2; i = 2
        while i <= x:
            q = x // i; j = x // q; res -= (j - i + 1) * F(q); i = j + 1
        res = res if mod is None else res % mod; memo[x] = res; return res
    return F(n)


def mertens(n):
    if n <= 0:
        return 0
    m = min(max(10, int(n ** (2 / 3)) + 1), n, 4_000_000); _, mu = _phi_mu_sieve(m); small = np.cumsum(mu); memo = {}

    def M(x):
        if x <= m:
            return int(small[x])
        if x in memo:
            return memo[x]
        res = 1; i = 2
        while i <= x:
            q = x // i; j = x // q; res -= (j - i + 1) * M(q); i = j + 1
        memo[x] = res; return res
    return M(n)


def divisor_count_sum(n):
    r = math.isqrt(n)
    return 2 * sum(n // i for i in range(1, r + 1)) - r * r


def divisor_sum_sum(n, mod=None):
    res = 0; i = 1
    while i <= n:
        q = n // i; j = n // q; res += q * (i + j) * (j - i + 1) // 2; i = j + 1
    return res if mod is None else res % mod


def berlekamp_massey(seq, p):
    s = [x % p for x in seq]; C, B = [1], [1]; L, m, b = 0, 1, 1
    for n_ in range(len(s)):
        d = s[n_]
        for i in range(1, L + 1):
            d = (d + C[i] * s[n_ - i]) % p
        if d == 0:
            m += 1; continue
        T = C[:]; coef = d * pow(b, p - 2, p) % p
        C = C + [0] * (len(B) + m - len(C))
        for i in range(len(B)):
            C[i + m] = (C[i + m] - coef * B[i]) % p
        if 2 * L <= n_:
            L, B, b, m = n_ + 1 - L, T, d, 1
        else:
            m += 1
    return [(-c) % p for c in C[1:L + 1]]


def linear_rec_nth(seq, n, p):
    c = berlekamp_massey(seq, p); d = len(c)
    if d == 0:
        return 0
    if n < len(seq):
        return seq[n] % p

    def mul(a, b):
        r = [0] * (2 * d - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    r[i + j] = (r[i + j] + x * y) % p
        for i in range(2 * d - 2, d - 1, -1):
            if r[i]:
                for j in range(d):
                    r[i - 1 - j] = (r[i - 1 - j] + r[i] * c[j]) % p
        return r[:d]
    res = [1] + [0] * (d - 1); base = [0, 1] + [0] * (d - 2) if d > 1 else [c[0]]; e = n
    while e:
        if e & 1:
            res = mul(res, base)
        base = mul(base, base); e >>= 1
    return sum(res[i] * seq[i] for i in range(d)) % p


def binom_mod(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    while n or k:
        a, b = n % p, k % p
        if b > a:
            return 0
        num = den = 1
        for i in range(b):
            num = num * (a - i) % p; den = den * (i + 1) % p
        res = res * num * pow(den, p - 2, p) % p; n //= p; k //= p
    return res


def crt(residues, moduli):
    x, M = 0, 1
    for r, m in zip(residues, moduli):
        g = math.gcd(M, m)
        if (r - x) % g:
            return None
        l = M // g * m; t = ((r - x) // g * pow(M // g, -1, m // g)) % (m // g); x = (x + M * t) % l; M = l
    return x, M


def test():
    from sympy import totient, mobius, primerange, divisor_count, divisor_sigma
    for n in (1, 2, 10, 97, 1000, 12345):
        ps = list(primerange(2, n + 1))
        assert prime_pi(n) == len(ps), ("pi", n)
        assert prime_sum(n, 1) == sum(ps) and prime_sum(n, 2) == sum(q * q for q in ps), ("ps", n)
        assert prime_sum(n, 1, 1000003) == sum(ps) % 1000003
        assert totient_sum(n) == sum(int(totient(i)) for i in range(1, n + 1)), ("phi", n)
        assert mertens(n) == sum(int(mobius(i)) for i in range(1, n + 1)), ("mu", n)
        assert divisor_count_sum(n) == sum(int(divisor_count(i)) for i in range(1, n + 1))
        assert divisor_sum_sum(n) == sum(int(divisor_sigma(i)) for i in range(1, n + 1))
    assert prime_pi(10 ** 7) == 664579 and totient_sum(10 ** 6) == 303963552392 and mertens(10 ** 6) == 212
    fib = [0, 1]
    for _ in range(40):
        fib.append(fib[-1] + fib[-2])
    p = 10 ** 9 + 7
    assert berlekamp_massey(fib, p) == [1, 1] and linear_rec_nth(fib[:20], 40, p) == fib[40] % p
    assert linear_rec_nth(fib[:20], 10 ** 18, p) == linear_rec_nth(fib[:30], 10 ** 18, p)
    assert binom_mod(10, 3, 7) == 120 % 7 and binom_mod(1000, 500, 13) == math.comb(1000, 500) % 13
    assert crt([2, 3, 2], [3, 5, 7]) == (23, 105) and crt([1, 2], [4, 6]) is None
    print("ntlib: all tests passed")


if __name__ == "__main__":
    test()
