# Restructuring notes for `original/MT26.tex`

Numbering as in [proof-check.md](proof-check.md): PDF numbering, §1 Pumps … §5 Quotient, Claims 21 and 22 are the two unlabelled claims of §5.
OF = orbit-finite; PF($\Sigma$) = "$\langle\Sigma\rangle$ has no pump"; OF($\Sigma$) = "$\langle\Sigma\rangle$ is orbit-finite".

Contents:
- **A.** Where the induction actually lives
- **B.** Special cases vs reductions: recommendation and a proof skeleton
- **C.** Proposed preliminaries P0–P8, with the gaps each one closes
- **D.** Pitts's name abstraction: where it applies and how much it buys
- **E.** Smaller notation suggestions

---

## A. Where the induction actually lives

| Step | Content | Uses IH? |
|---|---|---|
| Claims 9, 10 | pumps transfer from $\Gamma'$ back to $\Gamma$; OF($\Gamma'$) ⇒ OF($\Gamma$) | no |
| Claim 8 | OF($\Gamma$) | **yes**, on $\Gamma'$ |
| Claims 11–15 | top morphisms compose; naming; the functor $(-)^*$ | no |
| Claim 16 | OF of all $*$-trivial $\Delta\subseteq\langle\Sigma\rangle$ ⇒ OF($\Sigma$) | no |
| Claims 18–20 | structure of a pump-free, generically trivial $\langle\Delta\rangle$ | no |
| Claims 21, 22 | pumps transfer from $\Delta'$ back to $\Delta$; OF($\Delta'$) ⇒ OF($\Delta$) | no |
| last line of §5 | OF($\Delta$) | **yes**, on $\Delta'$ |

Three observations:

1. **The IH is used exactly twice.** Everything else holds for any $\Sigma$ in the relevant class, with no induction. So your suspicion is right: §§2–5 all take place inside the inductive step, and only two sentences in them depend on the IH.
2. **Theorems 7 and 17 are not standalone theorems.** As stated they are special cases of Theorem 5, and they can only be proved once the IH at their own $\mu$ is available. Stated without hypotheses, they read as if they were proved independently.
3. **$r\ge1$ is used once**, to make the rank of $\Delta'$ drop. When $r=0$ every object is finite, and the single-orbit case is trivial for the same reason the base case is: a morphism $X\to Y$ between finite sets is supported by $\operatorname{supp}X\cup\operatorname{supp}Y$. So the base case can be absorbed. The same holds for the low/top split at $\mu=(0,1)$: there are no low morphisms, because $\mu(Xf)\ge(0,1)$.

---

## B. Recommendation: induction-free lemmas plus a one-paragraph induction

**Recommendation: restructure, in this form.**
- Turn every reduction into a lemma that does not use the IH, with explicit hypotheses.
- Gather all uses of the IH into a short proof of Theorem 5 that cites those lemmas.
- Name the special classes, so that each lemma says which class it reduces to which.

