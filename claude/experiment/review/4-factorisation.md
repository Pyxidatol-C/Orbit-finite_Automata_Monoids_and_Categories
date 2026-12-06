# Referee report 4: Section 4 ("Top morphisms"), second half

Renaming notation $x^{\vec a \mapsto \vec b}$, Claim 13, Definition 14, the remark on surjections of finite sets, Lemma C (Factorisation), the two sentences after its statement, and its proof.

- **Reviewed file:** `/Users/jingjieyang/Desktop/PAPERS/claude-monoids/claude/experiment/review/MT26-review-copy.tex`
- **Scope:** from the sentence "Which morphisms does $(-)^*$ send to identities?" to the end of the proof of Lemma C.
- **Taken as given:** Claims 9-12 and the standing assumption of Section 4 that $\Sigma$ is top and named. The particular facts from Claims 9-12 that my part uses are listed in (P5) below; I re-derived those and they look correct.

Notation in this report: $\mathbb A$ is the set of atoms, $\langle\Sigma\rangle$ the generated category, $\mathrm{supp}$ the least support, $\mathcal C$ the target category of $(-)^*$. For named objects $\{\vec a\}\times X$ and $\{\vec b\}\times Y$ I write $A=\mathrm{supp}(X)=\mathrm{supp}(\vec a)$ and $B=\mathrm{supp}(Y)=\mathrm{supp}(\vec b)$. Functions act on the right and compose in diagrammatic order, as in the notes.

---

## 0. Verdict and list of findings

**No ERROR found.** Every statement in the part is true as stated (one sentence of the proof of Lemma C needs the reading given in N6), and the proof of Lemma C is correct, including all indices and off-by-one conventions. I re-derived every step by hand; the combinatorial core of Lemma C was also confirmed by a brute-force experiment (Section 9). Confidence: high.

What I do report (details in the sections indicated):

| Label | Class | Where | Content |
|---|---|---|---|
| G1 | GAP (minor) | Claim 13, proof, "Conversely, it is easy to check ..." | The converse is not written. Carried out in Section 3.3; it needs four ingredients, one of which is item 2 of the proof of Claim 11. |
| G2 | GAP (minor) | Renaming paragraph, "for some/any $\pi$" and "In particular $x^{\vec a\mapsto\vec b}\in X^{\vec a\mapsto\vec b}=Y$" | Existence of $\pi$ and the equality $X^{\vec a\mapsto\vec b}=Y$ are not justified; both use the hypothesis "in the same orbit". One line each, Section 2. |
| G3 | GAP (minor) | Lemma C, proof, "it is either empty or generically trivial, as its morphisms are top ..." | Claim 9 gives "top in $\Sigma$"; Definition 14 needs "top in $\Delta_{X^*}$" and that the objects form a whole orbit. Both hold; argument in Section 7.5. |
| G4 | GAP (minor) | Lemma C, proof, "at most the number of morphisms in the target category", "$\Delta_{X^*}$ is equivariant", "$\bigcup_{X_1}$" | Three silent uses of the invariance $(h^\pi)^*=h^*$ / of the fact that $X^*$ depends only on the orbit of $X$. Section 7.1, 7.5, 7.6. |
| N1 | NOTE | Renaming paragraph | The hypothesis $\mathrm{supp}_X(x)\cap\mathrm{supp}(Y)=\varnothing$ is sufficient but not literally necessary for the definition as written; see S1 for a formulation for which it is exact. |
| N2 | NOTE | "more generally makes sense for any $\bullet$ ..." | Needs $\vec a,\vec b$ injective tuples of the same length; $\mathrm{supp}_{\vec a}$ is used without definition. |
| N3 | NOTE | Claim 13, proof | The tuple $\vec c$ is never introduced; "$xf=x^\pi$" is left implicit; the codomain half of "Firstly" is omitted; "first component $X$" should be "first component in the orbit of $X$". |
| N4 | NOTE | Definition 14 | Non-emptiness of $\Delta$ is implicit; "top" is redundant (it follows from the other three conditions). |
| N5 | NOTE | Remark "Note that a surjective function from a finite set $X^*$ to itself must be bijective ..." and "As above, by the surjectivity of $f_0^*$" | The remark is true but is not used anywhere in the proof (nor later in the notes); the fact that is used is cancellation of surjections. "As above" has no clear referent. |
| N6 | NOTE | Lemma C, proof, "its number of $*$-prefixes", "consider a composition ... $\in\langle\Sigma\rangle_{\le k+1}$" | The number of $*$-prefixes is a property of the word, not of the morphism. The second quoted phrase must be read as "a word with at most $k+1$ $*$-prefixes". |
| N7 | NOTE | Lemma C, proof, "Let $i_0=0$ ... finally, put $i_{m+1}=n$" | $m$ is not defined; "next smallest" should be "smallest $i>i_j$"; the case $n=-1$ is not excluded; the convention $i_{m+1}=n$ makes the last block notationally different from the others; "by the choice of $i_{j+1}$" is not the reason when $j=m$. No error results. |
| N8 | NOTE | Lemma C, proof, "Put $\Delta_{X^*}=\ldots$" and the final formula | $\Delta_{X^*}$ depends on $k$; the index $X_1$ of the union clashes with the $X_1$ of the word; it is never said explicitly that the blocks lie in $\Delta_{X_1^*}$. |
| N9 | NOTE | "By Claim 13 (applied to $\Delta$ in place of $\Sigma$)" | Fine, but one should say once that $X^*$ and $f^*$ do not depend on the ambient $\Sigma$, since Claim 13 is applied both to $\Sigma$ (proof of Lemma C) and to $\Delta$ (here and in Claim 15). |
| S1 | SIMPLIFICATION | Renaming | Define $\bullet^{\vec a\mapsto\vec b}$ as $\bullet^\pi$ for any $\pi$ with $\vec a^\pi=\vec b$ fixing $\mathrm{supp}(\bullet)\setminus\mathrm{supp}(\vec a)$ pointwise. |
| S2 | SIMPLIFICATION | Claim 13 | Drop $W$: "$F^*$ is an identity iff the two objects lie in one orbit and $(\dagger)$". |
| S3 | SIMPLIFICATION | Definition 14, Claim 13, Claim 15 | Define "generically trivial" through $(-)^*$; then the converse of Claim 13 is not needed anywhere, and the proof of Lemma C does not need Claim 13 at all. |
| S4 | SIMPLIFICATION | Remark on surjections | Delete it, or replace it by the cancellation property. |
| S5 | SIMPLIFICATION | Lemma C, statement | Put the two sentences after the statement into the lemma, in the (a)(b)(c) format of Lemmas A, B, D, and state (a) for all non-empty $\Delta\subseteq\langle\Sigma\rangle$. |
| S6 | SIMPLIFICATION | Lemma C, proof | Work with words explicitly; uniform indexing; a cleaned-up proof is in Section 8. |
| S7 | SIMPLIFICATION | Lemma C | Isolate the purely combinatorial statement: a functor to a finite category all of whose morphisms are epimorphisms. |

---

## 1. Preliminary facts (all verified; used below)

**(P1) Bookkeeping for named objects.** Let $O=\{\vec a\}\times X$ and $P=\{\vec b\}\times Y$ be named, and let $F=\{\vec a\mapsto\vec b\}\times f$ be a morphism $O\to P$. Then

- $\mathrm{supp}(O)=\mathrm{supp}(X)$, $\mathrm{supp}_O((\vec a,x))=\mathrm{supp}_X(x)$ and $\dim O=\dim X$, hence $\underline{O}_T=\{\vec a\}\times\underline{X}_T$ for every finite $T$;
- $\mathrm{supp}(O\xrightarrow{F}P)=\mathrm{supp}(X,f,Y)$, because the graph of $F$ determines, and is determined by, $\vec a$, $\vec b$ and the graph of $f$ (equivariantly).

Consequently $F^*$ is given by
$$[(O,(\vec a,x),\vec c)]_\varnothing\;\mapsto\;[(P,(\vec b,xf),\vec c)]_\varnothing\qquad\text{for }x\in\underline X_{\mathrm{supp}(X,f,Y)}\text{ and }\vec c\text{ listing }\mathrm{supp}_X(x).$$
This is the form used in the proof of Claim 13 and in $(\dagger)$; the text uses these identifications silently. They are correct.

