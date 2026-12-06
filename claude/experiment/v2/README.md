# Experiment: restructured MT26 (version 2)

`MT26.tex` is `original/MT26.tex` with these changes applied:
- the restructuring from [../restructuring.md §B](../restructuring.md), revised after the user's first review (2026-12-04);
- fixes F1 and F2 from [../proof-check.md](../proof-check.md);
- fix F3, the empty-set edge cases.

**Marking.** Text that was added or changed is set in green. Green margin notes say what was moved or deleted, and give the old claim numbers. Everything else is the original text.

| File | What |
|---|---|
| `MT26.tex` | marked source (same preamble as the original, plus the macros `\chg`, `chgblock` and `\chgnote`) |
| `aux/MT26.pdf` | marked PDF |
| `aux/MT26-clean.pdf` | the same source with all marks off, for judging readability |
| `yjj-misc26.sty` | unchanged copy from `original/` |
| `v1/` | version 1 (source, README and both PDFs), the one the user reviewed |

Build:
```
pdflatex -output-directory=aux MT26.tex                                                # marked
pdflatex -output-directory=aux -jobname=MT26-clean "\def\noshowchanges{}\input{MT26}"  # clean
```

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
   - Old Theorems 7 and 17 are gone, along with the separate base case and the standing assumption μ ≥ (1,1).
   - The r = 0 case is now Lemma D(a).
4. **F1** (proof of Claim 20, old Claim 22): ζ now moves *all* of π(supp(x) ∖ S) to atoms outside C ∪ π(C).
5. **F2** (Δ′, §6): objects are {(a, c)} × ((X ∖ X_c) ⊔ {⊥}), where ⊥ is equivariant.
6. **F3**: μ(∅) = (−∞, 0).
7. **Renamed Σ₁, Σ₀ to Σ_top, Σ_low.** Σ₀ clashed with the variable of the inductive hypothesis.

## New material to review

- **Claim 13**: f* = id holds exactly when (†) holds. The statement was implicit in old Theorem 17; the proof is that theorem's footnote.
- **Definition 14** (generically trivial). These are the sets of morphisms considered in old Theorem 17.
- **Claim 15**: every morphism of ⟨Δ⟩ satisfies (†). This replaces "⟨Δ⟩ is again an equivariant subset by functoriality".
- **The check in the proof of Lemma C** that Δ_{X*} is generically trivial.
- **Lemma D(a)**: the old base-case argument.
- **§7**: the induction.

## Not applied (still open)

- The preliminaries P0–P8, the И / #T notation and Pitts abstraction ([../restructuring.md §C–E](../restructuring.md)).
- The remaining gaps listed in [../proof-check.md](../proof-check.md).
- Proofs that were only moved were not otherwise improved. For example, the proof of Lemma B is still the original one-liner.

## Numbering, old → new

| Old | New |
|---|---|
| Lemma 1 – Def 6 | unchanged |
| base case after Def 6 | Lemma D(a) |
| Theorem 7 | removed (Lemmas B–D, and Step 1 in §7) |
| Claim 8 | removed (Lemma A(b),(c), and Step 2 in §7) |
| Claims 9, 10, 11 | Claims 7, 8, 9 |
| Claim 12 | Lemma B |
| Claims 13, 14, 15 | Claims 10, 11, 12 |
| — | new: Claim 13, Definition 14 |
| Claim 16 | Lemma C (its statement was the contrapositive) |
| Theorem 17 | Definition 14 + Claim 13 + Lemma D |
| — | new: Claim 15 |
| Claims 18, 19, 20 | Claims 16, 17, 18 |
| Claims 21, 22 (unlabelled) | Claims 19, 20 |
| — | new: §2 (outline), §7 (proof of Theorem 5), Remark 21 |
