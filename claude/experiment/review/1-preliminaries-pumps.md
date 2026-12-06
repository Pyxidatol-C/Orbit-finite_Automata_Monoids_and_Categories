# Referee report 1: set-up, pumps and the Morley measure (start of the note through Definition 6)

Reviewed file: `claude/experiment/review/MT26-review-copy.tex`.

Part reviewed: the set-up paragraphs, Lemma 1, the notation at the start of Section 1 (with the footnote beginning "Four remarks"), Definition 2 (pump), Remark 3, Claim 4, the statement of Theorem 5, and Definition 6.

I read the whole file once for the architecture. Nothing after Definition 6 was checked, except to see how it uses this part. No other file of the repository was read, and nothing was sent outside.

Terminology of this report:

- FR1, FR2, FR3, FR4 are the four remarks in the footnote beginning "Four remarks" (to keep them apart from the numbered Remark 3).
- "The generic part of $[x]_S$ fresh for $T$" is $\underline{[x]_S}_{T}$.
- Fact 1, ..., Fact 4 are auxiliary statements of this report (proved here).

Standard facts about nominal sets over equality atoms that I use without proof:

- (F1) Every finitely supported element $x$ has a least finite support $\supp(x)$, and $\supp(x^\pi) = \supp(x)^\pi$.
- (F2) If $\pi$ and $\sigma$ agree on $\supp(x)$, then $x^\pi = x^\sigma$.
- (F3) Equivariant operations do not create atoms: $\supp(xf) \subseteq \supp(x) \cup \supp(f)$, $\supp(fg) \subseteq \supp(f) \cup \supp(g)$, the domain and the image of $f$ are supported by $\supp(f)$; the support of a tuple is the union of the supports of its entries.
- (F4) Homogeneity: every injection between two finite sets of atoms extends to a (finitary) permutation of $\A$.
- (F5) Orbit-finite sets are closed under finite products, equivariant subsets and equivariant images; an $S$-supported set with finitely many $S$-orbits has finitely many $S'$-orbits for every finite $S' \supseteq S$.
- (F6) A subset of an $S$-supported set which is itself supported by $S$ is a union of $S$-orbits.

---

## 1. Verdict and list of findings

**ERROR: none found.** As far as I can tell every statement in this part is true as written. In particular:

- Definition 2 is well-formed in all cases: the generic sets are never empty, and nothing depends on a choice (Section 4).
- Claim 4 is true exactly as stated, with Definition 2 exactly as written. The proof in the text is correct once the "one can show" step is filled in (Section 6).
- FR1, FR2, FR3, FR4 are all true (Section 3).
- $\dim$, $\deg$ and $\mu$ are well defined and independent of $S$; the order is a well-order; the convention for $\varnothing$ is consistent (Section 7).

Confidence that there is no error in this part: high. Every step was re-derived by hand, the statements were tried on the small examples of Section 9, and Definition 2, Remark 3, FR3, FR4 and the conclusions of Claim 4 were also tested by brute force in finite models (Section 9.2).

**GAP** (statement true, justification missing or incomplete; arguments are supplied in the sections indicated):

- **G1** (the main one). Claim 4, proof, the sentence beginning "On the other hand, one can show that $f_1 \cdots f_n$ is the identity on ...". No argument is given. It follows in three lines from FR1 and FR3 (Section 6, step 4).
- **G2**. Claim 4, proof: several tacit steps (the translates $f_i$ are endomorphisms of the same $X$ and pumps of the same kind; the two membership checks behind "$x_i f_1 \cdots f_{i-1} = x_i$" and behind the trap case). All routine; a complete proof is in Section 6.
- **G3**. Notation, third bullet ("for the unique $(S \cup T)$-orbit in $[x]_S$ of maximal Morley rank"), and FR1 to FR4: asserted without proof. Proofs in Section 3.
- **G4**. Remark 3, second bullet: the "because" clause is justified only by a footnote that is imprecise as written. It follows from FR4 and FR3 (Section 5).
- **G5**. Definition 6: the independence of $S$ is given as a hint; one also needs the comparison through $S_1 \cup S_2$ for incomparable sets, and the existence of the maximum defining $\mu(\Sigma)$ needs $\mu(X^\pi) = \mu(X)$ (Section 7).
- **G6**. Lemma 1, proof, "it suffices to show that, given $(X, Y, S)$, there are only finitely many morphisms ...": the reduction is not spelled out (Section 2.3).
- **G7**. $\dim([x]_S)$ and $\underline{[x]_S}_T$ are written as functions of the set $[x]_S$ but defined through the pair $(x, S)$; and Section 4 of the note later "extends" the underline notation to $\underline{X}_T$ without checking that the two agree. Both are fine, because $\supp([x]_S) = S$ whenever $\dim([x]_S) \geq 1$ (Section 3.3).

**NOTE** (details in the sections indicated):

