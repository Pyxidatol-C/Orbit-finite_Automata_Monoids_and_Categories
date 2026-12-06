# MT26, version 5

`MT26.tex` continues the clean rewrite of v4. v4 is kept in `../v4/`, and its README records the earlier decisions, reviews and history; that README uses v4 numbering. v5 makes the changes the user listed on 2026-12-05, a second round of changes from a later list the same day, a third round (2026-12-06), which restructures §4, a fourth round (theorem/lemma/claim classification) and a fifth (renaming, Claim 35, A∖{a} examples), both the same day. All are described below, with the outcomes of independent checks.

To build, run this twice from this folder:

```
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=aux MT26.tex
```

The output is `aux/MT26.pdf`, 28 pages, with no overfull boxes. The class is still tufte-handout. Examples and sketches sit in unnumbered margin notes (`\marginnote`).

## Terminology (new in v5)

- What v4 called a **pump** is now a **trap** (Def 4). Its items are now: f generically fixes Orbit_S(x); and xf ≠ x, but f generically fixes Orbit_S(xf). The second item matches the second item of a leak.
- **Leaks** are unchanged.
- The labels (Trap) and (Loss) are gone (second round). Every use now says what it means, for example "for a trap", "g generically fixes Orbit_{S'}(zg)".
- A category is **trapless** if it contains no traps, and **leakless** if it contains no leaks. The word "sealed" is gone: v4's "⟨Σ⟩ is sealed" is now "⟨Σ⟩ is trapless and leakless".
- The title is now "Which automata are monoids? -- no traps", version 5.

## Structure

| § | Content |
|---|---------|
| intro | The category ⟨Σ⟩, and Lemma 1 (orbit-finite iff bounded supports). |
| 1 Preliminaries | 1.1 Orbits: Orbit_S(x), supp_S(x), the standard facts, and the agreement principle. A margin sentence notes that Orbit_S(x) need not lie in a set containing x, which is why there is a monster set. 1.2 Dimension and generic points: Def 2, and unnumbered lemmas on the support and dimension of an orbit, on the generic points of an orbit, and on the generic points of a set. 1.3 Morley measure: Def 3, and an unnumbered lemma whose part (c) now covers injections. 1.4 Generic fixing: the Fixing Lemma, parts (a)–(c). |
| 2 Traps and leaks | Def 4 (trap), leaks (unnumbered), the Transfer Lemma (along a tagging y ↦ ⌜y⌝ of a subset Y ⊆ X into X′), Lemma 5 (a trap or a leak implies orbit-infinite). |
| 3 The induction | trapless and leakless; Theorem 6 (trapless and leakless implies orbit-finite), introduced as the converse of Claim 5; μ(Σ), the base case, and the inductive hypothesis (Theorem 6, standing until the end of §7). |
| 4 Generators acting trivially on generic points | Opens with strong sets (no intro paragraph); two sentences on the permutations with X^π = Y; Def 7 (renaming x^{X→Y}); Lemma 8 (Renaming); acting canonically, (†). 4.1 Quotient: standing assumption that every morphism of ⟨Δ⟩ acts canonically; tags ⌜x⌝^X_Z; X/Z, f/Z, Δ′; Claims 9–11; Lemma 12 (⟨Δ⟩ orbit-finite, by the inductive hypothesis). 4.2 Generically trivial generators: the weaker (‡); Lemma 13 ((‡) for all of ⟨Δ⟩ gives (†) for all, if trapless and leakless); Claim 14 ((‡) is closed under composition); Def 15 (generically trivial); Theorem 16 (generically trivial and trapless and leakless implies orbit-finite). |
| 5 Top generators, strong objects | top and low; Claims 17–21; Lemma 22 (Factorisation); Theorem 23. |
| 6 Top generators | named objects; Lemma 24 (Naming); Theorem 25. |
| 7 All generators | Σ_top, Σ_low, Γ and Γ′; Claims 26, 27; Theorem 28; Remark 29. |
| 8 Leaks are redundant | Claim 5 and Theorem 6 give "orbit-finite iff trapless and leakless". Theorem 30: ⟨Σ⟩ is orbit-finite iff it is trapless. It follows from Lemma 31 (a composite of copies of a leak is a trap), which is proved through Claims 32–35. |

The inductive hypothesis is used in Lemma 12 (for Δ′) and Theorem 28 (for Γ′).

## Numbering, v4 to v5

