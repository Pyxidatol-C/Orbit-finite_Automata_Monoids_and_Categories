# Experiment: restructured MT26 (version 3)

`MT26.tex` is `original/MT26.tex` with these changes applied:
- the restructuring from [../restructuring.md §B](../restructuring.md), revised after the user's first review (2026-12-04);
- fixes F1 and F2 from [../proof-check.md](../proof-check.md);
- fix F3, the empty-set edge cases;
- version 3 (2026-12-04): the Loss clause removed, and the repairs from the independent review of v2 ([review/SUMMARY.md](review/SUMMARY.md)) that the user asked for.

**Marking.**
- Green: text that v2 added or changed relative to the original. Green margin notes say what was moved or deleted, and give the old claim numbers.
- Purple: text that v3 added or changed relative to v2. Purple margin notes say what v3 deleted or replaced.
- Black: the original text, including text that v2 had deleted and v3 restored.

| File | What |
|---|---|
| `MT26.tex` | marked source (same preamble as the original, plus the macros `\chg`, `chgblock`, `\chgnote` for v2 and `\nw`, `nwblock`, `\nwnote` for v3) |
| `aux/MT26.pdf` | marked PDF |
| `aux/MT26-clean.pdf` | the same source with all marks off, for judging readability |
| `yjj-misc26.sty` | unchanged copy from `original/` |
| `v1/` | version 1 (source, README and both PDFs), the one the user reviewed |
| `v2/` | version 2 (source, README and both PDFs), the one the referees reviewed |
| `review/` | the independent review of v2: nine reports, [SUMMARY.md](review/SUMMARY.md), test scripts |

Build:
```
pdflatex -output-directory=aux MT26.tex                                                # marked
pdflatex -output-directory=aux -jobname=MT26-clean "\def\noshowchanges{}\input{MT26}"  # clean
```

## Changes from v2 (version 3)

Claim numbers in this section are v2's, except where marked "now". Up to Claim 14 the numbers are unchanged. v2's Claims 15–18 are now Proposition 15, and v2's Claims 19, 20 and Remark 21 are now Claims 16, 17 and Remark 18.


- **Loss removed from Definition 2.** It is redundant ([../loss-redundancy.md](../loss-redundancy.md)).
  - Claims 4 and 7 lose their loss cases.
  - The proof of Claim 16 (original Claim 18, the first claim of the original §4) gains a case: a generic point x₀ with x₀f of lower rank. This case used to give a loss. Now a composite g = f f^{π₂} ⋯ f^{πₙ} of conjugates of f is shown to be a trap pump. This is the argument of loss-redundancy.md §2, written out for this setting: types, persistent and transient atoms, and the witness v.
- **Base case restored** after Definition 6, verbatim. Lemma D now assumes r ≥ 1, and its parts are (a) measure drops, (b) pumpless, (c) orbit-finiteness transfers. §6 assumes r ≥ 1, so the measure-drop sentence is true again. §7 starts with the base case.
- **"Generically trivial" via (−)\*** (Definition 14), as in the original Theorem 17. Only the easy half of Claim 13 is used now.
- **Claim 19's bound is uniform.** E_i = exit(m_i) for the prefix m_i ∈ ⟨Δ′⟩, so there are at most M′ − 1 strict inclusions, where M′ is the number of orbits of ⟨Δ′⟩. The displayed formula is justified by Claim 18 applied to the tail. The explicit bound is 2k + (M′−1)(2N′+N_Δ) + N′.
- **Lemmas state what §7 uses.**
  - Lemma A has a new part (a): Σ_top, if nonempty, is top with μ(Σ_top) = μ(Σ). The old (a)–(c) are now (b)–(d).
  - Lemma C has a new part (a): every nonempty equivariant orbit-finite Δ ⊆ ⟨Σ⟩ is top and named, with μ(Δ) = μ(Σ), and pumpless if Σ is. The old statement is now (b).
