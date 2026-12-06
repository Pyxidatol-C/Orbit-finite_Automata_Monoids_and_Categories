# MT26, version 4

`MT26.tex` is a clean rewrite. It does not mark changes. Its baseline is v3, which is archived in `../experiment/v3/` (that folder has the marked and clean PDFs).

To build, run this twice from this folder:

```
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=aux MT26.tex
```

The output is `aux/MT26.pdf`, 28 pages. The class is still tufte-handout. All footnotes are gone. Examples and sketches sit in unnumbered margin notes (`\marginnote`).

## Structure

The proof starts with a special case and drops one assumption per section.

| § | Content |
|---|---------|
| intro | The category ⟨Σ⟩ and Lemma 1 (orbit-finite iff bounded supports). |
| 1 Preliminaries | 1.1 Orbits: Orbit_S(x), supp_S(x), the standard facts, and the agreement principle. 1.2 Dimension and generic points: #_T X for a general X (Def 2); unnumbered lemmas on the support and dimension of an orbit, on the generic points of an orbit, and on the generic points of a set. 1.3 Morley measure: μ (Def 3), an unnumbered lemma on its monotonicity, and the Transport Lemma. 1.4 Generic fixing: the Fixing Lemma, parts (a)–(c). |
| 2 Pumps | Def 4 (Trap only); leaks (unnumbered definition, with (Loss)); the Transfer Lemma, for pumps and leaks; Claim 5 (a pump or a leak implies orbit-infinite; one bullet per kind). |
| 3 The induction | Theorem 6 (no pumps implies orbit-finite); sealed categories (no pumps and no leaks) and Theorem 7 (if ⟨Σ⟩ is sealed, it is orbit-finite), with the plan: Theorem 7 by induction, then §8; the base case (one paragraph: finite objects, so bounded supports) and the standing inductive hypothesis, for Theorem 7 (it stands until the end of §7). |
| 4 Generators acting trivially on generic points | 4.1 Strong objects and renaming: Lemma 8, Def 9 (renaming x^{X→Y}, for x ∈ #_{supp Y} X), Lemma 10 (Renaming); when a single morphism acts canonically (unnumbered definition). 4.2 Generically trivial generators: (†), Lemma 11 ((†) is closed under composition), Def 12; the note "⟨Δ⟩ must be sealed"; Prop 13 (Canonical action: if Δ is generically trivial and ⟨Δ⟩ is sealed, every morphism of ⟨Δ⟩ acts canonically; Step 2 ends in a pump or a leak). 4.3 Quotient, for generically trivial Δ with ⟨Δ⟩ sealed: X/Z and Δ′, Claims 14–16, Prop 17. |
| 5 Top generators, strong objects | top/low; Claim 18 (f is top iff it maps #_S X onto #_S Y; then supp_Y(xf) = supp_X(x)); Claim 19 (all morphisms are top); X* and f* (Claims 20–22); Factorisation (Lemma 23), Prop 24. |
| 6 Top generators | Named objects, Lemma 25 (Naming), Prop 26. |
| 7 All generators | Σ_top, Σ_low, Γ and Γ′; Claims 27, 28; Prop 29; Remark 30. |
| 8 From leaks to pumps | Theorem 6 from Theorem 7: Lemma 31 (a leak yields a pump), proved through Claims 32–35 (formerly §2.1). |

The inductive hypothesis is used in Prop 17 (for Δ′) and in Prop 29 (for Γ′).

## Notation, v3 to v4

| v3 | v4 |
|----|----|
| [x]_S | Orbit_S(x) |
| supp(X →f Y) = supp(graph of f) ∪ supp(Y), and supp(f) | supp(f) only: the support of f as a graph. It contains supp(X) but not necessarily supp(Y); supp(Y) is added explicitly where needed (the user's choice, 2026-12-05) |
| \underline{X}_T, for an object X | #_T X, defined for any orbit-finite finitely supported X |
| \underline{[x]_S}_T | #_T Orbit_S(x) |
| φ in the Transfer Lemma | an injection u ↦ \underline{u} (the underline is free now) |
| x^{a⃗ ↦ b⃗}, with the objects named | x^{X→Y}, for any strong X and Y in the same orbit |
| tags (a⃗, c⃗) on the objects of Δ′ | X/Z, tagged by the pair (X, Z) |
| Lemmas A–D | dropped; each section ends with a proposition |

## Numbering, v3 to v4

| v3 | v4 |
|----|----|
| Lemma 1 | Lemma 1 |
| Def 2 (pump) | Def 4 |
| Remark 3 | dropped (unused) |
| Claim 4 | Claim 5 |
| Theorem 5 | Theorem 6 |
| Def 6 (Morley measure) | Def 2 (dim, #_T) and Def 3 (μ) |
| Lemma A, Claims 7, 8 | §7: Claims 27, 28, Prop 29 |
| Claim 9 | Claim 19, with the new Claim 18 |
| Lemma B | Lemma 25, Prop 26 |
| Claim 10 (μ(#_T X) = μ(X)) | part (a) of the unnumbered measure lemma in §1.3 |
| Claims 11, 12, 13 | Claims 20, 21, 22 |
| Def 14 (generically trivial) | Def 12 |
| Lemma C | Lemma 23, Prop 24 |
| Prop 15 (canonical action) | Prop 13; the loss case of its Step 2 became Lemma 31 |
| Lemma D, Claims 16, 17 | Claims 14, 15, 16, Prop 17 |
| §7 (the induction), Remark 18 | §3, the propositions of §§4–7, Remark 30 |
| Fixing Lemma, Transfer Lemma (unnumbered) | the same, in §1.4 and §2 |

New in v4: the unnumbered lemmas of §1 and the Transport Lemma, Theorem 7 (sealed), Lemma 31 (leaks), Lemma 8, Def 9, Lemma 10, Lemma 11 and Claim 18.

Lemma 12 was added after the first v4 draft, so every number from 12 on went up by one (old Theorem 12 became 13, and so on up to old Remark 34, which became 35). Later, Lemma 12's proof was split into Claims 13–16, in a subsection of its own (§2.1), so every number from 13 on went up by four (Theorem 13 became 17, and so on up to Remark 35, which became 39). After that, at the user's request, the basic lemmas of §1 lost their numbers: Lemmas 3, 4, 5 and 7 became unnumbered lemmas, Lemma 8 became the Transport Lemma, Def 6 became Def 3, and every number from 9 on went down by five (Def 9 became 4, and so on up to Remark 39, which became 34). Then §4 was reordered to start from canonical action, with the quotient before (†): Def 16 and Prop 20 are new, old Lemma 16, Def 17 and Prop 18 became Lemma 21, Def 22 and Prop 23, old Claims 19–21 became Claims 17–19, old Prop 22 became Prop 24, and every number from 23 on went up by two (Claim 23 became 25, and so on up to Remark 34, which became 36). Then leaks were carried through the induction, and §2.1 became §8, the last section: Lemma 7 and Claims 8–11 became Lemma 33 and Claims 34–37; Theorem 12 became Theorem 7, followed by the new Theorem 8 (sealed); and every number from 13 to 36 went down by four (Lemma 13 became 9, and so on up to Remark 36, which became 32). Loss pumps were then renamed leaks; no numbers changed. Finally, after the independent review, unused material was dropped and §4 was reordered back to (†) first: Remark 5, Def 12 and Prop 20 were removed (Prop 20's statement went to Prop 16's place), and Claim 18 is new. So Claims 6–11 became 5–10; Lemma 17, Def 18 and Prop 19 became Lemma 11, Def 12 and Prop 13; Claims 13–15 became 14–16; Prop 16 became Prop 17; and every number from 21 on went down by two (Claim 21 became 19, and so on up to Claim 37, which became 35). The tables here use the current numbers.

## Decisions

- **§4 order: (†), then canonical action, then the quotient** (2026-12-05). For a while §4 started from canonical action (the user's earlier suggestion): a Def 12 asked every morphism of ⟨Δ⟩ to act canonically, the quotient came next, and only then (†) and Prop 19. The independent review noted that for sealed ⟨Δ⟩ the two definitions agree, and the user asked for the merge. Now a single morphism X →f Y acts canonically if xf = x^{X→Y} for every x ∈ #_{supp Y} X (an unnumbered definition in §4.1). §4.2 has (†), Lemma 11, Def 12 (generically trivial) and Prop 13 (Canonical action: then every morphism of ⟨Δ⟩ acts canonically). §4.3, the quotient, assumes that Δ is generically trivial and ⟨Δ⟩ is sealed, gets canonical action from Prop 13, and ends with Prop 17. The §4 intro is a two-sentence roadmap.
  - There is no intermediate step "every generator acts canonically". The user asked whether canonical generators give canonical composites; they need not. On X_b = {b} × (A ∖ {b}), with π swapping b and b′, let f: X_b → X_{b′} send (b, b′) to (b′, d) and every other x to x^π, and let g: X_{b′} → X_b send y to y^π. Both act canonically: (b, b′) is not in #_{supp X_{b′}} X_b. But fg moves the generic point (b, b′) of X_b to (b, d) and fixes all other points, and it is a pump witnessed by ((b, b′), {b}). The composite does act canonically on #_{supp Y ∪ supp Z} X (Lemma 11(b)), which is all that (†) needs. The margin note "⟨Δ⟩ must be sealed" (p. 12, beside the lead-in to Prop 13) gives this example.
  - The diagram beside Prop 29 (p. 25) has four nodes: Props 17, 24, 26, 29.
- **Running examples, one per big step** (the user's request). Each sits in the margin where its section starts, headed "Running example of this section":
  - §4 (generically trivial): e_a on A ⊔ {⋄}, sending ⋄ to a and fixing the atoms; ⟨Δ⟩ = {id, e_a}; it acts canonically, and the quotient lowers the measure from (1, 1) to (0, 2) (pp. 10, 14);
  - §5 (top): the swap s and e_bc on A^(2) ⊔ {⋄}; every morphism acts on the pairs as the identity or the swap, (−)* records which, and blocks such as e_bc and s e_bc s = e_cb are generically trivial (p. 19);
  - §7 (all generators): the e_a of §4 together with the low maps l_a, whose image {a, ⋄} has measure (0, 2) (p. 23).
  The intro's f_a stays the running example of §§1–3, and the top/low note still refers to it.
- **Claim 5 sketch** (p. 8): top down, for n = 3, each x_i is first fixed by f_1, …, f_{i−1} (they generically fix its orbit and cannot see its atoms outside S), then moved by f_i, then trapped, as f_{i+1}, …, f_n fix x_i f_i by (Trap). A three-row figure shows this; the f_a instance follows in the same note.
- **Generically trivial (Def 12).** The definition no longer needs named objects or (−)*. It says that the objects are strong and lie in one orbit, and that every generator satisfies (†): xf = x^{X→Y} on #_{supp f ∪ supp Y} X. Claim 22 proves the direction §5 needs: if f* = id_{Z*}, then f satisfies (†) (the converse was dropped as unused).
- **supp(f) is the graph support.** At first v4 took supp(f) to be the support of the triple (X, f, Y). The user prefers the graph. Their point: when bounding the supports of morphisms, it makes no difference whether the codomain's support is included, because there are only orbit-finitely many objects, so their supports are bounded. This principle is stated once, right after ⟨Σ⟩ is defined in the intro. After that, proofs only bound the graph and add object supports where needed, without fuss:
  - Lemma 1's proof bounds the objects' supports by K, so supp(f) ∪ supp(Y) has at most N + K atoms;
  - (†) quantifies over #_{supp(f) ∪ supp(Y)} X, as the right-hand side x^{X→Y} needs x to avoid supp(Y);
  - Lemma 11;
  - Prop 13, Steps 1 and 3;
  - Claim 15: the renaming on Y_{i+1} \ Y_i is supported by supp(h_i) ∪ supp(h_{i+1}) ∪ supp(f_{i+1}) ∪ supp(X_{i+1}), as supp(X_n) ⊆ supp(h_i); at most 2N' + N_Δ + k atoms;
  - Claim 16: S' includes supp(X_i), and T contains every supp(X_j);
  - Claim 18, for any finite S ⊇ supp(f) ∪ supp(Y); f* and Claims 20–21 use S = supp(f) ∪ supp(Y);
  - Lemma 25(a).

  Claim 28 bounds no supports: the composites with nonempty domain are the image of an equivariant function Φ on pairs (f_0, h) ∈ Γ × ⟨Γ′⟩. The morphisms with empty domain are set aside, each determined by its codomain: there, the codomain ∅ × {Z} = ∅ of h would not determine Z. Endomorphisms and domains need nothing extra, as the graph support contains supp(X).
- **§1 is light** (the user's request): its basic lemmas are unnumbered, routine proofs are omitted, and later sections use these facts without citing them.
  - The support and dimension of an orbit (formerly Lemma 3): S ⊇ supp(Orbit_S(x)) ⊇ supp(x) ∩ S, so supp_{Orbit_S(x)}(y) = supp_S(y), with the dim and #_T formulas. There is no proof block. Two sentences before the lemma give the reason, using a new standard fact in §1.1: the support of a nonempty set contains the atoms that all its elements share.
  - Equivariance of #_T (formerly Lemma 4(c)) is one sentence after Def 2. That remark also reads #_{T ∪ supp(X)} X = #_T X = #_{T ∖ supp(X)} X; this replaced the old Lemma 4(b), which the user asked to drop.
  - The measure lemma (formerly Lemma 7) has no proof. The lead-in says that μ(X) can be computed from the S-orbits of X, for any finite S ⊇ supp(X).
  - Proofs remain for the generic-points-of-an-orbit lemma (both parts), part (b) of the generic-points-of-a-set lemma, the Transport Lemma (two sentences) and the Fixing Lemma.
  - Numbered citations of these lemmas in §§2–7 became plain statements, for example "As images and subsets have no larger measure, …", or "some σ maps supp_X(x) outside T".
- **Generic points of an orbit, (a)** starts from the decomposition of Orbit_S(x) into (S ∪ T)-orbits (the user's suggestion).
  - Each part Orbit_{S∪T}(z) has dimension |supp_S(z) ∖ T| ≤ dim(Orbit_S(x)), with equality iff z ∈ #_T Orbit_S(x). So #_T Orbit_S(x) is the union of the top-dimensional parts.
  - Exactly one such part exists. There is one by *no algebraicity*: some π ∈ Aut_S(A) sends supp_S(x) outside T. There is only one: given y and z in it, z = y^τ for some τ ∈ Aut_S(A), and τ can be adjusted to some σ ∈ Aut_{S∪T}(A).
  - Part (b) is the containment Orbit_{S'}(x) ⊆ Orbit_S(x) followed by the condition for #_T. Its note says that #_T need not preserve the containment, as #_T Orbit_S(x) need not contain x.
- **Generic points of a set, (b)** says that supp_X can be replaced by supp_S in Def 2, for #_T X as long as T ⊇ S (the user's phrasing), and then reads this in terms of S-orbits.
  - The proof picks a representative x of each S-orbit: dim(Orbit_S(x)) = |supp_S(x)| ≤ |supp_X(x)| ≤ dim(X), with equality iff x ∈ #_S X.
  - The top-dimensional supp(X)-orbits are still called X_1, …, X_k, and Lemma 11's proof uses the same names.
  - After Def 3, "here too" says that the same replacement works for the degree.
- **Transport Lemma** (formerly Lemma 8, now named, not numbered). Its only hypothesis is that S supports the injection; a support of a function on Y also supports Y (the user's remark). The Transfer Lemma's hypothesis was shortened in the same way.
- **Fixing Lemma (c)** says "the smaller orbit Orbit_{S'}(x)" (used in Lemma 31). A former part about the larger orbit Orbit_{S_0}(x) served only Remark 5, and both were dropped as unused (2026-12-05).
- **Renaming uses #.** The user asked why "Definition 15, Lemma 16" do not use the # notation. These numbers are from the build before the last; they were Def 19 and Lemma 20 in the last build, then Def 14 and Lemma 15, then Def 10 and Lemma 11, and are now Def 9 and Lemma 10.
  - Renaming is defined only for x ∈ #_{supp(Y)} X, which covers every use.
  - Lemma 10(a): renaming is a bijection #_{supp(Y)} X → #_{supp(X)} Y, which restricts to #_T X → #_T Y for T ⊇ supp(X) ∪ supp(Y). Part (b) is stated on #_∅ X and on #_{supp(Y) ∪ supp(Z)} X.
  - The remark after (†) now reads #_{supp(f) ∪ supp(Y)} X ⊆ #_{supp(Y)} X, and Claim 16 states y^π ∈ #_{supp(X_i) ∪ supp(Z)} X_i^π explicitly.
- **Empty sets are allowed** (the user's suggestion). dim(∅) = −∞ and deg(∅) = 0, so μ(∅) = (−∞, 0). The intro no longer says "non-empty". Defs 2 and 3 and the lemmas of §1 have no nonemptiness hypotheses, and §3 defines μ(Σ) as (−∞, 0) for Σ = ∅. The base case only needs that every object has dimension at most 0, so it is finite. Nothing else used nonemptiness: orbits are nonempty, and in §§4–6 every object has measure (r, d) ≥ (1, 1).
- **§1.3 Morley measure** holds Def 3, the measure lemma and the Transport Lemma. The model-theoretic name "Morley rank" appears only there, at the start; Def 2 just says "dimension". Its example is the user's: X = {a, b} × (A ∖ {a, b, c}) ⊆ A^2, of measure (1, 2).
- **§8 From leaks to pumps** (formerly §2.1) starts by deriving Theorem 6 from Theorem 7 and Lemma 31. Its proof is no longer one long gray block. Black setup paragraphs (copies of f; types; persistent atoms; the witness) alternate with Claims 32–35: g_n generically fixes Orbit_{S∪U}(x_0) and moves x_0; types evolve deterministically; there is a bound L on transient atoms; y g_n = y. Each claim has its own gray proof, and a closing paragraph assembles them.
- **Leaks (formerly loss pumps) are carried through the induction** (the user's decision, 2026-12-05, after I checked that every pump transfer works for them). The user asked for another name for loss pumps, as they are not pumps in the sense of Def 4; they are now *leaks*, and their condition keeps the label (Loss), next to the pump's (Trap). The hypothesis of the induction is that ⟨Σ⟩ is *sealed* (my word, which goes with "leak"): a category is sealed if it contains neither pumps nor leaks. At first I made "sealed" a property of Σ; the user asked for it to be a property of ⟨Σ⟩, so the text says "⟨Δ⟩ is sealed", "with ⟨Σ⟩ sealed", and so on. Theorem 6 keeps the original statement (no pumps), and Theorem 7 is the sealed version, which the induction proves. Lemma 31, which turns a leak into a pump, is no longer on the main path: §8 uses it only to get Theorem 6 from Theorem 7. What changed:
  - §2: leaks are defined right after Def 4 and the note "Trap needs composites". The Transfer Lemma also moves leaks, with a (Loss) bullet in its proof: by the Transport Lemma, supp_S(x) = supp_S(x') and supp_S(xf) = supp_S(x'f'). Claim 5 covers both kinds, with one bullet each: Trap, or a lost atom a_i that no f_j with j ≠ i can see.
  - §3: the inductive hypothesis is Theorem 7, and the assumptions stand until the end of §7. (The base case used to remark that no pumps or leaks exist; that was unused and is gone.)
  - Claim 16 (⟨Δ′⟩ is sealed): case xh ≠ ⊥ transfers either kind; case xh = ⊥ never uses (Trap), and still builds a pump. The paragraph showing that f generically fixes Orbit_S(x) now sits inside the case xh = ⊥, the only place it is used.
  - Prop 13, Step 2: the third bullet ends with "f is a leak", with no appeal to a lemma.
  - Lemma 25(b) and Claim 27 transfer either kind; Prop 24, Prop 26 and §7 pass "sealed" to sub-categories.
  - The running examples of §4 and §5 say "sealed"; the note "Pumplessness is needed" became "⟨Δ⟩ must be sealed".
  - Lemma 31 itself is unchanged; it originally replaced the loss case of the canonical-action proof (old Step 2), at the user's request. Its proof works for any S ⊇ supp(X).
- **Prop 13, Step 3.** The opposite morphism is taken as g_S ∈ #_S Orbit_{supp X ∪ supp Y}(g). The facts about generic points of an orbit are what Step 3 needs.
- **The red notes in v3.** The representative fact for X* (formerly item 2 of the f* claim) now takes one line, right after the definition of X*: some σ ∈ Aut_{supp(X)}(A) sends supp_X(x) outside T. Lemma 23 settles the question of free against evaluated decompositions: a decomposition is a word over Σ.
- **The Remark-3 footnote** on generic fixing became the Fixing Lemma's parts; v3's Remark 3 itself (Remark 5 until 2026-12-05) was dropped as unused.

## Independent review (2026-12-05)

Four reviewers each checked one part of the write-up (intro and §§1–3, §4, §§5–6, §§7–8), and a fifth checked the whole document. Then a separate verifier tried to refute every finding. They checked every proof step by step, and tested the claims on small examples.

**Result.** No mathematical errors and no gaps. In particular, the induction is sound: every proposition is applied only where its hypotheses hold, the measure drops at both uses of the inductive hypothesis, and sealedness passes to Δ′, Σ̃, Σ_top and Γ′. All 26 findings were minor clarity points or optional simplifications.

**Fixed** (the confirmed and partly confirmed clarity points; numbers as in the reviewed build):
- Claim 6. The opening sentence now says what the proof shows: composites of the maps f^π with π ∈ Aut_S(A) have unbounded supports. It no longer applies ⟨·⟩ to a non-equivariant set. A new sentence says that for j ≠ i, supp_S(x_i) and supp_S(x_i f_i) avoid supp(f_j). The pump bullet now says "each f_j", not "f_i".
- §3. The reduction of Theorem 7 to Theorem 8 is phrased as a plan ("will follow"). The deduction itself is made in §8.
- Lemma 11(b) gets x^{X→Y} ∈ #_{supp Z} Y from the first sentence of (a), which does not use (b), so the proof no longer looks circular.
- Claim 14. The support of each piece Y_{i+1} ∖ Y_i is now spelled out set by set. It uses supp(X_n) ⊆ supp(h_i), so the bound improves to 2k + (M′ − 1)(2N′ + N_Δ + k) + N′.
- Claim 15.
  - Identities are dismissed first.
  - The case xh = ⊥ takes the least i with x(f_1/Z)⋯(f_i/Z) = ⊥, instead of reusing the exit sets from inside the proof of Claim 14.
- The (†) margin note says "the introduction's A ⊔ {⊥}", so its ⊥ is not confused with the collapse point of §4.2.
- The fact that each element of X* has a representative x ∈ #_T X, for any finite T, now sits right after the definition of X*. It used to be item 2 inside the proof of Claim 22, and Claim 23 cited it from there.
- Claim 22, item 3 has the missing pigeonhole step: every top S-orbit of X maps onto a top S-orbit of Y, so f maps #_S X into, as well as onto, #_S Y.
- Lemma 25: the unused index i_{m+1} = n is dropped.
- The §8 margin note on lists calls the persistent atom b, not a; a is the lost atom, and it is never persistent.

**Done afterwards, at the user's request** ("drop the unused material you listed, and do the small restructurings"; numbers in this list are those of the reviewed build):
- Remark 5 and Fixing Lemma (c) were dropped: (c) served only Remark 5, and Remark 5 was cited nowhere. Fixing Lemma (d) became (c). The note "Trap needs composites" now sits after Def 4.
- The first bullet of the base case (no pumps or leaks) was dropped; the base case is one paragraph.
- Claim 24 now states only the direction from f* = id to (†), the one that is used.
- The sentence "a surjective self-map of a finite set is bijective, the identity if idempotent" was dropped. What the proof uses is left cancellation of the surjection f_0*.
- "A generically trivial Δ is top" was dropped.
- Claims 21 and 22(3) counted S-orbits in the same way. The new Claim 18 does it once: for S ⊇ supp(f) ∪ supp(Y), f is top iff (#_S X)f = #_S Y, and then supp_Y(xf) = supp_X(x). Claim 19 (formerly 21), Claim 20 (formerly 22) and Claim 21 (formerly 23) cite it.
- Claim 15: the paragraph showing that f generically fixes Orbit_S(x) moved into the case xh = ⊥, where it is needed.
- Claim 30 (now 28) is proved by an equivariant-image argument.
- Def 12 was merged into Def 18 by reordering §4: (†), Canonical action, then the quotient. Props 16 and 20 became one, Prop 17. This reverses the earlier special-case-first order of §4 (see Decisions).

**Fixed after an independent check of this round** (workflow wf_71ab206e-066, five checkers, each finding sent to a refuter; numbers are current):
- The lead-in to Claim 18 said that a top morphism maps the generic points of its domain onto those of its codomain. That is false for #_∅: the top f_a sends the generic point a to ⊥. It now says "the generic points of its domain whose atoms it cannot see".
- The §4 roadmap said that every morphism acts by renaming on *all* generic points of its domain. Prop 13 gives this only on #_{supp Y} X, and renaming is defined only there. It now says "whose atoms its codomain cannot see".
- Claim 28: Φ was not well defined when the codomain of h is empty, since ∅ × {Z} = ∅ loses the tag Z. Morphisms with empty domain are now set aside, and Φ is defined only for nonempty X. The proof also states that every object of ⟨Γ′⟩ is some W × {Z} with W ⊆ Z.
- The (†) examples note moved from inside the proof of Lemma 11 to its statement, at the top of p. 12. It cannot sit beside (†), which is on the last lines of p. 11.
- Refuted, so not changed: "Conversely, if ⟨Δ⟩ is sealed" (Prop 13 states the full hypotheses right after), and "Now we ask less" (it relaxes the canonical action just defined).

**Not done:**
- Leaks are needed in exactly one place, Prop 19 Step 2 (now Prop 13). Both the §4 and the whole-document reviewer suggest moving Lemma 33 (now 31) into §2 and running the induction under "no pumps", which would drop "sealed", Theorem 8 and the leak clauses. This reverses the user's choice to carry leaks through, so it is reported only.
- Kept: the leak case of Claim 6, now Claim 5 (cheap, and it avoids forward references).

## Naming guideline (stated at the start of §1)

| Letters | Used for |
|---------|----------|
| a, b, c | atoms |
| a⃗, b⃗, s⃗ | tuples (lists) of atoms |
| S, T, U | finite sets of atoms |
| X, Y, Z | orbit-finite sets (objects, their subsets, single orbits) |
| x, y, z | elements of these sets |
| f, g, h | functions and morphisms |
| Σ, Δ, Γ | sets of morphisms |
| π, σ, τ | permutations of 𝔸 |

Decorated letters (X', X_i, f*, f/Z, T_j, ...) follow the same pattern. The user ruled out u, v, w and W, which look like vectors. Letters for numbers (i, j, k, m, n, p, q, r, d, e, t; K, L, M', N, N', N_Δ) and θ (types in the proof of Lemma 31) are not covered by the guideline.

Support statements are written larger set first: S ⊇ supp(x), and supp(x) ∪ supp(f) ⊇ supp(xf). Inclusions between sets of points keep the ⊆ order. Permutations always act as exponents: x^π, T^π.

Renames made to follow the guideline (numbers as in the current build, unless marked as former):
- running example: Q → X; the constant maps c_a → g_a; k_a → h_a; the Trap example g_a → f'_a;
- §1: F, G → f, g; the orbits O, P in the generic-points-of-a-set lemma → Y, Z (later replaced by X_i and a representative x); the set D in the Transport Lemma → Y;
- Transfer Lemma: D → Y, in the lemma and in all its uses; the note's tag c → v;
- renaming example: atoms d, e → a', b', c;
- Lemma 11 and the former orbit-counting proof of Claim 19: the orbit O → W;
- the canonical-action proposition, Step 2 (now the proof of Lemma 31): B, B_j → T, T_j; the atom e → a; the lists ℓ_j → s⃗_j; the types τ_j → θ_j, with 𝒯(τ) → θ^+; ρ, ξ → σ, τ;
- Claim 15: m_i → h_i; the exit sets E_i → Z_i;
- Claim 16: α → v; C → T; ζ → σ; λ → g; π(·) → (·)^π.

Second round (no u, v, w or W):
- Transport and Transfer lemmas: the injection u ↦ underline(u) → y ↦ underline(y); the tag in the Transfer note → z;
- the canonical-action proposition, Step 2 (now the proof of Lemma 31): u_j → x_j, v → y, w → z;
- §4.3 (the quotient): the tag object W → Z, so X/W → X/Z and f/W → f/Z; the exit sets Z_i → Y_i;
  - Claim 16: the witness point is now x itself;
  - at each use of the Transfer Lemma in Claim 16, Lemma 25(b) and Claim 27, the subset is described rather than named Y;
- Lemma 11: orbit → X' (now X_i, as in the generic-points-of-a-set lemma); former proof of Claim 19: orbit → Y'; Claim 22: object W → Z;
- §7: the codomain W in the Γ' paragraph → Z'; in Claim 27, W_i → Y_i and the points w → y.

## Margin sketches

The user's rules:
- A page with no sidenote may be packing too much into one block, so consider splitting it up or adding notes, preferably with figures. This is a rule of thumb, not a strict requirement: a page without a note is fine when nothing natural fits there.
- A note must not run off the bottom of the page. Anchor it where its stack fits, and move an example to the next page rather than let it overflow.
- Notes should explain more and pile up fewer examples.
- A caption below a figure should not describe the obvious. So the explanation goes in the note's text above the figure, the figure carries labels, and a caption stays only where it is a legend: the timeline colours, the shaded parts, the values under the decomposition, the thick orbits, "the blue arrows compose to g".

Where the notes are (as of this build):

| Page | Note |
|------|------|
| 1 | running example: f_{a_1} f_{a_2} f_{a_3} and g_a g_b |
| 2 | orbits of (a, b) in A^(2) (beside the definition of S-orbits; it mentions no dimensions, which come later) |
| 3 | dimension and generic points of A ⊔ A^(2), and finite sets (beside the paragraph after Def 2) |
| 4 | Orbit_{a}(x) splits into two {a, b}-orbits, one of which is #_{b} Orbit_{a}(x) (in the proof of the generic-points-of-an-orbit lemma); #_T need not preserve containment |
| 5 | Morley measure: the user's example X = {a, b} × (A ∖ {a, b, c}), with μ(X) = (1, 2), and its S-orbits for S = {a, b, c, d} |
| 6 | generic fixing: f_a and h_a (Def 4 starts at the bottom of this page, so its note moved to the next) |
| 7 | pumps (at the last item of Def 4); Trap needs composites (at "In a pump, x is moved…"); leaks (after their definition); Transfer Lemma square |
| 8 | Claim 5, top down for n = 3: each x_i is fixed, then moved, then trapped, with f_a as the instance |
| 9 | μ(Σ) = (1, 1) |
| 10 | running example of §4: Δ = {e_a} on A ⊔ {⋄} (at the start of §4.1); strong sets; renaming example |
| 11 | none (the proof of Lemma 10, canonical action, the start of §4.2) |
| 12 | (†) examples (beside the statement of Lemma 11); ⟨Δ⟩ must be sealed: f and g act canonically, but fg is a pump (beside the lead-in to Prop 13; at Step 2 it ran off the page) |
| 13 | Step 3 cycle |
| 14 | X → X/Z schematic (beside the opening paragraph of §4.3); X/X for e_a (after the definition of Δ′) |
| 15 | exit sets, for Claim 15 (after their definition, so the caption can say Y_2 ∖ Y_1) |
| 16 | Claim 16, the case xh ≠ ⊥ |
| 17 | Claim 16, the case xh = ⊥ |
| 18 | top and low |
| 19 | running example of §5: s and e_bc on A^(2) ⊔ {⋄} (at "Next we record how each morphism acts on the generic points"); X* for it; A^(2) → binom(A, 2), f* onto but not injective (at item 3 of Claim 20's proof) |
| 20 | none (Claims 21 and 22, the start of Lemma 23) |
| 21 | *-prefixes and blocks (beside the definition of *-prefixes in Lemma 23's proof); why a block goes to the identity |
| 22 | named copies of A ∖ {a, b} (beside the statement of Lemma 25) |
| 23 | running example of §7: e_a and l_a (at the start of §7) |
| 24 | generators of Γ′ (at "The trick here is to consider…"); Transfer square in Claim 27 (at "Suppose the composite morphism") |
| 25 | how Props 17, 24, 26, 29 reduce to each other (beside Prop 29, as Remark 30, which says where the inductive hypothesis is used, sits at the page bottom; arrows point to the proposition reduced to, as the user asked) |
| 26 | f'_a f'_b, for Lemma 31 |
| 27 | timeline of atoms, for Claim 33 |
| 28 | the lists in the proof of Claim 35 (y g_n = y), and the square formed by τ and σ |

Anchors are fragile: a note between paragraphs, or near a page break, can land on the neighbouring page. After every build, check each page's margin, for example with `pdftotext -f N -l N -x 410 -y 30 -W 200 -H 740` (a bare page shows only the running head). A figure-only note, like the X/Z schematic on p. 14, shows only its labels.

Maps are drawn as rows, one copy of the set per row, read from top to bottom. Red arrows show the map, filled points are in the image so far, and hollow points are not (in the renaming and naming sketches, hollow points are holes in the set). A^(2) is drawn as A × A without the dotted diagonal.

\setlength{\marginparpush}{1.6\baselineskip} in the preamble stops stacked notes from overlapping. tufte's \marginnote shifts each note up by one line, so LaTeX underestimates its height. The preamble also loads the TikZ library decorations.pathreplacing, for the braces on p. 21.
