# Independent review of experiment v2: consolidated summary

**Reviewed:** `claude/experiment/MT26.tex` (version 2), through a copy without the change marks or margin notes: [MT26-review-copy.tex](MT26-review-copy.tex). Claim and lemma numbers are those of the compiled v2 PDF.

**How the review was run.** Nine independent referees each read only the copy above, with no access to the original, to my earlier analyses, or to each other's reports. Seven refereed one part each, line by line. One checked the global logic, and one looked only for simplifications. Several also tested the claims on examples by hand or by brute force over finite sets of atoms.

**How this summary was made.** I checked every gap listed here against the source before including it, and also every counterexample or example used to support a recommendation.

| # | Part | Report | Errors | Gaps |
|---|---|---|---|---|
| 1 | Set-up, Lemma 1, pumps, Claim 4, Definition 6 | [1-preliminaries-pumps.md](1-preliminaries-pumps.md) | none | 7, one substantive (Claim 4) |
| 2 | §3: low morphisms, Lemma A, Claims 7, 8 | [2-low-morphisms.md](2-low-morphisms.md) | none | 5 minor |
| 3 | §4 up to Claim 12: Lemma B, (−)* | [3-top-functor.md](3-top-functor.md) | none | 8, one structural (missing lemma) |
| 4 | §4 rest: Claim 13, Definition 14, Lemma C | [4-factorisation.md](4-factorisation.md) | none | 4 minor |
| 5 | §5: Claims 15–18 | [5-single-orbit.md](5-single-orbit.md) | none | 3 minor |
| 6 | §6 without Claim 20: Δ′, Lemma D(a), Claim 19 | [6-quotient-construction.md](6-quotient-construction.md) | none | 3, one substantive (Claim 19) |
| 7 | Claim 20 | [7-quotient-no-pumps.md](7-quotient-no-pumps.md) | none | 4 small |
| 8 | §2, §7, consistency, edge cases, tests | [8-assembly.md](8-assembly.md) | none | 1 minor |
| 9 | Simplifications, whole proof | [9-simplifications.md](9-simplifications.md) | none | (repeats gaps found by others) |

---

## 1. Verdict

**No mathematical error was found.** Every lemma and claim in v2 is true as stated, and every proof can be completed. In all, 35 gaps were found, all of them repaired in the reports.

The induction in §7 is sound (report 8):
- every use of Lemmas A–D and of the inductive hypothesis has its hypotheses met;
- there is no circularity;
- the edge cases go through: $\Sigma$, $\Sigma_{\mathrm{top}}$, $\Sigma_{\mathrm{low}}$ or $\Gamma'$ empty; $r = 0$; and the value $(-\infty, 0)$. The reviewers also wrote out complete proofs where the text has only a hint: Claim 9, Lemma B, the converse in Claim 13, and Claim 19.

Two sentences are literally false in an edge case. Nothing depends on either.

- **Introduced by me in v2.** The sentence before Lemma D says "$\mu(\text{new object}) < \mu(X)$ — in particular the Morley rank drops provided that $r \ge 1$". This asserts the inequality before the proviso, and it fails for $\mu = (0,1)$: then the new object is a single tagged $\bot$, again of measure $(0,1)$ (report 6, N1).
  - The original was correct, because the original had the standing assumption $\mu(\Sigma) \ge (1,1)$. I removed that assumption when I moved the base case into Lemma D(a).
  - Fix: write "If $r \ge 1$, then …", or better, simplification 4 below.
- **Original text.** "$\mu(\Sigma_{\mathrm{top}}) = \mu(\Sigma)$" fails when $\Sigma_{\mathrm{top}} = \varnothing$. The next sentence says "if nonempty" (report 2, G2).

## 2. Weak points I introduced in v2

These come from my restructuring, not from your text.