| v4 | v5 |
|----|----|
| Lemma 1, Defs 2–4, Claim 5 | the same numbers (Def 4 now defines traps) |
| Transport Lemma (unnumbered) | removed (item 6 below) |
| Theorem 6 (no pumps implies orbit-finite) | Theorem 30, in §8: orbit-finite iff trapless |
| Theorem 7 (sealed implies orbit-finite) | Theorem 6 (trapless and leakless implies orbit-finite) |
| 8–29 | 7–28 (one less); in the second round v4's Lemma 8 and Def 9 swapped places: Def 7 (renaming and acting canonically), Lemma 8, Lemma 9, Lemma 10, Def 11, Prop 12, Claims 13–15, Prop 16, Claims 17–21, Lemma 22, Prop 23, Lemma 24, Prop 25, Claims 26, 27, Prop 28 |
| Remark 30 | Remark 29 |
| third round, §4 (old v5 → new v5) | Def 7 (renaming; acting canonically is now unnumbered, (†)); Lemma 8 (old Lemma 9, Renaming); old Lemma 8 dropped (one sentence); Claims 9–11 (old 13–15); Lemma 12 (new: the quotient, old Prop 16 under the stronger assumption); Lemma 13 (old Prop 12, Step 1 removed); Lemma 14 (old Lemma 10); Def 15 (old Def 11); Theorem 16 (old Prop 16). Labels prop:canonical → lem:canonical, prop:trivial → thm:trivial, new lem:quotient; lem:renaming-perm removed. §5 on is unchanged. |
| Lemma 31, Claims 32–35 | unchanged |

Some labels were renamed with the terms, for example def:trap, cl:trap-then-oinf, cl:quotient-trapless, cl:restriction-cannot-create-traps, thm:trapless-leakless-then-of, thm:no-trap-then-of and sec:traps.

## Changes from v4 (the user's list, 2026-12-05)

1. **Orbit_S(x) may leave X.** "It's not needed in the text", so this is a margin sentence beside the definition of S-orbits (p. 2). It says that Orbit_S(x) need not lie in a set that contains x, unless S supports that set: x ∈ {x}, but Orbit_∅(x) = A^(2). It does lie in the equivariant monster set.
2. **Support and dimension of an orbit.** The lemma now says: for every y ∈ Orbit_S(x), Orbit_S(y) = Orbit_S(x), and thus supp(y) ∖ S ⊆ supp(y) ∖ supp(Orbit_S(x)) ⊆ supp(y) ∖ (supp(y) ∩ S). The two ends are equal, so supp_{Orbit_S(x)}(y) = supp_S(y).
3. **Generic points of an orbit, (a)** is now just "#_T Orbit_S(x) is a single (S ∪ T)-orbit (so it is nonempty)". Nothing later used the dropped part, which said the other (S ∪ T)-orbits have smaller dimension.
4. **Its proof** now has the shape the user asked for, and is shorter. The suggested iff, Orbit_{S∪T}(x^π) = Orbit_{S∪T}(x^τ) iff supp_S(x^π) ∩ T = supp_S(x^τ) ∩ T, is false when these sets are nonempty. Take x = (a, b), S = ∅, T = {a, b}, π = id and τ = (a b): both intersections are {a, b}, but Orbit_T((a, b)) = {(a, b)} ≠ {(b, a)} = Orbit_T((b, a)). The proof therefore states the case it needs: if supp_S(x^π) ∩ T = ∅, then Orbit_{S∪T}(x^π) = Orbit_{S∪T}(x^τ) iff supp_S(x^τ) ∩ T = ∅. Under that hypothesis this is the user's iff. Nonemptiness follows from no algebraicity. (Replaced in the second round; see below.)
5. **Generic points of a set.**
   - The statement writes X = Orbit_{supp X}(x_1) ⊔ ⋯ ⊔ Orbit_{supp X}(x_k) ⊔ Orbit_{supp X}(x_{k+1}) ⊔ ⋯ ⊔ Orbit_{supp X}(x_n), on two lines; the first k orbits are precisely those of dimension dim(X).
   - (a) reads #_T X = #_T Orbit_{supp X}(x_1) ⊔ ⋯ ⊔ #_T Orbit_{supp X}(x_k).
   - In (b), "as long as T ⊇ S" now comes after the dim(X) line.
   - The proof says "(a) is clear".
   - The sentence after Def 3 uses the same names.
6. **The Transport Lemma is removed.** The one fact that was used is now the last sentence of part (c) of the measure lemma: an injective f supported by S has supp_S(xf) = supp_S(x), as its inverse is also supported by S, and so μ(Xf) = μ(X). The former uses argue inline:
   - the Transfer Lemma's proof;
   - μ({a⃗} × X) = μ(X) and the image of a named generator, in §6;
   - μ(Xf × {Y}) = μ(Xf), in §7.