**(P2) $O^*$ depends exactly on the orbit of $O$.** For every $\pi$, $(O^\pi)^*=O^*$: indeed $\underline{O^\pi}_\varnothing=(\underline O_\varnothing)^\pi$ and $\mathrm{supp}_{O^\pi}(o^\pi)=\mathrm{supp}_O(o)^\pi$, so the generating triples of $(O^\pi)^*$ are the $\pi$-translates of those of $O^*$. Conversely, $O^*\neq\varnothing$ and every element of $O^*$ is an orbit of triples whose first components range over $[O]_\varnothing$; so $O^*\cap W^*\neq\varnothing$ implies $O\in[W]_\varnothing$. Hence the sets $O^*$, for $O$ an object of $\langle\Sigma\rangle$, are non-empty, pairwise equal or disjoint, and there is exactly one for each orbit of objects. In particular $\mathcal C$ has finitely many objects, each a finite set, and therefore finitely many morphisms.

**(P3) Cancellation.** If $e$ is a surjection then $eg=eg'$ implies $g=g'$. (If $y=ue$ then $yg=ueg=ueg'=yg'$.) This also holds when $g,g'$ are compared as morphisms of $\mathcal C$, i.e. together with their codomains.

**(P4) Standard facts about nominal sets that I use.**
1. If $\pi,\pi'$ agree on $\mathrm{supp}(x)$ then $x^\pi=x^{\pi'}$; and $\mathrm{supp}(x^\pi)=\mathrm{supp}(x)^\pi$.
2. Every bijection between two finite sets of atoms extends to a (finitary) permutation of $\mathbb A$.
3. The support of a tuple is the union of the supports of its entries; for $X\neq\varnothing$, $\mathrm{supp}(\{\vec a\}\times X)=\mathrm{supp}(\vec a)\cup\mathrm{supp}(X)$.
4. Orbit-finite sets (over equality atoms) are closed under finite products, finite unions, equivariant subsets and equivariant images.
5. A non-empty equivariant subset of a single orbit is the whole orbit.

**(P5) What I use from Claims 9-12.**
- Claim 9: every morphism of $\langle\Sigma\rangle$ is top in $\Sigma$.
- Claim 11: $f^*$ is a well-defined surjection $X^*\to Y^*$; more precisely, from its proof, item 1 (the value does not depend on the representative) and item 2 (every element of $X^*$ has a representative $(X,x,\vec c)$ with $x\in\underline X_{\mathrm{supp}(X\xrightarrow{f}Y)}$).
- Claim 12: functoriality, $(\mathrm{id}_X)^*=\mathrm{id}_{X^*}$, and the invariance $((X\xrightarrow{f}Y)^\pi)^*=(X\xrightarrow{f}Y)^*$.
- Claim 10 only through $\underline X_T\neq\varnothing$ (and in N4).

One thing Claim 12 does not say explicitly but Lemma C needs: that $\mathcal C$ has finitely many morphisms. This follows from (P2); see G4.

---

## 2. The renaming notation $x^{\vec a\mapsto\vec b}$

Text: "For named objects $\{\vec a\}\times X$, $\{\vec b\}\times Y$ in the same orbit and $x\in X$ with $\mathrm{supp}_X(x)\cap\mathrm{supp}(Y)=\varnothing$, by $x^{\vec a\mapsto\vec b}$ we mean $x^\pi$ for some/any $\pi\in\mathrm{Aut}(\mathbb A)$ that maps $\mathrm{supp}(X)\to\mathrm{supp}(Y);\vec a\mapsto\vec b$ but fixes $\mathbb A\setminus\mathrm{supp}(X,Y)$ ..."

Call $\pi$ *admissible* if $\vec a^\pi=\vec b$ and $\pi$ fixes $\mathbb A\setminus(A\cup B)$ pointwise.

**2.1 Existence (G2, first half).** The text says "some/any" but does not say that an admissible $\pi$ exists. It does: the objects are in one orbit, so there is $\rho$ with $\vec a^\rho=\vec b$ and $X^\rho=Y$; in particular $\vec a,\vec b$ are injective tuples of the same length, so $|B\setminus A|=|A\setminus B|$. An admissible $\pi$ is the union of $a_i\mapsto b_i$, an arbitrary bijection $B\setminus A\to A\setminus B$, and the identity on $\mathbb A\setminus(A\cup B)$. There are exactly $|B\setminus A|!$ admissible permutations.

**2.2 Independence of the choice. Correct.** All admissible $\pi$ agree on $A\cup(\mathbb A\setminus(A\cup B))=\mathbb A\setminus(B\setminus A)$, and $x^\pi$ depends only on $\pi$ restricted to $\mathrm{supp}(x)$ (P4.1). Now $\mathrm{supp}(x)\cap(B\setminus A)=\mathrm{supp}_X(x)\cap\mathrm{supp}(Y)$. So under the stated hypothesis $x^\pi$ does not depend on $\pi$, exactly as the parenthesis "(the choice of $\pi$ does not matter, as such $\pi$ are determined on $\mathrm{supp}(x)\subseteq\mathrm{supp}(X)\cup(\mathbb A\setminus\mathrm{supp}(X,Y))$)" says.

**2.3 Is the hypothesis exact? (N1)** It is sufficient, and it is exactly the condition under which all admissible $\pi$ agree on $\mathrm{supp}(x)$, except when $|B\setminus A|=1$: then the admissible $\pi$ is unique and $x^\pi$ is "well defined" for every $x$. (Example: $\vec a=(1,2)$, $\vec b=(1,3)$, $\pi=(2\;3)$.) Also $x^\pi$ can be independent of $\pi$ by symmetry of $x$: $\vec a=(1,2)$, $\vec b=(3,4)$, $x=((1,2),\{3,4\})$ gives $x^\pi=((3,4),\{1,2\})$ for both admissible $\pi$. A genuine failure outside the hypothesis: $\vec a=(1,2)$, $\vec b=(3,4)$, $x=(1,2,3)$ gives $(3,4,1)$ or $(3,4,2)$. None of this matters for the notes: every use of the notation that I saw ($(\dagger)$, Claims 16, 18, 19, 20) is inside the hypothesis. With the formulation of S1 the hypothesis becomes exact.

**2.4 The "more general" version (N2). Correct, with two tacit assumptions.** Text: "the notation $\bullet^{\vec a\mapsto\vec b}$ more generally makes sense for any $\bullet$ satisfying $\mathrm{supp}_{\vec a}(\bullet)\subseteq\mathbb A\setminus\mathrm{supp}(\vec b)$."
- $\mathrm{supp}_{\vec a}(\bullet)$ must mean $\mathrm{supp}(\bullet)\setminus\mathrm{supp}(\vec a)$; this extension of $\mathrm{supp}_S$ to a tuple in the subscript is not stated (the text only declares $\mathrm{supp}_X(x)=\mathrm{supp}_{\mathrm{supp}(X)}(x)$).
- $\vec a,\vec b$ must be tuples of pairwise distinct atoms of the same length (otherwise no admissible $\pi$ exists). In the surrounding context this holds because they name objects in one orbit; in the "more general" sentence it should be said.
With these, the argument of 2.1-2.2 goes through verbatim with $A=\mathrm{supp}(\vec a)$, $B=\mathrm{supp}(\vec b)$: the condition says $\mathrm{supp}(\bullet)\cap(B\setminus A)=\varnothing$. It specialises to the first version for $\bullet=x\in X$. Useful instances: $\vec a^{\vec a\mapsto\vec b}=\vec b$, $(\vec a,x)^{\vec a\mapsto\vec b}=(\vec b,x^{\vec a\mapsto\vec b})$.

**2.5 "In particular $x^{\vec a\mapsto\vec b}\in X^{\vec a\mapsto\vec b}=Y$" (G2, second half). True, but it does not follow from the "more general" remark alone.** $X^{\vec a\mapsto\vec b}$ is defined because $\mathrm{supp}_{\vec a}(X)=\varnothing$. The equality with $Y$ is where "in the same orbit" is used: take $\rho$ with $\vec a^\rho=\vec b$ and $X^\rho=Y$; an admissible $\pi$ agrees with $\rho$ on $\mathrm{supp}(\vec a)=\mathrm{supp}(X)$, so $X^\pi=X^\rho=Y$. Then $x^\pi\in X^\pi=Y$. (For two named objects that are not in one orbit but have names of equal length, $x^{\vec a\mapsto\vec b}$ is still defined but need not lie in $Y$.)

