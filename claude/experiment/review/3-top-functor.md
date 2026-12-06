# Referee report 3: Section 4 up to Claim 12 (top morphisms, naming, generic points, the functor $(-)^*$)

**File reviewed:** `/Users/jingjieyang/Desktop/PAPERS/claude-monoids/claude/experiment/review/MT26-review-copy.tex`

**Part reviewed:** Section 4 ("Top morphisms") from its beginning through Claim 12: the standing assumption, Claim 9, the paragraph "Named objects", Lemma B and its proof, the definition of $\underline{X}_T$, Claim 10, the definitions of $X^*$ and $f^*$, Claim 11, Claim 12. The rest of Section 4 (from "Which morphisms does $(-)^*$ send to identities?") was read but not refereed.

---

## 0. Verdict and list of findings

**No ERROR found.** Every statement in this part is true as stated (with two implicit conventions made explicit in N1 and N4): Claim 9, the assertions of "Named objects", Lemma B (a), (b), (c), Claim 10, the finiteness of $X^*$ with the bound $d \cdot r!$, Claim 11 and Claim 12. I could complete every proof, and the completed proofs are given below. Confidence: high. The basis is (i) full proofs written out from first principles, and (ii) a finite-universe sanity check (Section 10) on 14 top morphisms and 15 composites, with three negative controls.

What the text lacks is justification. Two proofs are only hints (Claim 9, Lemma B), several properties are asserted without proof ("Named objects", the bound on $X^*$), and one fact on which the definition of $f^*$, Claim 11 and Claim 12 all depend is never stated (G5).

| ID | Type | Where | Finding |
|---|---|---|---|
| G1 | GAP | Claim 9, proof | Only a hint. Complete proof in Section 3 (Lemma 9.1 plus induction; identities must be treated too). |
| G2 | GAP | "Named objects" | Four properties asserted without proof; two more are used later but never stated (support of a named morphism; generic points of a named object). Proofs in Section 4. |
| G3 | GAP | Lemma B, proof | Argues by analogy with Claims 7 and 8. Complete proofs of (a), (b), (c) in Section 5. All three are correct; (b) and (c) are in fact equivalences. |
| G4 | GAP | Definition of $X^*$ | "at most $d \cdot r!$ elements" is asserted; non-emptiness (used in Claim 13) and the fact that $X^*$ depends only on the orbit of $X$ are not stated. Proofs in Section 7. |
| G5 | GAP | Definition of $f^*$; Claim 11 part 3; Claim 12 | The key fact "if $x \in \underline{X}_T$ with $T \supseteq \operatorname{supp}(X,f,Y)$ then $xf \in \underline{Y}_T$ and $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$" is never stated. Without it $[(Y, xf, \vec a)]_\varnothing$ is not known to lie in $Y^*$. Proved as Lemma G in Section 6. |
| G6 | GAP (minor) | Claim 11, proof, part 1, "Now take some $\tau$" | The existence of $\tau$ needs $\operatorname{supp}_X(x)^\pi \cap \operatorname{supp}(X,f,Y) = \varnothing$; true because $\operatorname{supp}_X(x)^\pi = \operatorname{supp}_X(x_1)$. |
| G7 | GAP (minor) | Claim 11, proof, part 3, "So we must have" and the end | The step is a pigeonhole argument that uses $\mu(Xf) = (r,d)$; and the proof stops at a description of $Y^*$ without drawing either conclusion ("into" and "onto"). Completed in Section 8. |
| G8 | GAP (minor) | Claim 12, proof | Three unstated steps: why it suffices to test on $\underline{X}_{\operatorname{supp}(X,f,Y,g,Z)}$; that $\operatorname{supp}(X \xrightarrow{fg} Z) \subseteq \operatorname{supp}(X,f,Y,g,Z)$; and that $xf \in \underline{Y}_{\operatorname{supp}(Y,g,Z)}$ with $\vec a$ listing $\operatorname{supp}_Y(xf)$, which is needed before the formula for $g^*$ may be applied to the representative $(Y, xf, \vec a)$. Completed in Section 9. |
| N1-N10 | NOTE | various | See the sections below; collected in Section 11. |
| S1-S8 | SIMPLIFICATION | various | Section 12. The main ones: one "generic points" lemma (S2) and one "representatives" lemma (S3) replace the hint of Claim 9 and all three parts of Claim 11 and make Claim 12 a one-liner; Lemma B follows from a few properties, (U1)-(U6), of a forgetful map (S4). |

---

## 1. Conventions, standard facts, and what I use from outside my part

Notation. For a finite set $T$ of atoms, $\operatorname{supp}_T(x) = \operatorname{supp}(x) \setminus T$, $[x]_T$ is the orbit under $\operatorname{Aut}_T(\mathbb{A})$, and $\dim [x]_T = |\operatorname{supp}_T(x)|$. For a morphism I write $T_f := \operatorname{supp}(X \xrightarrow{f} Y) = \operatorname{supp}(\mathrm{graph}(f)) \cup \operatorname{supp}(Y)$; the text also writes this $\operatorname{supp}(X, f, Y)$. Note $T_f \supseteq \operatorname{supp}(X) \cup \operatorname{supp}(Xf) \cup \operatorname{supp}(Y)$.

Standard facts about nominal sets over equality atoms that I use:

- (F1) $\operatorname{supp}(x^\pi) = \operatorname{supp}(x)^\pi$; if $\pi$ and $\pi'$ agree on $\operatorname{supp}(x)$ then $x^\pi = x^{\pi'}$.
- (F2) A finite set $T$ supports $z$ if and only if $\operatorname{Aut}_T(\mathbb{A}) \subseteq \mathrm{Stab}(z)$; hence two elements with the same stabiliser have the same least support. The support of a tuple is the union of the supports of its entries. For finite $T, T'$: $\operatorname{Aut}_T(\mathbb{A}) \subseteq \operatorname{Aut}_{T'}(\mathbb{A})$ iff $T' \subseteq T$ (if $a \in T' \setminus T$, a transposition $(a\ b)$ with $b \notin T \cup \{a\}$ separates them).
- (F3) If a function $f$ is supported by $T$ then $x^\tau f = (xf)^\tau$ for $\tau \in \operatorname{Aut}_T(\mathbb{A})$, so $[x]_T f = [xf]_T$; and $\operatorname{supp}(xf) \subseteq \operatorname{supp}(x) \cup T$.
- (F4) Every injection from a finite set of atoms into $\mathbb{A}$ extends to a finitary permutation of $\mathbb{A}$.
- (F5) The image of an orbit-finite set under an equivariant map is orbit-finite.

From outside my part I use the following. I re-derived each of them and found them correct.