7. **Transfer Lemma: Y′ ⊆ X′.** The subset is now Y′. *Is it ever used with Y′ ≠ X′?* Yes, exactly once. In Claim 15, case xh ≠ ⊥, Y′ = X_0/Z ∖ {⊥}, and the subset cannot be all of X′: h sends to ⊥ the points that f sends to generic points, so ⊥ has no partner in X_0 that keeps the square commuting. The other two uses, Lemma 24(b) and Claim 26, take Y′ = X′, as in the "Typical use" note.
8. **Traps and leaks.** The induction (§§3–7) carries both, as v4 did. §3 no longer says that leaks are redundant; only §8 ("Leaks are redundant") says so, with Theorem 30. *Do the proofs get substantially longer?* No. Text that exists only because of leaks comes to about 10 typeset lines before §8:
   - the (Loss) bullet of the Transfer Lemma, 3 lines;
   - the leak bullet of Claim 5, 5 lines;
   - "and leakless" in §3, 1 line;
   - reflow, 1–2 lines.

   The leak definition and the leak case of Prop 12, Step 2 are needed in any arrangement, because Step 2 really meets leaks. Elsewhere (Claim 15, Lemma 24(b), Claim 26) "trap or leak" costs no extra argument. The only alternative is to prove Lemma 31, about 2.5 pages, before §4, because Prop 12 needs it.

## Second round of changes (the user's later list, 2026-12-05)

1. **S, T, C.** The naming line now reads "S, T, C are finite sets of atoms". The only set named U was the set of transient atoms in §8. It is now C, and its atom u, in the margin figure for Claim 35, is now d. C was not used anywhere else.
2. **p. 3.** "... as supp(x^π) = supp(x)^π for the injective map π, which fixes S pointwise". The sentence now has a single "and".
3. **Generic points of an orbit, (a).**
   - The "no algebraicity" parenthetical is gone. Nonemptiness is now the single clause "some π ∈ Aut_S(A) maps supp_S(x) outside T".
   - *Why the bare iff fails, even with cardinalities.* The set supp_S(·) ∩ T records which atoms of T occur, but not where in the point they occur. Take S = ∅ and T = {a, b}. The points (a, b) and (b, a) meet T in the same set, but each is fixed by Aut_T(A), so they lie in different T-orbits. Cardinalities lose even more: (a, d) and (b, d) both meet T in one atom, but Orbit_T((a, d)) = {(a, e) : e ∉ {a, b}} ≠ Orbit_T((b, d)). The bare iff does hold when x is a finite set of atoms, because then only which atoms occur matters.
   - The user found that counterexample boring and asked to record how supp_S(x) is mapped into T instead. The proof now opens with
     Orbit_{S∪T}(x^π) = {x^τ : τ ∈ Aut_S(A) maps supp_S(x) into T as π does},
     where "as π does" means that τ sends the same atoms of supp_S(x) into T as π, and agrees with π on them. (⊆): (x^π)^σ = x^{πσ}, and πσ maps supp_S(x) into T as π does, because σ fixes T pointwise. (⊇): π^{-1}τ fixes the atoms of x^π in S ∪ T, and maps the others outside S ∪ T, so it agrees on supp(x^π) with some σ ∈ Aut_{S∪T}(A). For (a), take a π that maps supp_S(x) outside T; the right-hand side is then #_T Orbit_S(x), by the previous lemma.
   - This is stated as a set equality, not as an iff in π and τ, because x^τ determines τ on supp(x) only up to the symmetries of x. For example, with x = {a, b} and T = {a, b}, the identity and the transposition (a b) give the same point, but they map x into T differently.
   - The margin note on p. 4 illustrates the formula on its own figure. There supp_S(x) = {b}: the τ that fix b give the red point, and the τ that move b give the rest.
   - Two independent checkers, a refuter and a first-time reader, verified this proof. Each brute-forced the set equality on a finite model, including points with symmetries; there were 27,500 and 4,620 cases, with no failures. Their one shared catch was in the margin note, which wrote bπ and bτ; these are now b^π and b^τ. Both noted that the existence of a π mapping supp_S(x) outside T relies on A being infinite, and that the extension of a finite partial injection to a permutation is used without being stated. At the user's request, both facts now appear in the list of standard facts in §1.1: "every injection from a finite set of atoms into A extends to a permutation of A; so, as A is infinite, for finite S and T, every finite set of atoms outside S is mapped outside T by some π ∈ Aut_S(A) (model-theoretically, no algebraicity)". The proof of (a) says "(one exists, by no algebraicity)" when it chooses π, and its last sentence was tightened. The two extra lines in §1.1 bring the document back to 29 pages.