1. **The measure-drop sentence** (section 1 above).
2. **Definition 14 defines "generically trivial" through (†).** Because of this, Claim 15 and the sentence after Definition 14 need the converse of Claim 13 ("(†) implies $F^* = \mathrm{id}$"). That converse is only asserted as "Conversely, it is easy to check" (reports 4 G1, 5 G1). It is true, and report 4 §3.3 writes it out. But your original framing avoids it entirely: Theorem 17 started from "the morphisms that map under $(-)^*$ to the identity". So does the outline in v2's §2. See simplification 5.
3. **The check in the proof of Lemma C** that $\Delta_{X^*}$ is generically trivial cites Claim 9 for "top". Claim 9 gives "top in $\Sigma$", but Definition 14 needs "top in $\Delta_{X^*}$" (report 4 G3). This holds, because every non-empty equivariant $\Delta \subseteq \langle\Sigma\rangle$ has $\mu(\Delta) = \mu(\Sigma)$. In fact "top" is redundant in Definition 14 altogether (reports 4 N4, 5 S5).
4. **Lemma D(a) carries hypotheses it does not use.** Its proof needs neither pumpless nor generically trivial: it works for any $\Sigma$ of rank 0, which is exactly your original base case (reports 6 S1 and 8 S1).
5. **§7 quotes facts that are not in the lemma statements** (report 8, G1 and N1).
   - Step 1 uses "$\Sigma_{\mathrm{top}}$ is top with $\mu(\Sigma_{\mathrm{top}}) = (r,d)$". This is only in the running text of §3, without an argument. The argument is one line: $\mu(\Sigma) = \mu(Xf) \le \mu(X) \le \mu(\Sigma_{\mathrm{top}}) \le \mu(\Sigma)$.
   - Step 1 also uses "any such $\Delta$ is pumpless with $\mu(\Delta) = (r,d)$", which is in the running text after Lemma C.
   - Fix: put both into the lemma statements, as a part (0) of Lemma A and a part of Lemma C, so that §7 quotes only lemmas. This is report 8 S3, and it matches report 4 S5.

## 3. Gaps worth closing, most substantive first

1. **Claim 19: the bound is not shown to be uniform** (report 6, G1 and G2). Lemma 1 needs a bound on the support size that does not depend on the length $n$. Two things are missing.
   - The text shows only that *consecutive* exit sets $E_i \subsetneq E_{i+1}$ lie in different orbits, not that *any* two distinct ones do.
   - "The subsets of $E_n$ of bounded support size" is a family that depends on the composition.

   The repair is short. $E_i$ is an equivariant function of the prefix $m_i \in \langle\Delta'\rangle$. So distinct sets in the chain come from distinct orbits of $\langle\Delta'\rangle$, and the chain has at most $M'$ distinct members, where $M'$ is the number of orbits of $\langle\Delta'\rangle$. The displayed formula for $x \in E_{i+1} \setminus E_i$ is correct, but it needs Claim 18 applied to the tail $f_{i+2} \cdots f_n$; this is why the tag must be $\vec a_n$. The result is an explicit bound:
   $$\lvert \operatorname{supp}(f_1 \cdots f_n) \rvert \le 2k + (M'-1)(N'+N_\Delta) + N',$$
   where $k$ is the length of the names, $N'$ bounds the supports of morphisms of $\langle\Delta'\rangle$, and $N_\Delta$ bounds the supports of generators of $\Delta$. A complete proof is in report 6 §4.