**2.6 Properties of the renaming used later; all verified.** Let $x\in X$ with $\mathrm{supp}_X(x)\cap B=\varnothing$ and $x'=x^{\vec a\mapsto\vec b}$.
- (R1) $\mathrm{supp}_Y(x')=\mathrm{supp}_X(x)$. (Because $\mathrm{supp}(x')=\mathrm{supp}(x)^\pi$, $A^\pi=B$, and $\pi$ fixes $\mathrm{supp}_X(x)\subseteq\mathbb A\setminus(A\cup B)$ pointwise.)
- (R2) $(x')^{\vec b\mapsto\vec a}$ is defined and equals $x$. (By (R1), $\mathrm{supp}_Y(x')\cap A=\varnothing$; and $\pi^{-1}$ is admissible for $\vec b\mapsto\vec a$.)
- (R3) For finite $T\supseteq A\cup B$, $x\mapsto x^{\vec a\mapsto\vec b}$ is a bijection $\underline X_T\to\underline Y_T$. (By (R1), (R2), and $\dim X=\dim Y$; moreover $T^\pi=T$ for admissible $\pi$.)
- (R4) $x^{\vec a\mapsto\vec a}=x$ (the only admissible $\pi$ is the identity).
- (R5) $(x^{\vec a\mapsto\vec b})^\sigma=(x^\sigma)^{\vec a^\sigma\mapsto\vec b^\sigma}$; so $x\mapsto x^{\vec a\mapsto\vec b}$ is supported by $A\cup B$.
- (R6) **Any** $\pi$ with $\vec a^\pi=\vec b$ that fixes $\mathrm{supp}_X(x)$ pointwise satisfies $x^\pi=x^{\vec a\mapsto\vec b}$, whether or not it fixes the other atoms outside $A\cup B$. (It agrees with an admissible permutation on $A\cup\mathrm{supp}_X(x)\supseteq\mathrm{supp}(x)$.) This is exactly the step used at the end of the forward direction of Claim 13.
- (R7) If $\{\vec c\}\times Z$ is a third named object in the orbit and $\mathrm{supp}_X(x)$ avoids $\mathrm{supp}(Y)\cup\mathrm{supp}(Z)$, then $(x^{\vec a\mapsto\vec b})^{\vec b\mapsto\vec c}=x^{\vec a\mapsto\vec c}$ (by (R6)).

---

## 3. Claim 13

Statement: "Let $W$ be an object of $\langle\Sigma\rangle$ and let $(\{\vec a\}\times X\xrightarrow{\{\vec a\mapsto\vec b\}\times f}\{\vec b\}\times Y)\in\langle\Sigma\rangle$. Then $(\{\vec a\mapsto\vec b\}\times f)^*=\mathrm{id}_{W^*}$ if and only if $\{\vec a\}\times X,\{\vec b\}\times Y\in[W]_\varnothing$ and $\forall x\in\underline X_{\mathrm{supp}(X,f,Y)}:\ xf=x^{\vec a\mapsto\vec b}$ $(\dagger)$."

Write $O=\{\vec a\}\times X$, $P=\{\vec b\}\times Y$, $F=\{\vec a\mapsto\vec b\}\times f$.

**3.1 The statement is well formed and true.** The equation $F^*=\mathrm{id}_{W^*}$ is an equation between morphisms of $\mathcal C$, so it includes $O^*=W^*=P^*$. On the right-hand side, $(\dagger)$ makes sense once the first conjunct holds (same orbit), and for $x\in\underline X_{\mathrm{supp}(X,f,Y)}$ the hypothesis $\mathrm{supp}_X(x)\cap\mathrm{supp}(Y)=\varnothing$ of the renaming notation holds. Both directions are correct (3.2, 3.3).

**3.2 Forward direction. Correct; three small imprecisions (N3).**

