# How long must a shortest trap be? (2026-12-08)

Question: if <Σ> is orbit-infinite, is there a bound N, depending on the dimension and the number of orbits in the objects, such that a trap or a leak is a composite of at most N generators?

Notation as in v5/MT26.tex. Parameters:
- d = the maximal dim(X) over objects X (dimension relative to supp(X), as in the notes);
- K = the maximal |supp(X)| over objects X;
- n = the number of orbits of E = {(Z, z) : Z an object, z ∈ Z}. This bounds both the number of orbits of objects and the number of orbits inside each object. For a monoid, K = 0 and n = the number of orbits of X.

## Answer

- **Not with d and n alone.** The size K of the object supports is also needed: example L1 has d = 1 and n = 2, yet the shortest trap grows like Landau's function g(K).
- **Yes once K is added.** The bound depends only on the objects, not on the generators (their supports or how many orbits they form):
  N ≤ n³ (K+d+1)^{K+d} (K+2d+1)^{K+d} (K+3d+1)^{K+3d}, which is at most n³ (2K+4d+1)^{3K+5d}.
  It already holds for traps alone.
- **For monoids, yes in d and n alone:** N ≤ n³ (3d+1)^{5d}.

Checked by workflow wf_d4582eca-166: two independent refuters on the lemma, one on the counting, and one per lower-bound example. They found no errors, only the tightenings that are built in here.

## Shortening Lemma

Let w = f_1 ⋯ f_j be a trap witnessed by (x, S), where f_i ∈ Σ, f_i : X_{i-1} → X_i and X_0 = X_j = X.
- Put x_t = x f_1 ⋯ f_t.
- Let T_0 = S ∪ supp(f_1) ∪ ⋯ ∪ supp(f_j).
- Pick y_0 ∈ Gen_{T_0} Orbit_S(x) and z_0 ∈ Gen_{T_0} Orbit_S(xw), and let y_t, z_t be their images under f_1 ⋯ f_t. Since T_0 ⊇ supp(w), we get y_j = y_0 and z_j = z_0.
- Let R = supp(X) ∪ supp(xw) ∪ supp(y_0) ∪ supp(z_0). It has at most K + 3d atoms, since xw, y_0 and z_0 lie in X.

Suppose that for some s < t there is a π ∈ Aut_R(A) with (X_s, x_s, y_s, z_s)^π = (X_t, x_t, y_t, z_t).
Then w' = f_1 ⋯ f_s (f_{t+1} ⋯ f_j)^{π⁻¹} is a trap witnessed by (x, S), with x w' = x w, and it has j − (t − s) generators.