2. **Claim 4: "one can show that $f_1 \cdots f_n$ is the identity on …"** (report 1, G1). Each $f_j$ fixes the generic part fresh for $\bigcup_j \operatorname{supp}(f_j)$. That set is non-empty and contained in the generic part fresh for $\operatorname{supp}(f_1 \cdots f_n)$, so footnote remark 3 ("fixes some iff fixes all") finishes the argument.
3. **A lemma that §4 uses but never states** (report 3, G5). For a top morphism $f$, a finite $T \supseteq \operatorname{supp}(X,f,Y)$ and a point $x \in \underline{X}_T$, we have $xf \in \underline{Y}_T$ and $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$. Without it, $[(Y, xf, \vec a)]_\varnothing$ is not known to lie in $Y^*$; the definition of $f^*$, Claim 11 part 3 and Claim 12 all depend on it. It holds by a pigeonhole argument on $T$-orbits (report 3, Lemma G).
4. **Claim 20: footnote remark 3 is used silently four times** (report 7, GAPs 1–4). The pump condition always concerns generic relatives fresh for the support of one particular map. The proof repeatedly passes between the supports of the composite in $\langle\Delta'\rangle$, of $f_1 \cdots f_n$, of its conjugate by $\pi$, and of $\lambda$. Each passage is footnote remark 3. Report 7 §8 gives five marked insertions that close all four gaps without changing the argument.
5. **Claim 7** (report 2, G5). $y$ is never introduced, and two steps pass from one generic orbit to an a priori larger one; both are footnote remark 3 again. Report 2 S1 gives a shorter proof that avoids this.
6. **Proofs that are hints or analogies:**
   - Claim 9 (report 3, G1). Its "composable generators" should read "composable top morphisms".
   - Lemma B, by analogy with Claims 7 and 8 (report 3, G3). All three parts hold, and (b) and (c) are in fact equivalences.
   - The converse in Claim 13 (report 4, G1).
   - Definition 6: independence of the choice of $S$ is only hinted at (report 1, G5).
   - Claim 17: three unstated steps, for example why $\pi$ can be taken finitary (report 5, G2).
   - Claim 18: "in particular bijective" is not proved (report 5, G3).
   - Lemma A(a), "shown above": four routine facts (report 2, G3).
   - The equality $\langle\Sigma\rangle = \langle\Sigma_{\mathrm{top}}\rangle \cup \langle\Gamma\rangle \cup \langle\Gamma\rangle\langle\Sigma_{\mathrm{top}}\rangle$ (report 2, G4).
   - $\Delta'$ is never actually shown to be an equivariant orbit-finite set of morphisms (report 6, G3).

## 4. Simplifications, ranked by how many referees proposed them independently

Report 9 was asked only for simplifications. It also checked whether any step of the architecture can be removed, and found that none can (its §1). For each of these features it gives a small example of what goes wrong without it:
- the degree in the measure;
- the naming;
- the enumeration inside $X^*$;
- surjections rather than bijections as the target of $(-)^*$;
- the reduction to a single orbit;
- the tag $\vec c$;
- the two separate uses of the inductive hypothesis.

Its §5 lists ideas that fail, with reasons. Examples: a quotient that is a functor; adding the renamings as morphisms (this creates pumps); induction on rank alone.

1. **One "generic fixing" lemma** (reports 1, 2, 7 and 9, independently). Say that $f$ *generically fixes* $[x]_S$ if it fixes some, equivalently every, generic relative of $x$ over $S$ fresh for some, equivalently every, finite $T \supseteq \operatorname{supp}(f)$. Prove once that this is closed under composition, equivariant, and preserved by shrinking $S$. It replaces:
   - footnote remarks 1, 3 and 4;
   - the second bullet of Remark 3 and its footnote;
   - the "one can show" in Claim 4;
   - the step of Claim 7 with the red footnote. This lemma is the "basic Morley for $(\mathbb{N},=)$ lemma" that footnote asks for.
   - the four silent uses in Claim 20.

   Definition 2 then reads: $f$ is a pump witnessed by $(x,S)$ if it generically fixes $[x]_S$, $xf \neq x$, and either some atom of $\operatorname{supp}_S(x)$ is lost, or $f$ generically fixes $[xf]_S$.
2. **One "transfer of pumps" lemma** (reports 2, 3, 7 and 9). A pump moves along an injective $S$-supported map that commutes with the endomorphisms. It replaces:
   - most of the proof of Claim 7;
   - the "similarly" in Lemma B(b);
   - the "it is easy to check" in Claim 20.