**Why not literally "a sequence of less general special cases"?** Suppose one proves P($\mathcal O$), then P($\mathcal N$), then P($\mathcal T$), then P(all), for the classes defined below. Each of these statements at level $(r,d)$ still needs the IH below $(r,d)$, because the most special case already uses it (for $\Delta'$). So every statement in the sequence would carry "assume Theorem 5 below $(r,d)$" as a hypothesis. That is the current situation with the IH moved into the statements. The lemma form avoids this, because the lemmas do not use the IH at all.

### B.1 Classes at a fixed level $(r,d)$

All sets of generators are equivariant and OF.
- $\mathcal T_{r,d}$ (top): $\mu(\Sigma)=(r,d)$ and every generator $X\xrightarrow fY$ has $\mu(Xf)=(r,d)$. Then every object has $\mu=(r,d)$.
- $\mathcal N_{r,d}\subseteq\mathcal T_{r,d}$ (named): additionally, every object is named, i.e. of the form $\{\vec a\}\times X$ with $\vec a$ enumerating $\operatorname{supp}X$.
- $\mathcal O_{r,d}\subseteq\mathcal N_{r,d}$ (one orbit, generically trivial): additionally, the objects form a single orbit and every generator has $f^*=\mathrm{id}$, i.e. $xf=x^{\vec a\mapsto\vec b}$ on generic points fresh for $f$.

### B.2 Lemmas (none uses the IH)

- **Lemma A (low/top split, §2).** Let $\mu(\Sigma)=(r,d)$. Let $\Sigma_1$ be the top generators, $\Gamma:=\Sigma_0\cup\langle\Sigma_1\rangle\Sigma_0$, and $\Gamma'$ the restricted generators. Then:
  1. $\Sigma_1\in\mathcal T_{r,d}$ or $\Sigma_1=\varnothing$;
  2. $\mu(\Gamma')<(r,d)$;
  3. PF($\Sigma$) ⇒ PF($\Sigma_1$) and PF($\Gamma'$) (Claim 9);
  4. OF($\Sigma_1$) and OF($\Gamma'$) ⇒ OF($\Sigma$) (Claim 10 and the decomposition of $\langle\Sigma\rangle$; $\Gamma$ is OF once $\langle\Sigma_1\rangle$ is).
- **Lemma B (naming, Claim 12).** For $\Sigma\in\mathcal T_{r,d}$, let $\Sigma^{\mathrm{nm}}$ be its named version. Then $\Sigma^{\mathrm{nm}}\in\mathcal N_{r,d}$, PF($\Sigma$) ⇒ PF($\Sigma^{\mathrm{nm}}$), and OF($\Sigma^{\mathrm{nm}}$) ⇒ OF($\Sigma$).
- **Lemma C (factorisation, Claims 11, 13–16).** Let $\Sigma\in\mathcal N_{r,d}$. If OF($\Delta$) holds for every $\Delta\in\mathcal O_{r,d}$ with $\Delta\subseteq\langle\Sigma\rangle$, then OF($\Sigma$). (PF passes to such $\Delta$ trivially.)
- **Lemma D (quotient, Claims 18–22).** Let $\Delta\in\mathcal O_{r,d}$ with PF($\Delta$).
  - If $r=0$, then OF($\Delta$).
  - If $r\ge1$, then $\mu(\Delta')<(r,d)$, PF($\Delta'$), and OF($\Delta'$) ⇒ OF($\Delta$).

### B.3 The whole induction

> **Proof of Theorem 5.** Use well-founded induction on $\mu(\Sigma)$ in $\{(0,0)\}\cup(\mathbb N\times\mathbb N_{\ge1})$, ordered lexicographically, with $\mu(\varnothing)=(0,0)$. If $\Sigma=\varnothing$ there is nothing to prove. Otherwise let $\mu(\Sigma)=(r,d)$, assume PF($\Sigma$), and assume the theorem below $(r,d)$.
>
> First, OF($\Sigma_1$). By Lemma B we may replace $\Sigma_1$ by $\Sigma_1^{\mathrm{nm}}$. By Lemma C it then suffices to prove OF($\Delta$) for each $\Delta\in\mathcal O_{r,d}$ inside $\langle\Sigma_1^{\mathrm{nm}}\rangle$, and every such $\Delta$ satisfies PF. If $r=0$, Lemma D gives OF($\Delta$). Otherwise Lemma D gives PF($\Delta'$) and $\mu(\Delta')<(r,d)$; the IH gives OF($\Delta'$); and Lemma D then gives OF($\Delta$).
>
> Second, OF($\Gamma'$). By Lemma A, PF($\Gamma'$) holds and $\mu(\Gamma')<(r,d)$, so the IH applies.
>
> Lemma A(4) then gives OF($\Sigma$). ∎

**Suggested order of presentation:** Pumps and Claim 4 → statement of Theorem 5 → the paragraph above, citing Lemmas A–D → sections proving A, B, C, D in that order.

The reader sees the whole induction on one page before the details. Each later section then has self-contained hypotheses, with no standing IH and no "$\mu\ge(1,1)$". The top-down order (A to D) is kept because it is the natural motivation for each class: $\mathcal O$ only makes sense after Claim 16.

### B.4 A unifying device (optional)

Three of the reductions have the same shape:

| Simplified generators | Original | Pumps transfer back | OF transfers forward |
|---|---|---|---|
| $\Gamma'$ | $\Gamma$ | Claim 9 | Claim 10 |
| $\Sigma^{\mathrm{nm}}$ | $\Sigma$ | Claim 12 | Claim 12 |
| $\Delta'$ | $\Delta$ | Claim 22 | Claim 21 |

So it may be worth one definition: "$\Sigma$ **reduces to** $\tilde\Sigma$ if PF($\Sigma$) ⇒ PF($\tilde\Sigma$) and OF($\tilde\Sigma$) ⇒ OF($\Sigma$)." Then each of these reductions is one lemma.

All three constructions also use the same trick: **tagging** objects so that sets that happen to be equal remain distinct objects. The tags are
- $\times\{Y\}$ in $\Gamma'$;
- $\{\vec a\}\times$ in the named version;
- $\{(\vec a,\vec c)\}\times$ in $\Delta'$, after fix F2 of proof-check.md.

Preliminary P5 below states once what tagging preserves.

---

## C. Proposed preliminaries

These close essentially all the gaps in [proof-check.md](proof-check.md). Proofs are short or standard. For references: Pitts, *Nominal Sets* (CUP 2013), Ch. 2–3 (support, freshness, the И-quantifier), Ch. 4 (name abstraction), Ch. 5 (orbit-finiteness); and Bojańczyk, *Slightly Infinite Sets* (sets with atoms, orbit-finite sets). I have not pinned down exact section numbers, so check them before citing.

### P0. Setting
- Work in hereditarily finitely supported sets over the equality atoms $\mathbb A$. This replaces the "monster set" of footnote 1.
- A morphism is a pair (graph, codomain), and $\operatorname{supp}(X\xrightarrow fY)\supseteq\operatorname{supp}X\cup\operatorname{supp}Y$.
- Composition is diagrammatic ($x\,fg$), and permutations act on the right ($x^\pi$).
- *Paths* are words in the free category $\Sigma^+$; the evaluation functor $\Sigma^+\to\langle\Sigma\rangle$ sends a path to its morphism. Properties of a decomposition, such as the $*$-prefix count, are properties of paths. (Fixes G1, G5 of proof-check.md.)
- $\mu(\varnothing):=(0,0)$ (F3).

### P1. Orbit-finiteness toolkit
1. An OF set supported by a finite $S$ has finitely many $S$-orbits.
2. OF sets are closed under finite products, finitely supported subsets, images under finitely supported maps, and finite unions. An equivariant set with an equivariant finite-to-one map onto an OF set is OF.
3. Support size is bounded on an OF set.
4. Let $\mathcal F$ be an OF family of sets and $N\in\mathbb N$. Then $\{E\subseteq X: X\in\mathcal F,\ |\operatorname{supp}E|\le N\}$ is OF. (Proof: $E$ is a union of $\operatorname{supp}(E,X)$-orbits of $X$; use item 1.)
5. If $\Phi,\Psi$ are OF sets of morphisms, then $\Phi\Psi:=\{fg: f\in\Phi,\ g\in\Psi\text{ composable}\}$ is OF.
6. $\operatorname{supp}(fg)\subseteq\operatorname{supp}f\cup\operatorname{supp}g$. If $X=X_1\sqcup\cdots\sqcup X_k$ with finitely supported pieces, then $\operatorname{supp}f\subseteq\bigcup_i\operatorname{supp}(X_i)\cup\operatorname{supp}(f|_{X_i})\cup\operatorname{supp}(\operatorname{cod}f)$.

*Closes:* the gaps in Lemma 1, §2 ($\Gamma$, $\Gamma'$ are OF), Claim 16, and Claim 21 (the chain bound and "piecing together").

### P2. Finitary permutations
1. Every $\pi$ agrees on any given finite set with a finitary permutation, and finitary permutations have finite order.
2. Hence no finitely supported $E$ satisfies $E\subsetneq E^\pi$: apply $\pi$ repeatedly to get $E\subsetneq E^\pi\subsetneq\cdots\subsetneq E^{\pi^e}=E$.
3. Hence a strict chain of finitely supported sets meets each orbit at most once.

*Closes:* Claim 19 ("taken finitary") and Claim 21 (strict chains).

### P3. Generic relatives and the some/any principle ("basic Morley theory for $(\mathbb A,=)$")

Proposed notation: for an element $x$ and finite sets $S,T$, write
$$[x]_S^{\#T}:=\{x'\in[x]_S:\ \operatorname{supp}_S(x')\cap T=\varnothing\}\qquad(\text{currently }\underline{[x]_S}_T).$$
Read it as "generic relatives of $x$ over $S$, fresh for $T$". No ambient $X$ is needed.

**Lemma.**
1. $[x]_S^{\#T}=\{x^\pi:\pi\in\operatorname{Aut}_S,\ \pi(\operatorname{supp}_Sx)\cap T=\varnothing\}\ne\varnothing$.
2. $[x]_S^{\#T}$ is a single $\operatorname{Aut}_{S\cup T}$-orbit.
   *Proof.* Given $x^\pi,x^\sigma$ in it, consider the partial map $\mathrm{id}_{S\cup T}\cup\big(\pi(a)\mapsto\sigma(a)\big)_{a\in\operatorname{supp}_Sx}$. It is injective because both free parts avoid $S\cup T$. Extend it to $\tau\in\operatorname{Aut}_{S\cup T}$; then $\tau$ maps $x^\pi$ to $x^\sigma$.
3. Every other $(S\cup T)$-orbit inside $[x]_S$ has strictly smaller dimension, because $|\operatorname{supp}(x')\setminus(S\cup T)|=|\operatorname{supp}_S x'|-|\operatorname{supp}_Sx'\cap T|$. Thus $[x]_S^{\#T}$ is the unique $(S\cup T)$-orbit of maximal dimension in $[x]_S$.
4. If $T\subseteq T'$ then $[x]_S^{\#T'}\subseteq[x]_S^{\#T}$. Also $[x]_S^{\#T}=[x]_S^{\#(T\setminus S)}$. If $S\subseteq S'$ with $(S'\setminus S)\cap T=\varnothing$, then $[x]_{S'}^{\#T}\subseteq[x]_S^{\#T}$.
5. **Some/any.** Let $P$ be a property of elements that is stable under $\operatorname{Aut}_{S\cup T}$. Examples: "$x'f=x'$" with $\operatorname{supp}f\subseteq S\cup T$; "$x'\in W$" with $\operatorname{supp}W\subseteq S\cup T$. Then $P$ holds for some element of $[x]_S^{\#T}$ if and only if it holds for all of them.

**The generic quantifier.** Write $\text{И}x'\in[x]_S.\,P(x')$ to mean that $P$ holds on $[x]_S^{\#T}$ for some finite $T$. By items 4–5 this is equivalent to: $P$ holds on $[x]_S^{\#T}$ for **every** $T$ such that $S\cup T$ supports $P$. It is closed under finite conjunctions.

**Definition 2 in this language.** $f:X\to X$ is a pump at $(x,S)$ if:
1. $\text{И}x'\in[x]_S.\ x'f=x'$, but $xf\neq x$; and
2. either (Loss) $\operatorname{supp}_S(x)\not\subseteq\operatorname{supp}(xf)$, or (Trap) $\text{И}y'\in[xf]_S.\ y'f=y'$.

Remark 3 becomes a one-liner. In Claim 4, "one can show" becomes: each $f_j$ satisfies $\text{И}x'.\,x'f_j=x'$, so by conjunction $\text{И}x'.\,x'f_1\cdots f_n=x'$.

*Model-theoretic gloss (optional, as a remark).*
- $[x]_S$ is (interdefinable with) a complete type over $S$, and $\dim[x]_S=|\operatorname{supp}_Sx|$ is its Morley rank.
- $[x]_S^{\#T}$ is the unique non-forking extension of that type to $S\cup T$.
- "$\text{И}x'\in[x]_S.\,P$" says that $P$ belongs to the global generic extension of the type, which exists by definability of types in a stable theory.
- Each orbit has Morley degree 1, so $\deg X$ counts the generic types of $X$.

*Closes:* the notation-block gap in §1, Claim 4, Claim 9 ("$y$ undefined", "But this means …"), Claim 14(2), and the generic-identity steps of Claims 18, 22. It also covers the red footnote "basic Morley for $(\mathbb N,=)$".

### P4. Morley measure
Let $X$ be OF and finitely supported with $\mu(X)=(r,d)$.
1. $\mu$ does not depend on the choice of $S\supseteq\operatorname{supp}X$ (by P3.3).
2. For every finite $T\supseteq\operatorname{supp}X$, $X$ has exactly $d$ $T$-orbits of dimension $r$, and all other $T$-orbits have smaller dimension. The rank-$r$ orbits make up $X^{\#T}:=\{x:\ |\operatorname{supp}_X x|=r,\ \operatorname{supp}_Xx\cap T=\varnothing\}$ (currently $\underline X_T$). In particular $\mu(X^{\#T})=\mu(X)$, which is Claim 13.
3. If $W\subseteq X$ is finitely supported, then $\mu(W)\le\mu(X)$, with equality iff $X^{\#T}\subseteq W$ for $T=\operatorname{supp}(W,X)$ (equivalently, for every larger $T$).
4. Let $g:X\to Y$ be finitely supported and $T\supseteq\operatorname{supp}g$. Then $\mu(Xg)\le\mu(X)$. If equality holds, then:
   - $g$ induces a bijection between the rank-$r$ $T$-orbits of $X$ and those of $Xg$;
   - for $x$ in such an orbit, $\operatorname{supp}(xg)\setminus T=\operatorname{supp}(x)\setminus T$.

   *Proof.* $g$ maps $[x]_T$ onto $[xg]_T$. Since $\operatorname{supp}(xg)\setminus T\subseteq\operatorname{supp}(x)\setminus T$, ranks do not increase; when the ranks are equal these two sets coincide. Then count orbits.
5. $\mu$ is invariant under finitely supported bijections. $\dim X=0$ iff $X$ is finite.
6. Consequences: top morphisms compose (Claim 11). Also, $\mu(\Sigma)$ is attained, and $\mathbb N\times\mathbb N$ with the lexicographic order is a well-order.

*Closes:* Def 6, the footnote in §2 (degree), Claim 11, Claim 14(3), the $\mu$ of $\Gamma'$ and $\Delta'$, and the rank drop in §5.

### P5. Tagging and named objects
1. For an element $t$ and nonempty finitely supported $X$: $\operatorname{supp}(\{t\}\times X)=\operatorname{supp}t\cup\operatorname{supp}X$, $\mu(\{t\}\times X)=\mu(X)$, and the sets $[(t,x)]_S$ and $\{t\}\times[x]_S$ coincide when $S\supseteq\operatorname{supp}t$.
2. **Named object:** $\{\vec a\}\times X$ with $\vec a$ enumerating $\operatorname{supp}X$. Its stabiliser is $\operatorname{Aut}_{\operatorname{supp}X}$ (it is "strong"). In a single orbit of named objects, the tag determines the object.

*Closes:* Claim 12, Claim 14(1), Claim 22's "$\vec a_0=\vec a_n\Rightarrow X_0=X_n$", and F2.

### P6. Generic points and top morphisms
For an object $X$, write $\operatorname{supp}_X(x):=\operatorname{supp}(x)\setminus\operatorname{supp}X$ for the free atoms, and $X^{\mathrm{gen}}:=X^{\#\varnothing}$ for the generic points. If $f:X\to Y$ is top and $T\supseteq\operatorname{supp}f$, then for every $x\in X^{\#T}$:
- $xf\in Y^{\#T}$, and $\operatorname{supp}_Y(xf)=\operatorname{supp}_X(x)$;
- $f$ maps $X^{\#T}$ onto $Y^{\#T}$, as a bijection on orbits.

(This is P4.4 specialised.)

*Closes:* Claims 14(3) and 15. With P3 it also gives Claim 14(1)–(2) at once.

### P7. Renaming parameters
For $\vec a,\vec b\in\mathbb A^{(n)}$ and any $z$ with $(\operatorname{supp}z\setminus\vec a)\cap\vec b=\varnothing$, define $z^{\vec a\mapsto\vec b}:=z^\pi$, where $\pi$ is any permutation with $\pi(\vec a)=\vec b$ that fixes $\operatorname{supp}z\setminus\vec a$. Such $\pi$ exists, and the result does not depend on the choice. This is $(\langle\vec a\rangle z)@\vec b$; see D.
1. $z^{\vec a\mapsto\vec a}=z$.
2. $(z^{\vec a\mapsto\vec b})^{\vec b\mapsto\vec c}=z^{\vec a\mapsto\vec c}$ whenever $(\operatorname{supp}z\setminus\vec a)\cap(\vec b\cup\vec c)=\varnothing$.
3. $(zf)^{\vec a\mapsto\vec b}=z^{\vec a\mapsto\vec b}f^{\vec a\mapsto\vec b}$ when both sides are defined.
4. If $\{\vec a\}\times X$ and $\{\vec b\}\times Y$ are in the same orbit, then $X^{\vec a\mapsto\vec b}=Y$, and $x\mapsto x^{\vec a\mapsto\vec b}$ is a bijection $X^{\#\operatorname{supp}Y}\to Y^{\#\operatorname{supp}X}$ with inverse $y\mapsto y^{\vec b\mapsto\vec a}$.

The text's definition (fix $\mathbb A\setminus\operatorname{supp}(X,Y)$) is a special case.

*Closes:* Theorem 17 (well-definedness and composition), Claim 20, and Claim 21's formula.

### P8. Lemma 1
Lemma 1 itself also belongs among the preliminaries.

---

## D. Pitts's name abstraction

**Short answer: the reviewer is right, and the payoff is mainly in PDF §4–§5 (single orbit, quotient).** In §4 abstraction turns the $x^{\vec a\mapsto\vec b}$ bookkeeping into standard notation and makes Claims 18–20 read as "$f$ is the identity on abstracted generic points". The closely related И-quantifier (P3) is the bigger win for the document as a whole. For §3 ($X^*$, $f^*$), abstraction gives free proofs of the well-definedness claims but is not obviously better than the current definition.

### D.0 The notion
For a nominal set $X$ and $n\ge1$, let $[\mathbb A^{(n)}]X:=(\mathbb A^{(n)}\times X)/{\approx}$, where $(\vec a,x)\approx(\vec b,y)$ iff $y=x^\pi$ for some $\pi$ with $\pi(\vec a)=\vec b$ that fixes $\operatorname{supp}(x)\setminus\vec a$. Equivalently: $(\vec a\,\vec c)\cdot x=(\vec b\,\vec c)\cdot y$ for some, or any, fresh $\vec c$.
- The class of $(\vec a,x)$ is written $\langle\vec a\rangle x$, and $\operatorname{supp}\langle\vec a\rangle x=\operatorname{supp}x\setminus\vec a$.
- **Concretion:** $(\langle\vec a\rangle x)@\vec b:=x^{\vec a\mapsto\vec b}$, defined iff $\vec b\mathrel\#\langle\vec a\rangle x$.
- **Functorial action** of a finitely supported $f$: $\langle\vec a\rangle x\mapsto\langle\vec a\rangle(xf)$ for $\vec a\mathrel\#f$. It is well-defined by some/any, and it is functorial.

Pitts treats $n=1$ in Ch. 4. The $n$-ary version is routine, by iterating or directly; check whether the book's generalised-abstraction material covers it.

There are two dual ways to use this here: abstract the **parameters** (the support of an object), or abstract the **free atoms** of a generic point. Abstracting both gives exactly an equivariant orbit, which is what $X^*$ consists of: $[(X,x,\vec c)]_\varnothing\leftrightarrow\langle\vec a\rangle\langle\vec c\rangle x$.

### D.1 Parameters (PDF §4–§5): the strongest fit
1. **Objects.** Let $Z$ have support enumerated by $\vec s$, and put $\hat Z:=\langle\vec s\rangle Z$, an equivariant element. The objects of $\Delta$ are then exactly the sets $\{\vec a\}\times(\hat Z@\vec a)$ for $\vec a\in\mathbb A^{(n)}$, so **the orbit of objects is $\mathbb A^{(n)}$**. Write objects as $\vec a$, put $X_{\vec a}:=\hat Z@\vec a$, and write morphisms as $f:\vec a\to\vec b$, meaning finitely supported functions $X_{\vec a}\to X_{\vec b}$. Every "$\{\vec a\}\times$" and "$\{\vec a\mapsto\vec b\}\times$" in §4–§5 disappears.
2. **Renaming.** $x^{\vec a\mapsto\vec b}=(\langle\vec a\rangle x)@\vec b$. The remark after Theorem 17 (the notation "makes sense for any $\bullet$ with $\operatorname{supp}_{\vec a}(\bullet)\subseteq\mathbb A\setminus\operatorname{supp}\vec b$") is exactly the freshness side-condition $\vec b\mathrel\#\langle\vec a\rangle\bullet$. The "some/any $\pi$" and the composition and inverse laws are standard concretion facts.
3. **The space of generic types.** Let $\hat G:=\{\langle\vec a\rangle x:\ \vec a\in\mathbb A^{(n)},\ x\in X_{\vec a}^{\mathrm{gen}}\}$. Then:
   - $\hat G$ is equivariant, has $d$ orbits, and each element has support size $r$, since $\operatorname{supp}\langle\vec a\rangle x=\operatorname{supp}_X(x)$;
   - for every $\vec a$ and finite $T$, $X_{\vec a}^{\#T}=\{\xi@\vec a:\ \xi\in\hat G,\ \xi\mathrel\#\vec a,T\}$.

   So **every object's generic part is the same $\hat G$, concreted at that object's parameters**.
4. **The statements become transparent:**
   - Theorem 17's hypothesis: $\text{И}\xi\in\hat G.\ (\xi@\vec a)f=\xi@\vec b$, i.e. $f$ acts as the identity on generic types. Equivalently, $\langle\vec b\rangle(xf)=\langle\vec a\rangle x$ for generic $x$ fresh for $f$.
   - Claim 18: for $f:\vec a\to\vec a$, $(\xi@\vec a)f=\xi@\vec a$ for **all** $\xi\in\hat G$ with $\xi\mathrel\#\vec a$.
   - Claim 20: for $f:\vec a\to\vec b$, $(\xi@\vec a)f=\xi@\vec b$ for all $\xi\in\hat G$ with $\xi\mathrel\#\vec a,\vec b$. In words: $f$ can only misbehave on generic points $\xi@\vec a$ whose free atoms clash with the target parameters $\vec b$.
   - §5: $\underline X_{\vec c}=\{\xi@\vec a:\xi\mathrel\#\vec a,\vec c\}$. The fact in Claim 21 that the restriction to the generic part "is supported by $\operatorname{supp}X_0\cup\operatorname{supp}X_n$" becomes obvious, since it is $\xi@\vec a_0\mapsto\xi@\vec a_n$.

### D.2 Free atoms (PDF §3: $X^*$, $f^*$): moderate fit
- For a named $X$, let $G(X):=\{\langle\vec c\rangle x:\ x\in X^{\mathrm{gen}},\ \vec c\text{ enumerates }\operatorname{supp}_X(x)\}$. Its elements are supported by $\operatorname{supp}X$, so $G(X)$ is finite.
- Since $\operatorname{Stab}X=\operatorname{Aut}_{\operatorname{supp}X}$, the map $\langle\vec c\rangle x\mapsto[(X,x,\vec c)]_\varnothing$ is a bijection $G(X)\cong X^*$.
- Under this bijection $f^*$ is the restriction of the functorial action $[\mathbb A^{(r)}]f$. So Claim 14(1)–(2) is the well-definedness of the action and Claim 15 is its functoriality. Only Claim 14(3), that $f^*$ lands in and onto $G(Y)$, is specific to the situation; it is P6.
- **Caveat.** $G(X^\pi)=G(X)^\pi$, whereas Claim 16 needs **one** finite set per orbit of objects. The current definition by orbits of triples gives that for free, and it is the double abstraction above. So keep $X^*$ as it is and cite abstraction for its properties.
- **Alternative.** Define $f^\natural:\hat G_{[X]}\to\hat G_{[Y]}$ as the equivariant map on the generic-type spaces of D.1 that $f$ induces, using one $\hat G$ per orbit of named objects. The target category is then equivariant, support-preserving surjections between finitely many OF equivariant sets. It is still finite, surjective endomaps are still bijections, and idempotents are still identities. This makes Theorem 17's class literally "$f^\natural=\mathrm{id}$", so §3 and §4 use the same language. It is not necessary.

### D.3 The И-quantifier everywhere: the most impactful change
Generic relatives are concretions too. With $\hat x:=\langle\operatorname{supp}_Sx\rangle x$, which is $S$-supported:
- $[x]_S=\{\hat x@\vec d:\ \vec d\mathrel\#S\}$;
- $[x]_S^{\#T}=\{\hat x@\vec d:\ \vec d\mathrel\#S\cup T\}$;
- "$\text{И}x'\in[x]_S.\,P(x')$" is Pitts's $\text{И}\vec d.\,P(\hat x@\vec d)$, and P3.5 is his some/any property.

In practice P3 plus the И notation suffices, without mentioning abstraction. It is the same toolkit, and it removes most of the "$\underline{[\cdot]}$" clutter and the undefined representatives ($y$, "generic relatives …") in §§1–5.

### D.4 Where it does not help
- §2 ($\Gamma'$).
- The combinatorics of Claim 16.
- The finitary-$\pi$ trick in Claim 19.
- The exit sets of Claim 21.
- The loop $\lambda$ in Claim 22. "Choose $\zeta$ fresh" can be phrased with И, but the construction stays.

### D.5 Recommendation
1. Adopt the И / $^{\#T}$ notation (P3) throughout.
2. In §4–§5, adopt D.1: objects $\vec a\in\mathbb A^{(n)}$, $X_{\vec a}=\hat Z@\vec a$, $\hat G$, concretion. This is where the reviewer's remark pays off.
3. In §3, keep $X^*$ but cite abstraction for well-definedness, or switch to $f^\natural$ if you want §3 and §4 to use the same language.

The cost is about one page of preliminaries on $n$-ary abstraction (definition, support, concretion, functorial action). Readers from automata theory may not know it; Bojańczyk and Klin certainly do.

---

## E. Smaller notation suggestions
- One notation for generic relatives, $[x]_S^{\#T}$, and for generic points of objects, $X^{\#T}$ and $X^{\mathrm{gen}}$. The current $\underline{[x]_S}_T$ and $\underline X_T$ have different implicit parameters.
- Rename to avoid the clashes in G4: e.g. $\Sigma_{\mathrm{low}},\Sigma_{\mathrm{top}}$ for the low and top generators, and $\Sigma^{\mathrm{nm}}$ for the named version.
- Objects of $\Delta'$: $\{(\vec a,\vec c)\}\times((X\setminus X^{\#\vec c})\sqcup\{\bot\})$ (fix F2).
- Declare once that $\operatorname{supp}(X,f,Y)$ means the support of the tuple (= the union).
- Make "free atoms" a named notion: $\operatorname{supp}_X(x)=\operatorname{supp}(x)\setminus\operatorname{supp}(X)$. It recurs in almost every claim.
