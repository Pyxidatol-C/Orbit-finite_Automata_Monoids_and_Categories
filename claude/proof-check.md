# Proof check of `original/MT26.tex`

**Numbering** follows the compiled PDF (`original/aux/MT26.pdf`):
§1 Pumps, §2 Low morphisms, §3 Top morphisms, §4 Top morphisms around a single orbit of objects, §5 Quotient and induct.
All results share one counter: Lemma 1, Def 2 (pump), Remark 3, Claim 4, **Theorem 5** (main), Def 6 ($\mu$), Theorem 7 (top case), Claim 8 ("$\langle\Gamma\rangle$ is orbit-finite"), Claims 9–16, Theorem 17 (single orbit), Claims 18–20, and the two unlabelled claims of §5, here called **Claim 21** ($\langle\Delta'\rangle$ OF $\Rightarrow$ $\langle\Delta\rangle$ OF) and **Claim 22** ($\Delta'$ has no pumps).

Abbreviations: OF = orbit-finite; "generic relatives of $x$ over $S$ fresh for $T$" = $\underline{[x]_S}_T$.

---

## Verdict

**The argument is correct.** I checked every step of Lemma 1, Claim 4 and the proof of Theorem 5 (§§1–5). Nothing needs a new idea. The issues:

| Kind | Count | Where |
|---|---|---|
| **Fix**: wrong or ambiguous as written; one-line repair | 2 | Claim 22 (choice of $\zeta$); objects of $\Delta'$ |
| **Edge**: case not covered by the text | 1 group | empty sets of generators |
| **Gap**: true, but the justification is missing or only a hint | ~25 | throughout |
| **Notation / Structure** | several | throughout |

Nearly all the gaps are uses of five standard facts:
(P3) generic relatives form a single orbit, plus the "some/any" principle;
(P4) how $\mu$ behaves under subsets and images;
(P1) closure properties of orbit-finiteness;
(P2) finitary permutations;
(P7) renaming $x^{\vec a\mapsto\vec b}$.
Each gap below is tagged with the preliminary that closes it. The preliminaries themselves are written out in [restructuring.md §C](restructuring.md).

The IH is used only twice, for $\Gamma'$ (§2) and $\Delta'$ (§5), and $\mu$ strictly drops in both places. So the induction is not circular.

---

## A. Fixes (wrong or ambiguous as written)

### F1. Claim 22, "generic identity" bullet: $\zeta$ must move *all* of $\pi(\operatorname{supp}(x)\setminus S)$

Write $F = f_1\cdots f_n$. The text reads: "the atoms of $z$ outside $S'$ lie in $\pi(\operatorname{supp}(x)\setminus S)$. Let $\zeta$ fix $S'$ and send these atoms to fresh ones; then … $x^{\pi\zeta}$ is a generic relative over $S$ of both $x$ and $x^\pi$, hence fixed by $F$ and by $F^\pi$."

As written, $\zeta$ is constrained only on $\operatorname{supp}(z)\setminus S'$, so it may fix the other atoms of $\pi(\operatorname{supp}(x)\setminus S)$. Some of those can lie in $\operatorname{supp}(F^\pi)$. If $a\in(\operatorname{supp}(x)\setminus S)\cap\operatorname{supp}(F)$, then $\pi(a)\in\operatorname{supp}(F^\pi)\cap\operatorname{supp}(x^\pi)$. Since $z = x^\pi f_1\cdots f_i$ can lose atoms, $\pi(a)$ need not be in $\operatorname{supp}(z)$. In that case $x^{\pi\zeta}$ still contains $\pi(a)$, it is not fresh for $F^\pi$, and $x^{\pi\zeta}F^\pi = x^{\pi\zeta}$ does not follow.