- "Firstly, $(\{\vec a\}\times X)^*=W^*$ implies $\{\vec a\}\times X\in[W]_\varnothing$ (the elements of $X^*$ are orbits of triples with first component $X$, and $X^*\neq\varnothing$)." Correct by (P2); "with first component $X$" should read "with first component in the orbit of $X$". The same argument is needed for the codomain, $(\{\vec b\}\times Y)^*=W^*$, which the text does not mention.
- "Secondly, ... $[(\{\vec b\}\times Y,(\vec b,xf),\vec c)]_\varnothing=[(\{\vec a\}\times X,(\vec a,x),\vec c)]_\varnothing$ for $x\in\underline X_{\mathrm{supp}(X,f,Y)}$". **The tuple $\vec c$ is never introduced.** It must be an enumeration of $\mathrm{supp}_X(x)$ (the tuple called $\vec a$ in the definitions of $X^*$ and $f^*$, renamed because $\vec a$ now names the object). With this reading the displayed equation is exactly "$F^*$ fixes the class of $(O,(\vec a,x),\vec c)$", by (P1). For $r=0$, $\vec c$ is the empty tuple and everything still works. The use of $\vec c$ is correct and essential: the same listing appears on both sides (by the definition of $f^*$), and this is what forces $\pi$ to fix $\mathrm{supp}_X(x)$ pointwise and not only setwise. (Without it the swap on $\mathbb A^{(2)}$ would be sent to an identity while violating $(\dagger)$.)
- "so any $\pi\in\mathrm{Aut}(\mathbb A)$ taking the second triple to the first must map $\mathrm{supp}(X)\to\mathrm{supp}(Y);\vec a\mapsto\vec b$ and fix $\mathrm{supp}_X(x)$. But $x^\pi=x^{\pi'}$ if $\pi'$ additionally fixes every atom outside $\mathrm{supp}(X,Y)$." Valid. Spelled out: comparing components, $\vec a^\pi=\vec b$, $(\vec a,x)^\pi=(\vec b,xf)$, hence $x^\pi=xf$ (this equation is the point and is left implicit), and $\vec c^\pi=\vec c$, hence $\pi$ fixes $\mathrm{supp}_X(x)$ pointwise. An admissible $\pi'$ exists (2.1) and fixes $\mathrm{supp}_X(x)$ pointwise because $x\in\underline X_{\mathrm{supp}(X,f,Y)}$ gives $\mathrm{supp}_X(x)\cap(A\cup B)=\varnothing$. So $\pi$ and $\pi'$ agree on $A\cup\mathrm{supp}_X(x)\supseteq\mathrm{supp}(x)$, and $xf=x^\pi=x^{\pi'}=x^{\vec a\mapsto\vec b}$. This is (R6). The word "additionally" is slightly misleading: $\pi'$ is a different permutation, which maps $\vec a\mapsto\vec b$ and fixes $\mathbb A\setminus(A\cup B)$; that it fixes $\mathrm{supp}_X(x)$ is then automatic.

**3.3 Converse (G1). Carried out; correct.** Assume $O,P\in[W]_\varnothing$ and $(\dagger)$.

1. By (P2), $O^*=W^*=P^*$, so $F^*$ is a map $W^*\to W^*$.
2. Let $e\in W^*=O^*$. By item 2 of the proof of Claim 11, $e=[(O,(\vec a,x),\vec c)]_\varnothing$ for some $x\in\underline X_{\mathrm{supp}(X,f,Y)}$ and some $\vec c$ listing $\mathrm{supp}_X(x)$. By the definition of $F^*$ and (P1), $eF^*=[(P,(\vec b,xf),\vec c)]_\varnothing$.
3. Let $\pi'$ be admissible. Then $\vec a^{\pi'}=\vec b$ and $X^{\pi'}=Y$ (2.5), so $O^{\pi'}=P$; $x^{\pi'}=x^{\vec a\mapsto\vec b}=xf$ by $(\dagger)$; and $\vec c^{\pi'}=\vec c$ because $\mathrm{supp}(\vec c)=\mathrm{supp}_X(x)$ is disjoint from $\mathrm{supp}(X,f,Y)\supseteq A\cup B$.
4. Hence $(O,(\vec a,x),\vec c)^{\pi'}=(P,(\vec b,xf),\vec c)$, i.e. $eF^*=e$. So $F^*=\mathrm{id}_{W^*}$.

The ingredients are: (P2); $X^{\vec a\mapsto\vec b}=Y$ (which again uses "same orbit"); $\vec c^{\pi'}=\vec c$ (which uses that $x$ is fresh for $\mathrm{supp}(Y)$, not only for $\mathrm{supp}(X)$); and Claim 11, item 2 (without it one only gets that $F^*$ fixes the classes that have a fresh representative). It is "easy", but it is not shorter than the forward direction, and S3 below shows that it is not needed at all.

**3.4 Remarks.**
- $W$ is redundant (S2): if $F^*=\mathrm{id}_{W^*}$ then $W\in[O]_\varnothing$, and conversely the right-hand side determines $W$ up to its orbit.
- $\Sigma$ plays no role: the claim is about one top morphism between named objects.
- Sanity checks: see Section 9, Examples 1-4.

---

## 4. Definition 14 and the sentence after it

Text: "An equivariant orbit-finite set $\Delta$ of morphisms is *generically trivial* if it is top and named, the objects of $\langle\Delta\rangle$ form a single orbit $[\{\vec s\}\times Z]_\varnothing$, and every generator in $\Delta$ satisfies $(\dagger)$." Then: "By Claim 13 (applied to $\Delta$ in place of $\Sigma$), the last condition says that $(-)^*$ sends every generator in $\Delta$ to the identity on $(\{\vec s\}\times Z)^*$."

**4.1 Correct.** Since $\Delta$ is top and named, Section 4 applies to $\Delta$ in place of $\Sigma$, so $(-)^*$ is defined on $\langle\Delta\rangle$ and Claim 13 applies with $W=\{\vec s\}\times Z$. For a generator, the first conjunct of the right-hand side of Claim 13 holds by the single-orbit condition, so the equivalence reduces to "$(\dagger)$ iff $F^*=\mathrm{id}_{W^*}$". This uses both directions of Claim 13. The condition $(\dagger)$ is well formed here because domain and codomain are in one orbit.

**4.2 (N9)** $X^*$ and $f^*$ are defined from the object $X$ and the morphism $(X,f,Y)$ alone; so for $\Delta\subseteq\langle\Sigma\rangle$ the functor $(-)^*$ of $\Delta$ is the restriction of that of $\Sigma$. This is used implicitly, because Claim 13 is applied to $\Sigma$ in the proof of Lemma C and to $\Delta$ here and in Claim 15. Worth one sentence.

**4.3 (N4) Non-emptiness.** "The objects of $\langle\Delta\rangle$ form a single orbit" forces $\Delta\neq\varnothing$; the proof of Lemma C accordingly says "either empty or generically trivial". Suggest writing "non-empty" in the definition. "Form a single orbit" can be read as "are contained in" or "are exactly"; for equivariant non-empty $\Delta$ these coincide (P4.5).

**4.4 (N4) "Top" is redundant in Definition 14.** Let $\Delta\neq\varnothing$ be equivariant, with named objects forming one orbit, and let every generator satisfy $(\dagger)$. Take a generator $F=\{\vec a\mapsto\vec b\}\times f$, put $T=\mathrm{supp}(X,f,Y)$, and let $\pi'$ be admissible. By $(\dagger)$ and (R3), $(\underline X_T)f=(\underline X_T)^{\pi'}=\underline Y_T$, and $\mu(\underline Y_T)=\mu(Y)$ by Claim 10 (whose proof does not use topness). So $\mu(Xf)\ge\mu(Y)$, hence $\mu(Xf)=\mu(Y)=\mu(\Delta)$ (all objects are in one orbit, so they all have measure $\mu(\Delta)$). So $\Delta$ is top. Keeping "top" in the definition is harmless and makes "Section 4 applies to $\Delta$" immediate; I only note that nothing has to be checked for it.

**4.5 Is a generically trivial $\Delta\subseteq\langle\Sigma\rangle$ automatically top relative to itself?** By Definition 14 it is top by definition, and "top" there can only mean top in the sense of Section 3 relative to $\Delta$ itself, i.e. $\mu(Xf)=\mu(\Delta)$ for every generator $(X\xrightarrow{f}Y)\in\Delta$. The real question is whether this has to be checked when one wants to show that some $\Delta\subseteq\langle\Sigma\rangle$ is generically trivial (proof of Lemma C). The answer is that it is automatic, for two independent reasons: by 4.4, and by the following fact, which is the one the text has in mind.

> **(T)** Let $\Sigma$ be top and named. Every non-empty equivariant orbit-finite $\Delta\subseteq\langle\Sigma\rangle$ is top (relative to itself) and named, and $\mu(\Delta)=\mu(\Sigma)$.

Proof: the objects of $\langle\Delta\rangle$ are objects of $\langle\Sigma\rangle$, hence named, and of measure $\mu(\Sigma)$ (every object of $\langle\Sigma\rangle$ is the domain or codomain of a generator, and $\Sigma$ is top). There is at least one, so $\mu(\Delta)=\mu(\Sigma)$. Every $h\in\Delta$ is a morphism of $\langle\Sigma\rangle$, so it is top in $\Sigma$ by Claim 9: its image has measure $\mu(\Sigma)=\mu(\Delta)$. This is the same remark as the one made in Section 3 for $\Sigma_{\mathrm{top}}$ ("in $\Sigma$ and hence in $\Sigma_{\mathrm{top}}$, as $\mu(\Sigma_{\mathrm{top}})=\mu(\Sigma)$").

---

## 5. The remark on surjections of finite sets (N5, S4)

Text: "Note that a surjective function from a finite set $X^*$ to itself must be bijective, and if it is an idempotent then it must be the identity."

Both assertions are true. **Neither is used**: not in the proof of Lemma C, and (as far as I can see) nowhere else in the notes. The proof of Lemma C uses only the cancellation property (P3) of the surjection $f_0^*$. The remark would be the right one if Lemma C were derived from Simon's Factorisation Forest Theorem as a black box (there the idempotent nodes of the forest have a common idempotent value, which, being an idempotent surjection of a finite set, is an identity). The proof actually given is the elementary prefix argument, which never meets an idempotent.

Consequently "As above, by the surjectivity of $f_0^*$" (proof of Lemma C) has no clear referent: if it points to this remark, the remark does not contain the property that is used, and nothing else above states it. Suggest replacing the remark by: "A surjection $e$ can be cancelled: $eg=eg'$ implies $g=g'$." (The second assertion of the remark is in fact a special case of cancellation, with no finiteness needed: $ee=e=e\,\mathrm{id}$ gives $e=\mathrm{id}$.)

Note that the side matters. Surjections cannot be cancelled on the other side, so the argument works with prefixes and would fail with suffixes: for the swap $s$ of $\mathbb A^{(2)}$ and the quotient $q:\mathbb A^{(2)}\to\binom{\mathbb A}{2}$ (Example 5), $s^*q^*=q^*$ although $s^*\neq\mathrm{id}$. The text has the side right ("pre-composing these $*$-prefixes with the surjection").

---

## 6. Lemma C: statement and the two sentences after it

Statement: "Let $\Sigma$ be top and named. If $\langle\Delta\rangle$ is orbit-finite for every generically trivial $\Delta\subseteq\langle\Sigma\rangle$, then $\langle\Sigma\rangle$ is orbit-finite." **True** (Sections 7, 8).

"Every generically trivial $\Delta\subseteq\langle\Sigma\rangle$ has $\mu(\Delta)=\mu(\Sigma)$, as every object of $\langle\Sigma\rangle$ has measure $\mu(\Sigma)$" **Correct**: this is part of (T); it uses $\Delta\neq\varnothing$ and that $\Sigma$ is top. It holds for every non-empty $\Delta\subseteq\langle\Sigma\rangle$, and in that generality it is what the proof of Lemma C needs (G3).

"and it is pumpless if $\Sigma$ is, as $\langle\Delta\rangle\subseteq\langle\Sigma\rangle$." **Correct**: being a pump is a property of the endomorphism $(X,f,X)$ alone, and the morphisms of $\langle\Delta\rangle$ (identities of objects of $\langle\Delta\rangle$ and composites of members of $\Delta$) are morphisms of $\langle\Sigma\rangle$.

Side remark, not needed for anything: generically trivial subsets of $\langle\Sigma\rangle$ always exist (the orbit of an identity morphism is one), so the hypothesis of the lemma is never vacuous.

---

## 7. Lemma C: the proof, step by step

**7.1 "its number of $*$-prefixes is the size of $\{X_0^*\xrightarrow{(f_0\cdots f_i)^*}X_{i+1}^*:0\le i\le n\}$, which is at most the number of morphisms in the target category of $(-)^*$ (and zero if, and only if $n=-1$)."**

- Correct. The equality $(f_0\cdots f_i)^*=f_0^*\cdots f_i^*$ is Claim 12.
- **(N6) It is a property of the word $(f_0,\dots,f_n)$, not of the morphism $f_0\cdots f_n$.** Example 5: the morphism $\mathrm{id}_{O_2}$ is the value of the empty word (0 $*$-prefixes) and of the word $(s,s)$ (2 $*$-prefixes). If $\Sigma$ contains an identity generator $e$, the word $(e)$ has one $*$-prefix while its value lies in $\langle\Sigma\rangle_{\le 0}$. The red footnote ("distinguish between a free $\Sigma^*$ and an evaluated $\langle\Sigma\rangle$") is right, and I recommend doing it (Section 8).
- **(G4) Finiteness.** That the target category has finitely many morphisms is not stated in Claim 12. It follows from (P2): one object $X^*$ per orbit of objects of $\langle\Sigma\rangle$, each a finite set.

**7.2 "the collection of morphisms $\langle\Sigma\rangle_{\le k}\subseteq\langle\Sigma\rangle$ that admit some (de)composition with $\le k$ $*$-prefixes ... we have $\langle\Sigma\rangle_{\le K}=\langle\Sigma\rangle$ for some $K$."**

Correct, with $K$ the number of morphisms of $\mathcal C$ (every word has at most $K$ $*$-prefixes, and every morphism of $\langle\Sigma\rangle$ is the value of a word, the identities being the values of the empty words). The existential definition ("admit some") is the right one given N6. Two properties are used later without being stated:
- monotonicity: $\langle\Sigma\rangle_{\le0}\subseteq\langle\Sigma\rangle_{\le k}\subseteq\langle\Sigma\rangle_{\le k+1}$;
- **(G4)** $\langle\Sigma\rangle_{\le k}$ is equivariant: if $(f_0,\dots,f_n)$ has at most $k$ $*$-prefixes then so has $(f_0^\pi,\dots,f_n^\pi)$, by the "Moreover" part of Claim 12. Without equivariance "orbit-finite" would not even be meaningful for this set.

**7.3 Base case: "$\langle\Sigma\rangle_{\le 0}$ consists only of the orbit-finitely many identities."** Correct (a word has no $*$-prefix iff it is empty; the objects of $\langle\Sigma\rangle$ are orbit-finitely many).

**7.4 The inductive step.**

"Now consider a composition $(X_0\xrightarrow{f_0\cdots f_n}X_{n+1})\in\langle\Sigma\rangle_{\le k+1}$." **(N6)** Must be read as: a word with at most $k+1$ $*$-prefixes. An arbitrary decomposition of a morphism of $\langle\Sigma\rangle_{\le k+1}$ may have more, and for such a decomposition the claims that follow are false: take $k=0$ in Example 5: $\mathrm{id}_{O_2}\in\langle\Sigma\rangle_{\le 0}\subseteq\langle\Sigma\rangle_{\le 1}$ is the value of the word $(s,s)$, which has two $*$-prefixes; for it $m=0$, and the tail $(s)$ has one $*$-prefix, not at most $k=0$. So the wording should be fixed, although the intended meaning is clear from the definition of $\langle\Sigma\rangle_{\le k}$. Also the case $n=-1$ should be set aside here (it is covered by the summand $\langle\Sigma\rangle_{\le 0}$ of the final formula), since "$i_0=0$" presupposes that $f_0$ exists.

"Let $i_0=0$ and define $i_{j+1}$ to be the next smallest $i$ such that $(X_0^*\xrightarrow{f_0^*}X_1^*)=(X_0^*\xrightarrow{f_0^*\cdots f_{i_j}^*f_{i_j+1}^*\cdots f_i^*}X_{i+1}^*)$; finally, put $i_{m+1}=n$." **(N7)** Meaning: $0=i_0<i_1<\dots<i_m\le n$ are all the indices $i$ with $(f_0\cdots f_i)^*=f_0^*$ (as morphisms of $\mathcal C$, so in particular $X_{i+1}^*=X_1^*$, i.e. $X_{i+1}\in[X_1]_\varnothing$). "Next smallest $i$" must mean "smallest $i>i_j$" (for $i=i_j$ the displayed equation holds trivially). $m$ is not introduced; it is the number of returns after the first letter, and $m=0$ is possible. With $i_{m+1}=n$ one can have $i_{m+1}=i_m$ (when the last prefix is a return); this is harmless. I checked all the index ranges that follow against this reading; they are consistent:

- "for $j=0,\dots,m-1$ the split $X_{i_j+1}^*\xrightarrow{f_{i_j+1}^*\cdots f_{i_{j+1}}^*}X_{i_{j+1}+1}^*$ must be the identity on $X_1^*$." Correct: $f_0^*\cdots f_{i_j}^*=f_0^*$ and $f_0^*\cdots f_{i_{j+1}}^*=f_0^*$, so $f_0^*\cdot g=f_0^*=f_0^*\cdot\mathrm{id}_{X_1^*}$ for $g=f_{i_j+1}^*\cdots f_{i_{j+1}}^*$, and $g=\mathrm{id}_{X_1^*}$ by (P3). The only fact used is that the surjection $f_0^*$ can be cancelled; bijectivity and idempotents play no role (N5). Domain and codomain are right: $X_{i_j+1}^*=X_{i_{j+1}+1}^*=X_1^*$. The range $j\le m-1$ is right: for $j=m$ the block ends at $n$, which need not be a return.

- "the composition $X_{i_j+1}\xrightarrow{f_{i_j+1}\cdots f_{i_{j+1}-1}}X_{i_{j+1}}$ for $j=0,\dots,m-1$ (respectively, the composition $X_{i_m+1}\xrightarrow{f_{i_m+1}\cdots f_{i_{m+1}}}X_{i_{m+1}+1}$ for $j=m$) has no more than $k$ $*$-prefixes". Correct. For $j<m$ the word is $u=(f_{i_j+1},\dots,f_{i_{j+1}-1})$, possibly empty; its $*$-prefixes are $q_i=(f_{i_j+1}\cdots f_i)^*$ for $i_j<i<i_{j+1}$, and $(f_0\cdots f_{i_j})^*q_i=(f_0\cdots f_i)^*$. The map $q\mapsto(f_0\cdots f_{i_j})^*q$ is injective by (P3), and its values $(f_0\cdots f_i)^*$, $i_j<i<i_{j+1}$, are $*$-prefixes of the whole word different from $f_0^*$, because no index strictly between $i_j$ and $i_{j+1}$ is a return. Since $f_0^*$ itself is a $*$-prefix of the whole word ($i=0$), at most $(k+1)-1=k$ values remain. For $j=m$ the word is $(f_{i_m+1},\dots,f_n)$ and the same argument works with the range $i_m<i\le n$; here the reason is that $i_m$ is the last return, not "the choice of $i_{j+1}$" (N7), since $i_{m+1}=n$ was not chosen that way. Codomains: $X_{i_{j+1}}$ for $j<m$ and $X_{n+1}$ for $j=m$; both right.

- Off-by-one conventions: for $j<m$ the block $f_{i_j+1}\cdots f_{i_{j+1}}$ is split as (word with at most $k$ $*$-prefixes) followed by (the single generator $f_{i_{j+1}}$); so it lies in $\langle\Sigma\rangle_{\le k}\Sigma$, with the generator on the right, matching the definition of $\Delta_{X^*}$. The last block $f_{i_m+1}\cdots f_n$ goes entirely into the factor $\langle\Sigma\rangle_{\le k}$. The first letter $f_0$ is the factor $\Sigma$. The letters are used exactly once: $1+(i_m-i_0)+(n-i_m)=n+1$.

**7.5 "Put $\Delta_{X^*}=\{(Y\xrightarrow{h}Z)\in\langle\Sigma\rangle_{\le k}\Sigma:(Y^*\xrightarrow{h^*}Z^*)=(X^*\xrightarrow{\mathrm{id}_{X^*}}X^*)\}$. Because $\langle\Sigma\rangle_{\le k}$ is orbit-finite by the induction on $k$, we see that $\Delta_{X^*}$ is equivariant and orbit-finite; by Claims 9 and 13 it is either empty or generically trivial, as its morphisms are top, go between named objects in the orbit of $X$, and satisfy $(\dagger)$."**

All correct. Details:

- *Equivariant and orbit-finite.* $\langle\Sigma\rangle_{\le k}\Sigma$ is the image of the set of composable pairs in $\langle\Sigma\rangle_{\le k}\times\Sigma$ under composition; the set of composable pairs is an equivariant subset of an orbit-finite set and composition is equivariant, so the image is equivariant and orbit-finite (P4.4). $\Delta_{X^*}$ is the subset cut out by the condition $h^*=\mathrm{id}_{X^*}$, which is invariant by Claim 12. **(G4)** Equivariance does not come from "orbit-finite by the induction", as the sentence suggests, but from the equivariance of $\langle\Sigma\rangle_{\le k}$ (7.2) and the invariance of $(-)^*$.
- *Contained in $\langle\Sigma\rangle$.* Yes, so the hypothesis of the lemma applies to it.
- *Named.* Its objects are objects of $\langle\Sigma\rangle$.
- *Single orbit.* By Claim 13 (forward direction, with $W=X$) the domain and codomain of each $h\in\Delta_{X^*}$ lie in $[X]_\varnothing$. **(G3)** Definition 14 wants the objects to form an orbit; they do, by (P4.5), if $\Delta_{X^*}\neq\varnothing$.
- *Top.* **(G3)** Claim 9 gives that each $h$ is top in $\Sigma$. What Definition 14 requires is top in $\Delta_{X^*}$. This is (T) of 4.5: $\mu(\Delta_{X^*})=\mu(\Sigma)$ because $\Delta_{X^*}\neq\varnothing$ and all objects of $\langle\Sigma\rangle$ have measure $\mu(\Sigma)$. (The sentence after the statement of Lemma C gives $\mu(\Delta)=\mu(\Sigma)$ only for $\Delta$ already known to be generically trivial, so quoting it here would be circular; the same argument works for every non-empty $\Delta\subseteq\langle\Sigma\rangle$.)
- *$(\dagger)$.* By Claim 13, forward direction.
- **(N8)** $\Delta_{X^*}$ depends on $k$ (a different set at each level of the induction); suggest $\Delta^{(k)}_{X^*}$. It depends on $X$ only through $X^*$, i.e. through the orbit of $X$ (P2), as the notation indicates. The letter $Z$ in the display is unrelated to the $Z$ of Definition 14.
- **(N8)** The text never states that the blocks $h_j=(f_{i_j+1}\cdots f_{i_{j+1}-1})f_{i_{j+1}}$ belong to $\Delta_{X_1^*}$. It follows from the two facts established in 7.4: $h_j\in\langle\Sigma\rangle_{\le k}\Sigma$ and $h_j^*=\mathrm{id}_{X_1^*}$.

**7.6 "Hence so is $\langle\Sigma\rangle_{\le 0}\cup\Sigma(\langle\Sigma\rangle_{\le 0}\cup\bigcup_{X_1}\langle\Delta_{X_1^*}\rangle)\langle\Sigma\rangle_{\le k}$, which contains our composition ... and $\langle\Sigma\rangle_{\le k+1}$ in general"**

- *Contains the composition.* Yes. For $n=-1$ the value is an identity, in the first summand. For $n\ge0$ the value is $f_0\cdot(h_0\cdots h_{m-1})\cdot(f_{i_m+1}\cdots f_n)$ with $f_0\in\Sigma$, $h_0\cdots h_{m-1}\in\langle\Delta_{X_1^*}\rangle$ if $m\ge1$, and the last factor in $\langle\Sigma\rangle_{\le k}$. If $m=0$ the middle factor is $\mathrm{id}_{X_1}$, which need not lie in $\langle\Delta_{X_1^*}\rangle$ (that set may be empty); this is why the inner summand $\langle\Sigma\rangle_{\le0}$ is there, and it is needed. If $i_m=n$ the last factor is $\mathrm{id}_{X_{n+1}}\in\langle\Sigma\rangle_{\le0}\subseteq\langle\Sigma\rangle_{\le k}$. The $h_j$ are composable inside $\langle\Delta_{X_1^*}\rangle$ ($h_j:X_{i_j+1}\to X_{i_{j+1}+1}$).
- *Orbit-finite.* Each of $\Sigma$, $\langle\Sigma\rangle_{\le0}$, $\langle\Sigma\rangle_{\le k}$, $\langle\Delta_{X^*}\rangle$ is equivariant and orbit-finite (the last by the hypothesis of the lemma, or trivially if $\Delta_{X^*}=\varnothing$), and products of composable morphisms and finite unions preserve this (P4.4). **(G4)** The union $\bigcup_{X_1}$ is written over all objects, which are infinitely many in general, but $\Delta_{X^*}$ depends only on $X^*$, and there are only finitely many sets $X^*$: one for each orbit of objects of $\langle\Sigma\rangle$ (P2). So it is a finite union. **(N8)** The index $X_1$ of the union clashes with the $X_1$ of the word under consideration; write $\bigcup_X$.
- *Conclusion.* $\langle\Sigma\rangle_{\le k+1}$ is an equivariant subset of an orbit-finite set, hence orbit-finite.

**7.7 The induction as a whole.** At level $k$ the hypothesis of the lemma is used for at most $N$ sets $\Delta^{(k)}_{X^*}$, where $N$ is the number of orbits of objects; in total for at most $NK$ sets. They are defined inductively (the definition at level $k$ needs level $k$ to be orbit-finite), so the formulation "for every generically trivial $\Delta\subseteq\langle\Sigma\rangle$" is the practical one. There is no circularity: the hypothesis is an assumption of the lemma, discharged in Section 7 of the notes by Lemma D and the induction on $\mu$.

---

## 8. A cleaned-up version of the proof of Lemma C (S6)

The proof in the text has no index or logic errors. The following version only makes the word/morphism distinction explicit, uses uniform indices, and states the facts listed under G3, G4, N5-N8. It can replace the proof as it stands.

> *Proof.* Let $\mathcal C$ be the target category of $(-)^*$. Since $(X^\pi)^*=X^*$ and the objects of $\langle\Sigma\rangle$ form finitely many orbits, $\mathcal C$ has finitely many objects, each a finite set, hence finitely many morphisms, say $K$. Every morphism $e$ of $\mathcal C$ is surjective and can therefore be cancelled:
> $$eg=eg'\ \Longrightarrow\ g=g'.\tag{$\ast$}$$
>
> A *word* $w=(X_0;f_0,\dots,f_n)$, $n\ge-1$, consists of an object $X_0$ and generators $(X_i\xrightarrow{f_i}X_{i+1})\in\Sigma$. Its *value* is $[w]=f_0\cdots f_n:X_0\to X_{n+1}$ (and $[w]=\mathrm{id}_{X_0}$ if $n=-1$), and its set of *$*$-prefixes* is
> $$P(w)=\{(f_0\cdots f_i)^*:0\le i\le n\}\subseteq\mathrm{Mor}(\mathcal C).$$
> So $|P(w)|\le K$, and $P(w)=\varnothing$ iff $n=-1$. Let $\langle\Sigma\rangle_{\le k}=\{[w]:|P(w)|\le k\}$. Then $\langle\Sigma\rangle_{\le0}$ is the set of identities, $\langle\Sigma\rangle_{\le k}\subseteq\langle\Sigma\rangle_{\le k+1}$, $\langle\Sigma\rangle_{\le K}=\langle\Sigma\rangle$, and each $\langle\Sigma\rangle_{\le k}$ is equivariant because $P(w^\pi)=P(w)$ by Claim 12. We show by induction on $k$ that $\langle\Sigma\rangle_{\le k}$ is orbit-finite. For $k=0$ this holds because the objects are orbit-finitely many.
>
> Assume that $\langle\Sigma\rangle_{\le k}$ is orbit-finite. For an object $X$ put
> $$\Delta^{(k)}_{X^*}=\{h\in\langle\Sigma\rangle_{\le k}\,\Sigma:\ h^*=\mathrm{id}_{X^*}\}.$$
> This set depends only on the orbit of $X$; it is equivariant and orbit-finite, because $\langle\Sigma\rangle_{\le k}\Sigma$ is and $(-)^*$ is invariant. If it is non-empty, it is generically trivial: its objects are named, being objects of $\langle\Sigma\rangle$; by Claim 13 they lie in $[X]_\varnothing$, hence form this orbit, and its members satisfy $(\dagger)$; and it is top, because its members are top in $\Sigma$ by Claim 9 and $\mu(\Delta^{(k)}_{X^*})=\mu(\Sigma)$, every object of $\langle\Sigma\rangle$ having measure $\mu(\Sigma)$. So $\langle\Delta^{(k)}_{X^*}\rangle$ is orbit-finite by assumption, and so is
> $$R=\langle\Sigma\rangle_{\le0}\ \cup\ \Sigma\cdot\Big(\langle\Sigma\rangle_{\le0}\cup\bigcup_{X}\langle\Delta^{(k)}_{X^*}\rangle\Big)\cdot\langle\Sigma\rangle_{\le k},$$
> the union being over one object $X$ from each of the finitely many orbits. It remains to show $\langle\Sigma\rangle_{\le k+1}\subseteq R$.
>
> Let $w=(X_0;f_0,\dots,f_n)$ be a word with $|P(w)|\le k+1$. If $n=-1$ then $[w]\in\langle\Sigma\rangle_{\le0}$. Let $n\ge0$, write $p_i=(f_0\cdots f_i)^*$, and let
> $$0=i_0<i_1<\dots<i_m\le n$$
> be all the indices $i$ with $p_i=p_0$. Consider the words
> $$u_j=(X_{i_{j-1}+1};f_{i_{j-1}+1},\dots,f_{i_j-1})\quad(1\le j\le m),\qquad u_{m+1}=(X_{i_m+1};f_{i_m+1},\dots,f_n),$$
> some of which may be empty.
>
> (i) $|P(u_j)|\le k$ for $1\le j\le m+1$. The elements of $P(u_j)$ are $q_i=(f_{i_{j-1}+1}\cdots f_i)^*$, for $i_{j-1}<i<i_j$ if $j\le m$ and for $i_m<i\le n$ if $j=m+1$, and $p_{i_{j-1}}q_i=p_i$. By $(\ast)$ the map $q\mapsto p_{i_{j-1}}q$ is injective on $P(u_j)$. Its values $p_i$ belong to $P(w)\setminus\{p_0\}$, as no such $i$ is among $i_0,\dots,i_m$; and this set has at most $k$ elements, since $p_0\in P(w)$.
>
> (ii) For $1\le j\le m$ put $h_j=[u_j]\,f_{i_j}:X_{i_{j-1}+1}\to X_{i_j+1}$. By (i), $h_j\in\langle\Sigma\rangle_{\le k}\Sigma$. Moreover $p_0h_j^*=p_{i_{j-1}}h_j^*=p_{i_j}=p_0=p_0\,\mathrm{id}_{X_1^*}$, so $h_j^*=\mathrm{id}_{X_1^*}$ by $(\ast)$. Hence $h_j\in\Delta^{(k)}_{X_1^*}$.
>
> (iii) Therefore
> $$[w]=f_0\cdot(h_1\cdots h_m)\cdot[u_{m+1}]\ \in\ \Sigma\cdot\big(\langle\Sigma\rangle_{\le0}\cup\langle\Delta^{(k)}_{X_1^*}\rangle\big)\cdot\langle\Sigma\rangle_{\le k}\ \subseteq R,$$
> where the middle factor is $\mathrm{id}_{X_1}$ if $m=0$. $\qquad\blacksquare$

Remarks on this version.
- In (ii), $p_{i_{j-1}}=p_0$ as morphisms of $\mathcal C$ includes $X_{i_{j-1}+1}^*=X_1^*$, so $h_j^*$ is indeed an endomorphism of $X_1^*$.
- With the $*$-based definition of S3, the sentence "If it is non-empty, it is generically trivial ..." shrinks to: "it is top and named by (T), and $(-)^*$ sends it to $\mathrm{id}_{X^*}$", and Claim 13 is not needed in this proof.

---

## 9. Stress tests

**Example 1 (naming matters; Claim 13 detects it).** Fix atoms $a\neq b$ and let $X=\{a,b\}\times\mathbb A$ (two copies of $\mathbb A$), with $\mathrm{supp}(X)=\{a,b\}$ and $\mu(X)=(1,2)$. The named objects $O=\{(a,b)\}\times X$ and $O'=\{(b,a)\}\times X$ are in one orbit ($O'=O^{(a\,b)}$) and have the same underlying $X$. Let $F=\{(a,b)\mapsto(b,a)\}\times\mathrm{id}_X$. Then $O^*=\{e_a,e_b\}$ with $e_u=[(O,((a,b),(u,c)),(c))]_\varnothing$ for $c\notin\{a,b\}$, and $e_a\neq e_b$. $F^*$ sends $e_a$ to $[(O',((b,a),(a,c)),(c))]_\varnothing=e_b$ (apply $(a\,b)$). So $F^*$ is the swap, not the identity; and indeed $(\dagger)$ fails: $(a,c)\,\mathrm{id}_X=(a,c)\neq(b,c)=(a,c)^{(a,b)\mapsto(b,a)}$. For $g:(u,c)\mapsto(u^{(a\,b)},c)$ instead, $(\dagger)$ holds and $(\{(a,b)\mapsto(b,a)\}\times g)^*=\mathrm{id}$. Both directions of Claim 13 are consistent with this.

**Example 2 (one-element $X^*$).** $X_a=\{a\}\times\mathbb A$ named by $(a)$: $\mu=(1,1)$, $|X_a^*|=1$, so every top morphism $X_a\to X_b$ has identity $*$; and indeed every finitely supported top $f:X_a\to X_b$ maps $(a,c)\mapsto(b,c)$ for all $c$ outside its support, which is $(\dagger)$.

**Example 3 (rank $0$).** If $r=0$ then $\underline X_T=X$ for all $T$, $\vec c$ is the empty tuple, $|X^*|=|X|=d$, and $(\dagger)$ says $xf=x^{\vec a\mapsto\vec b}$ for every $x\in X$. So a generically trivial $\Delta$ of rank $0$ consists of the canonical renaming bijections, in agreement with Lemma D(a). Claim 13 and its proof go through unchanged.

**Example 4 (equivariant objects, coinciding names).** If $\mathrm{supp}(X)=\varnothing$ the name is the empty tuple, the orbit of the object is a singleton, and $(\dagger)$ reads $xf=x$ for $x\in\underline X_{\mathrm{supp}(f)}$. More generally, for $\vec a=\vec b$ one has $X=Y$ and $x^{\vec a\mapsto\vec a}=x$ (R4).

**Example 5 (Lemma C on a small category).** Objects $O_2=\{()\}\times\mathbb A^{(2)}$ and $O_1=\{()\}\times\binom{\mathbb A}{2}$, both of measure $(2,1)$; $|O_2^*|=2$, $|O_1^*|=1$. Generators: the swap $s:(c,d)\mapsto(d,c)$ with $s^*$ the transposition, and the quotient $q:(c,d)\mapsto\{c,d\}$ with $q^*$ the unique map $2\to1$. Here $K=4$. The word $(s,s,s,s,q)$ has $P=\{s^*,\mathrm{id},q^*\}$; cutting at the returns to $p_0=s^*$ gives $i_0=0$, $i_1=2$, $m=1$, $h_1=f_1f_2=ss$ with $h_1^*=\mathrm{id}$, inner word $(s)$ with one $*$-prefix, and tail $(s,q)$ with two $*$-prefixes $\{s^*,q^*\}$, as predicted ($\le 3-1$). The morphism $\mathrm{id}_{O_2}$ is the value of words with $0$ and with $2$ $*$-prefixes (N6). Also $s^*q^*=q^*$ with $s^*\neq\mathrm{id}$: suffixes would not work (Section 5).

**Example 6 (a generically trivial subset that is not orbit-finite).** On $O_1$ of Example 5, let $t_{a,b}$ be the identity except $\{a,c\}\mapsto\{b,c\}$ for $c\notin\{a,b\}$. It is top, satisfies $(\dagger)$ and has identity $*$; its orbit $\Delta$ is generically trivial, $\langle\Delta\rangle$ is orbit-infinite, and $t_{a,b}$ is a pump (loss). So for $\Sigma=[s]_\varnothing\cup[q]_\varnothing\cup[t_{a,b}]_\varnothing$ the hypothesis of Lemma C fails, and so does its conclusion: the hypothesis is not automatic, and the lemma does not claim more than it should.

**Brute-force check of the combinatorial core of Lemma C.** I modelled $\langle\Sigma\rangle$ by a finite category of maps $(a,c)\mapsto(\sigma(a),\varphi_a(c))$ between finite sets $A_i\times C$, with $\sigma$ a random surjection, and $(-)^*$ by the projection to $\sigma$; several objects may share the same $A$ ("one orbit"). For about 1400 random instances I computed all the sets $\langle\Sigma\rangle_{\le k}$ by exhaustive search over pairs (value, set of $*$-prefixes) and verified the inclusion
$$\langle\Sigma\rangle_{\le k+1}\subseteq\langle\Sigma\rangle_{\le0}\cup\Sigma\big(\langle\Sigma\rangle_{\le0}\cup\textstyle\bigcup_X\langle\Delta^{(k)}_{X^*}\rangle\big)\langle\Sigma\rangle_{\le k}$$
for every $k$; and for 12000 random words I verified the explicit decomposition (returns to $f_0^*$, $h_j^*=\mathrm{id}$, at most $|P(w)|-1$ $*$-prefixes for the inner words and the tail). No failure. The instances were not trivial: the least $k$ with $\langle\Sigma\rangle_{\le k}=\langle\Sigma\rangle$ went up to $9$, and in many cases $\langle\Delta\rangle$ was strictly larger than $\Delta$ plus identities. The same search finds counterexamples at once for the variant with suffixes.

---

## 10. Is the statement of Lemma C the right one for Section 7?

Yes. Step 1 of Section 7 uses: (i) $\widetilde{\Sigma}_{\mathrm{top}}$ is top and named (Lemma B(a)), so Lemma C applies; (ii) "it suffices to show that $\langle\Delta\rangle$ is orbit-finite for every generically trivial $\Delta\subseteq\langle\widetilde{\Sigma}_{\mathrm{top}}\rangle$", which is the statement of Lemma C; (iii) "any such $\Delta$ is pumpless with $\mu(\Delta)=(r,d)$", which is the content of the two sentences after the statement of Lemma C together with $\mu(\widetilde{\Sigma}_{\mathrm{top}})=(r,d)$ and Lemma B(b). These are exactly the hypotheses of Lemma D ("$\Delta$ pumpless and generically trivial, with $\mu(\Delta)=(r,d)$"), and as far as I can see from reading (not reviewing) Sections 5-6, they use nothing about $\Delta$ beyond them (in particular not $\Delta\subseteq\langle\Sigma\rangle$). The sets to which the hypothesis is applied inside the proof of Lemma C consist of composite morphisms, not of generators of $\Sigma$; this is fine, since Theorem 5 and Lemma D are stated for arbitrary equivariant orbit-finite sets of morphisms.

Two remarks:
- Since (iii) is quoted in Section 7 as if it were part of Lemma C, it would be cleaner to make it part of the lemma (S5).
- The outline in Section 2 describes the outcome of Lemma C as "the case where the objects form a single orbit and $(-)^*$ sends every generator to an identity". That is the $*$-based description of S3, and it matches what the proof of Lemma C produces more directly than Definition 14 does.

---

## 11. Simplifications

**S1. Renaming.** Replace the definition by: "for tuples $\vec a,\vec b$ of pairwise distinct atoms of the same length, $\bullet^{\vec a\mapsto\vec b}$ denotes $\bullet^\pi$ for any $\pi$ with $\vec a^\pi=\vec b$ that fixes $\mathrm{supp}(\bullet)\setminus\mathrm{supp}(\vec a)$ pointwise". Such $\pi$ exists iff $(\mathrm{supp}(\bullet)\setminus\mathrm{supp}(\vec a))\cap\mathrm{supp}(\vec b)=\varnothing$ (so the hypothesis becomes exact), and it is determined on $\mathrm{supp}(\bullet)$. By (R6) this agrees with the current definition. Gains: no detour through "fixes $\mathbb A\setminus\mathrm{supp}(X,Y)$"; the general version is the definition; and the last step of the forward direction of Claim 13 becomes "$\pi$ maps $\vec a\mapsto\vec b$ and fixes $\mathrm{supp}_X(x)$, so $xf=x^\pi=x^{\vec a\mapsto\vec b}$ by definition".

**S2. Claim 13 without $W$.** "$(\{\vec a\mapsto\vec b\}\times f)^*$ is an identity morphism if and only if $\{\vec a\}\times X$ and $\{\vec b\}\times Y$ lie in one orbit and $(\dagger)$ holds." Equivalent to the present statement by (P2).

**S3. Define "generically trivial" through $(-)^*$, and drop the converse of Claim 13.** Proposed definition: *a non-empty equivariant orbit-finite set $\Delta$ of morphisms is generically trivial if it is top and named and $(-)^*$ sends all its generators to one and the same identity morphism $\mathrm{id}_{W^*}$.* Then:
- by functoriality every morphism of $\langle\Delta\rangle$ is sent to $\mathrm{id}_{W^*}$; by the forward direction of Claim 13 the objects of $\langle\Delta\rangle$ lie in (hence form) the orbit $[W]_\varnothing$ and every morphism of $\langle\Delta\rangle$ satisfies $(\dagger)$. This is Claim 15, now with a one-line proof;
- in the proof of Lemma C, "$\Delta_{X^*}$ is empty or generically trivial" follows from (T) alone;
- the converse of Claim 13 is no longer used. At present Claim 13 is used in three places: the sentence after Definition 14 (both directions), the proof of Lemma C (forward), and the proof of Claim 15 (converse, then forward). So the present text goes forward (Lemma C), back (Claim 15) and forward again (Claim 15); with the proposed definition only one forward application remains, and the direction that the text dismisses with "it is easy to check" disappears from the proof of the theorem. It can be kept as a remark.
This is also the formulation used in the outline (Section 2 of the notes). By 4.4 one could alternatively drop "top"; I would keep it.

**S4. The remark on bijections and idempotents** can be deleted (N5); state the cancellation property instead.

**S5. Lemma C in the format of Lemmas A, B, D.** For instance: "Let $\Sigma$ be top and named. (a) Every non-empty equivariant orbit-finite $\Delta\subseteq\langle\Sigma\rangle$ is top and named, with $\mu(\Delta)=\mu(\Sigma)$. (b) If $\Sigma$ is pumpless, so is every $\Delta\subseteq\langle\Sigma\rangle$. (c) If $\langle\Delta\rangle$ is orbit-finite for every generically trivial $\Delta\subseteq\langle\Sigma\rangle$, then $\langle\Sigma\rangle$ is orbit-finite." Part (a) in this generality is what the proof of (c) needs (G3), and Section 7 can then cite (a) and (b).

**S6. Proof of Lemma C:** see Section 8 (words made explicit; indices $0=i_0<\dots<i_m\le n$ without the extra $i_{m+1}$; blocks $h_j$ named; $\Delta$ indexed by $k$). A further cosmetic option: add the identities to the set, $\Delta^{(k)}_{X^*}=\{h\in\langle\Sigma\rangle_{\le0}\cup\langle\Sigma\rangle_{\le k}\Sigma:\ h^*=\mathrm{id}_{X^*}\}$. It then contains $\mathrm{id}_O$ for every $O\in[X]_\varnothing$, so it is never empty and always generically trivial; the case distinction "either empty or generically trivial" disappears, and so does the inner summand $\langle\Sigma\rangle_{\le0}$ of the final formula, since $\mathrm{id}_{X_1}\in\langle\Delta^{(k)}_{X_1^*}\rangle$.

**S7. Separate the combinatorics from the nominal part.** The proof of Lemma C uses about $(-)^*$ only that it is an invariant functor to a finite category in which every morphism can be cancelled as in (P3). So one can state:

> **Lemma C'.** Let $\Sigma$ be an equivariant orbit-finite set of morphisms, $\mathcal C$ a category with finitely many morphisms, each of which is an epimorphism ($eg=eg'\Rightarrow g=g'$), and $F:\langle\Sigma\rangle\to\mathcal C$ a functor with $F(h^\pi)=F(h)$ for all $h,\pi$. If $\langle\Delta\rangle$ is orbit-finite for every equivariant orbit-finite $\Delta\subseteq\langle\Sigma\rangle$ that $F$ sends to a single identity morphism, then $\langle\Sigma\rangle$ is orbit-finite.

The proof is Section 8 verbatim, without the sentence on generic triviality. Lemma C is then Lemma C' for $F=(-)^*$, plus (T) and Claim 13 (or plus (T) only, with S3). This makes visible that surjectivity is the only property of the maps $f^*$ that matters, that finiteness of the sets $X^*$ is used only to make $\mathcal C$ finite, and why no idempotents other than identities occur. I do not see a shorter argument than the prefix induction; in particular cutting at returns to the empty prefix instead of $f_0^*$, or using the value of the whole word as the cut value, leads to the same argument with more cases.

---

## 12. Coverage

**Checked and found correct**
- Renaming notation: existence and uniqueness (2.1-2.3), the "more general" version (2.4), the final "In particular" (2.5), and the properties (R1)-(R7) used in later sections.
- Claim 13: well-formedness of the statement; forward direction, including the role of $\vec c$ and the step from "$\pi$ taking the second triple to the first" to $xf=x^{\vec a\mapsto\vec b}$; the converse, written out in full.
- Definition 14 and the sentence after it; redundancy of "top"; (T).
- The remark on surjections (true; unused).
- Lemma C: the statement; the two sentences after it; every step of the proof: the count of $*$-prefixes, $\langle\Sigma\rangle_{\le k}$ and $K$, the base case, the indices $i_j$ and all index ranges, the cancellation step, the bound "no more than $k$ $*$-prefixes" with its injectivity argument for $j<m$ and $j=m$, the set $\Delta_{X^*}$ (equivariant, orbit-finite, contained in $\langle\Sigma\rangle$, empty or generically trivial), the final formula (contains the composition in the cases $n=-1$, $m=0$, $m\ge1$, $i_m=n$; is orbit-finite; the union is finite).
- The use of Lemma C in Section 7.
- Edge cases: $n=-1$, $n=0$, $m=0$, $i_m=n$, empty inner words, $\Delta_{X^*}=\varnothing$, rank $0$, empty names, $\vec a=\vec b$, overlapping names, identity generators.

**Not verified**
- Claims 9-12 as such (other referee). I only re-derived the facts listed in (P5) and the bookkeeping (P1), (P2).
- The closure properties of orbit-finite sets in (P4.4) are quoted as standard.
- That later sections (Claims 16-20) use the renaming notation only within its hypothesis: I looked at each occurrence but did not review those proofs.
- Simon's Factorisation Theorem itself is not used by the proof and was not consulted.
