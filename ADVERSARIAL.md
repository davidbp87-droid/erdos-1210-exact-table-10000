# Adversarial checks — #1210

- Stdlib verifier checks all 9999 witnesses: A subset of [1,n), pairwise
  coprime via prime-factor disjointness (different from the ILP prime-clique
  formulation), exact Fraction recomputation of D.
- Negative controls (all rejected): non-coprime set, element out of range,
  altered D value.
- Cross-check: results for n<=1000 reproduce the July 2026 report's claims
  (D<=1, equality only 2,3,4,6, max for n>=16 at n=204 with same value).
- Solver-trusted caveat: optimality (hence D(n)<=1 and the maxima) rests on
  HiGHS MIP gap-0 reports for all instances; dual bounds matched witness
  values to <5e-16 in floating point, but no exact rational dual certificate
  is supplied. Witness lower bounds on D(n) are unconditional.
- This is finite evidence only; the uniform O(1) question remains open.