- (D6) Definition 6 is independent of $S$: if $\mu(X) = (r,d)$ then for **every** finite $S \supseteq \operatorname{supp}(X)$, $X$ has exactly $d$ $S$-orbits of dimension $r$, and all its other $S$-orbits have dimension $< r$. (For $S' \supseteq S$, each $S$-orbit contains exactly one $S'$-orbit of the same dimension, namely $\underline{[x]_S}_{S'}$; this is Remark 2 of the footnote in Section 1.)
- (M) The footnote to the definition of "top" in Section 3: for finite $T \supseteq T_f$ and $x \in X$ we have $[x]_T f = [xf]_T$ and $\operatorname{supp}_T(xf) \subseteq \operatorname{supp}_T(x)$, so $\dim[xf]_T \le \dim[x]_T$, **with equality iff $\operatorname{supp}_T(xf) = \operatorname{supp}_T(x)$**; the $T$-orbits of $Xf$ are exactly the images of the $T$-orbits of $X$; and $\mu(W) \le \mu(Y)$ for $W \subseteq Y$. Consequently $\mu(X) \ge \mu(Xf) \le \mu(Y)$.

Lemma 1 is not needed anywhere in my part (see Section 5, part (c)).

---

## 2. The standing assumption

> "Throughout this section, $\Sigma$ is top with $\mu(\Sigma) = (r,d)$, i.e. $\Sigma$ is an equivariant orbit-finite set of morphisms where $\forall (X \xrightarrow{f} Y) \in \Sigma : \mu(X) = \mu(Xf) = \mu(Y) = (r,d)$."

Checked: the "i.e." is correct. If every generator is top in $\Sigma$, then $(r,d) = \mu(Xf) \le \mu(X), \mu(Y) \le \mu(\Sigma) = (r,d)$ by (M). Conversely, if the displayed condition holds then every object of $\langle\Sigma\rangle$ (a domain or codomain of a generator) has measure $(r,d)$, so $\mu(\Sigma) = (r,d)$ and every generator is top.

**N1 (NOTE).** The converse direction, and the phrase "$\mu(\Sigma) = (r,d)$" itself, need $\Sigma \neq \varnothing$ (for $\Sigma = \varnothing$ the displayed condition holds vacuously for every $(r,d)$ while $\mu(\varnothing) = (-\infty, 0)$). Section 3 says "Throughout this section, $\Sigma \neq \varnothing$"; Section 4 should say it too. Section 7 only applies Section 4 to nonempty sets, so nothing breaks.

Also checked: "Again we assume neither that $\Sigma$ is pumpless nor the inductive hypothesis." Correct: nothing in Claims 9-12 or Lemma B uses either.

Observation used below (see S5): under the standing assumption, "top in $\Sigma$" for a morphism $X \xrightarrow{f} Y$ of $\langle\Sigma\rangle$ is the intrinsic condition $\mu(X) = \mu(Xf) = \mu(Y)$; it no longer refers to $\Sigma$.

---

## 3. Claim 9 ("all morphisms in $\langle\Sigma\rangle$ are top")

> Proof in the text: "Take any composable generators $(X \xrightarrow{f} Y), (Y \xrightarrow{g} Z) \in \Sigma$, look at the $\operatorname{supp}(X, f, Y, g, Z)$-orbits of $X$, and induct on the length of the composition in $\langle\Sigma\rangle$."

**G1 (GAP).** The claim is true; the proof is a hint. Complete proof:

**Lemma 9.1.** Let $f : X \to Y$ and $g : Y \to Z$ be finitely supported functions between nonempty orbit-finite sets with $\mu(Xf) = \mu(Y) = \mu(Yg) = (r,d)$. Then $\mu(Xfg) = (r,d)$.

*Proof.* Put $S = T_f \cup T_g$; it supports $X, Xf, Y, Yg, Xfg, f, g$. By (D6), $Y$ has exactly $d$ $S$-orbits of dimension $r$, say $O_1, \dots, O_d$, and its other $S$-orbits have smaller dimension. The set $Xf \subseteq Y$ is a union of $S$-orbits of $Y$ and, as $\mu(Xf) = (r,d)$, contains $d$ of dimension $r$; so $Xf \supseteq O_1 \cup \dots \cup O_d$. By (M) every $S$-orbit of $Yg$ is $Og$ for an $S$-orbit $O$ of $Y$, with $\dim(Og) \le \dim(O)$. As $\mu(Yg) = (r,d)$, $Yg$ has $d$ distinct $S$-orbits of dimension $r$; each is the image of an orbit of $Y$ of dimension $\ge r$, i.e. of some $O_i$. There are only $d$ of the $O_i$, so $O_1 g, \dots, O_d g$ are pairwise distinct $S$-orbits of dimension $r$. They lie in $Xfg$. Hence $\mu(Xfg) \ge (r,d)$, and $\mu(Xfg) \le \mu(Yg) = (r,d)$ by (M). $\square$

*Proof of Claim 9.* The morphisms of $\langle\Sigma\rangle$ are the identities of its objects and the composites of $n \ge 1$ generators.

- Identities: the image of $\mathrm{id}_X$ is $X$, and $\mu(X) = (r,d)$ because $X$ is the domain or codomain of a generator.
- Composites, by induction on $n$. For $n = 1$ this is the standing assumption. For the step, let $h = f_1 \cdots f_n : X_0 \to X_n$ be top by the inductive hypothesis and let $g = f_{n+1} : X_n \to X_{n+1}$ be a generator. Then $\mu(X_0 h) = \mu(X_n) = \mu(X_n g) = (r,d)$, and Lemma 9.1 gives $\mu(X_0 h g) = (r,d)$. $\square$

**N2 (NOTE).** In the hint, "Take any composable generators" does not match "induct on the length": in the inductive step one of the two factors is a composite, not a generator. The statement to prove is "the composite of two top morphisms is top", plus the (trivial) case of identities, which the hint omits. The choice of the set $\operatorname{supp}(X,f,Y,g,Z)$ is right.

Checked on examples: rank $0$ (top means bijective between $d$-element sets); composites through objects with different supports; see Section 10.

---

## 4. The paragraph "Named objects"

> "An object is *named* if it has the form $\{\vec a\} \times X$ where $\vec a \in \operatorname{supp}(X)^{(|\operatorname{supp}(X)|)}$ enumerates $\operatorname{supp}(X)$. Then $\operatorname{supp}(\{\vec a\} \times X) = \operatorname{supp}(X)$ and $\mu(\{\vec a\} \times X) = \mu(X)$, and $\{\vec a\} \times X$ is strong. A morphism between named objects has the form $\{\vec a\} \times X \xrightarrow{\{\vec a \mapsto \vec b\} \times f} \{\vec b\} \times Y$ for a unique $X \xrightarrow{f} Y$."

**G2 (GAP).** All assertions are correct but unproved. Proofs (throughout, $X \neq \varnothing$, which is the standing convention on objects and is needed):

**(N-a) Stabiliser, support, strongness.** For $\pi \in \operatorname{Aut}(\mathbb{A})$ we have $(\{\vec a\} \times X)^\pi = \{\vec a^\pi\} \times X^\pi$. As $X \neq \varnothing$, this equals $\{\vec a\} \times X$ iff $\vec a^\pi = \vec a$ and $X^\pi = X$. Since $\vec a$ enumerates $\operatorname{supp}(X)$, $\vec a^\pi = \vec a$ iff $\pi \in \operatorname{Aut}_{\operatorname{supp}(X)}(\mathbb{A})$, and then $X^\pi = X$ automatically. So
$$\mathrm{Stab}(\{\vec a\} \times X) = \operatorname{Aut}_{\operatorname{supp}(X)}(\mathbb{A}).$$
By (F2), a finite $T$ supports $\{\vec a\} \times X$ iff $\operatorname{Aut}_T(\mathbb{A}) \subseteq \operatorname{Aut}_{\operatorname{supp}(X)}(\mathbb{A})$ iff $T \supseteq \operatorname{supp}(X)$. Hence $\operatorname{supp}(\{\vec a\} \times X) = \operatorname{supp}(X)$, and the displayed equality is exactly strongness.

**(N-b) Measure.** More generally, for any tuple $\vec b$ of atoms and any nonempty orbit-finite finitely supported $W$: $\mu(\{\vec b\} \times W) = \mu(W)$. Take a finite $S \supseteq \operatorname{supp}(W) \cup \operatorname{supp}(\vec b)$. The bijection $w \mapsto (\vec b, w)$ commutes with $\operatorname{Aut}_S(\mathbb{A})$ and satisfies $\operatorname{supp}_S((\vec b, w)) = \operatorname{supp}_S(w)$, so it matches $S$-orbits and their dimensions; apply (D6). (The general form, with $\vec b$ not enumerating $\operatorname{supp}(W)$, is needed in Lemma B (a) for the image $\{\vec b\} \times Xf$.)

**(N-c) Morphisms.** A named object determines its name and its second factor (it is a nonempty set of pairs with a common first component). A function $F : \{\vec a\} \times X \to \{\vec b\} \times Y$ therefore has the form $(\vec a, x) \mapsto (\vec b, xf)$ for a unique function $f : X \to Y$. Moreover $\pi$ stabilises the triple $(\{\vec a\} \times X, F, \{\vec b\} \times Y)$ iff $\vec a^\pi = \vec a$, $\vec b^\pi = \vec b$ and $\mathrm{graph}(f)^\pi = \mathrm{graph}(f)$ (the graph of $F$ is the nonempty set of all $((\vec a, x), (\vec b, xf))$), i.e. iff $\pi$ stabilises the tuple $(\vec a, \vec b, \mathrm{graph}(f))$. By (F2), $F$ is finitely supported iff $f$ is, and
$$\operatorname{supp}\big(\{\vec a\} \times X \xrightarrow{\{\vec a \mapsto \vec b\} \times f} \{\vec b\} \times Y\big) = \operatorname{supp}(X) \cup \operatorname{supp}(Y) \cup \operatorname{supp}(\mathrm{graph}(f)) = \operatorname{supp}(X \xrightarrow{f} Y).$$

**(N-d) Elements and generic points** (not stated in the text). For $x \in X$: $\operatorname{supp}((\vec a, x)) = \operatorname{supp}(X) \cup \operatorname{supp}(x)$, so every element of a named object contains the support of the object in its own support, and $\operatorname{supp}_{\{\vec a\} \times X}((\vec a, x)) = \operatorname{supp}_X(x)$. With (N-b), $\dim(\{\vec a\} \times X) = \dim(X)$ and, in the notation introduced after Lemma B,
$$\underline{\{\vec a\} \times X}_T = \{\vec a\} \times \underline{X}_T \quad \text{for every finite } T.$$

**(N-e) Equivariance.** $(\{\vec a\} \times X)^\pi = \{\vec a^\pi\} \times X^\pi$ and $\vec a^\pi$ enumerates $\operatorname{supp}(X^\pi) = \operatorname{supp}(X)^\pi$, so the translates of named objects are named.

**N3 (NOTE, notation).** The equalities in (N-c) and (N-d) are used silently from Claim 13 on, where statements about a morphism $\{\vec a \mapsto \vec b\} \times f$ between named objects are phrased with the un-named data ("for $x \in \underline{X}_{\operatorname{supp}(X,f,Y)}$"); they are also what makes Lemma B (b) work. They should be stated in this paragraph. Related: in Claims 10-12 the letter $X$ denotes a whole named object and $\vec a$ a list of free atoms of a point, whereas before and after (Lemma B, Claim 13 onwards) objects are written $\{\vec a\} \times X$ and $\vec a$ is the name. A warning sentence would help.

Remark. Strong is strictly weaker than named (for example $\{(c)\} \times \mathbb{A}$ is strong with support $\{c\}$ but not named, since $\operatorname{supp}(\mathbb{A}) = \varnothing$). Only strongness is used in Claims 10-12 (see S6).

---

## 5. Lemma B (Naming)

> Proof in the text: "The set $\widetilde{\Sigma}$ is still an orbit-finite set of morphisms that are all top, and its objects are named. Similarly to Claims 7 and 8 but much more straightforwardly, we can show that $\langle\widetilde{\Sigma}\rangle$ cannot contain any pumps if $\langle\Sigma\rangle$ does not, and that if $\langle\widetilde{\Sigma}\rangle$ is orbit-finite, then so is $\langle\Sigma\rangle$."

**G3 (GAP).** All three parts are correct. Complete proofs follow. The analogy with Claims 7 and 8 is only superficial: there the domains are restricted and the supports of the two morphisms being compared differ; here nothing of the sort happens, because the forgetful map below preserves supports exactly.

### 5.1 The forgetful map $U$

For a morphism $F = \big(\{\vec a\} \times X \xrightarrow{\{\vec a \mapsto \vec b\} \times f} \{\vec b\} \times Y\big)$ between named objects put $U(F) = (X \xrightarrow{f} Y)$; this is well defined by (N-c). Then:

- (U1) $U$ is equivariant.
- (U2) $U$ sends identities to identities and composites to composites. (If $F, G$ are composable, the codomain of $F$ and the domain of $G$ are the same set, hence have the same name and the same second factor; so $U(F), U(G)$ are composable and $U(FG) = U(F)U(G)$.)
- (U3) $U$ preserves supports: $\operatorname{supp}(F) = \operatorname{supp}(U(F))$, by (N-c).
- (U4) By definition, $\widetilde{\Sigma}$ is the set of all $F$ between named objects with $U(F) \in \Sigma$.

**Description of $\langle\widetilde{\Sigma}\rangle$.** Its objects are the sets $\{\vec a\} \times X$ with $X$ an object of $\langle\Sigma\rangle$ and $\vec a$ any enumeration of $\operatorname{supp}(X)$. Its morphisms are the identities of these objects, together with all $\{\vec a \mapsto \vec b\} \times h$ where $(X \xrightarrow{h} Y)$ is a composite of $n \ge 1$ generators of $\Sigma$ and $\vec a$, $\vec b$ are **arbitrary** enumerations of $\operatorname{supp}(X)$, $\operatorname{supp}(Y)$.

*Proof.* A composable sequence in $\widetilde{\Sigma}$ has the form $\{\vec a_{i-1} \mapsto \vec a_i\} \times f_i$ ($i = 1, \dots, n$) with $(X_{i-1} \xrightarrow{f_i} X_i) \in \Sigma$ composable, and its composite is $\{\vec a_0 \mapsto \vec a_n\} \times f_1 \cdots f_n$. Conversely, given composable $f_1, \dots, f_n \in \Sigma$ and enumerations $\vec a_0, \vec a_n$, choose any enumerations $\vec a_i$ of $\operatorname{supp}(X_i)$ for $0 < i < n$. $\square$

In particular:

- (U5) $U$ maps $\langle\widetilde{\Sigma}\rangle$ **onto** $\langle\Sigma\rangle$.
- (U6) The endomorphisms of $\{\vec a\} \times X$ in $\langle\widetilde{\Sigma}\rangle$ are exactly the $\{\vec a \mapsto \vec a\} \times h$ with $(X \xrightarrow{h} X)$ an endomorphism in $\langle\Sigma\rangle$.

**N7 (NOTE).** It is *not* quite true that $\langle\widetilde{\Sigma}\rangle$ consists of all named versions of morphisms of $\langle\Sigma\rangle$: for $\vec a \neq \vec a'$, the morphism $\{\vec a \mapsto \vec a'\} \times \mathrm{id}_X$ belongs to $\langle\widetilde{\Sigma}\rangle$ only if $\mathrm{id}_X$ is a composite of $n \ge 1$ generators. This is harmless for (a)-(c) but should be kept in mind if a description of $\langle\widetilde{\Sigma}\rangle$ is ever written down.

### 5.2 Part (a): $\widetilde{\Sigma}$ is top and named, with $\mu(\widetilde{\Sigma}) = \mu(\Sigma)$

- *Set of morphisms.* Each $\{\vec a\} \times X$ is a nonempty orbit-finite finitely supported set, and $\{\vec a \mapsto \vec b\} \times f$ is finitely supported, by (N-a), (N-b), (N-c).
- *Equivariant.* By (U1) and (U4), using that $\Sigma$ is equivariant and (N-e).
- *Orbit-finite.* A fixed $(X \xrightarrow{f} Y) \in \Sigma$ has $|\operatorname{supp}(X)|! \cdot |\operatorname{supp}(Y)|!$ named versions, and the named versions of $(X \xrightarrow{f} Y)^\pi$ are the $\pi$-translates of the named versions of $(X \xrightarrow{f} Y)$. So each orbit of $\Sigma$ gives rise to at most $|\operatorname{supp}(X)|! \cdot |\operatorname{supp}(Y)|!$ orbits of $\widetilde{\Sigma}$.
- *Named.* The objects of $\langle\widetilde{\Sigma}\rangle$ are the domains and codomains of elements of $\widetilde{\Sigma}$, which are named by construction.
- *Measure and top.* By (N-b) every object $\{\vec a\} \times X$ has measure $\mu(X) = (r,d)$, so $\mu(\widetilde{\Sigma}) = (r,d) = \mu(\Sigma)$ (here $\widetilde{\Sigma} \neq \varnothing$ because $\Sigma \neq \varnothing$). The image of $\{\vec a\} \times X$ under $\{\vec a \mapsto \vec b\} \times f$ is $\{\vec b\} \times Xf$, of measure $\mu(Xf) = (r,d)$ by the general form of (N-b). So every generator is top. $\square$

**N6 (NOTE).** The text's proof does not mention that $\widetilde{\Sigma}$ is equivariant, nor $\mu(\widetilde{\Sigma}) = \mu(\Sigma)$; and for "all top" it needs $\mu(\{\vec b\} \times W) = \mu(W)$ for a tuple $\vec b$ that does *not* enumerate $\operatorname{supp}(W)$ (namely $W = Xf$), which is slightly more than the sentence "$\mu(\{\vec a\} \times X) = \mu(X)$" of "Named objects".

### 5.3 Part (b): pumps

Let $F = \{\vec a \mapsto \vec a\} \times h$ be an endomorphism of $\{\vec a\} \times X$ in $\langle\widetilde{\Sigma}\rangle$, so $(X \xrightarrow{h} X) \in \langle\Sigma\rangle$ by (U6). Let $x \in X$ and let $S$ be a finite set of atoms. I claim: **$(F, (\vec a, x), S)$ is a pump if and only if $(h, x, S)$ is a pump.** The ingredients:

1. $S \supseteq \operatorname{supp}(\{\vec a\} \times X)$ iff $S \supseteq \operatorname{supp}(X)$, by (N-a). Assume this from now on; then $\operatorname{supp}(\vec a) \subseteq S$.
2. $\operatorname{supp}(F) = \operatorname{supp}(h)$, by (U3).
3. For every $y \in X$: $[(\vec a, y)]_S = \{\vec a\} \times [y]_S$, because $\operatorname{Aut}_S(\mathbb{A})$ fixes $\vec a$; and $\operatorname{supp}_S((\vec a, y')) = \operatorname{supp}_S(y')$ for $y' \in [y]_S$. Hence $\underline{[(\vec a, y)]_S}_{\operatorname{supp}(F)} = \{\vec a\} \times \underline{[y]_S}_{\operatorname{supp}(h)}$.
4. $(\vec a, y) F = (\vec a, yh)$.

Now go through Definition 2:

| Condition of Definition 2 | for $(F, (\vec a, x), S)$ | equivalent condition for $(h, x, S)$ | why |
|---|---|---|---|
| 1, first half | $F$ is the identity on $\underline{[(\vec a, x)]_S}_{\operatorname{supp}(F)}$ | $h$ is the identity on $\underline{[x]_S}_{\operatorname{supp}(h)}$ | 2, 3 ($y = x$), 4 |
| 1, second half | $(\vec a, x)F \neq (\vec a, x)$ | $xh \neq x$ | 4 |
| 2, Loss | $\operatorname{supp}_S((\vec a, x)) \not\subseteq \operatorname{supp}((\vec a, xh))$ | $\operatorname{supp}_S(x) \not\subseteq \operatorname{supp}(xh)$ | $\operatorname{supp}((\vec a, xh)) = \operatorname{supp}(\vec a) \cup \operatorname{supp}(xh)$ and $\operatorname{supp}_S(x) \cap \operatorname{supp}(\vec a) = \varnothing$ |
| 2, Trap | $F$ is the identity on $\underline{[(\vec a, x)F]_S}_{\operatorname{supp}(F)}$ | $h$ is the identity on $\underline{[xh]_S}_{\operatorname{supp}(h)}$ | 2, 3 ($y = xh$), 4 |

So a pump in $\langle\widetilde{\Sigma}\rangle$ yields a pump in $\langle\Sigma\rangle$, with the same witness point (up to the tag) and the same $S$. This proves (b). Conversely a pump $(h, x, S)$ in $\langle\Sigma\rangle$ yields the pump $(\{\vec a \mapsto \vec a\} \times h, (\vec a, x), S)$ for any enumeration $\vec a$ (a pump is not an identity, so $h$ is a composite of $n \ge 1$ generators and its named versions lie in $\langle\widetilde{\Sigma}\rangle$). Hence $\widetilde{\Sigma}$ is pumpless **iff** $\Sigma$ is. $\square$

### 5.4 Part (c): orbit-finiteness

By (U1) and (U5), $U$ restricts to an equivariant surjection $\langle\widetilde{\Sigma}\rangle \to \langle\Sigma\rangle$. By (F5), if $\langle\widetilde{\Sigma}\rangle$ is orbit-finite then so is $\langle\Sigma\rangle$. $\square$

This is how orbit-finiteness transfers: along an equivariant surjection; no support bound and no appeal to Lemma 1 is needed. (The route in the style of Claim 8 also works: by (U3) a bound on $|\operatorname{supp}(F)|$ over $\langle\widetilde{\Sigma}\rangle$ is a bound on $|\operatorname{supp}(h)|$ over $\langle\Sigma\rangle$, then apply Lemma 1 twice.) The converse also holds, since the fibres of $U$ have at most $(N!)^2$ elements, where $N$ bounds the size of the supports of the objects.

Checked: Section 7 uses Lemma B exactly as stated ("its named version $\widetilde{\Sigma}_{\mathrm{top}}$ is top, named and pumpless, and it suffices to show that $\langle\widetilde{\Sigma}_{\mathrm{top}}\rangle$ is orbit-finite").

Edge cases checked: objects with empty support (name $()$); generators that are endomorphisms (they also get named versions with $\vec a \neq \vec b$, which are not endomorphisms; no problem); objects whose setwise stabiliser permutes the support, e.g. $X = \{c, e\} \subseteq \mathbb{A}$: the two named versions $\{(c,e)\} \times X$ and $\{(e,c)\} \times X$ are then in the same orbit, and both are strong.

---

## 6. The definition of $\underline{X}_T$, Claim 10, and the missing lemma on generic points

> "We will extend the notation $\underline{[x]_S}_T$ by writing, given a finite $T \subseteq \mathbb{A}$: $\underline{X}_T = \{x \in X : |\operatorname{supp}_X(x)| = \dim(X), \operatorname{supp}_X(x) \subseteq \mathbb{A} \setminus T\}$ where by $\operatorname{supp}_X(x)$ we mean $\operatorname{supp}_{\operatorname{supp}(X)}(x)$."

### 6.1 Relation to the earlier notation

Write $S_0 = \operatorname{supp}(X)$ and let $X = [x_1]_{S_0} \sqcup \dots \sqcup [x_n]_{S_0}$. Directly from the definitions,
$$\underline{X}_T = \bigsqcup \big\{ \underline{[x_i]_{S_0}}_T : \dim [x_i]_{S_0} = \dim X \big\},$$
i.e. $\underline{X}_T$ is the union of the generic parts (fresh for $T$) of the top-rank $\operatorname{supp}(X)$-orbits. Like the old notation, $\underline{X}_T = \underline{X}_{T \setminus \operatorname{supp}(X)}$ and $\underline{X}_{T'} \subseteq \underline{X}_T$ for $T' \supseteq T$.

**N8 (NOTE).** Is it an "extension"? Yes, in the following sense, which needs a small argument: if $X = [x]_S$ is a single $S$-orbit for a finite $S \supseteq \operatorname{supp}(X)$, then $\underline{X}_T = \underline{[x]_S}_T$. Indeed, if $\dim[x]_S = 0$ both sides are $\{x\}$; and if $\dim [x]_S \ge 1$ then $\operatorname{supp}([x]_S) = S$ (for $b \in S$, a transposition of $b$ with a suitable atom outside $S$ fixes $S \setminus \{b\}$ pointwise and moves some element of $[x]_S$ out of $[x]_S$), so the two definitions coincide literally. But there is a caveat for readers of later sections: for $S \supsetneq \operatorname{supp}(X)$ and $x \in \underline{X}_\varnothing$, the set $\underline{[x]_S}_T$ need **not** be contained in $\underline{X}_T$ (take $X = \mathbb{A}$, $S = T = \{b\}$, $x = b$: $\underline{[b]_S}_T = \{b\}$ but $\underline{X}_T = \mathbb{A} \setminus \{b\}$). The correct general dictionary is: for finite $S \supseteq \operatorname{supp}(X)$,
$$\underline{X}_{S \cup T} = \bigsqcup \big\{ \underline{[x]_S}_T : [x]_S \text{ an } S\text{-orbit of } X \text{ with } \dim[x]_S = \dim X \big\}.$$
(This follows from (G1) below.)

### 6.2 Claim 10: $\mu(\underline{X}_T) = \mu(X)$

Correct; the proof in the text is correct. A slightly sharper statement, which is what is actually used later (Claim 11 part 3 uses it in the form "$X = \bigsqcup_i x_i^{\operatorname{Aut}} \sqcup$ lower rank orbits"):

**(G1)** Let $\mu(X) = (r,d)$ and let $T \supseteq \operatorname{supp}(X)$ be finite. Then
$$\underline{X}_T = \{x \in X : |\operatorname{supp}(x) \setminus T| = r\},$$
this set is the union of exactly $d$ $T$-orbits, each of dimension $r$, and every other point of $X$ has $|\operatorname{supp}(x) \setminus T| < r$.

*Proof.* For $x \in X$, $\operatorname{supp}(x) \setminus T \subseteq \operatorname{supp}_X(x)$ because $T \supseteq \operatorname{supp}(X)$, and $|\operatorname{supp}_X(x)| \le r$ by the definition of $\dim(X)$. So $|\operatorname{supp}(x) \setminus T| \le r$, with equality iff $|\operatorname{supp}_X(x)| = r$ and $\operatorname{supp}_X(x) \cap T = \varnothing$, i.e. iff $x \in \underline{X}_T$. The rest is (D6) with $S = T$. $\square$

Claim 10 follows: for arbitrary finite $T$ we have $\underline{X}_T = \underline{X}_{T \cup \operatorname{supp}(X)}$, this set is supported by $T \cup \operatorname{supp}(X)$, and by (G1) it consists of exactly $d$ orbits of dimension $r$ for that set; apply (D6). Edge cases: $\underline{X}_T \neq \varnothing$ always; for $r = 0$, $\underline{X}_T = X$ for all $T$.

Claim 10 and the definition of $\underline{X}_T$ use neither "named" nor "top".

### 6.3 The lemma that the text never states (G5)

**Lemma G (generic points).** Let $f : X \to Y$ be a finitely supported function between nonempty orbit-finite sets with $\mu(X) = \mu(Xf) = \mu(Y) = (r,d)$, and let $T \supseteq T_f = \operatorname{supp}(X \xrightarrow{f} Y)$ be finite. Then:

- (G2) if $x \in \underline{X}_T$ then $xf \in \underline{Y}_T$ and $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$;
- (G3) $f$ maps the $d$ $T$-orbits of $\underline{X}_T$ bijectively onto the $d$ $T$-orbits of $\underline{Y}_T$; in particular $\underline{X}_T f = \underline{Y}_T$;
- (G4) if $x \in X \setminus \underline{X}_T$ then $xf \notin \underline{Y}_T$ (this part needs only $\dim X = \dim Y$).

*Proof.* Let $P_1, \dots, P_d$ be the $T$-orbits of $\underline{X}_T$; by (G1) they are the $T$-orbits of $X$ of dimension $r$. By (M), the $T$-orbits of $Xf$ are the images of the $T$-orbits of $X$, and $f$ does not increase dimension. As $\mu(Xf) = (r,d)$, the set $Xf$ has $d$ distinct $T$-orbits of dimension $r$; each is the image of some $P_i$; there are only $d$ of the $P_i$; hence $P_1 f, \dots, P_d f$ are pairwise distinct $T$-orbits of dimension $r$, contained in $Y$. By (G1) for $Y$, they lie in $\underline{Y}_T$, and since $\underline{Y}_T$ consists of exactly $d$ $T$-orbits, $\underline{Y}_T = P_1 f \sqcup \dots \sqcup P_d f$. This is (G3), and it gives $xf \in \underline{Y}_T$ for $x \in \underline{X}_T$. For such $x$, $\operatorname{supp}(xf) \setminus T \subseteq \operatorname{supp}(x) \setminus T$ by (F3), and both sets have $r$ elements, so they are equal. Finally $\operatorname{supp}(x) \setminus T = \operatorname{supp}_X(x)$ because $x \in \underline{X}_T$ and $\operatorname{supp}(X) \subseteq T$; likewise $\operatorname{supp}(xf) \setminus T = \operatorname{supp}_Y(xf)$ because $xf \in \underline{Y}_T$ and $\operatorname{supp}(Y) \subseteq T$. So $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$, which is (G2). For (G4): $|\operatorname{supp}(xf) \setminus T| \le |\operatorname{supp}(x) \setminus T| < r$ by (F3) and (G1). $\square$

By Claim 9, Lemma G applies to every morphism of $\langle\Sigma\rangle$. Note where the hypotheses enter: $T \supseteq \operatorname{supp}(Y)$ is needed for $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$, and top-ness is needed for (G2) and (G3). The restriction $f : \underline{X}_T \to \underline{Y}_T$ need not be injective (Example A in Section 10).

---

## 7. The definitions of $X^*$ and $f^*$

> "$X^* := \{ [(X, x, \vec a)]_\varnothing : x \in \underline{X}_\varnothing, \vec a \text{ lists } \operatorname{supp}_X(x) \}$ which has at most $d \cdot r!$ elements with $(r,d) = \mu(X)$."

**N4 (NOTE).** "$\vec a$ lists $\operatorname{supp}_X(x)$" must mean "enumerates without repetition", $\vec a \in \operatorname{supp}_X(x)^{(r)}$, as for names. With repetitions allowed the bound would fail.

**G4 (GAP).** The bound, non-emptiness and the dependence on the orbit only are not proved. Proofs:

**(X1) $X^*$ depends only on the orbit of $X$:** $(X^\pi)^* = X^*$, literally, as sets. Indeed $(x, \vec a) \mapsto (x^\pi, \vec a^\pi)$ is a bijection between the index set of $X^*$ and that of $(X^\pi)^*$ (by (F1), $x \in \underline{X}_\varnothing$ iff $x^\pi \in \underline{X^\pi}_\varnothing$, and $\vec a$ lists $\operatorname{supp}_X(x)$ iff $\vec a^\pi$ lists $\operatorname{supp}_{X^\pi}(x^\pi)$), and $(X^\pi, x^\pi, \vec a^\pi) = (X, x, \vec a)^\pi$ lies in the same orbit as $(X, x, \vec a)$. Conversely, if $X$ and $Y$ are in different orbits then $X^* \cap Y^* = \varnothing$, because the elements of $X^*$ are orbits of triples whose first component lies in $[X]_\varnothing$. So, given non-emptiness, $X^* = Y^*$ iff $[X]_\varnothing = [Y]_\varnothing$ (this is used in Claim 13 and Lemma C).

**Lemma R (representatives).** Let $T \supseteq \operatorname{supp}(X)$ be finite and put $\widehat{X}_T = \{(x, \vec a) : x \in \underline{X}_T,\ \vec a \in \operatorname{supp}_X(x)^{(r)}\}$, a $T$-supported set. The map
$$\rho_T : \widehat{X}_T / \operatorname{Aut}_T(\mathbb{A}) \to X^*, \qquad [(x, \vec a)]_T \mapsto [(X, x, \vec a)]_\varnothing$$
is well defined and surjective. If $X$ is strong, it is a bijection.

*Proof.* Well defined: $\tau \in \operatorname{Aut}_T(\mathbb{A})$ fixes $X$, so $(X, x, \vec a)^\tau = (X, x^\tau, \vec a^\tau)$. Surjective: this is the argument of Claim 11 part 2 with $T$ in place of $\operatorname{supp}(X,f,Y)$. Given $x_2 \in \underline{X}_\varnothing$ and $\vec a_2$, choose by (F4) some $\sigma \in \operatorname{Aut}_{\operatorname{supp}(X)}(\mathbb{A})$ with $\operatorname{supp}_X(x_2)^\sigma \cap T = \varnothing$ (possible as $\operatorname{supp}_X(x_2)$ is disjoint from $\operatorname{supp}(X)$); then $x_2^\sigma \in X$, $\operatorname{supp}_X(x_2^\sigma) = \operatorname{supp}_X(x_2)^\sigma$, so $(x_2^\sigma, \vec a_2^\sigma) \in \widehat{X}_T$ and $(X, x_2, \vec a_2)^\sigma = (X, x_2^\sigma, \vec a_2^\sigma)$. Injective for strong $X$: this is the argument of Claim 11 part 1. Suppose $(X, x, \vec a)^\pi = (X, x_1, \vec a_1)$ with $(x, \vec a), (x_1, \vec a_1) \in \widehat{X}_T$. Then $X^\pi = X$, so $\pi$ fixes $\operatorname{supp}(X)$ pointwise by strongness, and $\operatorname{supp}_X(x)^\pi = \operatorname{supp}_X(x_1)$ by (F1). Both $\operatorname{supp}_X(x)$ and $\operatorname{supp}_X(x_1)$ are disjoint from $T$, so $\mathrm{id}_T \cup \pi|_{\operatorname{supp}_X(x)}$ is an injection between finite sets of atoms, and by (F4) it extends to some $\tau \in \operatorname{Aut}_T(\mathbb{A})$. Now $\tau$ and $\pi$ agree on $\operatorname{supp}(X) \cup \operatorname{supp}_X(x) \supseteq \operatorname{supp}(x) \cup \operatorname{supp}(\vec a)$, so $(x, \vec a)^\tau = (x_1, \vec a_1)$ by (F1). $\square$

**(X2) Count.** Take $T = \operatorname{supp}(X)$ in Lemma R. Let $[x_1], \dots, [x_d]$ be the $\operatorname{supp}(X)$-orbits of $X$ of dimension $r$. Every $(x, \vec a) \in \widehat{X}_{\operatorname{supp}(X)}$ lies in the $\operatorname{supp}(X)$-orbit of some $(x_i, \vec a')$ with $\vec a'$ one of the $r!$ enumerations of $\operatorname{supp}_X(x_i)$. Hence $|X^*| \le d \cdot r!$ (this needs only surjectivity of $\rho$, so it holds for all $X$). For strong $X$, exactly
$$|X^*| = \sum_{i=1}^{d} \frac{r!}{|G_i|},$$
where $G_i$ is the group of permutations of $\operatorname{supp}_X(x_i)$ induced by $\{\pi \in \operatorname{Aut}_{\operatorname{supp}(X)}(\mathbb{A}) : x_i^\pi = x_i\}$. So $d \le |X^*| \le d \cdot r!$; in particular $X^*$ is finite and nonempty ($d \ge 1$ as $X \neq \varnothing$). **The bound $d \cdot r!$ is right and it is attained** (for $X = \{()\} \times \mathbb{A}^{(r)}$: $d = 1$, $|X^*| = r!$); it can be strict (for $X = \{()\} \times \binom{\mathbb{A}}{2}$: $r = 2$, $|X^*| = 1$). For $r = 0$: $X$ is finite with $d$ elements and, for strong $X$, $X^* = \{[(X, x, ())]_\varnothing : x \in X\}$ has exactly $d$ elements.

> "$f^* : [(X, x, \vec a)]_\varnothing \mapsto [(Y, xf, \vec a)]_\varnothing$ for $x \in \underline{X}_{\operatorname{supp}(X \xrightarrow{f} Y)}$, $\vec a$ listing $\operatorname{supp}_X(x)$."

**Is $[(Y, xf, \vec a)]_\varnothing$ an element of $Y^*$?** Yes, but only by (G2): for $x \in \underline{X}_{T_f}$ we have $xf \in \underline{Y}_{T_f} \subseteq \underline{Y}_\varnothing$ and $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$, so $\vec a$ lists $\operatorname{supp}_Y(xf)$. The text never says this (**G5**); Claim 11 part 3 contains the ingredients (see Section 8).

**Where strongness and top-ness are used.**

- *Strong (of the domain $X$)*: exactly once, for single-valuedness of $f^*$ (Claim 11 part 1; injectivity of $\rho_T$ in Lemma R). It is necessary: let $X = \{c, e\} \subseteq \mathbb{A}$ (support $\{c,e\}$, not strong, $\mu(X) = (0,2)$), $Y = \{(c,e)\} \times \{c,e\}$ and $f : c \mapsto ((c,e),c),\ e \mapsto ((c,e),e)$, a top bijection. Then $X^*$ has one element (the transposition $(c\ e)$ fixes $X$ and exchanges its two points), $Y^*$ has two, and the relation $f^*$ relates the single element of $X^*$ to both elements of $Y^*$. Strongness of the *codomain* is not needed for $f^*$ to be a well-defined surjection. Being *named* (beyond strong) is not used in Claims 10-12 at all.
- *Top*: for (G2), i.e. for $f^*$ to take values in $Y^*$; for surjectivity (G3); and in Claim 12 to know that $xf$ is again a fresh generic point. It is necessary: the constant map $\{()\} \times \mathbb{A} \to \{()\} \times (\mathbb{A} \sqcup \{\star\})$ with value $\star$ sends generic points to a point with $\operatorname{supp}_Y = \varnothing$, so $\vec a$ does not list $\operatorname{supp}_Y(xf)$; the inclusion $\{()\} \times \mathbb{A} \to \{()\} \times (\mathbb{A} \sqcup \mathbb{A})$ gives a non-surjective $f^*$.
- *Freshness for the whole of $\operatorname{supp}(X \xrightarrow{f} Y)$, including $\operatorname{supp}(Y)$*: necessary; see Examples B and C in Section 10.

---

## 8. Claim 11 ("$f^*$ is a well-defined surjection $X^* \to Y^*$")

Correct. Detailed check of the three parts, with $T = T_f = \operatorname{supp}(X,f,Y)$:

**Part 1 ("$f^*$ is a function").** Correct. Steps checked:

- "Then $x^\pi = x_1$ and $\vec a^\pi = \vec a_1$ for some $\pi$ fixing $X$, hence fixing $\operatorname{supp}(X)$ as $X$ is strong": correct (pointwise fixing is meant).
- "Now take some $\tau \in \operatorname{Aut}_{\operatorname{supp}(X,f,Y)}(\mathbb{A})$ to agree with $\pi$ on $\operatorname{supp}_{X,f,Y}(x) = \operatorname{supp}_X(x)$". The equality $\operatorname{supp}(x) \setminus T = \operatorname{supp}_X(x)$ holds because $x \in \underline{X}_T$ and $\operatorname{supp}(X) \subseteq T$. **G6:** the existence of $\tau$ needs in addition that $\pi$ maps $\operatorname{supp}_X(x)$ into $\mathbb{A} \setminus T$; this holds because $\operatorname{supp}_X(x)^\pi = \operatorname{supp}_X(x_1)$ (as $\pi$ fixes $\operatorname{supp}(X)$) and $x_1 \in \underline{X}_T$. Then (F4) applies to $\mathrm{id}_T \cup \pi|_{\operatorname{supp}_X(x)}$.
- "so $\tau$ in fact agrees with $\pi$ on the entire $\operatorname{supp}(x)$": correct, as both are the identity on $\operatorname{supp}(X)$ and $\operatorname{supp}(x) \subseteq \operatorname{supp}(X) \cup \operatorname{supp}_X(x)$.
- The displayed chain $(Y, xf, \vec a)^\tau = (Y^\tau, x^\tau f^\tau, \vec a^\tau) = (Y, x^\pi f, \vec a^\pi) = (Y, x_1 f, \vec a_1)$: correct ($\tau$ fixes $\operatorname{supp}(Y)$ and $\operatorname{supp}(f)$; $x^\tau = x^\pi$ and $\vec a^\tau = \vec a^\pi$ by (F1)).

**Part 2 ("$f^*$ has domain $X^*$").** Correct. $\sigma$ exists by (F4) because $\operatorname{supp}_X(x_2)$ is finite and disjoint from $\operatorname{supp}(X)$; $x_2^\sigma \in X$ because $\sigma$ fixes $X$; $\operatorname{supp}_X(x_2^\sigma) = \operatorname{supp}_X(x_2)^\sigma$ has $r$ elements and avoids $T$. **N9 (NOTE):** "$\vec a_2^\sigma$ enumerates its support" should read "its support relative to $X$". The argument works verbatim for any finite $T$ in place of $\operatorname{supp}(X,f,Y)$; this is what Claim 12 needs.

**Part 3 ("$f^*$ maps into -- in fact, onto -- $Y^*$").** Correct, but compressed (**G7**):

- "write $\underline{X}_{\operatorname{supp}(X,f,Y)} = \bigsqcup_i x_i^{\operatorname{Aut}_{\operatorname{supp}(X,f,Y)}(\mathbb{A})}$": fine; the index runs over $i = 1, \dots, d$ and each orbit has dimension $r$, by (G1).
- "By Claim 10, we see that $X = \bigsqcup_i x_i^{\operatorname{Aut}} \sqcup$ lower rank orbits": correct; strictly this is (G1), i.e. Claim 10 together with the observation that $\underline{X}_T$ is a union of $T$-orbits of dimension $r$.
- "So we must have $Xf = \bigsqcup_i (x_i f)^{\operatorname{Aut}} \sqcup$ lower rank orbits where $\operatorname{supp}_{(X,f,Y)}(x_i f) = \operatorname{supp}_{(X,f,Y)}(x_i)$": correct. The inference is the pigeonhole argument in the proof of Lemma G: $\mu(Xf) = (r,d)$ demands $d$ distinct $T$-orbits of dimension $r$ in $Xf$, and only the $d$ orbits $[x_i]_T$ can supply them; so the $[x_i f]_T$ are pairwise distinct and of dimension $r$, and equality of dimension forces $\operatorname{supp}_T(x_i f) = \operatorname{supp}_T(x_i)$ by (M).
- "and in turn $Y = \bigsqcup_i (x_i f)^{\operatorname{Aut}} \sqcup$ more lower rank orbits": correct, because $Y \supseteq Xf$ is $T$-supported and has exactly $d$ $T$-orbits of dimension $r$ by (D6).
- "It follows that $\underline{Y}_{\operatorname{supp}(X,f,Y)} = \bigsqcup_i (x_i f)^{\operatorname{Aut}}$": correct by (G1) for $Y$.
- "Finally, like in the item above, we have $Y^* = \{[(Y, y, \vec b)]_\varnothing : y \in \underline{Y}_{\operatorname{supp}(X,f,Y)} \subseteq \underline{Y}_\varnothing, \vec b \text{ lists } \operatorname{supp}_Y(y)\}$": correct (surjectivity of $\rho_T$ for $Y$).

The proof ends there. Two conclusions remain to be drawn:

1. *Into.* For $x \in \underline{X}_T$, write $x = x_i^\tau$ with $\tau \in \operatorname{Aut}_T(\mathbb{A})$; then $xf = (x_i f)^\tau \in \underline{Y}_T$, and $\operatorname{supp}_Y(xf) = \operatorname{supp}(xf) \setminus T = \operatorname{supp}(x) \setminus T = \operatorname{supp}_X(x)$ (the first equality because $xf \in \underline{Y}_T$ and $\operatorname{supp}(Y) \subseteq T$). So $\vec a$ lists $\operatorname{supp}_Y(xf)$ and $[(Y, xf, \vec a)]_\varnothing \in Y^*$.
2. *Onto.* Take an element of $Y^*$, written as $[(Y, y, \vec b)]_\varnothing$ with $y \in \underline{Y}_T$. Then $y = (x_i f)^\tau = x_i^\tau f$ for some $i$ and $\tau \in \operatorname{Aut}_T(\mathbb{A})$; put $x = x_i^\tau \in \underline{X}_T$. By 1, $\vec b$ lists $\operatorname{supp}_Y(y) = \operatorname{supp}_X(x)$, so $[(X, x, \vec b)]_\varnothing \in X^*$ and $f^*$ sends it to $[(Y, y, \vec b)]_\varnothing$.

The use of Claim 9 ("$f$, which is top by Claim 9") is legitimate, including for identities.

---

## 9. Claim 12 (functoriality and invariance)

> "$(-)^*$ is a functor from $\langle\Sigma\rangle$ to the category of surjective functions between the finite sets $X^*$. Moreover $((X \xrightarrow{f} Y)^\pi)^* = (X \xrightarrow{f} Y)^*$ for $\pi \in \operatorname{Aut}(\mathbb{A})$."

Correct.

**Invariance** ("Equivariance is immediate"). The equality is a **literal equality of functions**: same domain, same codomain, same graph. By (X1), $(X^\pi)^* = X^*$ and $(Y^\pi)^* = Y^*$ as sets, because their elements are orbits under the full group $\operatorname{Aut}(\mathbb{A})$. The defining pairs of $(f^\pi)^*$ are $\big([(X^\pi, x', \vec a')]_\varnothing, [(Y^\pi, x' f^\pi, \vec a')]_\varnothing\big)$ for $x' \in \underline{X^\pi}_{T_{f^\pi}}$; writing $x' = x^\pi$, $\vec a' = \vec a^\pi$ with $x \in \underline{X}_{T_f}$ (as $T_{f^\pi} = T_f^\pi$ and $\underline{X^\pi}_{T^\pi} = (\underline{X}_T)^\pi$), and using $x^\pi f^\pi = (xf)^\pi$, these are $\big([(X, x, \vec a)^\pi]_\varnothing, [(Y, xf, \vec a)^\pi]_\varnothing\big)$, i.e. exactly the defining pairs of $f^*$. So no identification is involved, and neither strongness nor top-ness is used. **N10 (NOTE):** "Equivariance" should read "invariance" (the target carries the trivial action). Also, distinct objects of one orbit have the same $X^*$, so "$(-)^*$" is not injective on objects and "the finite sets $X^*$" are indexed by the orbits of objects; the target category is finite (finitely many orbits of objects, each $X^*$ finite), which is what Lemma C uses.

**Identities.** $\operatorname{supp}(X \xrightarrow{\mathrm{id}_X} X) = \operatorname{supp}(X)$ and $\underline{X}_{\operatorname{supp}(X)} = \underline{X}_\varnothing$, so $(\mathrm{id}_X)^*$ is $[(X, x, \vec a)]_\varnothing \mapsto [(X, x, \vec a)]_\varnothing$ for all $x \in \underline{X}_\varnothing$: the identity of $X^*$.

**Composites** (**G8**). Let $T' = \operatorname{supp}(X,f,Y,g,Z) = T_f \cup T_g$. The text says "It suffices to check that $f^* g^*$ and $(fg)^*$ agree on $[(X, x, \vec a)]_\varnothing$ for $x \in \underline{X}_{\operatorname{supp}(X,f,Y,g,Z)}$; but the image under either is $[(Z, xfg, \vec a)]_\varnothing$." The three steps behind this:

1. *Why it suffices.* By Claim 11 part 2 with $T'$ in place of $T_f$ (surjectivity of $\rho_{T'}$), every element of $X^*$ has a representative $(X, x, \vec a)$ with $x \in \underline{X}_{T'}$. By Claim 11, $f^*$, $g^*$ and $(fg)^*$ are functions, so each may be evaluated on any representative that satisfies its own freshness condition.
2. *$(fg)^*$.* The graph of $fg$ is obtained equivariantly from those of $f$ and $g$, so $T_{fg} = \operatorname{supp}(X \xrightarrow{fg} Z) \subseteq T'$ and $\underline{X}_{T'} \subseteq \underline{X}_{T_{fg}}$. Hence $(fg)^*$ sends $[(X,x,\vec a)]_\varnothing$ to $[(Z, xfg, \vec a)]_\varnothing$.
3. *$f^* g^*$.* As $\underline{X}_{T'} \subseteq \underline{X}_{T_f}$, $f^*$ sends $[(X,x,\vec a)]_\varnothing$ to $[(Y, xf, \vec a)]_\varnothing$. To apply the defining formula of $g^*$ to **this** representative one needs $xf \in \underline{Y}_{T_g}$ and that $\vec a$ lists $\operatorname{supp}_Y(xf)$. Both follow from (G2) applied to $f$ with the set $T'$: $xf \in \underline{Y}_{T'} \subseteq \underline{Y}_{T_g}$ and $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$. Then $g^*$ sends it to $[(Z, xfg, \vec a)]_\varnothing$.

So $(fg)^* = f^* g^*$ (diagrammatic order). The text does not mention step 3's requirement; it is the same missing fact as G5.

---

## 10. Examples, edge cases, and a finite sanity check

Worked by hand (all confirm the statements; several show that hypotheses are needed):

- **Example A (the factor $r!$; $f^*$ need not be injective).** $P = \{()\} \times \mathbb{A}^{(2)}$, $U = \{()\} \times \binom{\mathbb{A}}{2}$, both of measure $(2,1)$. $P^*$ has $2 = 1 \cdot 2!$ elements, $[(P, (a,b), (a,b))]$ and $[(P, (a,b), (b,a))]$; $U^*$ has one. The map $(a,b) \mapsto \{a,b\}$ is top and its $*$ is the surjection $2 \to 1$. The swap $(a,b) \mapsto (b,a)$ on $P$ has $*$ equal to the transposition of $P^*$. This also shows that the lists $\vec a$ cannot be dropped from $X^*$: a coarser functor recording only top-rank orbits would send the swap to an identity.
- **Example B (freshness is needed).** On $P$ let $f$ swap the coordinates of $(a,b)$ unless $c \in \{a,b\}$, where it is the identity; $\operatorname{supp}(f) = \{c\}$; $f$ is a bijection, hence top. From fresh points, $f^*$ is the transposition; the non-fresh generic point $(c,b)$ would give the value "identity". So the relation defined with $\underline{X}_\varnothing$ in place of $\underline{X}_{\operatorname{supp}(f)}$ is not single-valued.
- **Example C ($\operatorname{supp}(Y)$ must be avoided, and non-generic points exist in named objects).** $Q_c = \{(c)\} \times \big((\mathbb{A} \setminus \{c\})^{(2)} \sqcup \{c\}\big)$, a named object with support $\{c\}$, measure $(2,1)$ and one non-generic point. Let $g : P \to Q_c$ send $(a,b)$ to $(a,b)$ if $c \notin \{a,b\}$ and to the point $c$ otherwise. It is top. For the generic but non-fresh $x = (c,b)$, the image has $\operatorname{supp}_{Q_c} = \varnothing$, so $\vec a$ does not list $\operatorname{supp}_Y(xf)$: (G2) fails without freshness for $\operatorname{supp}(Y)$. (For named codomains $\operatorname{supp}(Y) \subseteq \operatorname{supp}(\mathrm{graph}(f))$ automatically, since every image point contains the name; for un-named $Y$ the convention $\operatorname{supp}(X \xrightarrow{f} Y) \supseteq \operatorname{supp}(Y)$ really matters.)
- **Example D (strongness is needed).** The example $X = \{c,e\}$ of Section 7.
- **Example E (top is needed).** The constant map and the inclusion of Section 7.
- **Example F (rank $0$; objects in one orbit).** $F = \{(c,e)\} \times \{c,e\}$ and $F' = \{(e,c)\} \times \{c,e\} = F^{(c\ e)}$, of measure $(0,2)$; $F^* = F'^*$ has two elements. The map $((c,e),c) \mapsto ((e,c),e)$, $((c,e),e) \mapsto ((e,c),c)$ has $* = \mathrm{id}$ (it is $x \mapsto x^{\vec a \mapsto \vec b}$), whereas the map that is "the identity of $\{c,e\}$" on second components has $*$ equal to the transposition. So $f^*$ for $f : X \to Y$ with $X \neq Y$ in the same orbit is a permutation of $X^* = Y^*$ that genuinely depends on the names.
- **Example G (degree $2$).** $D = \{()\} \times (\mathbb{A} \times \{L,R\})$, measure $(1,2)$, $|D^*| = 2$; exchanging the two copies except at the atom $c$ is top, and its $*$ is the transposition.
- **Edge cases.** Empty support (name $()$): fine. $r = 0$: $\underline{X}_T = X$, $\vec a = ()$, top morphisms are bijections and $f^*$ is a bijection. Identities: Section 9. $\Sigma = \varnothing$: N1. Objects in the same orbit: Example F. Coinciding atoms cannot occur in $\vec a$ (N4), and $\vec a$ is disjoint from the name because $\operatorname{supp}_X(x) \cap \operatorname{supp}(X) = \varnothing$.

**Finite sanity check.** I also ran a brute-force check in a universe of $7$ atoms, with $\mathrm{Sym}(7)$ standing in for $\operatorname{Aut}(\mathbb{A})$ and supports of size at most $3$ (script, temporary: `/private/tmp/claude-501/s/270017679149/scratchpad/ref3/star.py`). Objects: $P$, $U$, $Q_c$, $Q_e$, $Q_g$, $D$, $F$, $F'$ and $\{(c)\} \times (\mathbb{A} \setminus \{c\})$; $14$ top morphisms between them (with exceptional points and supports of size $0$, $1$, $2$) and $15$ composites (supports up to size $3$). Results: supports, measures and strongness of the named objects as claimed; Definition 6 independent of $S$ and Claim 10 for several $T$; every composite top (Claim 9); for every morphism and composite the relation $f^*$, computed from *all* fresh generic points, is single-valued, total on $X^*$, onto $Y^*$, and $\vec a$ lists $\operatorname{supp}_Y(xf)$ (Claim 11); $(fg)^* = f^* g^*$ and $\operatorname{supp}(fg) \subseteq \operatorname{supp}(f) \cup \operatorname{supp}(g)$ for all $15$ composites, identities go to identities, and $(f^\pi)^* = f^*$ on three morphisms with full-group canonical forms (Claim 12); a larger fresh set $T$ gives the same function; $\operatorname{supp}(\{\vec a \mapsto \vec b\} \times f) = \operatorname{supp}(X \xrightarrow{f} Y)$ on an example with different supports (Lemma B). Negative controls behaved as predicted: without freshness the relation is multi-valued (Examples B, C), with a non-strong domain it is multi-valued (Example D), without top-ness it leaves $Y^*$ or is not onto (Example E). A finite check is of course no proof; it only confirms that I am reading the definitions as intended.

---

## 11. Notes (collected)

- **N1.** Section 4 implicitly assumes $\Sigma \neq \varnothing$ (Section 2 above).
- **N2.** Claim 9, proof: "composable generators" should be "composable top morphisms"; identities are omitted (Section 3).
- **N3.** State in "Named objects": $\operatorname{supp}(\{\vec a \mapsto \vec b\} \times f) = \operatorname{supp}(X \xrightarrow{f} Y)$, $\operatorname{supp}_{\{\vec a\} \times X}((\vec a, x)) = \operatorname{supp}_X(x)$ and $\underline{\{\vec a\} \times X}_T = \{\vec a\} \times \underline{X}_T$. Warn that in Claims 10-12 "$X$" is a whole named object and "$\vec a$" a list of free atoms (Section 4).
- **N4.** "$\vec a$ lists $\operatorname{supp}_X(x)$" means $\vec a \in \operatorname{supp}_X(x)^{(r)}$ (Section 7).
- **N5.** The same set is written $\operatorname{supp}(X \xrightarrow{f} Y)$ (definition of $f^*$), $\operatorname{supp}(X, f, Y)$ (Claim 11) and $\operatorname{supp}(f)$ (Definition 2, Claim 16). The relative supports $\operatorname{supp}_{X,f,Y}(x)$ (part 1) and $\operatorname{supp}_{(X,f,Y)}(x_i f)$ (part 3) are used without definition and with two spellings; they mean $\operatorname{supp}(\cdot) \setminus \operatorname{supp}(X,f,Y)$.
- **N6.** Lemma B, proof: equivariance of $\widetilde{\Sigma}$ and $\mu(\widetilde{\Sigma}) = \mu(\Sigma)$ are not mentioned; "all top" needs $\mu(\{\vec b\} \times W) = \mu(W)$ for arbitrary tuples $\vec b$ (Section 5.2).
- **N7.** $\langle\widetilde{\Sigma}\rangle$ is not exactly the set of all named versions of morphisms of $\langle\Sigma\rangle$ (renamed identities; Section 5.1).
- **N8.** "We will extend the notation": consistent with the old notation when $X$ is a single $S$-orbit; for $S \supsetneq \operatorname{supp}(X)$ the two notations must be compared via $\underline{X}_{S \cup T}$ (Section 6.1).
- **N9.** Claim 11, part 2: "enumerates its support" should be "its support relative to $X$".
- **N10.** Claim 12: "Equivariance" should be "invariance"; the equality is literal; several objects share one $X^*$ (Section 9).

---

## 12. Simplifications

- **S1. Define $\underline{X}_T$ by rank over $T$.** For finite $T$ put $\underline{X}_T = \{x \in X : |\operatorname{supp}(x) \setminus (T \cup \operatorname{supp}(X))| = \dim X\}$, "the points whose $(T \cup \operatorname{supp}(X))$-orbit has full rank". By (G1) this is the same set as in the text. It *replaces* the two-condition definition and makes Claim 10 an immediate consequence of Definition 6 (the proof of Claim 10 becomes one line), and it makes the comparison with $\underline{[x]_S}_T$ in N8 transparent.

- **S2. One lemma on generic points.** State Lemma G of Section 6.3 once, right after Claim 10. It *replaces*: (i) the hint for Claim 9, since Claim 9 becomes a corollary: for composable top $f, g$ and $T = T_f \cup T_g$, $\underline{X}_T fg = \underline{Y}_T g = \underline{Z}_T$, so $\mu(Xfg) \ge \mu(\underline{Z}_T) = (r,d)$ by Claim 10 (Lemma G is about a single function, so there is no circularity); (ii) all the orbit bookkeeping of Claim 11 part 3; (iii) the unstated step of Claim 12. It is also what later sections use repeatedly ("generic points go to generic points with the same free atoms", and (G4) "non-generic points never go to generic points over the same $T$"). Correctness: proved in Section 6.3.

- **S3. One lemma on representatives.** State Lemma R of Section 7. It *replaces* parts 1 and 2 of Claim 11, which are really statements about the object $X$ alone and do not involve $f$; this is, I believe, the "better notation/setup" asked for in the red footnote to part 2. With S2 and S3, Claim 11 becomes: for $T = T_f$, the map $\hat f : \widehat{X}_T \to \widehat{Y}_T$, $(x, \vec a) \mapsto (xf, \vec a)$, is well defined by (G2), commutes with $\operatorname{Aut}_T(\mathbb{A})$ by (F3), and is surjective by (G3) and (G2); so it induces a surjection $\hat f / \operatorname{Aut}_T$ on $T$-orbits, and $f^*$ is the composite of $(\rho^X_T)^{-1}$, $\hat f / \operatorname{Aut}_T$ and $\rho^Y_T$ (where $\rho^X_T$ is a bijection because $X$ is strong, and $\rho^Y_T$ is a surjection). Moreover any finite $T \supseteq T_f$ gives the same $f^*$ (the relation defined from a larger $T$ is a subset of the one defined from $T_f$, and both are total functions on $X^*$). Claim 12 is then one line: with $T = T_f \cup T_g$, $\widehat{fg} = \hat f \hat g$ on $\widehat{X}_T$.

- **S4. Lemma B via the forgetful map.** Replace the proof by analogy with properties (U1)-(U6) of Section 5.1; then (b) is the table of Section 5.3 and (c) is one sentence ($U$ is an equivariant surjection $\langle\widetilde{\Sigma}\rangle \to \langle\Sigma\rangle$). This needs neither Lemma 1 nor the analysis of Claims 7 and 8. Three further remarks: (b) and (c) are equivalences ($\widetilde{\Sigma}$ is pumpless iff $\Sigma$ is; $\langle\widetilde{\Sigma}\rangle$ is orbit-finite iff $\langle\Sigma\rangle$ is); the hypothesis "Let $\Sigma$ be top" is used only for the word "top" in (a) (naming preserves $\mu$ of objects and of images, so $\widetilde{\Sigma}$ is top iff $\Sigma$ is), so Lemma B could be stated for arbitrary $\Sigma \neq \varnothing$; and naming commutes with the split into top and low generators, so it could equally be applied once to $\Sigma$ at the start of the induction instead of to $\Sigma_{\mathrm{top}}$ (a matter of taste; the present order is fine).

- **S5. Remove $\Sigma$ from Claims 9-12.** Nothing in Claims 9-12 depends on $\Sigma$ beyond: objects are strong and of measure $(r,d)$, and morphisms satisfy $\mu(Xf) = (r,d)$. One can call a finitely supported function $f : X \to Y$ *top* if $\mu(X) = \mu(Xf) = \mu(Y)$ and state: top functions are closed under composition (Lemma 9.1); for strong $X$, $Y$ of measure $(r,d)$ and top $f$, $f^*$ is a surjection (Claim 11); $(-)^*$ is functorial and invariant (Claim 12). This *replaces* the relativised notion "top (in $\Sigma$)" inside Section 4, and it justifies something the text uses silently: in Lemma C and in Section 5 ("In particular Section 4 applies to $\Sigma = \Delta$") the functor $(-)^*$ for $\Delta \subseteq \langle\Sigma\rangle$ is taken to be the restriction of the one for $\Sigma$. That is true because $X^*$ and $f^*$ depend only on $X$ and on $(X, f, Y)$.

- **S6. Weaker hypotheses.** In Claims 10-12 only strongness is used, never the name itself, and only the strongness of the *domain*, only for single-valuedness (Section 7). Claim 10 and the definition of $\underline{X}_T$ need nothing. The separate word "strong" could be dropped in favour of the one property $\mathrm{Stab}(\{\vec a\} \times X) = \operatorname{Aut}_{\operatorname{supp}(X)}(\mathbb{A})$ of named objects, or kept and Claims 11-12 stated for strong objects.

- **S7. The bound.** Only "finite and nonempty" is used later (Claim 13, Lemma C). The exact count is $\sum_i r!/|G_i|$ (Section 7), between $d$ and $d \cdot r!$.

- **S8 (optional; goes beyond what my part needs).** The "generic behaviour" of a top $f : X \to Y$ can be packaged as a function instead of a map on orbits. For $x \in \underline{X}_{\operatorname{supp}(Y)}$ put $x \bar f = (x^\sigma f)^{\sigma^{-1}}$ for any $\sigma \in \operatorname{Aut}_{\operatorname{supp}(X) \cup \operatorname{supp}(Y)}(\mathbb{A})$ with $\operatorname{supp}_X(x)^\sigma \cap T_f = \varnothing$. This is independent of $\sigma$: for two choices $\sigma, \sigma'$ take $\tau \in \operatorname{Aut}_{T_f}(\mathbb{A})$ equal to $\sigma^{-1}\sigma'$ on $\operatorname{supp}_X(x)^\sigma$; then $x^{\sigma'} = x^{\sigma\tau}$, so $x^{\sigma'} f = (x^\sigma f)^\tau$, and $\tau\sigma'^{-1}$ agrees with $\sigma^{-1}$ on $\operatorname{supp}(x^\sigma f) \subseteq \operatorname{supp}(Y) \cup \operatorname{supp}_X(x)^\sigma$, where the inclusion is (G2). It follows that $\bar f$ is supported by $\operatorname{supp}(X) \cup \operatorname{supp}(Y)$ (for $\rho$ fixing this set pointwise, use $\rho^{-1}\sigma$ at the point $x^\rho$ to get $x^\rho \bar f = (x \bar f)^\rho$). So $\bar f : \underline{X}_{\operatorname{supp}(Y)} \to \underline{Y}_{\operatorname{supp}(X)}$ is the unique function supported by $\operatorname{supp}(X) \cup \operatorname{supp}(Y)$ that agrees with $f$ on $\underline{X}_{T_f}$; it satisfies $\operatorname{supp}_Y(x \bar f) = \operatorname{supp}_X(x)$, and $f^*$ is $[(X, x, \vec a)]_\varnothing \mapsto [(Y, x \bar f, \vec a)]_\varnothing$ for *all* $x \in \underline{X}_{\operatorname{supp}(Y)}$. In these terms, condition $(\dagger)$ of Claim 13 reads "$\bar f$ is the renaming $x \mapsto x^{\vec a \mapsto \vec b}$", and Claim 18 reads "$f = \bar f$ on $\underline{X}_{\operatorname{supp}(X,Y)}$". This might shorten the exposition of the rest of Section 4 and of Section 5, but the present formulation with orbits is correct as it stands.

---

## 13. Coverage

**Checked and found correct** (with the gaps filled as indicated):

- the standing assumption and its "i.e." (N1);
- Claim 9 (G1, N2);
- "Named objects": support, measure, strongness, form of morphisms, plus support of named morphisms and generic points of named objects (G2, N3);
- Lemma B, statement and parts (a), (b), (c), every condition of Definition 2 in (b), and the use of Lemma B in Section 7 (G3, N6, N7);
- the definition of $\underline{X}_T$, its relation to $\underline{[x]_S}_T$ (N8), and Claim 10;
- $X^*$: finite, nonempty, bound $d \cdot r!$ correct and attained, dependence on the orbit only (G4, N4);
- $f^*$: the image lies in $Y^*$ and $\vec a$ lists $\operatorname{supp}_Y(xf)$ (G5); where strongness, top-ness and freshness are used, with counterexamples showing each is needed;
- Claim 11, parts 1, 2, 3, including both orbit decompositions and the final description of $Y^*$ (G6, G7, N9);
- Claim 12: identities, composites, the reduction to $\underline{X}_{\operatorname{supp}(X,f,Y,g,Z)}$, invariance as a literal equality, finiteness of the target category (G8, N10);
- consistency with the outline in Section 2, item 2 (first three sentences);
- from outside my part, re-derived: independence of Definition 6 from $S$; the footnote "$\mu(\Sigma) \ge \mu(X) \ge \mu(Xf) \le \mu(Y) \le \mu(\Sigma)$"; Remarks 1 and 2 of the footnote in Section 1.

**Not verified:**

- everything in Section 4 after Claim 12 (the notation $x^{\vec a \mapsto \vec b}$, Claim 13, Definition 14, Lemma C), and Sections 5-7, beyond checking that they use my part's results in the form in which those results hold (they do: Claim 13 uses $X^* \neq \varnothing$ and "$X^* = W^*$ implies same orbit", both true by Section 7; Lemma C uses finiteness of the target, functoriality, invariance and Claim 9, all true);
- Sections 1 and 3 apart from the facts (D6) and (M) listed in Section 1; Lemma 1 (not needed in my part);
- that the file compiles, and the claim numbers beyond trusting the `% [[...]]` comments.

I have no point in my part that I was unable to decide.