- **N1**. Definition 2 uses $\supp(f)$, the set-up defines $\supp(X \xrightarrow{f} Y)$; for an endomorphism the two agree and contain $\supp(X)$. This is used silently, for instance for $S \cap \supp(f) \supseteq \supp(X)$ in Remark 3 (Section 2.1).
- **N2**. Definition 2 defines "is a pump" for an endomorphism, but Remark 3 says "$(X \xrightarrow{f} X, x, S)$ is a pump" and Claim 7 later says that such a triple "is a loss" or "is a trap". Add "witnessed by $(x, S)$" and the two names to Definition 2 (Section 4.1).
- **N3**. The footnote of Remark 3 ("Whether $\pi \in \Aut_{S \cap \supp(f)}(\A)$ fixes $\supp(y) \setminus \supp(f)$ or maps those atoms elsewhere ...") is imprecise: it is correct only for a $y$ that is already generic over $S$ (Section 5).
- **N4**. Claim 4, proof, "$\gen{(X \xrightarrow{f} X)^{\Aut_S(\A)}} \subseteq \gen{\Sigma}$ is already orbit-infinite": this set is not equivariant; what is shown, and needed, is that it contains morphisms of unbounded support size (Section 6).
- **N5**. The notation of Section 1 is introduced for $x$ in an object $X$, but it is applied to pairs $(f, x)$ in Claim 4 and to morphisms in Claim 17. It makes sense for any finitely supported element and any finite $S$ (Section 3).
- **N6**. FR4 holds under the weaker hypothesis $\supp(x) \cap (S' \setminus S) \cap T = \varnothing$, which is sharp. In FR3 the $\supp(f)$ in the subscript cannot be dropped. In FR2 "$0 \leq$" is vacuous (Section 3.2).
- **N7**. Definition 6: $\mu$ is overloaded (objects, and sets of morphisms); "equivariant" is missing in "given an orbit-finite set of morphisms $\Sigma$"; "lexicographically" should say rank first (Section 7).
- **N8**. Definition of $\gen{\Sigma}$: $n \geq 1$ is implicit; later sections index composites from $0$ and write $n = -1$ for identities (Section 2.2).
- **N9**. Remark 3 is never referenced later (no `\ref{rq:pumps-normalised}` in the file), and FR4 is used only for its second bullet. There is a `\qedhere` inside the remark (Section 5).
- **N10**. Lemma 1: $\binom{\A}{\leq N}$ and $\supp(X, Y)$ are used before being introduced (Section 2.3).

**SIMPLIFICATION** (details in Section 8):

- **S1**. One predicate "$f$ generically fixes $[x]_S$" with one lemma (Fact 3) replaces FR1, FR3, FR4, the second bullet of Remark 3 with its footnote, the "one can show" of Claim 4, and the step of Claim 7 that carries the red footnote.
- **S2**. An equivalent form of Definition 2 without the underline notation: with one independent $S$-translate $f'$ of $f$, the pump conditions read $x f' = x \neq x f$, and ($\supp_S(x) \not\subseteq \supp(xf)$ or $x f f' = x f$) (Fact 4).
- **S3**. Either delete the second bullet of Remark 3, its footnote and FR4 (none is used later), or use the bullet: for $S \subseteq \supp(f)$ the generic part is a single $\supp(f)$-orbit.
- **S4**. One underline notation $\underline{X}_T$ instead of two.
- **S5**. Definition 6 with the canonical choice $S = \supp(X)$; independence of $S$ as a lemma, which is the same fact as Claim 10.
- **S6**. Claim 4: a symmetric choice of the translates; with Fact 3 the proof is six lines.
- **S7**. Lemma 1 holds for any equivariant set of morphisms on orbit-finitely many objects, and with $\lvert \supp(f) \rvert$ in place of the support of the triple.

---

## 2. Set-up paragraphs and Lemma 1

### 2.1 Action and support of a morphism

Text: "$(X \xrightarrow{f} Y)^\pi = (X^\pi \xrightarrow{f^\pi} Y^\pi : x^\pi \mapsto (x f)^\pi)$ and $\supp(X \xrightarrow{f} Y) = \supp(\{ (x, xf) : x \in X \}) \cup \supp(Y)$ -- we view $f$ as a graph, from which $X$ can be recovered."

Checked and correct.

- $f^\pi = \{(x^\pi, y^\pi) : (x, y) \in f\}$ is a right action, $(xf)^\pi = x^\pi f^\pi$, $(fg)^\pi = f^\pi g^\pi$ and $(\id_X)^\pi = \id_{X^\pi}$.
- The support of the triple $(X, f, Y)$ is $\supp(X) \cup \supp(f) \cup \supp(Y)$ by (F3), and $\supp(X) \subseteq \supp(f)$ because $X$ is the domain of the graph. So the formula is right.
- The term $\supp(Y)$ is needed: for $X = \{0\}$ (an equivariant point), $Y = \{0, a\}$ with $a$ an atom, and $f : 0 \mapsto 0$, we have $\supp(f) = \varnothing$ and $\supp(Y) = \{a\}$.

**N1.** For an endomorphism, $\supp(X \xrightarrow{f} X) = \supp(f) \supseteq \supp(X)$. Definition 2, Remark 3 and Claim 4 write $\supp(f)$ and rely on this (for instance $S \cap \supp(f) \supseteq \supp(X)$ in the second bullet of Remark 3). One sentence in the set-up would help.

### 2.2 The category $\gen{\Sigma}$

Text: "The subcategory $\gen{\Sigma}$ consists of the morphisms [identities and composites] ...; note there are only orbit-finitely many objects."

Checked and correct.

- $\gen{\Sigma}$ is closed under composition, contains the identity of each of its objects, and is equivariant because $\Sigma$ is.
- Its objects are the domains and codomains of the generators. Domain and codomain are equivariant maps, so the objects form an equivariant set with at most twice as many orbits as $\Sigma$ (F5).
- $\supp(\id_X) = \supp(X)$, so identities never contribute to unbounded supports.
- The footnote "If $\Sigma = \varnothing$ then $\gen{\Sigma} = \varnothing$ is orbit-finite" is consistent with the definition.

**N8.** The display implicitly has $n \geq 1$. Lemma C later indexes composites as $f_0 \cdots f_n$ and writes $n = -1$ for an identity. Harmless, but the two conventions differ.

### 2.3 Lemma 1

Statement: "$\gen{\Sigma}$ has orbit-finitely many morphisms iff $\sup_{(X \xrightarrow{f} Y) \in \gen{\Sigma}} \lvert \supp(X \xrightarrow{f} Y) \rvert < \infty$."

Correct, both directions.

- ($\Rightarrow$) The support size is constant on orbits by (F1), and each morphism has finite support.
- ($\Leftarrow$) The set $\{(X, Y, S)\}$ of the proof is an equivariant subset of a product of orbit-finite sets, hence orbit-finite (F5). An $S$-supported $f \subseteq X \times Y$ is a union of $S$-orbits of $X \times Y$ (F6), and $X \times Y$ has finitely many $S$-orbits (F5), so there are finitely many such $f$.

**G6.** "it suffices to show that, given $(X, Y, S)$, there are only finitely many morphisms $(X \xrightarrow{f} Y) \in \gen{\Sigma}$ supported by $S$." The missing sentence: the map $(X \xrightarrow{f} Y) \mapsto (X, Y, \supp(X \xrightarrow{f} Y))$ is equivariant and lands in the orbit-finite set of triples; if $m$ is sent into the orbit of $(X, Y, S)$, say to $(X, Y, S)^\pi$, then $m^{\pi^{-1}}$ is an $S$-supported morphism $X \to Y$ of $\gen{\Sigma}$. Hence the number of orbits of morphisms is at most the sum, over representatives $(X, Y, S)$ of the finitely many orbits of triples, of the finite numbers of $S$-supported morphisms $X \to Y$.

**N10.** $\binom{\A}{\leq N}$ (sets of at most $N$ atoms) and $\supp(X, Y)$ (union of supports) are not introduced before this proof.

Edge cases: $\Sigma = \varnothing$ (both sides hold vacuously); $\Sigma$ consisting of identities (orbit-finite, supports bounded); $\Sigma$ the transpositions of $\A$ (both sides fail).

---

## 3. The notation at the start of Section 1, and the four footnote remarks

Standing data: $X \neq \varnothing$ orbit-finite and finitely supported, $S \supseteq \supp(X)$ finite, $x \in X$.

Checked: $[x]_S \subseteq X$ because $S$ supports $X$. $\dim([x]_S) = \lvert \supp_S(x) \rvert$ does not depend on the representative: for $\pi \in \Aut_S(\A)$, $\supp_S(x^\pi) = \supp_S(x)^\pi$ by (F1), since $\pi$ fixes $S$ pointwise and therefore permutes $\A \setminus S$. This is what the footnote "It is easier to see how this special case is well-defined" refers to.

**N5.** None of these definitions needs the ambient $X$: $[x]_S$, $\supp_S(x)$ and $\underline{[x]_S}_T$ make sense for every finitely supported element $x$ and all finite $S, T$; the hypothesis $S \supseteq \supp(X)$ only ensures $[x]_S \subseteq X$. The text uses this generality: Claim 4 applies the notation to pairs $(f, x)$, and Claim 17 to a morphism.

### 3.1 The generic part is one orbit (G3)

Text, third bullet: "$\underline{[x]_S}_{T} = \{ x^\pi \in [x]_S : \supp_S(x^\pi) \subseteq \A \setminus T \}$, where $T \subseteq \A$ is any finite set, for the unique $(S \cup T)$-orbit in $[x]_S$ of maximal Morley rank." No proof is given.

**Fact 1.** Let $G = \underline{[x]_S}_T$. Then $G \neq \varnothing$, $G$ is a single orbit of $\Aut_{S \cup T}(\A)$, and for every $y \in [x]_S$
$$\dim([y]_{S \cup T}) = \lvert \supp_S(y) \setminus T \rvert \leq \dim([x]_S), \quad \text{with equality iff } y \in G.$$

Proof.

1. Non-empty: by (F4) choose $\pi \in \Aut_S(\A)$ sending $\supp_S(x)$ into $\A \setminus (S \cup T)$; then $\supp_S(x^\pi) = \supp_S(x)^\pi$ avoids $T$. This uses that $T$ is finite and $\A$ is infinite.
2. Closed under $\Aut_{S \cup T}(\A)$: for $y \in G$ and $\sigma \in \Aut_{S \cup T}(\A)$ we have $y^\sigma \in [x]_S$ and $\supp_S(y^\sigma) = \supp_S(y)^\sigma$, which avoids $T$ because $\sigma$ preserves $\A \setminus T$.
3. Transitive: let $y, y' \in G$ and $y' = y^\pi$ with $\pi \in \Aut_S(\A)$. Then $\pi$ maps $\supp_S(y)$ onto $\supp_S(y')$, and both sets are disjoint from $S \cup T$. So $\id_{S \cup T} \cup (\pi \text{ restricted to } \supp_S(y))$ is an injection between finite sets; by (F4) it extends to some $\sigma \in \Aut_{S \cup T}(\A)$. Now $\sigma$ agrees with $\pi$ on $\supp(y) \subseteq S \cup \supp_S(y)$, so $y^\sigma = y^\pi = y'$ by (F2).
4. Rank: $\supp(y) \setminus (S \cup T) = \supp_S(y) \setminus T$, and $\lvert \supp_S(y) \rvert = \dim([x]_S)$; equality holds iff $\supp_S(y) \cap T = \varnothing$, that is iff $y \in G$. $\square$

Edge cases: if $T \subseteq S$ then $G = [x]_S$; if $\supp_S(x) = \varnothing$ then $[x]_S = G = \{x\}$ for every $T$.

### 3.2 The four footnote remarks

All four are true. Proofs, comments, and where each is used.

**FR1.** "For $T' \supseteq T$ we have $\underline{[x]_S}_{T'} \subseteq \underline{[x]_S}_{T} = \underline{[x]_S}_{T \setminus S}$."

Proof. The defining condition $\supp_S(y) \cap T = \varnothing$ is monotone in $T$, and $\supp_S(y)$ is disjoint from $S$, so only $T \setminus S$ matters. $\square$

Used: (a) Claim 4, to complete "one can show ..." (Section 6, step 4). (b) Claim 7, proof, item 1, the displayed step "$\supseteq \underline{[x_0 f_0]_S}_{\supp(g \times \{X_1 \mapsto X_1\}) \cup \supp(f_1 \cdots f_n)} \times \{X_1\}$", and again in the trap part of item 2. (c) In the version for $\underline{X}_T$: Claim 11, item 3 ("$\underline{Y}_{\supp(X, f, Y)} \subseteq \underline{Y}_\varnothing$"), Claim 16 ("$\underline{X}_{\supp(X)} = \underline{X}_\varnothing$" and "$\underline{X}_{\supp(X, f, X)} = \underline{X}_{\supp(f)}$"), Claim 18 ("$\underline{X}_{\supp(X, Y)} = \underline{X}_{\supp(Y)}$").

**FR2.** "For $y \in [x]_S$, we have $0 \leq \dim([y]_{S \cup T}) \leq \dim([x]_S)$ with $\dim([y]_{S \cup T}) = \dim([x]_S)$ iff $y \in \underline{[x]_S}_T$."

Proof. This is item 4 of Fact 1. $\square$ ("$0 \leq$" is vacuous.)

Used: (a) Definition 6, "for $S' \supseteq S$ only the 'generic part' $\underline{[x_i]_S}_{S'} \subseteq [x_i]_S$ keeps its rank" (take $T = S'$). (b) Through the independence of $S$ in Definition 6: the footnote of Section 3 beginning "Because:" (both items), and Claim 9. (c) Claim 10, proof ("there will only be one orbit $x^{\Aut_{\supp(X) \cup T}(\A)}$ with $\supp_X(x) \subseteq \A \setminus T$"). (d) Claim 11, item 3 (the decompositions into top-rank orbits and "lower rank orbits").

**FR3.** "$X \xrightarrow{f} X$ fixes some $y \in \underline{[x]_S}_{T \cup \supp(f)}$ iff it fixes all of them."

Proof. By Fact 1 the set is non-empty and is one orbit of $\Aut_{S \cup T \cup \supp(f)}(\A)$. Every $\sigma$ in this group fixes $f$, so $y^\sigma f = (yf)^\sigma$; hence $yf = y$ iff $y^\sigma f = y^\sigma$. $\square$

Comment (N6). The $\supp(f)$ in the subscript is necessary: on $X = \A$ let $f$ send $a \mapsto b$ and fix every other atom; then $\underline{[c]_\varnothing}_\varnothing = \A$, and $f$ fixes some but not all of its elements.

Used: (a) Remark 3, second bullet (Section 5). (b) Claim 4, "one can show ..." (Section 6). (c) Claim 7, proof, item 1: the sentence "But this means that $f_1 \cdots f_n$ is the identity on $[y]_{S \cup \supp(f_1 \cdots f_n)} = \underline{[x_0 f_0]_S}_{\supp(f_1 \cdots f_n)}$" is exactly FR3 (this is the sentence with the red footnote "With better notations or some basic Morley for $(\N, =)$ lemma, all this should become obvious"); likewise the trap part of item 2. (d) Claim 20, proof, the bullet "Generic identity": it exhibits one generic relative $z^\zeta$ of $z$ fixed by $\lambda$; condition 1 of Definition 2 for all generic relatives then needs FR3.

**FR4.** "For $S' \supseteq S$ with $(S' \setminus S) \subseteq \A \setminus T$, we have $\underline{[x]_{S'}}_T \subseteq \underline{[x]_{S}}_T$."

Proof. Let $y \in \underline{[x]_{S'}}_T$. Then $y \in [x]_{S'} \subseteq [x]_S$, and $\supp_S(y) = \supp_{S'}(y) \cup (\supp(y) \cap (S' \setminus S))$. The first set avoids $T$ by assumption on $y$, the second by the hypothesis. $\square$

Comment (N6): sharp form. Every $y \in [x]_{S'}$ has $\supp(y) \cap S' = \supp(x) \cap S'$. So for $y \in \underline{[x]_{S'}}_T$ we get $y \in \underline{[x]_S}_T$ iff $\supp(x) \cap (S' \setminus S) \cap T = \varnothing$, a condition that does not depend on $y$. Hence: if $\supp(x) \cap (S' \setminus S) \cap T = \varnothing$ then $\underline{[x]_{S'}}_T \subseteq \underline{[x]_S}_T$, and otherwise the two sets are disjoint. Example for the second case: $x = a \in \A$, $S = \varnothing$, $S' = T = \{a\}$, where $\underline{[a]_{S'}}_T = \{a\}$ and $\underline{[a]_S}_T = \A \setminus \{a\}$.

Used: only in Remark 3, second bullet, as far as I can see. Claim 20 passes from $S$ to a larger $S'$, but it builds its witness directly and does not quote FR4.

### 3.3 Coherence of the notation (G7)

$\dim([x]_S)$ and $\underline{[x]_S}_T$ are written as functions of the set $[x]_S$, but are defined through the pair $(x, S)$. One set can be an orbit for several $S$: $\{x\} = [x]_S$ for every finite $S \supseteq \supp(x)$.

**Fact 2.** If $\dim([x]_S) \geq 1$, then $\supp([x]_S) = S$. If $\dim([x]_S) = 0$, then $[x]_S = \{x\}$ and $\underline{[x]_S}_T = \{x\}$ for every $T$. Hence $\dim([x]_S)$ and $\underline{[x]_S}_T$ depend only on the set $[x]_S$ (and on $T$).

Proof. Let $O = [x]_S$; it is supported by $S$. Every $y \in O$ satisfies $\supp(y) \cap S = \supp(x) \cap S$. Suppose $\dim(O) \geq 1$ and let $s \in S$; I claim that $S \setminus \{s\}$ does not support $O$, which gives $\supp(O) = S$.

- If $s \in \supp(x)$: take an atom $s' \notin S \cup \supp(x)$ and $\tau = (s \; s')$. Then $\tau$ fixes $S \setminus \{s\}$ pointwise, and $s \notin \supp(x^\tau)$, so $x^\tau \notin O$.
- If $s \notin \supp(x)$: take $b \in \supp_S(x)$ and $\tau = (s \; b)$. Then $\tau$ fixes $S \setminus \{s\}$ pointwise, and $s \in \supp(x^\tau)$, so $x^\tau \notin O$.

The case $\dim = 0$ is clear: $\supp(x) \subseteq S$, so $\Aut_S(\A)$ fixes $x$. $\square$

Consequence. For $Y = [x]_S$, in both cases,
$$\underline{[x]_S}_T = \{ y \in Y : \lvert \supp(y) \setminus \supp(Y) \rvert = \dim(Y), \ (\supp(y) \setminus \supp(Y)) \cap T = \varnothing \}.$$
The right-hand side is the formula by which Section 4 of the note defines $\underline{X}_T$ ("We will extend the notation $\underline{[x]_S}_T$ by writing ..."). So that definition really is an extension; the text does not check this. See S4.

---

## 4. Definition 2 (pump)

Text: "An endomorphism $X \xrightarrow{f} X$ is a pump if for some $x \in X$ and some finite $S \supseteq \supp(X)$, (1) $\id_{\underline{[x]_S}_{\supp(f)}} f = \id_{\underline{[x]_S}_{\supp(f)}}$ but $x f \neq x$, (2) and at least one of: (Loss) $\supp_S(x) \not\subseteq \supp(x f)$; or (Trap) $\id_{\underline{[x f]_S}_{\supp(f)}} f = \id_{\underline{[x f]_S}_{\supp(f)}}$."

### 4.1 Well-formedness

The definition is well-formed in all cases.

- Everything is defined: $\supp(f)$ is finite; $xf \in X$ because $f$ is an endomorphism; $[x]_S, [xf]_S \subseteq X$ because $S \supseteq \supp(X)$.
- The generic sets are never empty (Fact 1), so neither "identity on the generic part" condition is ever vacuous.
- No dependence on choices:
  - the two identity conditions depend on $x$ and $xf$ only through the orbits $[x]_S$ and $[xf]_S$, and on these only as sets (Fact 2);
  - each of them can be tested on a single element (FR3);
  - $\supp(f)$ may be replaced by any finite $T \supseteq \supp(f)$ without changing the notion (Fact 3 below). Claim 7 uses exactly this, with $T = \supp(g \times \{X_1 \mapsto X_1\}) \cup \supp(f_1 \cdots f_n)$.
- Being a pump is a property of the endomorphism alone: it does not refer to $\Sigma$.

**Fact 3 (generic fixing).** Let $f$ be an endomorphism of $X$, $x \in X$, and $S \supseteq \supp(X)$ finite. The following are equivalent:

- (i) $f$ is the identity on $\underline{[x]_S}_{\supp(f)}$ (the condition of Definition 2);
- (ii) $f$ fixes some element of $\underline{[x]_S}_{\supp(f)}$;
- (iii) for some (equivalently, every) finite $T \supseteq \supp(f)$, $f$ fixes some (equivalently, every) element of $\underline{[x]_S}_T$.

Say then that $f$ *generically fixes* $[x]_S$. Moreover:

- (a) equivariance: $f^\pi$ then generically fixes $[x^\pi]_{S^\pi}$;
- (b) composition: if the endomorphisms $f_1, \dots, f_n$ of $X$ all generically fix $[x]_S$, then so does $f_1 \cdots f_n$;
- (c) shrinking $S$: if $\supp(X) \subseteq S_0 \subseteq S$ and $(S \setminus S_0) \cap \supp(f) = \varnothing$ (for instance $S_0 = S \cap \supp(f)$), then $f$ generically fixes $[x]_{S_0}$.

Proof. (i) implies (ii) because the set is non-empty (Fact 1). (ii) implies (i) is FR3 with $T = \varnothing$. For (iii): $\underline{[x]_S}_T$ is a non-empty subset of $\underline{[x]_S}_{\supp(f)}$ (FR1, Fact 1), so (i) implies the strongest version of (iii), and the weakest version of (iii) implies (ii). (a) is transport of structure: $(\underline{[x]_S}_T)^\pi = \underline{[x^\pi]_{S^\pi}}_{T^\pi}$ and $\supp(f^\pi) = \supp(f)^\pi$. (b) Let $U = \supp(f_1) \cup \dots \cup \supp(f_n)$ and pick $y \in \underline{[x]_S}_U$. By (iii) for $f_j$ with $T = U$, each $f_j$ fixes $y$, so $y f_1 \cdots f_n = y$. Since $U \supseteq \supp(f_1 \cdots f_n)$ by (F3), (iii) for $f_1 \cdots f_n$ with $T = U$ gives the claim. (c) By FR4, applied with $(S_0, S, \supp(f))$ in the roles of $(S, S', T)$, $\underline{[x]_S}_{\supp(f)} \subseteq \underline{[x]_{S_0}}_{\supp(f)}$; so $f$ fixes some element of the larger set, and (ii) implies (i) for $S_0$. $\square$

**N2.** Definition 2 only defines "is a pump". Remark 3 speaks of a triple "$(X \xrightarrow{f} X, x, S)$ is a pump", Claim 4 of a pump "as witnessed by $x \in X$ and $S$", and Claim 7 of a triple that "is a loss" or "is a trap". Suggested wording in Definition 2: "... is a pump, *witnessed by* $(x, S)$, ..." and "a *loss* pump / a *trap* pump".

### 4.2 Consequences that hold for every pump

- $\supp_S(x) \cap \supp(f) \neq \varnothing$. Indeed $x \notin \underline{[x]_S}_{\supp(f)}$, because $f$ is the identity there and $xf \neq x$. Hence $\dim([x]_S) \geq 1$ and $\supp(f) \not\subseteq S$.
- Identities are never pumps. An endomorphism of a set of rank $0$ is never a pump: there every $x$ has $\supp(x) \subseteq \supp(X) \subseteq S$. This is what Lemma D(a) uses ("No pumps can exist in $\gen{\Delta}$ anyway").
- (Loss) alone implies $xf \neq x$, so "but $xf \neq x$" only matters together with (Trap).
- (Trap) holds automatically when $xf \in [x]_S$ (then $[xf]_S = [x]_S$). Example: a transposition $(a \; b)$ of $\A$, with $x = a$ and $S = \varnothing$.
- (Trap) does not say that $f$ fixes $xf$. For the transposition, $xf = b$ and $xff = a$.
- Whether a pump is of loss or of trap type depends on the witness. On $X = \A \sqcup \A'$ (two copies of the atoms, $b'$ the copy of $b$) let $f$ send $a \mapsto c'$, fix the other atoms of the first copy, and be constant $c'$ on $\A'$. With $(x, S) = (a, \varnothing)$ this is a loss and not a trap (the generic $b' \in [c']_\varnothing$ are moved). With $(x, S) = (a, \{c\})$ it is a loss and also a trap ($[c']_{\{c\}} = \{c'\}$ is fixed).

### 4.3 Each ingredient of the definition is needed

These are stress tests, not objections; the examples are verified in Section 9.1.

- **Condition 2 cannot be dropped: Claim 4 would become false.** Example E3 is a category with two orbits of morphisms in which condition 1 holds for a generator.
- **(Trap) cannot be dropped: Theorem 5 would become false.** Example E2 is orbit-infinite, and no morphism of it ever loses an atom.
- **The quantifier over $S$ cannot be replaced by $S = \supp(X)$: Theorem 5 would become false.** Example E4 is orbit-infinite, contains a pump witnessed with $S = \{c\} \supsetneq \supp(X) = \varnothing$, and contains no pump witnessed with $S = \varnothing$.
- I did not determine whether (Loss) could be dropped without changing which categories contain a pump. In the examples I tried, a category with a loss pump also contains a trap pump (after composing with a fresh translate, or after enlarging $S$, as in the last bullet of Section 4.2). I have no proof, and the proof of Claim 16 uses (Loss) when $x_0 f$ leaves the top-rank orbits. I do not propose a change.

---

## 5. Remark 3

**First bullet**: "$(X^\pi \xrightarrow{f^\pi} X^\pi, x^\pi, S^\pi)$ for any $\pi \in \Aut(\A)$". Correct: $[x^\pi]_{S^\pi} = ([x]_S)^\pi$ because $\Aut_{S^\pi}(\A) = \pi^{-1} \Aut_S(\A) \pi$; $\supp_{S^\pi}(y^\pi) = \supp_S(y)^\pi$; $\supp(f^\pi) = \supp(f)^\pi$; $x^\pi f^\pi = (xf)^\pi$; $S^\pi \supseteq \supp(X^\pi)$. All conditions of Definition 2 are transported, each of (Loss) and (Trap) separately.

**Second bullet**: "$(X \xrightarrow{f} X, x, S \cap \supp(f))$ -- because for $y \in X$, if $f$ is the identity on $\underline{[y]_S}_{\supp(f)}$, then $f$ is also the identity on $\underline{[y]_{S \cap \supp(f)}}_{\supp(f)}$." Correct.

**G4.** Complete argument. Put $S_0 = S \cap \supp(f)$.

1. $S_0 \supseteq \supp(X)$, since $\supp(X) \subseteq S$ and $\supp(X) \subseteq \supp(f)$ (N1). So $(x, S_0)$ is an admissible witness.
2. The "because" clause is Fact 3(c): FR4 gives $\underline{[y]_S}_{\supp(f)} \subseteq \underline{[y]_{S_0}}_{\supp(f)}$ (its hypothesis reads $S \setminus S_0 = S \setminus \supp(f) \subseteq \A \setminus \supp(f)$), the smaller set is non-empty, and FR3 (with $T = \varnothing$ and $S_0$ in place of $S$) upgrades "fixes some element" to "fixes all elements". Apply it to $y = x$ for condition 1 and to $y = xf$ for (Trap).
3. (Loss) is preserved because $\supp_{S_0}(x) \supseteq \supp_S(x)$. The condition $xf \neq x$ does not involve $S$.

**N3.** The footnote reads: "Whether $\pi \in \Aut_{S \cap \supp(f)}(\A)$ fixes $\supp(y) \setminus \supp(f)$ or maps those atoms elsewhere in $\A \setminus \supp(f)$ does not change whether $y^\pi f = y^\pi$." As written, with the $y$ of the remark, this is imprecise. If $y$ is not itself generic over $S$, the atoms of $\supp_S(y) \cap \supp(f)$ must be moved out of $\supp(f)$, and the footnote says nothing about them. Moreover the atoms that the group $\Aut_{S \cap \supp(f)}(\A)$ newly allows to move are those of $(\supp(y) \cap S) \setminus \supp(f)$, not all of $\supp(y) \setminus \supp(f)$. A correct version: let $y_0 \in \underline{[y]_S}_{\supp(f)}$, so that $\supp(y_0) \cap \supp(f) \subseteq S_0$. Every element of $\underline{[y]_{S_0}}_{\supp(f)}$ is $y_0^\pi$ for some $\pi \in \Aut_{S_0}(\A)$ that maps $\supp(y_0) \setminus \supp(f)$ into $\A \setminus \supp(f)$; such a $\pi$ agrees on $\supp(y_0)$ with an element of $\Aut_{\supp(f)}(\A)$, so $y_0^\pi f = y_0^\pi$ iff $y_0 f = y_0$. Shorter: for $S_0 \subseteq \supp(f)$ the set $\underline{[y]_{S_0}}_{\supp(f)}$ is a single $\supp(f)$-orbit (Fact 1 with $S_0 \cup \supp(f) = \supp(f)$), it contains $\underline{[y]_S}_{\supp(f)}$, and the set of fixed points of $f$ is supported by $\supp(f)$.

**N9.** Remark 3 is not referenced anywhere in the file. The first bullet is used tacitly in Claim 4 (with $\pi \in \Aut_S(\A)$) and wherever "pumpless" is treated as an equivariant property. The second bullet is not used at all, and FR4 is used only for it. See S3. The `\qedhere` inside the remark will print a stray end-of-proof mark.

---

## 6. Claim 4

Statement: "If $\gen{\Sigma}$ contains a pump, then it is orbit-infinite."

**The claim is true exactly as stated, with Definition 2 exactly as written.** The proof in the text is correct; below is the complete argument, with the tacit steps (G2) and the "one can show" step (G1) filled in. It uses only that $\gen{\Sigma}$ is closed under composition and under $\Aut_S(\A)$; orbit-finiteness of $\Sigma$ plays no role.

Let $(X \xrightarrow{f} X) \in \gen{\Sigma}$ be a pump witnessed by $(x, S)$, and let $n \geq 1$.

**Step 0: the choice of the $(f_i, x_i)$.** Text: "choose $(f_1, x_1) = (f, x)$ and $(f_i, x_i) \in \underline{[(f, x)]_S}_{\supp(f_1, x_1, \dots, f_{i-1}, x_{i-1})}$; so $\supp(f_i, x_i) \cap \supp(f_j, x_j) \subseteq S$ for $j < i$." Correct. The generic part of the $S$-orbit of the pair $(f, x)$ is non-empty (Fact 1, see N5), so there are $\pi_1 = \id, \pi_2, \dots, \pi_n \in \Aut_S(\A)$ with $(f_i, x_i) = (f, x)^{\pi_i}$ and $\supp(f_i, x_i) \setminus S$ disjoint from $\supp(f_j, x_j)$ for $j < i$. Tacit facts:

- $f_i$ is an endomorphism of $X^{\pi_i} = X$, because $\pi_i$ fixes $S \supseteq \supp(X)$ pointwise. So $F = f_1 \cdots f_n$ is defined, it is an endomorphism of $X$, and $F \in \gen{\Sigma}$ because $\gen{\Sigma}$ is equivariant.
- $(f_i, x_i, S)$ is a pump of the same kind as $(f, x, S)$: first bullet of Remark 3 with $S^{\pi_i} = S$.
- $[x_i]_S = [x]_S$ and $[x_i f_i]_S = [(xf)^{\pi_i}]_S = [xf]_S$ for all $i$.
- The condition is symmetric: $\supp(f_i, x_i) \cap \supp(f_j, x_j) \subseteq S$ for all $i \neq j$.

**Step 1: "$x_i f_1 f_2 \cdots f_{i-1} = x_i f_2 \cdots f_{i-1} = \cdots = x_i$".** Correct. For $j \neq i$: $x_i \in [x_j]_S$, and $\supp_S(x_i) \subseteq \supp(f_i, x_i) \setminus S$ is disjoint from $\supp(f_j)$. So $x_i \in \underline{[x_j]_S}_{\supp(f_j)}$, on which $f_j$ is the identity by condition 1 for $(f_j, x_j, S)$. Hence $x_i f_j = x_i$ for all $j \neq i$; only $j < i$ is needed.

**Step 2: the trap case.** Text: "$(x_i f_i) f_{i+1} \cdots f_n = \cdots = (x_i f_i) f_n = x_i f_i$". Correct. For $j \neq i$: $x_i f_i \in [x_j f_j]_S$, and $\supp_S(x_i f_i) \subseteq \supp(f_i, x_i) \setminus S$ by (F3), which is disjoint from $\supp(f_j)$. So $x_i f_i \in \underline{[x_j f_j]_S}_{\supp(f_j)}$, on which $f_j$ is the identity by (Trap) for $(f_j, x_j, S)$. Hence $x_i F = x_i f_i \neq x_i$.

**Step 3: the loss case.** Text: "the atom $a_i \in \supp_S(x_i) \setminus \supp(x_i f_i)$ remains lost in $\supp((x_i f_i) f_{i+1} \cdots f_n) \subseteq \supp(x_i f_i) \cup \supp(f_{i+1}) \cup \cdots \cup \supp(f_n)$". Correct. The atom $a_i$ exists by (Loss) for $(f_i, x_i, S)$; $a_i \in \supp(f_i, x_i) \setminus S$, so $a_i \notin \supp(f_j)$ for $j \neq i$; the inclusion is (F3). So $a_i \notin \supp(x_i F)$ while $a_i \in \supp(x_i)$, and $x_i F \neq x_i$.

**Step 4 (G1): "one can show that $f_1 \cdots f_n$ is the identity on $\underline{[x]_S}_{\supp(f_1 \cdots f_n)}$".** Missing argument. Let $U = \supp(f_1) \cup \dots \cup \supp(f_n)$; by (F3), $\supp(F) \subseteq U$.

1. For each $j$, $f_j$ is the identity on $\underline{[x_j]_S}_{\supp(f_j)} = \underline{[x]_S}_{\supp(f_j)}$ (condition 1 for $(f_j, x_j, S)$, and $[x_j]_S = [x]_S$).
2. $\underline{[x]_S}_U$ is the intersection of the sets $\underline{[x]_S}_{\supp(f_j)}$. So every $f_j$, and hence $F$, is the identity on $\underline{[x]_S}_U$, and this set is non-empty (Fact 1).
3. $\underline{[x]_S}_U \subseteq \underline{[x]_S}_{\supp(F)}$ by FR1. So $F$ fixes some element of $\underline{[x]_S}_{\supp(F)}$, and by FR3 (with $T = \varnothing$) it fixes all of them.

The point that needs an argument: $\supp(F)$ may be much smaller than $U$ (the proof is about to bound it from below), so the set in the statement is a priori larger than the set on which $F$ is obviously the identity. FR3 bridges this. In the language of Fact 3 this step is "(a) and (b)".

**Step 5: the counting.** Text: "Therefore $x_i \notin \underline{[x]_S}_{\supp(f_1 \cdots f_n)}$ for $i = 1, \dots, n$, which means $\supp(f_1 \cdots f_n)$ contains at least one atom from $\supp_S(x_i)$ -- making at least $n$ atoms in total ...". Correct. $x_i \in [x]_S$ and $x_i F \neq x_i$ (Steps 1 to 3), while $F$ is the identity on $\underline{[x]_S}_{\supp(F)}$ (Step 4); so $\supp_S(x_i) \cap \supp(F) \neq \varnothing$. The sets $\supp_S(x_i) \subseteq \supp(f_i, x_i) \setminus S$ are pairwise disjoint by Step 0. Hence $\lvert \supp(F) \rvert \geq n$.

**Step 6.** $\lvert \supp(X \xrightarrow{F} X) \rvert = \lvert \supp(F) \rvert \geq n$ for every $n$, so $\gen{\Sigma}$ is orbit-infinite by the direction ($\Rightarrow$) of Lemma 1.

**N4.** "We show that $\gen{(X \xrightarrow{f} X)^{\Aut_S(\A)}} \subseteq \gen{\Sigma}$ is already orbit-infinite." The set $(X \xrightarrow{f} X)^{\Aut_S(\A)}$ is $S$-supported, not equivariant, so $\gen{\cdot}$ and "orbit-infinite" are not literally defined for it. What is shown, and all that is needed, is that the composites of $S$-translates of $f$ have unbounded support size. Suggested wording: "We show that composites of $S$-translates of $f$, which all lie in $\gen{\Sigma}$, have unbounded support size."

Remark. The proof uses condition 2 of Definition 2 only through its consequence "$x_i f_i f_{i+1} \cdots f_n \neq x_i$ for fresh translates": the point $x$ cannot be recovered from $xf$ by fresh copies of $f$. (Loss) and (Trap) are two checkable conditions that guarantee this.

Edge cases checked: $n = 1$; $S \not\subseteq \supp(f)$; $S \supsetneq \supp(X)$; $\supp(X) \neq \varnothing$ (example E5); a pump that is both a loss and a trap; a pump where $xf \in [x]_S$.

---

## 7. Definition 6 (Morley measure)

Text: "Given any finite $S \supseteq \supp(X)$, consider the $S$-orbits $X = [x_1]_S \sqcup \cdots \sqcup [x_n]_S$; write: $\dim(X) = \max_i \dim([x_i]_S)$, $\deg(X) = \lvert \{i : \dim([x_i]_S) = \dim(X)\} \rvert$, and $\mu(X) = (\dim(X), \deg(X))$ -- none of these depends on the choice of $S$ (or $x_i$'s): for $S' \supseteq S$ only the 'generic part' $\underline{[x_i]_S}_{S'} \subseteq [x_i]_S$ keeps its rank."

Checked and correct.

- Finitely many $S$-orbits: this is what orbit-finite means for a finitely supported set, together with (F5). $X \neq \varnothing$ makes the maximum meaningful.
- Independence of the representatives $x_i$: Section 3.
- **G5(a), independence of $S$.** Let $S \subseteq S'$. Every $S'$-orbit of $X$ lies in exactly one $S$-orbit. By Fact 1 with $T = S'$, each $S$-orbit $O$ contains exactly one $S'$-orbit of rank $\dim(O)$, namely $\underline{O}_{S'}$, and all other $S'$-orbits inside $O$ have smaller rank. Therefore the maximal rank is the same for $S$ and for $S'$, and $O \mapsto \underline{O}_{S'}$ is a bijection from the $S$-orbits of maximal rank onto the $S'$-orbits of maximal rank. For two arbitrary finite $S_1, S_2 \supseteq \supp(X)$, compare both with $S_1 \cup S_2$. The text gives the first half as a hint and omits the second.
- Equivalent descriptions that involve no choice of orbits: for every finite $S \supseteq \supp(X)$, $\dim(X) = \max_{x \in X} \lvert \supp(x) \setminus S \rvert$, and $\deg(X)$ is the number of $S$-orbits of $\{x \in X : \lvert \supp(x) \setminus S \rvert = \dim(X)\}$.
- Consistency with the notation of Section 1: for $X = [x]_S$, Definition 6 gives $\dim = \lvert \supp_S(x) \rvert$ and $\deg = 1$.
- **G5(b), the maximum defining $\mu(\Sigma)$.** $\mu(X^\pi) = \mu(X)$ for every $\pi$, because the $S^\pi$-orbits of $X^\pi$ are the images of the $S$-orbits of $X$ and $\supp_{S^\pi}(x^\pi) = \supp_S(x)^\pi$. The objects of $\gen{\Sigma}$ form finitely many orbits (Section 2.2), so $\mu$ takes finitely many values on them and the maximum exists. This uses that $\Sigma$ is equivariant; Definition 6 says only "given an orbit-finite set of morphisms $\Sigma$" (N7).
- Values and order: $\dim(X) \in \N$ and $\deg(X) \in \N_{\geq 1}$. The set $\N \times \N_{\geq 1}$ with the lexicographic order, rank first, is a well-order (of type $\omega^2$), and adding the least element $(-\infty, 0)$ keeps it one. So "well-founded induction on $\mu(\Sigma)$" is legitimate.
- The convention $\mu(\varnothing) = (-\infty, 0)$ agrees with the footnote in the set-up. It is needed: in Lemma A(a), $\Gamma'$ can be empty (for example when $\Slow = \varnothing$), and "$\mu(\Gamma') < \mu(\Sigma)$" must still make sense. It also provides the base case in Section 7 of the note.
- Sanity values: $\mu(\A) = (1, 1)$; $\mu(\A \sqcup \A) = (1, 2)$; $\mu(\A^2) = \mu(\A^{(2)}) = \mu(\binom{\A}{2}) = (2, 1)$; $\mu(\A \sqcup \{\bot\}) = (1, 1)$; $\mu(\{a\} \times \A) = (1, 1)$, computed with $S = \{a\}$ (orbits $\{(a, a)\}$ of rank $0$ and $\{(a, b) : b \neq a\}$ of rank $1$); a finite set with $k$ elements has $\mu = (0, k)$. Rank $0$ means exactly: every orbit is a singleton, that is, $X$ is finite with $\supp(x) \subseteq \supp(X)$ for all $x$.
- Two properties used immediately afterwards (footnote of Section 3 beginning "Because:") also follow: $\mu(W) \leq \mu(Y)$ for $W \subseteq Y$, and $\mu(Xf) \leq \mu(X)$. For the second, take $S = \supp(f)$: $f$ maps $S$-orbits of $X$ onto $S$-orbits of $Xf$ without raising the rank, and distinct top-rank orbits of $Xf$ come from distinct orbits of $X$.

**N7.** (a) $\mu$ is overloaded: $\mu(X)$ for an object and $\mu(\Sigma)$ for a set of morphisms. $\Sigma$ is itself an orbit-finite set and has a rank and degree as a set, which is a different pair: for the orbit $\Sigma$ of the map $a \mapsto b$ on $\A$, the set $\Sigma$ has rank $2$, while $\mu(\Sigma) = \mu(\A) = (1, 1)$. Likewise "$\mu(\varnothing)$" means the empty set of morphisms, not the empty object, which is excluded. A different symbol, or one sentence, would avoid this. (b) Say "rank first" for the lexicographic order. (c) Optional: $\mu(\varnothing) = (0, 0)$ would also lie below every $(r, d)$ with $d \geq 1$ and avoids the symbol $-\infty$; this is a matter of taste.

---

## 8. Simplifications

**S1. One predicate and one lemma for "generic fixing".** Replace FR1, FR3 and FR4, the second bullet of Remark 3 and its footnote, the "one can show" of Claim 4, and the step of Claim 7 with the red footnote, by Fact 3 of Section 4.1. Definition 2 then reads:

> An endomorphism $f$ of $X$ *generically fixes* $[x]_S$ if $yf = y$ for some (equivalently, every) $y \in [x]_S$ with $\supp_S(y) \cap \supp(f) = \varnothing$. It is a *pump*, witnessed by $(x, S)$, if it generically fixes $[x]_S$, $xf \neq x$, and either $\supp_S(x) \not\subseteq \supp(xf)$ (loss) or $f$ generically fixes $[xf]_S$ (trap).

This is the same notion (Fact 3, (i) iff (ii)). FR2 is then only needed for Definition 6 and can move there.

**S2. Translate form of Definition 2.**

**Fact 4.** Let $f$ be an endomorphism of $X$, $x \in X$, $S \supseteq \supp(X)$ finite, and let $f' \in [f]_S$ be any $S$-translate of $f$ with $\supp(f') \cap \supp(f, x) \subseteq S$ (such $f'$ exist, by Fact 1 for the element $f$). Then $(f, x, S)$ is a pump iff
$$x f' = x \neq x f \quad \text{and} \quad \big( \supp_S(x) \not\subseteq \supp(xf) \ \text{ or } \ x f f' = x f \big).$$

Proof. Write $f' = f^\rho$ with $\rho \in \Aut_S(\A)$. Let $y \in X$ with $\supp_S(y) \cap \supp(f') = \varnothing$. Then $y f' = y$ iff $y^{\rho^{-1}} f = y^{\rho^{-1}}$. Also $y^{\rho^{-1}} \in [y]_S$, and $\supp_S(y^{\rho^{-1}}) = \supp_S(y)^{\rho^{-1}}$ is disjoint from $\supp(f')^{\rho^{-1}} = \supp(f)$, so $y^{\rho^{-1}} \in \underline{[y]_S}_{\supp(f)}$. By FR3, $y f' = y$ iff $f$ is the identity on $\underline{[y]_S}_{\supp(f)}$. Apply this to $y = x$ and to $y = xf$; both satisfy the freshness condition because $\supp_S(x)$ and $\supp_S(xf)$ are contained in $\supp(f, x) \setminus S$. $\square$

In this form a pump is a statement about $f$ and one independent copy of it, and Claim 4 is transparent: for independent translates, $x_i f_j = x_i$ and (trap case) $x_i f_i f_j = x_i f_i$ for all $j \neq i$. Fact 4 was also confirmed numerically (Section 9.2).

**S3. Remark 3, second bullet.** It is not used later. Two options:

- Delete the second bullet, its footnote, and FR4.
- Keep it and use it: for $\supp(X) \subseteq S \subseteq \supp(f)$ the set $\underline{[x]_S}_{\supp(f)}$ is a single $\supp(f)$-orbit, there are finitely many such $S$, and the pump conditions are invariant under $\Aut_{\supp(f)}(\A)$ acting on $x$ (first bullet). So whether a given endomorphism is a pump is a finite check, which may be worth a sentence.

**S4. One underline notation.** Define once, for every non-empty finitely supported orbit-finite $X$ and finite $T$,
$$\underline{X}_T = \{ x \in X : \lvert \supp(x) \setminus \supp(X) \rvert = \dim(X), \ (\supp(x) \setminus \supp(X)) \cap T = \varnothing \},$$
as Section 4 of the note does. By Fact 2 the notation $\underline{[x]_S}_T$ of Section 1 is the special case $X = [x]_S$. The sentence "We will extend the notation $\underline{[x]_S}_T$" then needs no justification.

**S5. Definition 6 with a canonical $S$.** Define $\dim(X) = \max_{x \in X} \lvert \supp(x) \setminus \supp(X) \rvert$ and $\deg(X)$ as the number of $\supp(X)$-orbits on which the maximum is attained, and state as a lemma that every finite $S \supseteq \supp(X)$ gives the same numbers. With S4 this lemma, FR2, and Claim 10 ("$\mu(\underline{X}_T) = \mu(X)$") are one fact with one proof (Fact 1), currently given in three places.

**S6. Proof of Claim 4.** Choose the translates symmetrically: $\pi_1 = \id, \pi_2, \dots, \pi_n \in \Aut_S(\A)$ such that the sets $(\supp(f, x) \setminus S)^{\pi_i}$ are pairwise disjoint. Then Steps 1 and 2 of Section 6 hold for all $j \neq i$, and Step 4 is Fact 3(b). Suggested text:

> Let $f_i = f^{\pi_i}$, $x_i = x^{\pi_i}$ and $F = f_1 \cdots f_n$. For $j \neq i$ the point $x_i$, and in the trap case also $x_i f_i$, is a generic relative of $x_j$, respectively $x_j f_j$, over $S$, fresh for $\supp(f_j)$; so $x_i F = x_i f_i f_{i+1} \cdots f_n$, which is $x_i f_i \neq x_i$ in the trap case, and which does not contain the lost atom $a_i \in \supp_S(x_i)$ in its support in the loss case. Each $f_j$ generically fixes $[x]_S$, hence so does $F$. As $x_i \in [x]_S$ is not fixed by $F$, $\supp(F)$ meets $\supp_S(x_i)$; these $n$ sets are pairwise disjoint.

**S7. Lemma 1.** The proof uses only that the morphisms form an equivariant set whose domains and codomains form an orbit-finite set of orbit-finite sets. Stating it in that generality costs nothing. The supremum may be taken of $\lvert \supp(f) \rvert$ alone, since $\lvert \supp(Y) \rvert$ is bounded over the orbit-finitely many objects.

---

## 9. Stress tests

### 9.1 Examples by hand

Throughout, $a, b, c, d$ are pairwise distinct atoms unless said otherwise, and $\Sigma$ is the orbit of the displayed morphism.

**E1.** $X = \A$, $f : a \mapsto b$, identity elsewhere; $\supp(f) = \{a, b\}$. With $(x, S) = (a, \varnothing)$: the generic part of $[a]_\varnothing = \A$ fresh for $\supp(f)$ is $\A \setminus \{a, b\}$ and is fixed; $af = b \neq a$; (Loss) holds as $\{a\} \not\subseteq \{b\}$; (Trap) holds too. A composite of $n$ independent translates sends $a_i \mapsto b_i$ and has support of size $2n$. The same works for the transposition $(a \; b)$, where $xf \in [x]_S$.

**E2 (trap, no loss anywhere).** $X = \A \times \{0, 1\}$, $f_a : (a, 0) \mapsto (a, 1)$, identity elsewhere. With $(x, S) = ((a, 0), \varnothing)$: generic relatives $(b, 0)$ are fixed, $xf = (a, 1) \neq x$, no loss (same support), trap (the generic relatives $(b, 1)$ of $(a, 1)$ are fixed). $\gen{\Sigma}$ consists of the identity and the maps $g_D : (b, 0) \mapsto (b, 1)$ for $b \in D$, with $D$ finite and non-empty; $\supp(g_D) = D$, so $\gen{\Sigma}$ is orbit-infinite. Every morphism preserves the first coordinate, so $\supp(xg) = \supp(x)$ always: no morphism of $\gen{\Sigma}$ satisfies (Loss) for any witness.

**E3 (condition 1 without condition 2, orbit-finite).** $X = \A \times \{0, 1\}$, $h_a : (b, i) \mapsto (b, [b = a])$, that is, the bit is set to $1$ on the column of $a$ and to $0$ elsewhere; $\supp(h_a) = \{a\}$. Then $h_a h_c = h_c$ for all atoms $a, c$, so $\gen{\Sigma} = \{\id\} \cup \{h_a : a \in \A\}$ has two orbits. With $(x, S) = ((a, 0), \varnothing)$: generic relatives $(b, 0)$, $b \neq a$, are fixed and $x h_a = (a, 1) \neq x$, so condition 1 holds. There is no loss (same support) and no trap (the generic relatives $(b, 1)$ of $(a, 1)$ are sent to $(b, 0)$). So condition 1 alone does not imply orbit-infiniteness.

**E4 (the witness needs $S \supsetneq \supp(X)$).** $X = \A^2$, and for $c \neq d$
$$f_{c,d} : \quad (c, d) \mapsto (c, c), \qquad (c, b) \mapsto (c, b) \ \text{ for } b \neq d, \qquad (a, b) \mapsto (a, a) \ \text{ for } a \neq c.$$
$\supp(f_{c,d}) = \{c, d\}$ and $\supp(X) = \varnothing$.

- Pump with $(x, S) = ((c, d), \{c\})$: $[x]_S = \{(c, b) : b \neq c\}$; its generic part fresh for $\{c, d\}$ is fixed; $xf = (c, c) \neq x$; (Loss) holds as $\supp_S(x) = \{d\} \not\subseteq \{c\}$.
- For finite non-empty $D \not\ni c$ let $f_{c,D}$ send $(c, b) \mapsto (c, c)$ for $b \in D$, fix $(c, b)$ for $b \notin D$, and send $(a, b) \mapsto (a, a)$ for $a \neq c$; let $\Delta : (a, b) \mapsto (a, a)$. Then $f_{c,D} f_{c,D'} = f_{c, D \cup D'}$, $f_{c,D} f_{c',D'} = \Delta$ for $c \neq c'$, and $\Delta g = g \Delta = \Delta$ for every morphism $g \neq \id$. So $\gen{\Sigma} = \{\id, \Delta\} \cup \{f_{c,D}\}$, with $\supp(f_{c,D}) = \{c\} \cup D$: orbit-infinite.
- No pump with $S = \varnothing$: the $\varnothing$-orbits of $X$ are the diagonal and $\A^{(2)}$. Every morphism other than $\id$ fixes the diagonal pointwise, and sends the generic elements of $\A^{(2)}$ to the diagonal. So no moved point has its generic relatives over $\varnothing$ fixed.

**E5 (object with non-empty support).** $X = \{a\} \times \A$, $f : (a, b) \mapsto (a, c)$, identity elsewhere. Pump with $(x, S) = ((a, b), \{a\})$, by loss of $b$. The translates over $S = \{a\}$ remain endomorphisms of $X$, which is where $S \supseteq \supp(X)$ is used in Claim 4.

**E6 (two-element subsets).** $X = \binom{\A}{2}$, $f : \{a, b\} \mapsto \{a, c\}$, identity elsewhere. Pump with $(x, S) = (\{a, b\}, \varnothing)$, by loss of $b$; composites of $n$ independent translates have support of size $3n$.

**E7 (no pumps).** A constant map on $\A$: no pump ($x \notin S$ has moved generic relatives, $x \in S$ gives a singleton orbit), and $\gen{\Sigma}$ consists of the identity and the constants, so it is orbit-finite. Any $\Sigma$ on finite objects of rank $0$: no pumps (Section 4.2).

**E8 (lost atom outside $\supp(f)$).** $X = \A \sqcup \A^2$, $f : (c, v) \mapsto c$ for all $v$, identity elsewhere; $\supp(f) = \{c\}$. Pump with $(x, S) = ((c, v), \varnothing)$, $v \neq c$; the lost atom $v$ is not in $\supp(f)$. So (Loss) cannot be restricted to atoms of $\supp(f)$.

### 9.2 Brute-force check in finite models

As an independent sanity check (not a proof) I ran a script on finite models of the atoms. Set-up: $X = \{0, 1\} \times \A^{\leq 2}$ (tagged tuples of length at most $2$, repetitions allowed; an equivariant set); $103$ random endomorphisms with $\lvert \supp(f) \rvert \leq 3$; all $32$ subsets $S$ of a pool of five atoms, three of which may lie in $\supp(f)$; all $114$ points $x$ with atoms in a window of seven atoms. In total $375{,}744$ triples $(f, x, S)$, of which $37{,}660$ are pumps ($6{,}836$ loss only, $4{,}724$ trap only, $26{,}100$ both), and $1{,}340$ satisfy condition 1 but not condition 2. Checked, with no failure:

- FR3, for $T \in \{\supp(f), \supp(f) \cup \{3\}, \supp(f) \cup \{3, 5\}\}$ and for the orbits of $x$ and of $xf$: in each of $2{,}254{,}464$ generic sets either all or no elements are fixed;
- Fact 4: both equivalences (condition 1 and trap), for every triple;
- Remark 3, second bullet: for every pump triple, $(f, x, S \cap \supp(f))$ is again a pump;
- FR4 in the sharp form of N6, on $37{,}915$ random instances;
- Claim 4 with $n = 3$ on $1{,}157$ sampled pump triples: $x_i F \neq x_i$, $\supp(F) \cap \supp_S(x_i) \neq \varnothing$, $\lvert \supp(F) \rvert \geq 3$, and $F$ is the identity on $\underline{[x]_S}_{\supp(F)}$.

The script is at `/private/tmp/claude-501/s/270017679149/scratchpad/ref1/check_pumps.py` (a temporary directory; it is not part of the repository).

---

## 10. Coverage

Checked and found correct:

- the action of permutations on morphisms; the formula for the support of a morphism;
- the definition of $\gen{\Sigma}$, its equivariance, and "there are only orbit-finitely many objects";
- both footnotes of the set-up;
- Lemma 1, both directions;
- the three bullets of notation, including well-definedness of $\dim([x]_S)$ and the claim that $\underline{[x]_S}_T$ is the unique $(S \cup T)$-orbit of maximal rank;
- FR1, FR2, FR3, FR4;
- Definition 2: well-formedness, non-emptiness of the generic sets, independence of choices;
- Remark 3, both bullets (the footnote only in the corrected form of N3);
- Claim 4: the choice of the $(f_i, x_i)$, the trap case, the loss case, the "one can show" step, the counting of atoms, the appeal to Lemma 1;
- Definition 6: well-definedness of $\dim$, $\deg$, $\mu$, independence of $S$, existence of the maximum, the well-order, the convention for $\varnothing$.

Not verified:

- anything in Sections 2 to 7 of the note (in particular Theorem 5 itself); I only looked at how those sections use this part, and found nothing there that relies on a false statement of this part;
- whether (Loss) is redundant at the level of categories (Section 4.3);
- the standard facts (F1) to (F6), which I took as known.