**Repair.** Choose $\zeta\in\operatorname{Aut}_{S'}(\mathbb A)$ sending *every* atom of $\pi(\operatorname{supp}(x)\setminus S)$ to atoms fresh for $\operatorname{supp}(F)\cup\operatorname{supp}(F^\pi)\cup\operatorname{supp}(\lambda)$. This is possible because $\pi(\operatorname{supp}(x)\setminus S)$ lies outside $C\supseteq S'$. Then:
- $x^{\pi\zeta}\in[x]_S$, and its $S$-free atoms are all fresh, so $F$ and $F^\pi$ both fix it;
- $z^\zeta$ is still a generic relative of $z$ over $S'$ fresh for $\operatorname{supp}(\lambda)$;
- $z^\zeta = x^{\pi\zeta}f_1\cdots f_i$, since $\zeta$ fixes $\operatorname{supp}(f_1\cdots f_i)\subseteq S'$.

The rest of the bullet goes through.

### F2. Objects of $\Delta'$ (§5) are ambiguous, and one reading breaks Claim 22's first sentence

The object "$\{\vec a\}\times(X\setminus\underline X_{\vec c})\sqcup\{\bot_{\vec c}\}$" has ambiguous precedence. Suppose it means $(\{\vec a\}\times(X\setminus\underline X_{\vec c}))\sqcup\{\bot_{\vec c}\}$. When $X\setminus\underline X_{\vec c}=\varnothing$, the object is $\{\bot_{\vec c}\}$ and $\vec a$ is lost.

This does happen. Take $X=\{(a_1,b): b\notin\{a_1,a_2\}\}$, which has support $\{a_1,a_2\}$, and $X' = X^{(a_1\,a_2)}$. Both are named by enumerations of the same set $\{a_1,a_2\}$. With $\vec c=(a_1,a_2)$, both $X\setminus\underline X_{\vec c}$ and $X'\setminus\underline{X'}_{\vec c}$ are empty. So generators built over $(a_1,a_2)\times X$ and over $(a_2,a_1)\times X'$ become composable through $\{\bot_{\vec c}\}$, and "Any composition in $\langle\Delta'\rangle$ must be of the form …" is false.

The damage is limited: every such composite is constant $\bot$, so it is never a pump. Still, the sentence as stated is false.

**Repair.** Tag the whole object, $\{(\vec a,\vec c)\}\times\big((X\setminus\underline X_{\vec c})\sqcup\{\bot\}\big)$, with $\bot$ an equivariant point. Objects then determine $(\vec a,\vec c)$ and are named. Claim 22's first sentence becomes true. Also, "$S\supseteq\operatorname{supp}(X_0,\vec c)$" becomes automatic for any $S\supseteq\operatorname{supp}(\text{object})$.

### F3 (Edge). Empty sets of generators

- If $\Sigma=\varnothing$ (the red footnote "??"), then $\langle\Sigma\rangle=\varnothing$ is OF and there is nothing to prove, but $\mu(\varnothing)$ is undefined.
- The same gap recurs in three places:
  - $\Sigma_1=\varnothing$ in §2 (all generators low). Here $\mu(\Sigma_1)$ is undefined, but $\Gamma=\Sigma_0\cup\langle\Sigma_1\rangle\Sigma_0$ and $\langle\Sigma\rangle=\langle\Sigma_1\rangle\cup\langle\Gamma\rangle\cup\langle\Gamma\rangle\langle\Sigma_1\rangle$ still hold with $\langle\varnothing\rangle=\varnothing$.
  - $\Sigma_0=\varnothing$, so $\Gamma=\varnothing$.
  - $\Delta_{X^*}=\varnothing$ in Claim 16.
- **Repair:** set $\mu(\varnothing):=(-\infty,0)$ (the user's preferred convention; (0,0) would also work), which lies below every nonempty set, and note $\langle\varnothing\rangle=\varnothing$.

---

## B. Global points

- **G1 [Notation] Ambient universe.** Footnote 1 says objects are "subsets of some 'monster' set (that gets larger through the proof)". Instead, work in hereditarily finitely supported sets (sets with atoms), as in Bojańczyk's book. Then "an orbit-finite set of morphisms", $Xf\times\{Y\}$, $\{\vec a\}\times X$ and $\bot$ all make sense without an ambient set.
- **G2 [Notation] Equivariance.** Theorem 5 is about equivariant $\Sigma$. So every set to which the IH (or Theorem 7/17) is applied must be equivariant: $\Sigma_0,\Sigma_1,\Gamma,\Gamma'$, the named $\Sigma'$ of Claim 12, $\Delta_{X^*}$ and $\Delta'$. They all are, being defined equivariantly from $\Sigma$. But Theorem 7 leaves out "equivariant" while Theorem 17 includes it. One sentence ("all constructions below are equivariant") settles it.
- **G3 [Structure]** Theorems 7 and 17 are stated without hypotheses, but they are proved only under the IH (for $\mu(\Sigma')$, resp. $\mu(Z)$). As stated they are special cases of Theorem 5. See [restructuring.md §A–B](restructuring.md).
- **G4 [Notation] Name clashes.**
  - $\Sigma_0$ is the bound variable in the IH (first line of §2) and also the set of low generators.
  - $\Sigma'$ is the set in Theorem 7 and also the named version in Claim 12.
  - $S$ is the pump witness and also the freshness set in Claims 19–20.
- **G5 [Notation] Paths vs morphisms** (the note flags this in red). "A composition $f_0\cdots f_n$" sometimes means a path and sometimes the morphism it evaluates to. The $*$-prefix count of Claim 16 and the chains in Claims 9, 21 and 22 are properties of the *path*. Introduce the free category of paths and the evaluation functor once.
- **G6 [Structure]** The standing assumption $\mu(\Sigma)\ge(1,1)$ is used in exactly one place, the rank drop for $\Delta'$ in §5. See [restructuring.md §B](restructuring.md).

---

## C. Item by item

### Lemma 1
Correct.
- **[Gap, P1]** The ($\Leftarrow$) direction uses three standard facts:
  1. an OF set has finitely many $S$-orbits for each finite $S$ supporting it;
  2. a morphism is determined by its graph and codomain, and $\operatorname{supp}(\text{graph})\supseteq\operatorname{supp}(\text{dom})$, since the domain can be read off the graph;
  3. an equivariant set with an equivariant finite-to-one map onto an OF set is OF. This is what turns "finitely many morphisms per $(X,Y,S)$" into "orbit-finite".
- The ($\Rightarrow$) direction uses only that support size is constant on orbits.

### §1, notation block
- **[Gap, P3]** The note asserts, without proof, that $\underline{[x]_S}_T$ is nonempty, a single $(S\cup T)$-orbit, and the unique one of maximal dimension in $[x]_S$. This is **the most-used fact in the note**. Footnote item 3 rests on it, and so do Remark 3 and Claims 4, 9, 14 and 18–22.
- **[Notation]** $\underline{[x]_S}_T$ is defined for $x$ in an object $X$ with $S\supseteq\operatorname{supp}X$. But Claim 4 uses it for $x=(f,x)$ and Claim 19 for $x=G$, a morphism, with no such $X$ around. It only needs $x$ and $S$ (take $X:=[x]_S$), so define it that way.
- Footnote item 4 is used only by Remark 3, which is itself unused (see below).

### Definition 2 / Remark 3
- **[Notation]** State explicitly that condition 1 forces $\dim[x]_S\ge1$: otherwise $[x]_S=\{x\}$, so $xf=x$. The base case relies on this.
- Remark 3 is correct (I checked both bullets; the second uses footnote item 4 with $S'=S$, $S=S\cap\operatorname{supp}f$, $T=\operatorname{supp}f$). It is **never used**: there is no `\ref` to it. Either drop it or use it.

### Claim 4
Correct.
- **[Gap]** Say that $f_i$ is an endomorphism of $X$ (because $\pi\in\operatorname{Aut}_S$ fixes $\operatorname{supp}X\subseteq S$) and lies in $\langle\Sigma\rangle$ by equivariance. It inherits conditions 1–2 at $x_i$, because $[x_i]_S=[x]_S$ and $[x_if_i]_S=[xf]_S$.
- **[Gap, P3]** Why $x_if_1\cdots f_{i-1}=x_i$: $\operatorname{supp}_S(x_i)\cap\operatorname{supp}(f_j)=\varnothing$ for $j<i$, so $x_i$ is a generic relative of $x$ over $S$ fresh for $f_j$. The trap case uses the same argument for $x_if_i$ and $j>i$.
- **[Gap, P3]** For "one can show that $f_1\cdots f_n$ is the identity on $\underline{[x]_S}_{\operatorname{supp}(f_1\cdots f_n)}$":
  1. pick $y\in[x]_S$ with $\operatorname{supp}_S(y)$ disjoint from every $\operatorname{supp}(f_j)$;
  2. every $f_j$ fixes $y$;
  3. $\operatorname{supp}(f_1\cdots f_n)\subseteq\bigcup_j\operatorname{supp}(f_j)$, so $y$ lies in the set in question;
  4. conclude by some/any.

### Definition 6 and the footnote in §2
- **[Gap, P4]** Independence of $S$ needs: for $S\subseteq S'$, each $S$-orbit splits into finitely many $S'$-orbits, exactly one of the same dimension. The note states this but does not prove it (it is P3).
- **[Gap, P4]** The footnote proving $\mu(X)\ge\mu(Xf)$ only argues about rank. The degree part:
  - suppose $\dim Xf=\dim X=r$;
  - every rank-$r$ $\operatorname{supp}(f)$-orbit of $Xf$ is the image of a rank-$r$ orbit of $X$, because images of lower-rank orbits have lower rank;
  - distinct orbits of $Xf$ have disjoint preimages;
  - so $\deg Xf\le\deg X$.
- **[Gap, P4]** Three more facts are used without comment:
  - $\mu$ is invariant under finitely supported bijections. This gives $\mu(Xf\times\{Y\})=\mu(Xf)$ in §2, $\mu(\{\vec a\}\times X)=\mu(X)$ in Claim 12, and the $\mu$ of $\Delta'$'s objects.
  - $\mu(\Sigma)$ is a maximum over an OF set of objects and is constant on orbits, so the maximum is attained.
  - $\mathbb N\times\mathbb N$ with the lexicographic order is a well-order.

### Base case
Correct. The no-pump hypothesis is not even used. It can be absorbed into the inductive step ([restructuring.md §B](restructuring.md)).

### §2 Low morphisms
- **[Edge]** $\Sigma_1=\varnothing$ or $\Sigma_0=\varnothing$: see F3.
- **[Gap, P1]** $\langle\Sigma\rangle=\langle\Sigma_1\rangle\cup\langle\Gamma\rangle\cup\langle\Gamma\rangle\langle\Sigma_1\rangle$: cut each path after every $\Sigma_0$-letter. $\Gamma$ is OF because a composite of OF sets of morphisms is OF.
- **[Gap]** Claim 9, "$W_{i+1}=X_if_i$ necessarily":
  - composability forces the domain of generator $i+1$ to be $X_if_i\times\{X_{i+1}\}$;
  - a generator of $\Gamma'$ is determined by its domain together with its second morphism;
  - so generator $i+1$ is the one built from $(f_i,f_{i+1})$.

  This deserves a sentence, since it is exactly why the tag $\times\{Y\}$ is there.
- **[Notation, P3]** Claim 9, item 1:
  - "$[y]_{S\cup\cdots}$" uses an undefined $y$;
  - the "But this means …" step, the subject of the red footnote, is the some/any principle.

  With P3 the argument is:
  1. $G$ fixes the generic relatives of $w$ over $S$ fresh for $\operatorname{supp}G\cup\operatorname{supp}F$;
  2. these lie in $[w]_S\subseteq W_1$, because $S\supseteq\operatorname{supp}W_1$, and on $W_1$ we have $g=F$;
  3. so $F$ fixes some of its generic relatives fresh for $\operatorname{supp}F$;
  4. by some/any, it fixes all of them.
- **[Gap]** Claim 9, trap case: it also uses $[wg]_S\subseteq W_1$. This holds because $wg\in W_{n+1}=W_1$ and $S\supseteq\operatorname{supp}W_1$.
- Claim 10 is correct. Two minor points:
  - "$\langle\Gamma\rangle\setminus\Gamma$" should read "composites of $n+1\ge2$ generators";
  - $\operatorname{supp}(g\times\{X_1\mapsto X_{n+1}\})\supseteq\operatorname{supp}(g)\cup\operatorname{supp}(X_{n+1})$ uses $W_1\ne\varnothing$.

### §3 Top morphisms
- **[Gap, P4/P6]** The proof of Claim 11 is only a hint. What it needs:
  1. if $Xf\subseteq Y$ and $\mu(Xf)=\mu(Y)$, then $Xf$ contains every rank-$r$ $T$-orbit of $Y$;
  2. a top $g$ maps the rank-$r$ $T$-orbits of $Y$ bijectively onto those of $Yg$;
  3. so $Xfg$ contains every rank-$r$ orbit of $Yg$.

  Identities are top because every object has $\mu=(r,d)$.
- **[Structure]** Claim 12 replaces $\Sigma$ in the middle of the section ("we may assume"). Afterwards Claim 11 is applied to the new $\Sigma'$, so one should check that $\Sigma'$ is top and $\mu(\Sigma')=\mu(\Sigma)$; both hold. "Similarly to Claims 9 and 10 but much more straightforwardly" takes two lines:
  - the forgetful map $\{\vec a\}\times X\mapsto X$ is a functor $\langle\Sigma'\rangle\to\langle\Sigma\rangle$;
  - it preserves supports, since $\operatorname{supp}(\{\vec a\mapsto\vec b\}\times f)=\operatorname{supp}f$ because $\operatorname{supp}f\supseteq\operatorname{supp}X\cup\operatorname{supp}Y$;
  - it sends pumps to pumps with the same $S$;
  - every morphism of $\langle\Sigma\rangle$ lifts.
- **[Notation]** There are two notations, $\underline X_T$ and $\underline{[x]_S}_T$, with different implicit parameters. The relation is $\underline X_T=\bigcup\underline O_T$, the union over the top-rank $\operatorname{supp}(X)$-orbits $O$ of $X$. Say so, or use one notation ([restructuring.md §E](restructuring.md)).
- **[Gap]** Strongness is used for $|X^*|\le d\cdot r!$ and in Claim 14(1), to get $\operatorname{Stab}(X)=\operatorname{Aut}_{\operatorname{supp}X}$. Otherwise it is used only for Theorem 17's $\vec a\mapsto\vec b$ and in Claim 22 ($\vec a_0=\vec a_n\Rightarrow X_0=X_n$). Saying this would motivate Claim 12.
- **[Notation, P3]** Claim 14(2), the subject of a red footnote, is just the nonemptiness of the generic relatives fresh for $\operatorname{supp}f$.
- **[Gap, P6]** Claim 14(3) is correct. Its key fact should be a lemma: a top $f$ maps the rank-$r$ $T$-orbits of $X$ bijectively onto those of $Y$ and preserves free atoms. The same fact is used again in Claim 15, as $xf\in\underline Y_{\operatorname{supp}g}$.
- **[Gap]** Two implicit facts about $X^*$:
  - $X^*$ depends only on the orbit of $X$: $(X^\pi)^*=X^*$. This is why the target category is finite and $\Delta_{X^*}$ is equivariant in Claim 16.
  - $X^*$ determines that orbit, since $X^*\neq\varnothing$. This is used in the footnote to Theorem 17.
- **Claim 16** is correct. I checked:
  - pre-composition with the surjection $f_0^*$ is injective;
  - the block decomposition, including empty blocks and the case $i_m=n$.

  **[Notation]** The paths-vs-morphisms issue (G5) applies here. "The target category is finite" needs the previous bullet.
- **Theorem 17**, three points:
  - **[Notation]** "$\langle\Delta\rangle$ is again an equivariant subset" should read "… subset of the set of such morphisms".
  - **[Gap]** Functoriality of $(-)^*$ was proved for top morphisms of $\langle\Sigma\rangle$. For an arbitrary $\Delta$ as in the statement, either note that its generators are top (the generic part maps bijectively), or check composition directly with P7.
  - **[Gap, P7]** For the "some/any $\pi$" in $x^{\vec a\mapsto\vec b}$: the result does not depend on the choice of $\pi$, because $x\in\underline X_{\operatorname{supp}(X,f,Y)}$ gives $\operatorname{supp}_X(x)\cap\operatorname{supp}Y=\varnothing$, so $\pi$ is determined on $\operatorname{supp}x$.

### §4 Single orbit
- **Claim 18** is correct. **[Notation]** Two small points:
  - loss is checked as $\operatorname{supp}_S(x_0)\not\subseteq\operatorname{supp}_S(x_0f)$, whereas the definition says $\not\subseteq\operatorname{supp}(x_0f)$; they are equivalent because $\operatorname{supp}_S(x_0)\cap S=\varnothing$;
  - "$S=\operatorname{supp}(\vec a),\operatorname{supp}(X)$" uses a comma to mean union.
- **Claim 19** is correct.
  - **[Gap, P2]** "$\pi$ can be taken finitary" because only $\pi|_{\operatorname{supp}X}$ matters.
  - **[Notation]** $\underline{[G]_{\operatorname{supp}(X,Y)}}_S$ has the same issue as in the §1 notation block.
- **Claim 20** is correct. **[Gap, P7]** $(x^{\vec a\mapsto\vec b})^{\vec b\mapsto\vec a}=x$ and $x^{\vec a\mapsto\vec b}\in\underline Y_{\operatorname{supp}X}$ are renaming facts.

### §5 Quotient and induct
- See F2 for the objects.
- **[Gap, P4]** "$\mu(\cdots)<\mu(X)$, in particular the rank drops":
  - $\underline X_{\vec c}$ is exactly the union of the rank-$r$ $(\operatorname{supp}X\cup\vec c)$-orbits of $X$, so $X\setminus\underline X_{\vec c}$ has rank $<r$;
  - $\{\bot\}$ has rank $0<r$. This is the one place $r\ge1$ is used.
- **Claim 21** is correct. Gaps:
  - **[Gap, P1/P2]** "the subsets of $E_n$ of a bounded support size is orbit-finite, so $E_i\subsetneq E_{i+1}$ can only happen a bounded number of times." A precise version:
    1. Let $N$ bound the supports in $\langle\Delta'\rangle$.
    2. The family $\mathcal E=\{E: E\subseteq X\text{ for an object }X,\ |\operatorname{supp}E|\le N\}$ is equivariant and OF.
    3. By the finitary-permutation argument, a strict chain meets each orbit of $\mathcal E$ at most once.
    4. So there are at most $|\mathcal E/\operatorname{Aut}|$ strict steps, uniformly in $n$.
  - **[Gap]** The formula for $x\in E_{i+1}\setminus E_i$ applies Claim 20 to $f_{i+2}\cdots f_n$ at the point $xf_1\cdots f_{i+1}\in\underline{X_{i+1}}_{\vec a_n}=\underline{X_{i+1}}_{\operatorname{supp}(X_{i+1},X_n)}$. Say so.
  - **[Gap, P1]** "Piecing everything together" uses the fact that a function defined piecewise on boundedly many pieces of bounded support has bounded support.
  - **[Notation]** Set $E_0:=\varnothing$.
- **Claim 22** is correct once F1 and F2 are applied. Gaps:
  - **[Gap]** "It is easy to check that $(f_1\cdots f_n,\alpha,S)$ is a pump." The trap case needs $[xF]_S\subseteq X_0\setminus\underline{X_0}_{\vec c}$, which holds because $S$ supports that set. Then $F$ and $F'$ agree on the generic relatives of $xF$.
  - **[Gap]** State that the case split is exhaustive. Either $\alpha=\bot$; or $\alpha=(\vec a_0,x)$ with $xF'\ne\bot$; or $xF'=\bot$, and then $x\in E_i\setminus E_{i-1}$ for a unique $i\ge1$.

---

## D. Steps I checked that might look suspicious but are fine
- Remark 3, second bullet: the generic relatives over $S$ fresh for $\operatorname{supp}f$ are contained in those over $S\cap\operatorname{supp}f$.
- Claim 9: composable chains in $\Gamma'$ always come from chains in $\Gamma$ (see the gap above).
- Claim 14(1): the partial bijection $\mathrm{id}_{\operatorname{supp}(X,f,Y)}\cup\pi|_{\operatorname{supp}_X(x)}$ is injective because both free parts avoid $\operatorname{supp}(X,f,Y)$.
- Claim 16: empty blocks ($i_{j+1}=i_j+1$) and $m=0$ are covered by $\langle\Sigma\rangle_{\le0}$.
- Footnote to Theorem 17: the equivalence "$f^*=\mathrm{id}$ ⟺ the generic condition" holds in both directions.
- Claim 22, first bullet: Claim 20 applies to $(f_{i+1}\cdots f_n)^\pi(f_1\cdots f_i)$ at $y^\pi$. Its free atoms $\pi(\operatorname{supp}_{X_i}(y))$ avoid $\operatorname{supp}(X_i)\cup\vec c$, as the text says, and avoid $\operatorname{supp}(X_i^\pi)$ by definition. The image lies in $\underline{X_i}_{\vec c}$.
- Claim 22: the case $\alpha F'\ne\bot$ does give a pump of $\langle\Delta\rangle$, including the loss case, since $\operatorname{supp}_S((\vec a_0,x))=\operatorname{supp}_S(x)$.
