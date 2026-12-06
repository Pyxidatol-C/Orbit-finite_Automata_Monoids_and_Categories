# Experiment: restructured MT26

`MT26.tex` is `original/MT26.tex` with these changes applied:
- the restructuring recommended in [../restructuring.md §B](../restructuring.md);
- fixes F1 and F2 from [../proof-check.md](../proof-check.md);
- fix F3, the empty-set edge cases, which the new induction needs anyway.

**Marking.** Text that was added or changed is set in green. Green margin notes record what was moved or deleted, and the old claim numbers. Everything else is the original text.

| File | What |
|---|---|
| `MT26.tex` | marked source (same preamble as the original, plus macros `\chg`, `chgblock`, `\chgnote`) |
| `aux/MT26.pdf` | marked PDF |
| `aux/MT26-clean.pdf` | same source with all marks switched off, to judge readability |
| `yjj-misc26.sty` | unchanged copy from `original/` |

Build:
```
pdflatex -output-directory=aux MT26.tex                                       # marked
pdflatex -output-directory=aux -jobname=MT26-clean "\def\noshowchanges{}\input{MT26}"  # clean
```

## What changed

1. **New §2 "Structure of the proof".**
   - It defines three classes of generators: $\mathcal T_{r,d}$ (top), $\mathcal N_{r,d}$ (named) and $\mathcal O_{r,d}$ (one orbit, generically trivial).
   - It states Lemmas A–D, none of which uses induction.
   - It proves Theorem 5 from them in one paragraph. The inductive hypothesis is used there and nowhere else.
   - The separate base case and the standing assumption $\mu\ge(1,1)$ are gone. The $r=0$ case is Lemma D(a).
2. **§§3–6 are now the proofs of Lemmas A, B+C, D.** Old Theorems 7 and 17 and Claims 8, 12, 16 dissolve into these lemmas.
3. **F1** (proof of Claim 21, old Claim 22): $\zeta$ now moves *all* of $\pi(\operatorname{supp}(x)\setminus S)$ to atoms outside $C\cup\pi(C)$.
4. **F2** ($\Delta'$, §6): objects are $\{(\vec a,\vec c)\}\times((X\setminus\underline X_{\vec c})\sqcup\{\bot\})$ with $\bot$ equivariant.
5. **F3**: $\mu(\varnothing)=(0,0)$.
6. Renamed $\Sigma_1,\Sigma_0\to\Sigma_{\rm top},\Sigma_{\rm low}$, because $\Sigma_0$ clashed with the bound variable of the inductive hypothesis.

## New material to review

The restructuring needed a few statements that the original never wrote down explicitly:
- **Claim 15**: $f^*=\mathrm{id}$ iff the generic condition $(\dagger)$ holds. The statement was implicit in old Theorem 17; the proof is that theorem's footnote.
- **Claim 16**: every morphism of $\langle\Delta\rangle$ satisfies $(\dagger)$. This replaces "$\langle\Delta\rangle$ is again an equivariant subset by functoriality".
- **The check in the proof of Lemma C** that $\Delta_{X^*}\in\mathcal O_{r,d}$.
- **Lemma D(a)**: the old base-case argument.
- **The proof of Theorem 5** in §2.

## Not applied (still open)

- Preliminaries P0–P8, the И / $^{\#T}$ notation, and Pitts abstraction ([../restructuring.md §C–E](../restructuring.md)).
- The remaining gaps listed in [../proof-check.md](../proof-check.md).
- Proofs that were only moved were not otherwise improved. For example, the proof of Lemma B is still the original one-liner "Similarly to Claims 9 and 10 … much more straightforwardly".

## Numbering, old → new

| Old | New |
|---|---|
| Lemma 1 – Def 6 | unchanged |
| Theorem 7 | removed (Lemmas B–D, and Step 1 of the proof of Theorem 5) |
| Claim 8 | removed (Lemma A(c),(d), and Step 2) |
| Claims 9, 10, 11 | Claims 9, 10, 11 |
| Claim 12 | proof of Lemma B |
| Claims 13, 14, 15 | Claims 12, 13, 14 |
| Claim 16 | Lemma C (its statement was the contrapositive) |
| Theorem 17 | class $\mathcal O_{r,d}$ (Def 7) + Claim 15 + Lemma D |
| Claims 18, 19, 20 | Claims 17, 18, 19 |
| Claims 21, 22 (unlabelled) | Claims 20, 21 |
| — | new: Def 7, Lemmas A–D, Remark 8, Claims 15, 16 |
