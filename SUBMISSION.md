# Submission — Erdős problem #1210

Exact finite computation for Erdős problem #1210 (pairwise coprime
A subset of [1,n), sum_{a in A} 1/(n-a) <= sum_{p<n} 1/p + O(1)?), which
remains open. Extends the July 2026 exact computation (2<=n<=1000) to
2<=n<=10000. December 2026 submissions on limiting laws explicitly leave the
pointwise bound open; no exact table beyond n=1000 was found on 2026-12-24.

## Result

For every 2<=n<=10000, M(n) = max_A sum 1/(n-a) and defect
D(n) = M(n) - sum_{p<n} 1/p were computed (results1210.jsonl.gz: witness A
and D for each n).

- D(n) <= 1 for all 2<=n<=10000, with equality exactly for n=2,3,4,6
  (extending the n<=1000 finding).
- For 16<=n<=10000 the largest defect is still at n=204:
  D(204)=0.969538935774...
- For 1001<=n<=10000 the largest defect is at n=1044: D=0.937237636895...

## Method

ILP (SciPy/HiGHS, solve1210.py): binary x_a, one constraint
sum_{a: p|a} x_a <= 1 per prime p<n (equivalent to pairwise coprime),
maximize sum x_a/(n-a). All 9999 instances solved with reported MIP gap 0.

## Verification and caveat

`python3 verify.py` (stdlib) certifies every witness: pairwise coprime,
D recomputed exactly with Fraction, D<=1, equality cases, maxima.
**Optimality of each witness is solver-trusted** (HiGHS gap-0 reports; no
independent dual certificate is included). The witnesses alone prove
D(n) >= stored values; D(n)<=1 in this range relies on solver optimality.
See ADVERSARIAL.md.


## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.

Repository: https://github.com/davidbp87-droid/erdos-1210-exact-table-10000