3. **One notation $\underline{X}_T$, and $\mu$ with the canonical $S = \operatorname{supp}(X)$** (reports 1 and 3). Define $\underline{X}_T$ as the points of full rank over $T \cup \operatorname{supp}(X)$. Then footnote remark 2, the independence of $S$ in Definition 6 and Claim 10 become one fact with one proof; today they are proved in three places. Report 3 adds a caveat: for $S \supsetneq \operatorname{supp}(X)$ the inclusion $\underline{[x]_S}_T \subseteq \underline{X}_T$ can fail. Example: $X = \mathbb{A}$, $S = T = \{b\}$, $x = b$. No proof in the notes relies on that inclusion.
4. **Settle the rank-0 case first, as your original did** (reports 6 and 9). Lemma D then loses part (a) and has the same three-part shape as the others. It also removes the false sentence of section 1. This reverts one of my v2 changes.
5. **Define "generically trivial" through $(-)^*$** (reports 4 and 5): top, named, and every generator sent to one identity. Then the converse of Claim 13 is never needed, Claim 15 is functoriality plus the proved half of Claim 13, and the proof of Lemma C does not need Claim 13 at all.
6. **Two lemmas for §4** (report 3; the first also in report 9).
   - A "generic points" lemma: a top $f$ maps the $d$ generic $T$-orbits of $X$ bijectively onto those of $Y$, preserving relative supports. This is gap 3 above. It makes Claim 9 a corollary and replaces the orbit bookkeeping in Claim 11 part 3.
   - A "representatives" lemma: for strong $X$, the $T$-orbits of pairs $(x, \vec a)$ with $x \in \underline{X}_T$ correspond bijectively to $X^*$. It replaces Claim 11 parts 1 and 2, which do not involve $f$, and it is the "better setup" asked for in the red footnote. Claim 12 then has a one-line proof.
7. **Claims 15–18 as one proposition** (reports 5 and 9). Report 9, proposal 3, merges them into one "canonical action" proposition with a 12-line proof, saving about 90 source lines. The key step is the following argument (report 5, S3; I checked it). Claim 17 only needs to give *some* morphism $g$ back. Take a conjugate $f'$ of $f$, fixing $\operatorname{supp}(X,Y)$, that is fresh for $x$; then $x f' = y$ where $y = x^{\vec a \mapsto \vec b}$. Claim 16 for $f'g$ gives $yg = x$, and Claim 16 for $gf$ gives $ygf = y$; hence $xf = y$. This removes $g_S$, the relative support of a morphism, and the second meaning of $S$.
8. **Claims 19 and 20 share bookkeeping** (reports 6, 7 and 9).
   - State once the first-exit lemma: a point that has not been sent to $\bot$ has been moved by the original functions.
   - In Claim 19, count orbits of $\langle\Delta'\rangle$, as in gap 1.
   - In Claim 20: take $S' = C$, and choose $\zeta$ explicitly as a swap with a second set of fresh atoms. Report 7 also proposes a corollary of Claim 16 that merges the bullets "$z\lambda \neq z$" and "Trap" into one direct contradiction.
9. **Delete unused material.**
   - The second bullet of Remark 3, its footnote, and footnote remark 4: unused (report 1, S3).
   - The remark "a surjective function from a finite set $X^*$ to itself must be bijective, and if it is an idempotent then it must be the identity": unused. Lemma C uses only that the surjection $f_0^*$ can be cancelled on the left. "As above, by the surjectivity of $f_0^*$" has no referent (report 4, N5 and S4).
   - "No pumps can exist in $\langle\Delta\rangle$ anyway" in Lemma D(a): true but unused (report 6, N6).
10. **Lemma C.**
    - Distinguish words from morphisms, as the red footnote suggests: the number of $*$-prefixes belongs to the word (report 4, N6).
    - Optionally isolate the combinatorial core as a lemma about any invariant functor into a finite category whose morphisms are all epimorphisms (reports 4 and 9). Prefixes are essential here: the variant with suffixes fails. Report 9 gives a 12-line "first return" proof, and an 8-line version that cites Simon's theorem.
    - Report 4 §8 has a cleaned-up proof.
11. **Smaller points.**
    - Lemma B via the forgetful map $\langle\widetilde\Sigma\rangle \to \langle\Sigma\rangle$ (report 3, S4).
    - Claims 9–12 do not depend on $\Sigma$, which justifies using the same $(-)^*$ for $\Delta \subseteq \langle\Sigma\rangle$ (report 3, S5).
    - An equivalent form of Definition 2 using one independent translate $f'$ of $f$ instead of underlines: $xf' = x \neq xf$, and either loss or $xff' = xf$ (report 1, S2).
    - A six-line proof of Claim 4 with symmetric translates (report 1, S6).
    - The three "(c)" parts of Lemmas A, B and D can be proved as equivariant images of orbit-finite sets. The hard direction of Lemma 1 is then needed only for rank 0 (report 9, proposal 11).