4. **Generic points of a set, proof of (b).** It now begins "For x ∈ X, as S ⊇ supp(X), ...".
5. **Def 4 and the labels.**
   - The two items are now "f generically fixes Orbit_S(x)" and "and xf ≠ x, but f generically fixes Orbit_S(xf)".
   - The labels (Trap) and (Loss) are removed. Their uses are rephrased in:
     - the "Traps need composites" note;
     - the proof of the Transfer Lemma ("For a trap, ...", "For a leak, ...");
     - Claim 5 and its note;
     - Claim 15 ("g generically fixes Orbit_{S′}(zg)");
     - §8.
6. **The Claim 5 note (p. 8).** The figure now shows f_1, ..., f_4 as a staircase:
   - x_i is fixed by f_1, ..., f_{i−1}, shown by vertical arrows in its column;
   - f_i moves it half a step to the right (red);
   - it is fixed from then on.

   No two arrows cross. The text says n = 4.
7. **§4.1 Canonical action.**
   - A two-line motivation comes first: a morphism between sets in one orbit can act as a permutation π with X^π = Y does.
   - Def 7 (acting canonically, including the renaming) follows directly.
   - The text then explains its way through:
     - all such π agree outside supp X ∪ supp Y;
     - strong sets make them agree on supp X (Lemma 8);
     - they need not agree on supp Y ∖ supp X, which a point of #_{supp Y} X avoids (margin example with a′);
     - so the renaming is well defined.
   - Lemma 9 (Renaming) comes next, then the bijection sentence and the running example.
   - The former Def 8 and the separate canonical-action paragraph are merged into Def 7.
- **Layout.** The document is 29 pages; pp. 23 and 29 have no margin note. The reflows of this round moved these notes:
  - the (†) examples, now in the proof of Lemma 10;
  - "The hypothesis on ⟨Δ⟩ is needed", now before "A morphism that acts canonically satisfies (†)";
  - the renaming example, now at the start of the proof of Lemma 9;
  - X/X for e_a, now after "We identify ...";
  - the case xh = ⊥ of Claim 15, now in its first bullet, on p. 17;
  - the A^(2) → binom(A, 2) example, now at "For functoriality", on p. 20;
  - the block note in Lemma 22, now at "is the identity on X_1^*";
  - the running example of §7, now at "This means that", on p. 24;
  - the Transfer square, now at the sentence defining f′ in the proof of Claim 26 (see the check below);
  - the Prop 28 diagram, now beside Remark 29, which says where the inductive hypothesis enters.

## Third round of changes (the user's list, 2026-12-06)