Proof.
- w' is a morphism of <Σ>: Σ is equivariant, X_t^{π⁻¹} = X_s, and X^{π⁻¹} = X because π fixes supp(X).
- x w' = (x_t f_{t+1} ⋯ f_j)^{π⁻¹} = (xw)^{π⁻¹} = xw, because π fixes supp(xw). So x w' ≠ x. In particular (s, t) ≠ (0, j).
- Likewise y_0 w' = y_0^{π⁻¹} = y_0 and z_0 w' = z_0.
- supp(w') lies in the union of the supp(f_i) for i ≤ s and the supp(f_i)^{π⁻¹} for i > t.
  Suppose an atom a of supp_S(y_0) were in some supp(f_i)^{π⁻¹}.
  Then a^π would be in supp(f_i); but a^π = a, as a ∈ R, and a ∉ T_0.
  So y_0 ∈ Gen_{supp(w')} Orbit_S(x), and the Fixing Lemma (a) says that w' generically fixes Orbit_S(x).
- The same argument with z_0 shows that w' generically fixes Orbit_S(xw') = Orbit_S(xw). ∎

Leaks: the same argument works with the triples (X_t, x_t, y_t) and R = supp(X) ∪ supp(y_0) ∪ {a}, where a is the lost atom. Since π fixes a, the atom a is still lost in xw' = (xw)^{π⁻¹}.

Corollary.
- The states (X_t, x_t, y_t, z_t) of a shortest trap lie in pairwise distinct R-orbits of Q = {(Z, x', y', z') : Z an object, x', y', z' ∈ Z}.
- So j + 1 ≤ #(R-orbits of Q).
- Counting: an equivariant set with p orbits, whose elements have supports of size ≤ m, has at most p (|R|+1)^m R-orbits. This gives the bound above.
- By the leak-to-trap lemma (formerly Appendix A of v5, now in loss-redundancy.md §6), an orbit-infinite <Σ> has a trap, so the bound holds for traps alone.
- A sharper count (unverified): n³ (K!)² (k+1)^{K+d} (k+d+1)^d (k+2d+1)^d, with k = |R| ≤ K + 3d. Here K! accounts for objects that are not strong. For monoids this is n³ (5d+1)^{3d}.

## Lower bounds (all orbit-infinite; shortest trap/leak computed exactly)

- **L1, objects with large supports** (d = 1, n = 2, one orbit of objects, one orbit of generators).
  - Objects: O_c = {c} × ((A ∖ C) ⊔ {⊥}) for tuples c ∈ A^(K) with entries C.
  - Generators: for σ ∈ Sym(K), g_{c,b} : O_c → O_{c∘σ} moves the tag from c to c∘σ, and sends b and ⊥ to ⊥.
  - A composite is an endomorphism only if ord(σ) divides its length.
  - So the shortest trap has length ord(σ), which is g(K) = exp((1+o(1)) √(K ln K)) for the best σ.
  - The cycle of objects is forced because the objects are tagged by the ordered tuple c.
- **Cycle of equivariant objects** X_0 → X_1 → ⋯ → X_{p−1} → X_0, copies of A ⊔ {⊥}: the shortest trap has length p, so the number of orbits of objects matters too.
- **L3, monoid** X = A^(d) ⊔ {⊥}: f_b permutes coordinates by σ, and sends tuples containing b to ⊥. The shortest trap has length ord(σ), which is g(d) for the best σ.
  The explorer (not independently verified) improves this to max lcm(ord ρ_1, ord ρ_2) over ρ_1, ρ_2 ∈ Sym(d), still with 2 orbits.
- **Example C, monoid with d = 1** (explorer; hand proof plus exhaustive search for L = 2..9; not independently verified). The shortest trap has length exactly (n−1)², and there are no leaks.
  - X = A × T with T = Z_L ⊔ {ι}, so n = L + 1.
  - α is equivariant: it rotates Z_L and fixes ι.
  - β_b, for a ≠ b: 0 ↦ 1, other u ↦ ι, ι ↦ ι.
  - β_b, at the atom b: 0 ↦ 1, u ↦ u+2 for u ≠ 0, ι ↦ 2.
  - A shortest trap is (β_b α^{L−1})^L, witnessed by ((b, ι), ∅).

## Other findings of the explorer (not independently verified)

- **Smaller witness set.** The witness set S can be shrunk to supp(X) ∪ (S ∩ (supp(x) ∪ supp(xw))). This follows from the Fixing Lemma (c) and Lemma (b) on generic points of an orbit. As a consequence, being a trap is decidable for one given morphism. So checking the composites of length ≤ N decides orbit-finiteness of <Σ>.
- **Smaller R.** R can be cut to K + 2d atoms by a case split on whether Orbit_S(xw) = Orbit_S(x).
- **Monoid, one top orbit, d = 1.** Then N = 1 for "trap or leak", since the first generator that moves the witness atom is a leak. For traps alone this fails: on A ⊔ {c_0, …, c_{q−1}}, with b ↦ c_0 and the c_v cycled, every trap has length ≥ q.
- **Monoid, d = 1.** (n−1)² ≤ N ≤ n³. Conjecture: N = Θ(n²).

## Gaps

| parameter | lower bound | upper bound |
| --- | --- | --- |
| K | about g(K) = e^{Θ(√(K log K))} | e^{O(K log K)} |
| d | e^{O(√(d log d))} | e^{O(d log d)} |
| n | n² | n³ |