12. **Drop the explicit names after Lemma B** (report 9, proposal 3).
    - Only strongness of the objects is used later. So objects can be written $X$ and morphisms $f$, without $\{\vec a\} \times$ and $\{\vec a \mapsto \vec b\} \times$.
    - The renaming becomes a canonical $x^{X \to Y}$: for strong $X$ and $Y$ in one orbit, all $\pi$ with $X^\pi = Y$ agree on $\operatorname{supp}(X)$.
    - In Pitts' terms, $x^{X \to Y}$ is the concretion of a name abstraction. This is the abstraction idea of [../../restructuring.md §D](../../restructuring.md), reached independently.
    - This would simplify every display in §§4–6.
13. **An alternative architecture** (report 9, proposal 4; only sketched, not a complete proof).
    - Define the germ $f^\natural$ of *every* morphism as a partial function on the generic types of the global rank $R$. This is a functor.
    - Apply the full Factorisation Forest Theorem once. At an idempotent node with idempotent $e$ there are three cases:
      - the objects have rank $< R$: apply the inductive hypothesis directly;
      - the germ is the identity: generically trivial, so §§5–6 apply;
      - the germ is a non-identity idempotent: every factor has a smaller image, so restrict as in §3.
    - What disappears: the top/low split, $\Gamma$, Lemma A(a) and (c), Claim 9, Claim 11 part 3, Lemma C, and the order of Steps 1 and 2.
    - The cost: the note stops being self-contained, since it needs the full forest theorem rather than the easy variant.
    - I checked the trichotomy argument and it looks right. The reviewer did not write out the full proof.

## 5. Facts learned from the stress tests

- **The tags $\times\{Y\}$ in $\Gamma'$ are essential** (report 2, N1; I checked it). Take $P = \mathbb{A} \cup \{\bot\}$ and $Y_j = P \cup (\{j\} \times \mathbb{A})$ for $j = 0,1,2$. Let $u : Y_0 \to Y_1$ be the identity on $P$ and send $(0,b) \mapsto b$. Let $v_a : Y_1 \to Y_2$ send $a \mapsto \bot$, fix the rest of $P$, and send $(1,b) \mapsto b$.
  - $\langle\Sigma\rangle$ is orbit-finite and pumpless.
  - Without tags, the restricted generators would be the endomorphisms $h_a$ of $P$. Each is a pump, so Step 2 of the induction would fail.
  - The text never says what the tags are for; one sentence would help.
- **Systematic tests** (report 8, §9). Two independent programs ran an exact enumeration of orbits and a literal search for pumps. They covered 24,385 small systems in 8 families: ranks 1 and 2, with one or two orbits of objects.
  - Claim 4 was never contradicted: no system was found orbit-finite with a pump.
  - Theorem 5 was not contradicted in any decided case. 49 systems on which the enumeration did not terminate were shown orbit-finite by hand arguments.
  - 26 systems of one rank-2 family remain undecided. The enumeration reached its cap of 40,000 orbits, with supports of size at most 8 and no pump found. They are listed in report 8 §9 for reproducibility.
    - I traced one of them by hand. It behaves like an orbit-finite system: its composites have supports of about 3–6 atoms.
    - In the same family some pumps first appear only at length 6.
    - So these are limits of the computation, not evidence against the theorem.
  - A test of the statement of Lemma D(b) alone: for 29 pumpless generically trivial systems, $\langle\Delta'\rangle$ was orbit-finite and pumpless. In these systems non-generic points do exit and return, the delicate case of Claim 20.
