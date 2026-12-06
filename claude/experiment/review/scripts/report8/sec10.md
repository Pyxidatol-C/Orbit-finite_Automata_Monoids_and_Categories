
## 10. What was checked, what was not, and what was assumed

**Checked and found correct** (in addition to the items of Sections 2-7 above).
- Section 7 line by line: every invocation of a lemma (table in Section 2), both "it suffices" chains, the use of Step 1 in Step 2, the measures of the two sets to which the inductive hypothesis is applied, and all the edge cases of Section 3.
- The statements of Lemmas A, B, C and D against the running text that defines $\Sigma_{\mathrm{top}}$, $\Sigma_{\mathrm{low}}$, $\Gamma$, $\Gamma'$, $\widetilde{\Sigma}$, "generically trivial" and $\Delta'$; in particular that $\Gamma'$ and $\Delta'$ are equivariant, orbit-finite (under the stated hypotheses), have non-empty objects and have measure $< (r,d)$ (re-derived independently, Section 3).
- The two statements that Section 7 takes from running text (G1 and N1; re-derived).
- Remark 3, both items; Remark 21 (the inductive hypothesis is used exactly twice; the degree is used only for $\Gamma'$).
- The proof of Claim 4 (read once in full, to answer the question about the ingredients of Definition 2; no problem found).
- From the proofs of Sections 3-6, read once without finding a problem, but not as carefully as my own part: the decomposition $\langle \Sigma \rangle = \langle \Sigma_{\mathrm{top}} \rangle \cup \langle \Gamma \rangle \cup \langle \Gamma \rangle \langle \Sigma_{\mathrm{top}} \rangle$ and Claims 7 and 8 (with the remarks of N12 and the alternative proof S4, which I checked in full); Claim 9; the key step of Claim 11; both directions of Claim 13; the structure of the proof of Lemma C (inner induction on $k$, the sets $\Delta_{X^*}$); Claims 15-18; Claims 19 and 20.
- Definition 2, Claim 4 and Theorem 5 on the examples E1-E9 and on the families of Section 9; the statement of Lemma D(b) on the 29 systems of Section 9 to which it was applied.

**Not verified.**
- That $\mu$ (Definition 6) is independent of the choice of the supporting set, and the footnote remarks on $\underline{[x]_S}_T$ other than remarks 1 and 3. I used them as standard facts.
- Claims 10 and 12 and the details of Claim 11 (well-definedness and functoriality of $(-)^*$): statements read, proofs not checked.
- The proofs of Claims 7, 19 and 20 line by line. For Claim 20 I checked the overall structure and the three bullets against Definition 2, not every equality of supports.
- The systems of family 8 that Section 9 reports as undecided.
- The correctness of my programs beyond the cross-checks described in Section 9 (two independent implementations agreeing on E1-E9 and on the first family; hand computation of E1-E9; agreement of the enumeration with the two hand criteria of Section 9 on 2916 and 1096 systems).
- Whether the Loss clause is necessary for the truth of the theorem (S7).

**Standard facts used.**
1. Every finitely supported element has a least support; $\mathrm{supp}(xf) \subseteq \mathrm{supp}(x) \cup \mathrm{supp}(f)$; the support of a pair is the union of the supports; $\mathrm{supp}(x^\pi) = \mathrm{supp}(x)^\pi$.
2. Orbit-finite sets are closed under finite products, finitely supported subsets and images under finitely supported functions; an $S$-supported subset of an orbit-finite set is a finite union of $S$-orbits.
3. Over the equality atoms, for finite $S \subseteq S'$, every $S$-orbit splits into finitely many $S'$-orbits, exactly one of which has the same dimension (the elements whose free atoms avoid $S'$); two elements of that piece are related by a permutation fixing $S'$.
4. Every finite partial injection of atoms extends to a finitary permutation.
5. The set $\{(-\infty,0)\} \cup (\mathbb{N} \times \mathbb{N}_{\ge 1})$ is well-ordered by the lexicographic order.
6. Only for S7: every finitely supported endofunction of an orbit-finite set has an idempotent power (argument given there).

I also used Lemma 1 of the note (orbit-finiteness from bounded supports) as stated.

**Programs.** The scripts are in the session's temporary directory `/private/tmp/claude-501/s/270017679149/scratchpad/rev8/` (`symb.py`: exact engine; `engine.py`: finite-truncation engine; `symfam.py`, `named.py`, `twoorb.py`, `quot.py`: the families and the test of Lemma D(b); `crit3.py`, `am.py`: the two hand criteria; `e9.py`: Example E9). That directory is not durable: if the scripts are wanted, they should be copied from there. The families are described in Section 9 in enough detail to be reproduced.