- **Claim 9's proof is written out in full**, following the hint: ``generators'' became ``top morphisms'', and identities are covered. This covers the other reading of ``the first claim of section 4'', namely §4 of v2/v3.
- **Two new lemmas in §1** (added at the user's request, still v3). They are unnumbered, so the numbering of v2 is kept.
  - *Fixing Lemma* (before Definition 2): if f fixes one generic relative of x over S fresh for some T ⊇ supp(f), it fixes all of them for every such T. Then f "generically fixes [x]_S". This holds for (a) conjugates, (b) composites, (c) a smaller S avoiding supp(f), and (d) a larger S avoiding supp(x). It is the third footnote remark made citable, and it is the "basic Morley for (N, =) lemma" asked for in the red footnote of Claim 7.
  - *Transfer Lemma* (after Remark 3): a pump moves along an S-supported injection φ : D → X that intertwines the two endomorphisms.
  - Uses:
    - the proof of Claim 7 is now one application of the Transfer Lemma (the two hand-checked items and the red footnote are deleted);
    - the "one can show" in Claim 4;
    - Remark 3;
    - the "similarly" in Lemma B;
    - the "easy to check" and the generic-identity step in Claim 20;
    - item (i) and the trap step in the new part of Claim 16.
- **Claims 15–18 merged into one proposition** (added at the user's request, still v3): now *Proposition 15 (canonical action)*. Its statement is Claim 18's (the original Claim 20). Its proof has three steps:
  - Step 1 is Claim 15: every morphism of ⟨Δ⟩ satisfies (†).
  - Step 2 is Claim 16 (the original Claim 18): endomorphisms fix every generic point.
  - Step 3 is Claim 17 (the original Claim 19, the opposite morphism g_S), followed by the proof of Claim 18.

  The text of the four claims is kept. Added: the step headings, a sentence moving the "(This already holds…)" remark, and the short proof of "in particular bijective" (review report 5, gap G3). The intermediate claim statements are now inside the proof. Report 5's shortcut, which avoids g_S, was not applied: the user's argument is kept.
- Not done: the other simplifications in review/SUMMARY.md.

## Changes from v1, after the user's review

- **μ(∅) = (−∞, 0)**, instead of (0, 0).
- **Removed** the remark "the maximum defining μ(Σ) is attained".
- **No forward references.** v1 stated all four lemmas in §2, using sets that are only defined in later sections. Now each lemma is stated in its own section, after the definitions it needs. §2 is an informal outline, and the induction is assembled at the end, in §7.
- **Defined terms instead of classes.** The classes 𝒯, 𝒩, 𝒪 are gone. They are replaced by the terms:
  - *top* Σ (§3);
  - *named* Σ (§4);
  - *generically trivial* Δ (Definition 14).

  The condition (†) is now introduced in Claim 13, where it comes from: it characterises the morphisms that (−)* sends to identities.
- **Old order restored.** Definitions that v1 had moved to §2 are back where the original had them: the Morley measure, top/low, and generic points.
- **New notation for the named version:** Σ̃ (`\widetilde\Sigma`) instead of Σ^nm.

## What changed relative to the original

1. **§2 is a new, informal outline.** Nothing later depends on it.
2. **§§3–6 each end in a lemma that does not use induction:** Lemma A (low morphisms), B (naming), C (factorisation), D (quotient). Each lemma has the same shape:
   - the new set of morphisms is orbit-finite and of a special shape or of smaller measure;
   - it is pumpless whenever the old one is;
   - its orbit-finiteness transfers back to the old one.
3. **§7 proves Theorem 5 by induction from Lemmas A–D.** The inductive hypothesis is used there, twice, and nowhere else.
   - Old Theorems 7 and 17 are gone, along with the standing assumption μ ≥ (1,1) of Theorem 7.
   - v2 also moved the base case into Lemma D(a). v3 moved it back after Definition 6.
4. **F1** (proof of Claim 20, old Claim 22): ζ now moves *all* of π(supp(x) ∖ S) to atoms outside C ∪ π(C).
5. **F2** (Δ′, §6): objects are {(a, c)} × ((X ∖ X_c) ⊔ {⊥}), where ⊥ is equivariant.
6. **F3**: μ(∅) = (−∞, 0).
7. **Renamed Σ₁, Σ₀ to Σ_top, Σ_low.** Σ₀ clashed with the variable of the inductive hypothesis.

## New material to review

- **Claim 13**: f* = id holds exactly when (†) holds. The statement was implicit in old Theorem 17; the proof is that theorem's footnote.
- **Definition 14** (generically trivial). These are the sets of morphisms considered in old Theorem 17.
- **Claim 15**: every morphism of ⟨Δ⟩ satisfies (†). This replaces "⟨Δ⟩ is again an equivariant subset by functoriality".
- **The check in the proof of Lemma C** that Δ_{X*} is generically trivial.
- **§7**: the induction.
- **v3**: the Fixing and Transfer Lemmas, the new case in the proof of Claim 16, the additions to the proof of Claim 19, the proof of Claim 9, and the new proof of Claim 7.

## Not applied (still open)

- The preliminaries P0–P8, the И / #T notation and Pitts abstraction ([../restructuring.md §C–E](../restructuring.md)).
- The remaining gaps listed in [../proof-check.md](../proof-check.md).
- Proofs that were only moved were not otherwise improved. For example, the proof of Lemma B is still the original one-liner.

## Numbering, old → new

| Old | New |
|---|---|
| Lemma 1 – Def 6 | unchanged (v3 adds the unnumbered Fixing Lemma before Def 2 and Transfer Lemma after Remark 3) |
| base case after Def 6 | unchanged (in v2 it was Lemma D(a)) |
| Theorem 7 | removed (Lemmas B–D, and Step 1 in §7) |
| Claim 8 | removed (Lemma A(b)–(d), and Step 2 in §7) |
| Claims 9, 10, 11 | Claims 7, 8, 9 |
| Claim 12 | Lemma B |
| Claims 13, 14, 15 | Claims 10, 11, 12 |
| — | new: Claim 13, Definition 14 |
| Claim 16 | Lemma C (its statement was the contrapositive) |
| Theorem 17 | Definition 14 + Claim 13 + Lemma D |
| — | new in v2: Claim 15; merged in v3 into Proposition 15, Step 1 |
| Claims 18, 19, 20 | v2: Claims 16, 17, 18; v3: Proposition 15 (Step 2, first half of Step 3, the statement and the rest of Step 3) |
| Claims 21, 22 (unlabelled) | v2: Claims 19, 20; v3: Claims 16, 17 |
| — | new: §2 (outline), §7 (proof of Theorem 5), Remark 21 (v3: Remark 18) |