- **Every ingredient of Definition 2 is needed** (report 1, §4.3; report 8, §7 and E9).
  - Without condition 2, Claim 4 fails. Example: the maps $h_a : (b,i) \mapsto (b,[b=a])$ on $\mathbb{A} \times \{0,1\}$ generate an orbit-finite category, yet one generator satisfies condition 1.
  - Without (Trap), Theorem 5 fails. Example: the maps $(a,0) \mapsto (a,1)$ on $\mathbb{A} \times \{0,1\}$ generate an orbit-infinite category in which no atom is ever lost.
  - Requiring $S = \operatorname{supp}(X)$ makes Theorem 5 fail. Reports 1 (E4) and 8 (E9) found the same example on $\mathbb{A}^2$ independently: it is orbit-infinite and has a pump only for $S = \{c\}$. In report 8's tests, 786 of the 1888 pumped systems of one family have only witnesses with $S \supsetneq \operatorname{supp}(X)$.
  - Open: whether (Loss) is redundant at the level of categories.
    - Report 9 observes that only one step of the proof ever produces a loss: in Claim 16, when a generic point is sent to a non-generic one.
    - In three examples, a trap exists elsewhere, but sometimes only for a composite and a larger $S$.
    - In report 8's tests, every one of the 7078 pumped systems whose witnesses were recorded also has a trap pump.
    - Neither a proof nor a counterexample is known. If loss is redundant, Definition 2 loses a case and Theorem 5 becomes stronger.
- **$f \mapsto f_{\vec c}$ is not functorial** (reports 6 and 7). It is compatible with composition exactly when $\vec c$ names the last object, which is all Claim 19 uses. The word "quotient" invites the wrong reading; one sentence would prevent it.
- **Pumplessness is needed in Claim 19** (report 6, Example 5.4). With $X_a = \mathbb{A} \setminus \{a\}$ and transpositions, $\Delta$ is generically trivial and $\langle\Delta'\rangle$ is orbit-finite, but $\langle\Delta\rangle$ is not orbit-finite.
- **The loop $\lambda$ in Claim 20 is needed** (report 7, Example B, rank 2). There, $\langle\Delta'\rangle$ has a pump, the direct triple $(f_1 \cdots f_n, x, S)$ is not a pump, and the proof's triple $(\lambda, z, S')$ is. No shorter loop was found. Any test of Claim 20 needs rank at least 2: in rank 1, $\langle\Delta'\rangle$ never has a pump.
- **The hypotheses of §4 are sharp** (report 3).
  - Strongness is needed for $f^*$ to be single-valued: for $X = \{c,e\}$, $f^*$ is multi-valued.
  - Topness is needed for $f^*$ to land in, and onto, $Y^*$.
  - Claim 18 cannot be extended from $\underline{X}_{\operatorname{supp}(Y)}$ to all generic points (report 5, E2).

## 6. Notation and wording

The outline in §2 has a few imprecisions (report 8, N5 and N6):
- the "three things" do not fit Lemmas A and C exactly;
- "does not itself use induction" should read "does not use the inductive hypothesis", since Lemma C has an inner induction;
- the outline does not say that "no pump" is used exactly to make the action on generic points canonical (Claims 16, 18 and 20).

Elsewhere the reports list many small points; the recurring ones are:

- one set written three ways: $\operatorname{supp}(X \xrightarrow{f} Y)$, $\operatorname{supp}(X,f,Y)$ and $\operatorname{supp}(f)$;
- $\operatorname{supp}_{X,f,Y}(x)$, $\operatorname{supp}_{(X,Y)}(g_S)$ and $\underline{X}_{\vec c}$ used without definition;
- "objects of$(\Delta)$" in the definition of $\Delta'$, where the dummy $X'$ is unused: the condition is just $\vec c \in \mathbb{A}^{(k)}$;
- "witnessed by", "loss" and "trap" used for triples, while Definition 2 only defines "is a pump";
- "equivariance" in Claim 12 should be "invariance": $((X \xrightarrow{f} Y)^\pi)^* = (X \xrightarrow{f} Y)^*$ is a literal equality;
- the `\qedhere` inside Remark 3 prints a stray end-of-proof mark;
- typos in the proof of Claim 19, and a comma for "=" in the definition of $S$ in the proof of Claim 16.

Full lists: report 3 §11, report 4 §0, report 6 N9, report 7 Notes.

## 7. Files

- The nine full reports are linked in the table at the top.
- `scripts/reportN/`: the test scripts written by referee N, copied from a temporary folder. They are throwaway code, not reviewed. Report 2 used no scripts.
  - `scripts/report8/`: the exact orbit enumeration and the pump search. It can be used to try to decide the 26 undecided systems.
- [MT26-review-copy.tex](MT26-review-copy.tex): the copy the referees read, with the compiled numbers as comments (`% [[Claim 13]]`).