1. **Orbit lemma, proof of (a) (p. 4).** Everything after "agrees with π on them" is removed, as asked: the (⊆)/(⊇) argument and the closing step (take π mapping supp_S(x) outside T; the right-hand side is then #_T Orbit_S(x)). The example note now sits beside the lemma.
2. **Measure lemma (c) (p. 6).** "If f is injective" starts a new paragraph. It now also says that no orbits are merged: f maps distinct S-orbits of X onto disjoint S-orbits of Xf; so μ(Xf) = μ(X).
3. **Fixing Lemma.** "If f fixes one point of #_T Orbit_S(x), for some finite T ⊇ supp(f), then it fixes all of #_T Orbit_S(x), and even all of #_{T′} Orbit_S(x) for any other finite T′ ⊇ supp(f); in particular, f generically fixes Orbit_S(x)."
4. **Claim 5.** After the first display: "so supp_S(f_i, x_i) ∩ supp_S(f_j, x_j) = ∅ for i ≠ j". The leak bullet and the final intersection use this.
5. **Base case (p. 9).** A margin example replaces the reference to the running example: g_{abc} : {a, b} → {b, c}; objects have measure (0, 2); the chain g_{a_1a_2a_3} ⋯ g_{a_n a_{n+1} a_{n+2}} involves n + 2 atoms but is supported by four. Staircase figure.
6. **Standard facts (§1.1)** are now a bulleted list.
7. **§4 restructured.**
   - No intro paragraph: the section opens with the definition of strong sets, and the strong-set examples are in the margin.
   - Renaming is explained in two sentences and a definition: all π with X^π = Y agree on supp(X), and some fix everything outside supp X ∪ supp Y; Def 7 defines x^{X→Y}, followed by one sentence on why it does not depend on π. The old Lemma 8 is gone (its content is the first of the two sentences).
   - Acting canonically is condition (†): xf = x^{X→Y} on #_{supp Y} X.
   - §4.1 Quotient comes right away, assuming that every morphism of ⟨Δ⟩ acts canonically. It ends with Lemma 12, ⟨Δ⟩ orbit-finite (via the inductive hypothesis for Δ′).
   - Explicit tags: ⌜x⌝^X_Z = ((X, Z), x), written just ⌜x⌝ when X and Z are clear (said at the definition, before any figure uses it). X/Z, f/Z, the exit sets, Claim 11 and the figures use the tags; the Transfer Lemma in Claim 11 applies to the injection underline(⌜y⌝) = y.
   - §4.2 lifts the assumption in two steps: the weaker (‡) (the old (†)); Lemma 13: if all of ⟨Δ⟩ satisfies (‡), then all of ⟨Δ⟩ acts canonically (old Prop 12, Steps 2–3, now Steps 1–2); Lemma 14: (‡) is closed under composition, so (‡) for the generators suffices.
   - Def 15 (generically trivial) and Theorem 16 wrap up: generically trivial, μ(Δ) = (r, d), ⟨Δ⟩ trapless and leakless implies ⟨Δ⟩ orbit-finite.
   - No Propositions in §4. Outside it: Claim 21 and the paragraph before it say (‡); "As X is strong" replaces the citation of the old Lemma 8 in §5; Prop 23 cites Theorem 16; Remark 29 cites Lemma 12; the diagram node says "Thm. 16", and its caption says "Each result".
8. **Layout.** 28 pages, no overflow; pp. 5, 17 and 23 have no note.

## Fourth round (the user's answers, 2026-12-06)

1. **Theorems, lemmas, claims.** The rule is: "the important ones theorems, the useful ones lemmas, and the rest claims". I read it as follows. Theorems are the main results (6, 30) plus the result that closes each stage of the induction (16, 23, 25, 28). Lemmas are results used across sections, or self-contained tools. Claims are one-off steps toward a section's result. Changes:
   - Props 23, 25, 28 became Theorems 23, 25, 28 (labels thm:strong, thm:top, thm:all). The proposition environment is gone from the preamble. The Remark 29 diagram says "Thm." throughout.
   - Claim 5 became Lemma 5 (label lem:trap-then-oinf). It is used in §3, in the §5 running example and in §8.
   - Lemma 14 became Claim 14 (label cl:dagger-compose). It is a routine step, used once, in Theorem 16.
   - Numbers are unchanged, because all of these share one counter.
2. **Orbit lemma (a).** The proof now starts "It is easy to check that, for every π ∈ Aut_S(A), [display]". The closing sentence is back, as a single sentence: taking a π that maps supp_S(x) outside T (one exists, by no algebraicity), the right-hand side becomes the set of x^τ with supp_S(x^τ) = supp_S(x)^τ avoiding T, which is #_T Orbit_S(x) by the previous lemma.
3. **Layout.** The extra line reflowed pp. 4–16, and the document is 29 pages again. Notes moved:
   - the leak examples, to the start of the Transfer Lemma's proof, p. 8;
   - the Claim 5 staircase, to the first line of Lemma 5's proof;
   - the §4 running example, to the end of Lemma 8's proof;
   - the X → X/Z schematic, to "Let ⊥ be ...";
   - the Claim 11 case ⌜x⌝h = ⌜⊥⌝, to its second bullet, p. 15;
   - the (‡) examples, to the sentence that introduces (‡).

   Pages 5, 17, 23 and 29 have no note.

## Fifth round (the user's request after the (A∖S)^(d)/G investigation, 2026-12-06)

The investigation (workflow wf_8985ef65-67a) concluded that identifying Orbit_S(x) with (A∖S)^(d)/G_x does not earn a statement in the preliminaries. It found two side improvements, which the user asked to apply.

1. **Renaming.** Def 7 now reads x^{X→Y} = x^π for any π with X^π = Y that fixes every atom of supp_X(x). The old condition was "fixes every atom outside supp X ∪ supp Y"; both give the same value. The text after the definition says:
   - such π exist, as supp_X(x) avoids supp(X) ∪ supp(Y);
   - x^π does not depend on π, as all such π agree on supp(X) ∪ supp_X(x) ⊇ supp(x);
   - renaming keeps the atoms of x outside supp(X).

   The clause "some of them fix every atom outside supp X ∪ supp Y, as ... have the same size" is gone. Two proofs got shorter:
   - Lemma 8(b) loses its τ step: πσ is directly a valid permutation for renaming from X to Z.
   - Claim 21 ends "it satisfies X^π = Y and fixes supp_X(x), so xf = x^π = x^{X→Y}".
2. **Claim 35** now runs y through all of f_1 ⋯ f_n. z, τ, x_m and the commuting square are gone. The proof checks four things:
   - y avoids T_1, ..., T_m, so the first L ≤ m steps follow θ_{n+1}, ..., θ_{n+L}, and the transient atoms (C) die within them.
   - An atom of T_k can only arrive at step k, so every y f_1 ⋯ f_{k−1} avoids T_k. The types therefore run to θ_{2n} = θ_n.
   - The list of y g_n is s_n^σ: fresh atoms in the persistent positions, and C in the rest.
   - A permutation in Aut_S(A) taking (y g_n, s_n^σ) to (y, s_n^σ) fixes supp(y g_n), so y g_n = y.

   The margin note now shows the three lists x_n, y and y g_n, with d dying and arriving again from T_k. The document is back to 28 pages.
3. **§4 examples on A∖{a}.** The user asked for the flagship example of §4 to use the objects A∖{a}.
   - **Running example (e_a on A ⊔ {⋄}) kept.** It can't move to A∖{a}. Every point of A∖{a} is generic, so a canonical endomorphism of A∖{a} is the identity. A canonical m : A∖{a} → A∖{b}, composed with its conjugate under (a b), must then be the identity, which forces m = t_ab (b ↦ a, other atoms fixed). And t_ab t_bc t_ca is the transposition (b c) on A∖{a}. So under §4's assumptions these objects admit only identities.
   - **Strong sets:** A∖{a} is strong, and A∖{a,b} is not.
   - **Renaming:** X = A∖{a}, Y = A∖{b}. Then c^{X→Y} = c. The renaming of b is not defined, because a π would have to send a to b and also fix b. The figure was redrawn, with "?" at b.
   - **(‡):** t_ab : A∖{a} → A∖{b} sends b to a; it acts canonically.
   - **"Trapless and leakless is needed"** now uses Δ = {t_ab}. Every morphism of ⟨Δ⟩ is a restricted permutation, so it satisfies (‡). But t_ab t_bc t_ca = (b c) on A∖{a}: it does not act canonically, and it is a trap and a leak witnessed by (b, {a}). It has a four-row figure.

4. **Transfer Lemma, reversed (user's suggestion).** The injection now goes from the plain side to the tagged side: y ↦ ⌜y⌝, from a subset Y ⊆ X into X′. The condition stays guarded on the tagged side: ⌜y⌝f′ = ⌜yf⌝ whenever y ∈ Y and ⌜y⌝f′ ∈ ⌜Y⌝. (A guard "whenever yf ∈ Y" would not do. The proof needs to get yf = y from ⌜y⌝f′ = ⌜y⌝, and in Claim 11 a point can reach ⌜⊥⌝ even when yf ∈ Y.) Hypothesis: f′ is a trap or leak witnessed by (⌜x⌝, S), with ⌜x⌝f′ ∈ ⌜Y⌝. Conclusion: f is one too, witnessed by (x, S). Each application now uses the tagging map itself, so no untagging map is needed:
   - Claim 11: y ↦ ⌜y⌝ on Y = X_0 ∖ #_{supp Z} X_0. Its image is X_0/Z ∖ {⌜⊥⌝}, so the condition is the dichotomy just before it.
   - Lemma 24(b): y ↦ (a⃗, y), from X onto {a⃗} × X.
   - Claim 26: y ↦ (y, X_1), from Y_1 onto Y_1 × {X_1}.
   - In the "Typical use" note and in the Claim 26 note, the vertical arrows of the square now add the tag; f is in the top row, f′ in the bottom row.
   - This supersedes the y → y′ renaming from earlier in this round. Layout is unchanged: 28 pages, no overflow, pages 5 and 17 have no note. I checked the new proof and the three applications myself.

## Independent check of the fifth round (workflow wf_7294f7c1-39c)

Four checkers (renaming and all its uses; Claim 35, re-derived step by step; the A∖{a} examples; global references), each followed by a refuter. Results are in /private/tmp/claude-501/s/270017679149/scratchpad/v5review-round5.json.

No mathematical errors. The new Claim 35 proof and the new renaming definition were both confirmed, including every use of renaming in §§4–5. Confirmed minor issues, all fixed:
- **Spaces swallowed after margin notes:** "supported by S,we have", "supported by S,and", "(zg):zg is". These came from re-anchoring notes after a comma or colon.
- **Spurious paragraph breaks:** a scan found four more, made the same way, after "is empty.", "the original functions.", "cannot see:" (before the (‡) display) and "is orbit-finite.". All are fixed. The move helper (scratchpad mv.py) no longer creates them.
- **W in §7** (Claim 27) became Y′.
- **Claim 35 figure:** the label f_1 ⋯ f_n was wider than its arrow; it is now g_n.

Layout after the fixes: 28 pages, no overflow; pp. 5 and 17 have no note.

## Independent check of the third round (workflow wf_773e5fb6-2e5)

Four checkers (§4 mathematics; the tags; the user's requests and cross-references; the edits outside §4), each followed by a refuter. Results are in /private/tmp/claude-501/s/270017679149/scratchpad/v5review-round3.json. No mathematical errors in the new §4. Confirmed and fixed:
- the lead-in to Claim 21 said "act on generic points by renaming", which now names (†); it now says "act by renaming on the generic points whose atoms they cannot see", i.e. (‡);
- the shorthand ⌜x⌝ was announced after two figures used it; it is now announced at the definition of X/Z;
- with tags, Y_i mentions X_i, a codomain; the proof now notes ⌜⊥⌝^{X_i}_{X_n} = ⌜⊥⌝^{X_0}_{X_n} h_i, so supp(h_i) still supports Y_i;
- the note "The hypothesis on ⟨Δ⟩ is needed" now inside Lemma 13's proof: it is headed "Trapless and leakless is needed", and says why every morphism of ⟨f, g⟩ satisfies (‡) (without citing the later Lemma 14);
- the base-case note claimed every composite of n generators is {a_1, a_2} → {a_{n+1}, a_{n+2}}; objects are unordered, so this holds only for the chain drawn; it now names that chain.

Confirmed but left as the user asked: the proof of orbit-(a) no longer proves the display, nor picks a π mapping supp_S(x) outside T. The deleted text is in the check's results file, ready to restore.

## Independent check of v5 (workflow wf_4aa24db4-fac)

Five checkers looked at the preliminaries, the rename, the Transfer Lemma, the margin notes and the cross-references, and a refuter tried to knock down every finding above nit level. They found no mathematical errors. The two confirmed findings, and the nits worth taking, are fixed:
- §8 said "it suffices to show that a trapless *category* is also leakless". That is false for an arbitrary category: Lemma 31 needs the conjugates f^π, which only an equivariant Σ supplies. The refuter gave a two-element category {id, f} that is trapless but not leakless. The sentence now says "a trapless ⟨Σ⟩".
- §3 said "The rest of the note is devoted to proving the converse", but Theorem 6 is now finished at the end of §7. It now says "We now prove the converse:".
- Nits:
  - the margin example "The hypothesis on ⟨Δ⟩ is needed" (formerly "⟨Δ⟩ must be sealed") now says the atoms b, b′, d are distinct; if d = b, then fg = id;
  - the item 1 sentence names Orbit_S(x);
  - the leftover X_i after Def 3 is now written with the new names;
  - "as these move a point" in Claim 15 now says "as traps and leaks move a point";
  - the proof of orbit-(a) no longer introduces a permutation ρ.
- Layout: the Transfer Lemma's "Typical use" note is back beside the lemma, on p. 7. The reflow moved several notes; see the table below.

## Independent check of the second round (workflow wf_6d312e3c-679)

Four checkers covered the orbit lemma, §4.1, the trap and leak edits, and the whole file; a refuter then tried to knock down each finding. Results are in /private/tmp/claude-501/s/270017679149/scratchpad/v5review-round2.json. No mathematical errors were found, and the new equivalence in the proof of orbit-(a) was checked in both directions. Changes made after the check:
- **Confirmed and fixed:** when the Transfer-square note was re-anchored before Claim 26, it ended up using f′ a page before f′ is defined. It now sits inside the proof, at the sentence that defines f′, on p. 25. That page had been bare.
- **Taken although refuted:**
  - three checkers counted two "and"s in the p. 3 sentence, so it was rephrased again;
  - ρ became σ′, and the proof said why the generic points form a whole (S ∪ T)-orbit. That proof has since been replaced by the "maps into T" version above, which has neither issue.
- **Refuted and left as is:** "c next to C = {d}" in the Claim 35 note; "the composite sketched in the running example" now that n = 4 (the running example states the composite for every n).

## Naming guideline (stated at the start of §1)

| Letters | Used for |
|---------|----------|
| a, b, c | atoms |
| a⃗, b⃗, s⃗ | tuples (lists) of atoms |
| S, T, C | finite sets of atoms |
| X, Y, Z | orbit-finite sets (objects, their subsets, single orbits) |
| x, y, z | elements of these sets |
| f, g, h | functions and morphisms |
| Σ, Δ, Γ | sets of morphisms |
| π, σ, τ | permutations of 𝔸 |

Decorated letters (X', X_i, f*, f/Z, T_j, ...) follow the same pattern. The user ruled out u, v, w and W, which look like vectors. Letters for numbers (i, j, k, m, n, p, q, r, d, e, t; K, L, M', N, N', N_Δ) and θ (types in the proof of Lemma 31) are not covered by the guideline.

Support statements are written larger set first: S ⊇ supp(x), and supp(x) ∪ supp(f) ⊇ supp(xf). Inclusions between sets of points keep the ⊆ order. Permutations always act as exponents: x^π, T^π.

Renames made to follow the guideline (numbers as in v4; see ../v4/README.md for the mapping):
- running example: Q → X; the constant maps c_a → g_a; k_a → h_a; the Trap example g_a → f'_a;
- §1: F, G → f, g; the orbits O, P in the generic-points-of-a-set lemma → Y, Z (later replaced by X_i and a representative x); the set D in the Transport Lemma → Y;
- Transfer Lemma: D → Y, in the lemma and in all its uses, and Y → Y′ in v5 (a subset of X′); the note's tag c → v;
- renaming example: atoms d, e → a', b', c;
- Lemma 11 and the former orbit-counting proof of Claim 19: the orbit O → W;
- the canonical-action proposition, Step 2 (now the proof of Lemma 31): B, B_j → T, T_j; the atom e → a; the lists ℓ_j → s⃗_j; the types τ_j → θ_j, with 𝒯(τ) → θ^+; ρ, ξ → σ, τ;
- Claim 15: m_i → h_i; the exit sets E_i → Z_i;
- Claim 16: α → v; C → T; ζ → σ; λ → g; π(·) → (·)^π.

v5, second round: U → C throughout (the set of transient atoms in §8), and its atom u → d.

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
| 1 | running example: f_{a_1} f_{a_2} f_{a_3}, and g_a g_b |
| 2 | orbits of (a, b) in A^(2); Orbit_S(x) need not lie in a set containing x (monster set) |
| 3 | dimension and generic points of A ⊔ A^(2), and of finite sets |
| 4 | Orbit_{a}(x) splits into two {a, b}-orbits (at the start of the orbit lemma); #_T need not preserve containment |
| 5 | none |
| 6 | Morley measure: X = {a, b} × (A ∖ {a, b, c}), μ(X) = (1, 2); generic fixing: f_a and h_a |
| 7 | traps (Def 4); traps need composites |
| 8 | leaks; Transfer Lemma, typical use; Lemma 5, top down for n = 4 (staircase) |
| 9 | base case: g_{abc} (staircase) |
| 10 | strong sets (A∖{a} strong, A∖{a,b} not); renaming from A∖{a} to A∖{b} |
| 11 | running example of §4: Δ = {e_a}; X → X/Z schematic |
| 12 | X/X for e_a |
| 13 | exit sets, for Claim 10 (at "taking π finitary") |
| 14 | Claim 11, case ⌜x⌝h ≠ ⌜⊥⌝ |
| 15 | Claim 11, case ⌜x⌝h = ⌜⊥⌝; (‡) examples, with t_ab |
| 16 | trapless and leakless is needed: t_ab t_bc t_ca = (b c); Step 2 cycle |
| 17 | none |
| 18 | top and low (at "A morphism is top exactly if") |
| 19 | running example of §5; X* for it |
| 20 | A^(2) → binom(A, 2) |
| 21 | *-prefixes and blocks; blocks fix X_1^* |
| 22 | named copies of A ∖ {a, b} |
| 23 | running example of §7 (at "Finally, let ⟨Σ⟩ be trapless") |
| 24 | generators of Γ′; the Transfer square, in the proof of Claim 26 |
| 25 | how Theorems 16, 23, 25, 28 reduce to each other (beside Theorem 28) |
| 26 | f'_a f'_b, for Lemma 31 |
| 27 | timeline of atoms, for Claim 33 |
| 28 | the lists x_n, y, y g_n, for Claim 35 |

Anchors are fragile: a note between paragraphs, or near a page break, can land on the neighbouring page. After every build, check each page's margin, for example with `pdftotext -f N -l N -x 410 -y 30 -W 200 -H 740` (a bare page shows only the running head). A figure-only note, like the X/Z schematic on p. 11, shows only its labels.

Maps are drawn as rows, one copy of the set per row, read from top to bottom. Red arrows show the map, filled points are in the image so far, and hollow points are not (in the renaming and naming sketches, hollow points are holes in the set). A^(2) is drawn as A × A without the dotted diagonal.

\setlength{\marginparpush}{1.6\baselineskip} in the preamble stops stacked notes from overlapping. tufte's \marginnote shifts each note up by one line, so LaTeX underestimates its height. The preamble also loads the TikZ library decorations.pathreplacing, for the braces on p. 21.
