#!/usr/bin/env python3
"""Independent stdlib verifier for results1210.jsonl.gz.
For every 2<=n<=10000: A subset of [1,n), pairwise coprime (checked via
prime-factor disjointness), D recomputed exactly with Fraction and compared
to stored float. Optimality of A is solver-trusted (HiGHS gap 0 recorded);
this verifier certifies the witnesses and defect values, not optimality.
"""
import gzip, json, sys
from fractions import Fraction

def spf_upto(N):
    spf = list(range(N + 1))
    for i in range(2, int(N ** .5) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf

def check_row(n, A, Dstored, spf, psum):
    assert A == sorted(set(A)), n
    assert all(1 <= a < n for a in A), n
    used = set()
    for a in A:
        x = a
        while x > 1:
            p = spf[x]
            assert p not in used, (n, a, p)
            used.add(p)
            while x % p == 0:
                x //= p
    D = sum(Fraction(1, n - a) for a in A) - psum[n]
    assert abs(float(D) - Dstored) < 1e-12, (n, float(D), Dstored)
    return D

def main():
    spf = spf_upto(10000)
    primes = [i for i in range(2, 10001) if spf[i] == i]
    psum = [Fraction(0)] * 10002
    s = Fraction(0); pi = 0
    for n in range(2, 10002):
        while pi < len(primes) and primes[pi] < n:
            s += Fraction(1, primes[pi]); pi += 1
        psum[n] = s
    rows = [json.loads(l) for l in gzip.open("results1210.jsonl.gz", "rt")]
    assert [r["n"] for r in rows] == list(range(2, 10001))
    Ds = {}
    for r in rows:
        assert r["gap"] == 0.0
        Ds[r["n"]] = check_row(r["n"], r["A"], r["D"], spf, psum)
    assert all(D <= 1 for D in Ds.values())
    assert [n for n, D in Ds.items() if D == 1] == [2, 3, 4, 6]
    m16 = max((D, n) for n, D in Ds.items() if n >= 16)
    m1001 = max((D, n) for n, D in Ds.items() if n >= 1001)
    print(f"rows OK: {len(rows)}")
    print(f"D(n)<=1 for all 2<=n<=10000; equality exactly n=2,3,4,6")
    print(f"max D for n>=16: n={m16[1]} D={float(m16[0]):.12f}")
    print(f"max D for n>=1001: n={m1001[1]} D={float(m1001[0]):.12f}")
    # negative controls
    for name, (n, A, D) in {
        "non-coprime": (20, [6, 10], 0.0),
        "out of range": (20, [20], 0.0),
        "altered D": (20, rows[18]["A"], rows[18]["D"] + 0.1),
    }.items():
        try:
            check_row(n, A, D, spf, psum)
        except AssertionError:
            print(f"negative control {name}: rejected")
        else:
            print(f"negative control {name}: NOT REJECTED"); sys.exit(1)
    print("ALL CHECKS PASS")

if __name__ == "__main__":
    main()
