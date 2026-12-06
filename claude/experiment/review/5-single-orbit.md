# Referee report on Section 5, "Top morphisms around a single orbit of objects"

Reviewed file: `MT26-review-copy.tex`. Result numbers are those of the compiled PDF (the `% [[...]]` comments in the source).

Scope: the two opening sentences of Section 5 (standing assumptions) and Claims 15, 16, 17, 18 with their proofs.
Taken as given: Definition 2 (pump), the notations $\underline{X}_{T}$ and $x^{\vec a \mapsto \vec b}$, Claims 12 and 13, Definition 14. I re-derived the parts of Claims 11 to 13 that Section 5 actually uses (see Section 7 of this report).

Shorthand used throughout this report: for a morphism between named objects I write
$\hat X = \{\vec a\} \times X$, $\hat Y = \{\vec b\} \times Y$, $\hat f = \{\vec a \mapsto \vec b\} \times f$.

---

## 0. Verdict and list of findings

**No ERROR found.** Claims 15, 16, 17 and 18 are true as stated, and every proof step is valid under hypotheses that are available at that point. I re-derived every step, checked the degenerate cases, and tested Claims 17 and 18 mechanically on about 29 500 small example categories (Section 6.6).

What remains are three small gaps (true statements whose justification is not on the page), some notational points, and a few simplifications.

Confidence in the verdict: high. The proofs in this section are short, each step was re-derived from the definitions, and the alternative arguments given below (S2, S3, S5) reach the same conclusions by slightly different routes.

| id | kind | where | summary |
|----|------|-------|---------|
| G1 | GAP (minor) | Claim 15, proof, first clause; rests on Claim 13, proof, last sentence | Uses the direction "$(\dagger)$ implies $\hat f^{\ast} = \mathrm{id}$" of Claim 13, which is only asserted there ("it is easy to check"). Argument supplied. |
| G2 | GAP (minor) | Claim 17, proof | Three unstated steps: why a finitary $\pi$ with $\hat X^{\pi} = \hat Y$ exists; that $\langle\Delta\rangle$ is closed under permutations (this is why $f^{\pi^k}$ and $g_S$ are morphisms of $\langle\Delta\rangle$); that conjugating by $\operatorname{Aut}_{\operatorname{supp}(X,Y)}(\mathbb{A})$ keeps the endpoints. Arguments supplied. |
| G3 | GAP (minor) | Claim 18, last sentence of the statement | The "In particular ... is bijective, with inverse ..." part is not addressed in the proof. Argument supplied (two lines). |
| N1-N10 | NOTE | various | Typo in the definition of $S$ in Claim 16; Loss written in a slightly different form from Definition 2; two roles of the letter $S$; undefined $\operatorname{supp}_{(X,Y)}$; generic-relative notation applied to a morphism; "assumption on $\langle\Delta\rangle$" is a proved claim; "bijective" refers to a restriction; and others. |
| S1 | SIMPLIFICATION | Definition 14 / Claim 15 | Define "generically trivial" through $(-)^{\ast}$; then Claim 15 is functoriality plus the proved half of Claim 13, and the unproved half of Claim 13 is never needed. |
| S2 | SIMPLIFICATION | Claim 16 | State and prove it for an arbitrary endomorphism (no names); the proof loses all its bookkeeping. |
| S3 | SIMPLIFICATION | Claims 17 and 18 | Drop the parameter $S$ and the generic relative $g_S$ from Claim 17; prove Claim 18 by a two-line cancellation argument using Claim 16 twice. |
| S4 | SIMPLIFICATION | Claim 18, statement | State it in the form in which Section 6 uses it. |
| S5 | SIMPLIFICATION (optional) | Claim 15 / Definition 14 | Direct proof that $(\dagger)$ is closed under composition; shows that "top" in Definition 14 follows from the other conditions. |

---

## 1. Auxiliary facts (all re-derived; used below)

Standard facts about nominal sets that I use: least supports exist; $\operatorname{supp}(x^{\pi}) = \operatorname{supp}(x)^{\pi}$; if $\pi, \pi'$ agree on $\operatorname{supp}(x)$ then $x^{\pi} = x^{\pi'}$; $\operatorname{supp}((x,y)) = \operatorname{supp}(x) \cup \operatorname{supp}(y)$; the value of an equivariant operation is supported by the supports of its arguments (so $\operatorname{supp}(xf) \subseteq \operatorname{supp}(x) \cup \operatorname{supp}(f)$, and the domain $X$ of a graph $f$ has $\operatorname{supp}(X) \subseteq \operatorname{supp}(f)$); every finite partial injection between atoms extends to a finitary permutation.

- **(A1)** $\underline{X}_{T} = \underline{X}_{T \cup \operatorname{supp}(X)} = \underline{X}_{T \setminus \operatorname{supp}(X)}$ for every finite $T$, because $\operatorname{supp}_X(x) = \operatorname{supp}(x) \setminus \operatorname{supp}(X)$ never meets $\operatorname{supp}(X)$.
- **(A2)** $\lvert \operatorname{supp}_X(x) \rvert \le \dim(X)$ for every $x \in X$ (Definition 6 with $S = \operatorname{supp}(X)$: $\dim(X)$ is the maximum of these numbers).
- **(A3)** For a named object $\hat X = \{\vec a\} \times X$: $\operatorname{supp}(\hat X) = \operatorname{supp}(\vec a) = \operatorname{supp}(X)$; $\operatorname{supp}((\vec a, x)) = \operatorname{supp}(X) \cup \operatorname{supp}(x)$, hence $\operatorname{supp}_{\hat X}((\vec a,x)) = \operatorname{supp}_X(x)$, $\dim \hat X = \dim X$ and $\underline{\hat X}_{T} = \{\vec a\} \times \underline{X}_{T}$.
- **(A4)** $\operatorname{supp}(\hat f) = \operatorname{supp}(\vec a) \cup \operatorname{supp}(\vec b) \cup \operatorname{supp}(f)$ and $\operatorname{supp}(X) \subseteq \operatorname{supp}(f)$; so the support of the morphism $\hat X \xrightarrow{\hat f} \hat Y$ (graph together with codomain, as on the first page) is $\operatorname{supp}(X, f, Y) = \operatorname{supp}(f) \cup \operatorname{supp}(Y)$. For an endomorphism ($\vec a = \vec b$) this is just $\operatorname{supp}(f)$.
- **(A5) Renaming.** Let $\hat X, \hat Y$ be named objects in one orbit, and let $\rho$ be a permutation with $\vec a^{\rho} = \vec b$ that fixes $\mathbb{A} \setminus \operatorname{supp}(X,Y)$ (it exists: extend $a_i \mapsto b_i$ to a permutation of the finite set $\operatorname{supp}(X) \cup \operatorname{supp}(Y)$). Then $X^{\rho} = Y$. For $x \in \underline{X}_{\operatorname{supp}(Y)}$ we have $x^{\vec a \mapsto \vec b} = x^{\rho}$ and
  $\operatorname{supp}(x^{\rho}) = (\operatorname{supp}(x) \cap \operatorname{supp}(X))^{\rho} \cup \operatorname{supp}_X(x)^{\rho} \subseteq \operatorname{supp}(Y) \cup \operatorname{supp}_X(x)$, where $\operatorname{supp}_X(x)^{\rho} = \operatorname{supp}_X(x)$ is disjoint from $\operatorname{supp}(Y)$. Hence
  $$\operatorname{supp}_Y(x^{\vec a \mapsto \vec b}) = \operatorname{supp}_X(x).$$
  Since $\dim Y = \dim X$, it follows that for every finite $T \supseteq \operatorname{supp}(X,Y)$ the map $x \mapsto x^{\vec a \mapsto \vec b}$ sends $\underline{X}_{T}$ into $\underline{Y}_{T}$. The same holds for $\rho^{-1}$ (which sends $\vec b \mapsto \vec a$ and fixes $\mathbb{A} \setminus \operatorname{supp}(X,Y)$), and the two maps are mutually inverse. So renaming is a bijection $\underline{X}_{T} \to \underline{Y}_{T}$ with inverse $y \mapsto y^{\vec b \mapsto \vec a}$.
- **(A6)** $\langle\Delta\rangle$ is closed under the action of $\operatorname{Aut}(\mathbb{A})$: $\Delta$ is equivariant (Definition 14), $(f_1 \cdots f_m)^{\sigma} = f_1^{\sigma} \cdots f_m^{\sigma}$, and $(\mathrm{id}_W)^{\sigma} = \mathrm{id}_{W^{\sigma}}$ where $W^{\sigma}$ is again a domain or codomain of a generator.

---

## 2. Findings in detail

### 2.1 ERRORS

None.

### 2.2 GAPS

#### G1. Claim 15 relies on the unproved half of Claim 13 (minor)

*Where.* Claim 15, proof, first clause: "By Claim 13, $(-)^{\ast}$ sends every generator in $\Delta$ to $\mathrm{id}_{(\{\vec s\} \times Z)^{\ast}}$". The same step is made in the sentence after Definition 14 ("By Claim 13 (applied to $\Delta$ in place of $\Sigma$), the last condition says that ...").

*Issue.* This is the direction of Claim 13 from "$\hat X, \hat Y \in [W]_\varnothing$ and $(\dagger)$" to "$\hat f^{\ast} = \mathrm{id}_{W^{\ast}}$". The proof of Claim 13 only says: "Conversely, it is easy to check that the description given indeed forces ...". The statement is true. The gap sits in Section 4, but this direction is used only in these two places (I searched the source for all citations of Claim 13; the third citation, in the proof of Lemma C, uses the other direction).

*Missing argument.* First, $(-)^{\ast}$ is constant on orbits of objects: $\hat X^{\ast}$ is a set of $\operatorname{Aut}(\mathbb{A})$-orbits of triples, and $(\hat X, \hat x, \vec c) \mapsto (\hat X^{\sigma}, \hat x^{\sigma}, \vec c^{\sigma})$ is a bijection between the triples allowed for $\hat X$ and those allowed for $\hat X^{\sigma}$. So $\hat X^{\ast} = \hat Y^{\ast} = W^{\ast}$. By Claim 11, every element of $\hat X^{\ast}$ can be written as $[(\hat X, (\vec a, x), \vec c)]_\varnothing$ with $x \in \underline{X}_{\operatorname{supp}(X,f,Y)}$ and $\vec c$ listing $\operatorname{supp}_X(x)$, and $\hat f^{\ast}$ sends it to $[(\hat Y, (\vec b, xf), \vec c)]_\varnothing$. Take $\rho$ as in (A5). Then $\hat X^{\rho} = \hat Y$; $(\vec a, x)^{\rho} = (\vec b, x^{\vec a \mapsto \vec b}) = (\vec b, xf)$ by $(\dagger)$; and $\vec c^{\rho} = \vec c$, because the entries of $\vec c$ lie in $\operatorname{supp}_X(x)$, which is disjoint from $\operatorname{supp}(X,f,Y) \supseteq \operatorname{supp}(X,Y)$. So the two triples lie in one orbit, i.e. $\hat f^{\ast}$ fixes every element of $W^{\ast}$.

*Repair.* Either add these lines to the proof of Claim 13, or adopt S1 below, after which this direction is not needed at all.

*Confidence.* High.

#### G2. Claim 17: three unstated steps (minor)

*Where.* Claim 17, proof: "... for some $\pi \in \operatorname{Aut}(\mathbb{A})$, which can furthermore be taken to be finitary"; "Now, in $\langle\Delta\rangle$ we can find the morphisms: ..."; and the last display defining $g_S$.

*Missing arguments.*

1. *A finitary $\pi$ exists.* Let $\rho$ be any permutation with $\hat X^{\rho} = \hat Y$; then $\vec a^{\rho} = \vec b$. Take $\pi$ as in (A5): a permutation of the finite set $\operatorname{supp}(X) \cup \operatorname{supp}(Y)$ extending $a_i \mapsto b_i$, and the identity elsewhere. It agrees with $\rho$ on $\operatorname{supp}(\vec a) = \operatorname{supp}(\hat X)$, so $\hat X^{\pi} = \hat X^{\rho} = \hat Y$. Being a permutation of a finite set, $\pi$ has finite order $n \ge 1$.
2. *Why $f^{\pi^k}$, with those endpoints, is a morphism of $\langle\Delta\rangle$.* By (A6), $(\hat X \xrightarrow{\hat f} \hat Y)^{\pi^k} = (\hat X^{\pi^k} \xrightarrow{\hat f^{\pi^k}} \hat Y^{\pi^k})$ is in $\langle\Delta\rangle$, and $\hat Y^{\pi^k} = (\hat X^{\pi})^{\pi^k} = \hat X^{\pi^{k+1}}$ (right action). So the $k$-th morphism runs from $\hat X^{\pi^k}$ to $\hat X^{\pi^{k+1}}$; consecutive ones are composable; the chain for $k = 1, \dots, n-1$ starts at $\hat X^{\pi} = \hat Y$ and ends at $\hat X^{\pi^n} = \hat X$.
3. *Why $g_S$ is a morphism $\hat Y \to \hat X$ of $\langle\Delta\rangle$ and exists.* Every $\sigma \in \operatorname{Aut}_{\operatorname{supp}(X,Y)}(\mathbb{A})$ fixes $\hat X$ and $\hat Y$ (their supports are $\operatorname{supp}(X)$ and $\operatorname{supp}(Y)$), so by (A6) every element of the $\operatorname{supp}(X,Y)$-orbit of $\hat Y \xrightarrow{\hat g} \hat X$ is again a morphism $\hat Y \to \hat X$ of $\langle\Delta\rangle$. Choosing $\sigma$ that moves the finitely many atoms of $\operatorname{supp}(\hat g) \setminus \operatorname{supp}(X,Y)$ outside $S$ gives $g_S = g^{\sigma}$ with $\operatorname{supp}(\hat g_S) \setminus \operatorname{supp}(X,Y) = (\operatorname{supp}(\hat g) \setminus \operatorname{supp}(X,Y))^{\sigma}$ disjoint from $S$.

*Confidence.* High. None of this uses pumplessness, $(\dagger)$, or that objects are named; only (A6) and that $\hat X, \hat Y$ lie in one orbit.

#### G3. Claim 18: the bijectivity statement is not proved (minor)

*Where.* Claim 18, statement: "In particular $f : \underline{X}_{\operatorname{supp}(X,Y)} \to \underline{Y}_{\operatorname{supp}(X,Y)}$, $x \mapsto x^{\vec a \mapsto \vec b}$ is bijective, with inverse $y \in \underline{Y}_{\operatorname{supp}(X,Y)} \mapsto y^{\vec b \mapsto \vec a}$."

*Issue.* The proof shows $xf = x^{\vec a \mapsto \vec b}$ and (first two sentences) that $x^{\vec a \mapsto \vec b} \in \underline{Y}_{\operatorname{supp}(X)}$. Surjectivity and the inverse are not mentioned.

*Missing argument.* This is (A5) with $T = \operatorname{supp}(X,Y)$: the renaming $\vec b \mapsto \vec a$ maps $\underline{Y}_{\operatorname{supp}(X,Y)}$ into $\underline{X}_{\operatorname{supp}(X,Y)}$ by the symmetric computation, and $(x^{\vec a \mapsto \vec b})^{\vec b \mapsto \vec a} = x$, $(y^{\vec b \mapsto \vec a})^{\vec a \mapsto \vec b} = y$ because $\rho$ and $\rho^{-1}$ are inverse permutations. One sentence in the proof would do.

*Confidence.* High.

### 2.3 NOTES

- **N1.** Claim 16, proof: "$S = \operatorname{supp}(\{\vec a\} \times X) = \operatorname{supp}(\vec a), \operatorname{supp}(X)$". The comma should be "$=$" (all three sets coincide for a named object).
- **N2.** Claim 16, proof, second bullet: Loss is written as "$\operatorname{supp}_S(x_0) \not\subseteq \operatorname{supp}_S(x_0 f)$", whereas Definition 2, applied to the witness $(\vec a, x_0)$, reads $\operatorname{supp}_S((\vec a,x_0)) \not\subseteq \operatorname{supp}((\vec a, x_0 f))$. These are equivalent: the left sides agree by (A3), $\operatorname{supp}((\vec a, x_0 f)) = S \cup \operatorname{supp}(x_0 f)$, and $\operatorname{supp}_S(x_0)$ is disjoint from $S$. Worth half a sentence.
- **N3.** Claim 16, proof, first bullet: the displayed equality of generic sets silently uses $\operatorname{supp}(\{\vec a \mapsto \vec a\} \times f) = \operatorname{supp}(f)$ (by (A4)) and $\operatorname{supp}_S((\vec a, y)) = \operatorname{supp}_S(y)$ (by (A3)). Correct; see Section 3.3.
- **N4.** The letter $S$ changes role. In Definition 2 and in Claim 16 it is the base set of the orbit ($S \supseteq \operatorname{supp}(X)$, the subscript of $[x]_S$). In Claims 17 and 18 it is the set to be avoided, i.e. the role of $T$ in $\underline{[x]_S}_{T}$; in the last display of the proof of Claim 17 both roles occur (base $\operatorname{supp}(X,Y)$, fresh for $S$). Writing $T$ and $g_T$ in Claims 17 and 18 would avoid confusion.
- **N5.** $\operatorname{supp}_{(X,Y)}$ is never defined. By analogy with $\operatorname{supp}_X = \operatorname{supp}_{\operatorname{supp}(X)}$ it must mean $\operatorname{supp}(\cdot) \setminus (\operatorname{supp}(X) \cup \operatorname{supp}(Y))$. The statement of Claim 17 applies it to the morphism $\{\vec b \mapsto \vec a\} \times g_S$, the proof of Claim 18 to the function $g_S$. These give the same set: by (A4) the support of the morphism is $\operatorname{supp}(g_S) \cup \operatorname{supp}(X,Y)$, so in both cases the set is $\operatorname{supp}(g_S) \setminus \operatorname{supp}(X,Y)$. (Section 4 has the similar undefined variants $\operatorname{supp}_{X,f,Y}$ and $\operatorname{supp}_{(X,f,Y)}$.)
- **N6.** Claim 17, last display: the notation $\underline{[\,\cdot\,]_{\operatorname{supp}(X,Y)}}_{S}$ is applied to a morphism. Section 1 introduces $\underline{[x]_S}_{T}$ for $x$ in an orbit-finite set $X$ with $S \supseteq \operatorname{supp}(X)$; here the natural ambient set, the set of morphisms $\hat Y \to \hat X$ of $\langle\Delta\rangle$, is supported by $\operatorname{supp}(X,Y)$ but is not yet known to be orbit-finite. This is harmless (take the single orbit $[\hat g]_{\operatorname{supp}(X,Y)}$ as ambient set; the definition makes sense for an element of any nominal set), but deserves a word, or can be avoided altogether (S3).
- **N7.** "This is what 'the assumption on $\langle\Delta\rangle$' refers to below": what is referred to is Claim 15, a proved statement, not an assumption. "Claim 15" or "$(\dagger)$ for $\langle\Delta\rangle$" would be clearer at the three places where it is invoked (statement of Claim 16; statement and proof of Claim 18).
- **N8.** Claim 18, statement: "$f : \underline{X}_{\operatorname{supp}(X,Y)} \to \underline{Y}_{\operatorname{supp}(X,Y)}$ ... is bijective" refers to the restriction of $f$. The function $f$ itself need not be injective, the preimage $f^{-1}(\underline{Y}_{\operatorname{supp}(X,Y)})$ can be strictly larger than $\underline{X}_{\operatorname{supp}(X,Y)}$, and non-generic points can be sent to generic ones (Examples E2, E3 in Section 6). This is exactly what the exit sets of Section 6 deal with, so it may be worth saying here.
- **N9.** Claim 18 is sharp: $\underline{X}_{\operatorname{supp}(Y)}$ cannot be replaced by $\underline{X}_\varnothing$. For $x \in \underline{X}_\varnothing$ with $\operatorname{supp}_X(x)$ meeting $\operatorname{supp}(Y)$ the renaming $x^{\vec a \mapsto \vec b}$ is not even defined, and $xf$ can be non-generic (Example E2). In contrast, for endomorphisms Claim 16 covers all of $\underline{X}_\varnothing$.
- **N10.** Which standing hypotheses are used where (the opening sentence makes both hypotheses global):

  | | generically trivial (top, named, one orbit, $(\dagger)$ on generators) | pumpless | $\Delta$ equivariant |
  |---|---|---|---|
  | Claim 15 | yes, through Claims 11 to 13 | not used | through Claim 12 |
  | Claim 16 | only through Claim 15: first bullet and Trap case | yes: the final contradiction, and only for the endomorphism at hand | not used |
  | Claim 17 | only "objects in one orbit" | not used | yes (A6) |
  | Claim 18 | through Claim 15, applied to $g_S$ | through Claim 16, applied to $g_S f$ | through Claim 17 |

### 2.4 SIMPLIFICATIONS

#### S1. Define "generically trivial" through $(-)^{\ast}$; Claim 15 becomes two lines

*What it replaces.* The last condition of Definition 14 ("every generator in $\Delta$ satisfies $(\dagger)$"), the sentence after Definition 14, the last sentence of the proof of Claim 13 ("Conversely, it is easy to check ..."), and the first clause of the proof of Claim 15.

*Proposal.* In Definition 14 require instead: $\Delta$ is top and named, and $(-)^{\ast}$ sends every generator of $\Delta$ to the identity of one set $W^{\ast}$, $W$ an object. Then:
- all objects of $\langle\Delta\rangle$ lie in $[W]_\varnothing$ by the first paragraph of the proof of Claim 13, and they form the whole orbit because $\Delta$ is equivariant;
- Claim 15: by functoriality (Claim 12) every morphism of $\langle\Delta\rangle$ is sent to $\mathrm{id}_{W^{\ast}}$ (identities included, since $(\mathrm{id}_{\hat X})^{\ast} = \mathrm{id}_{\hat X^{\ast}}$), and the proved direction of Claim 13 gives $(\dagger)$;
- in Lemma C, "$\Delta_{X^{\ast}}$ is either empty or generically trivial" holds by the very definition of $\Delta_{X^{\ast}}$ together with Claim 9.

*Why still correct.* Sections 5 and 6 use generic triviality only through Claim 15, through "named" and through "one orbit"; all three are still available. The unproved direction of Claim 13 (G1) is then never used, and Claim 13 can be stated as an implication. (This touches Definition 14 and Lemma C, which are outside my part; the minimal alternative is to keep everything and add the argument of G1.)

#### S2. Claim 16 for an arbitrary endomorphism

*What it replaces.* The proof of Claim 16, in which every formula carries the decoration $\{\vec a\} \times$, and the two displayed identities between generic sets.

*Proposal.* Prove once, with no names:

> **Lemma.** Let $W$ be a non-empty orbit-finite finitely supported set and $h : W \to W$ a finitely supported function that fixes $\underline{W}_{\operatorname{supp}(h)}$ pointwise. If $w_0 h \ne w_0$ for some $w_0 \in \underline{W}_\varnothing$, then $h$ is a pump, witnessed by $w_0$ and $S = \operatorname{supp}(W)$.

*Proof.* Every $w \in \underline{[w_0]_S}_{\operatorname{supp}(h)}$ lies in the $S$-orbit of $w_0$, so $\lvert \operatorname{supp}_W(w) \rvert = \dim W$, and $\operatorname{supp}_W(w) = \operatorname{supp}_S(w)$ avoids $\operatorname{supp}(h)$; thus $w \in \underline{W}_{\operatorname{supp}(h)}$ and $wh = w$. Together with $w_0 h \neq w_0$ this is item 1 of Definition 2. If $\operatorname{supp}_S(w_0) \not\subseteq \operatorname{supp}(w_0 h)$ we have Loss. Otherwise $\operatorname{supp}_S(w_0) \subseteq \operatorname{supp}_S(w_0 h)$, so $\dim W = \lvert \operatorname{supp}_S(w_0) \rvert \le \lvert \operatorname{supp}_S(w_0 h) \rvert \le \dim W$ by (A2), hence $w_0 h \in \underline{W}_\varnothing$, and the first sentence of this proof, applied to $w_0 h$ in place of $w_0$, gives Trap. $\square$

Claim 16 is the case $W = \hat X$, $h = \hat f$: the hypothesis holds by Claim 15, since $\underline{\hat X}_{\operatorname{supp}(\hat f)} = \{\vec a\} \times \underline{X}_{\operatorname{supp}(f)}$ by (A3) and (A4).

*Why still correct.* It is the same argument; naming plays no role in it. As a by-product it makes visible that Loss and Trap are exhaustive for a witness of maximal rank, and that pumplessness is needed only for the single endomorphism under consideration. Example E1 shows that the Trap clause cannot be dropped.

#### S3. Claim 17 without $S$; Claim 18 by cancellation

*What it replaces.* In Claim 17: the parameter $S$, the support condition in the statement, and the last display of the proof (the generic relative $g_S$). In the proof of Claim 18: everything from "Put $S = \dots$" to the end. Claim 17 is cited only in the proof of Claim 18, so nothing else is affected.

*Proposal.*

> **Claim 17'.** For every morphism $\hat X \to \hat Y$ of $\langle\Delta\rangle$ there is a morphism $\hat Y \to \hat X$ of $\langle\Delta\rangle$.

Proof: the chain $f^{\pi} f^{\pi^2} \cdots f^{\pi^{n-1}}$ of the present proof (with G2).

> **Proof of Claim 18.** Let $x \in \underline{X}_{\operatorname{supp}(Y)}$ and $y = x^{\vec a \mapsto \vec b}$; as in the present proof, $y \in \underline{Y}_{\operatorname{supp}(X)} \subseteq \underline{Y}_\varnothing$. Choose $\sigma \in \operatorname{Aut}_{\operatorname{supp}(X,Y)}(\mathbb{A})$ moving $\operatorname{supp}(f) \setminus \operatorname{supp}(X,Y)$ off $\operatorname{supp}_X(x)$, and put $f' = f^{\sigma}$. Then $\hat f' = \hat f^{\sigma}$ is again a morphism $\hat X \to \hat Y$ of $\langle\Delta\rangle$, and $x \in \underline{X}_{\operatorname{supp}(X, f', Y)}$, so $x f' = y$ by Claim 15. Let $g$ be a morphism $\hat Y \to \hat X$ (Claim 17'). Claim 16, applied to the endomorphism $f' g$ of $\hat X$ and to $x \in \underline{X}_\varnothing$, gives $y g = x f' g = x$. Claim 16, applied to the endomorphism $g f$ of $\hat Y$ and to $y \in \underline{Y}_\varnothing$, gives $y g f = y$. Hence $x f = (y g) f = y$. $\square$

*Why still correct.* $\hat f^{\sigma}$ has the same endpoints because $\sigma$ fixes $\operatorname{supp}(X,Y)$, and is in $\langle\Delta\rangle$ by (A6). $\operatorname{supp}(f') = \operatorname{supp}(f)^{\sigma}$ meets $\operatorname{supp}_X(x)$ neither inside $\operatorname{supp}(X,Y)$ (as $x \in \underline{X}_{\operatorname{supp}(Y)}$) nor outside (choice of $\sigma$). The rest is two applications of Claim 16.

*Assessment.* The freshness is moved from the opposite morphism to a conjugate of $f$ itself, so one still conjugates a morphism once; the gain is that Claim 17 becomes a plain existence statement, the undefined $\operatorname{supp}_{(X,Y)}$ (N5), the generic relative of a morphism (N6) and the second meaning of $S$ (N4) disappear, and the proof isolates a reusable fact: two parallel morphisms $f, f'$ of $\langle\Delta\rangle$ agree at $x \in \underline{X}_\varnothing$ as soon as $x f' \in \underline{Y}_\varnothing$. The price is a second application of Claim 16. The present proof is equally correct; this is a matter of taste.

#### S4. State Claim 18 in the form used later

Section 6 uses Claim 18 as: "the restriction of $f$ to $\underline{X}_{\operatorname{supp}(Y)}$ is the renaming $x \mapsto x^{\vec a \mapsto \vec b}$, a bijection onto $\underline{Y}_{\operatorname{supp}(X)}$, and is therefore supported by $\operatorname{supp}(X) \cup \operatorname{supp}(Y)$" (Claim 19, proof, the sentence beginning "Recall from Claim 18"). The last clause is the point of the whole section (the support of $f$ on generic points does not depend on $f$) and could be made part of the statement. The statement currently uses three names for two sets ($\underline{X}_{\operatorname{supp}(X,Y)} = \underline{X}_{\operatorname{supp}(Y)}$ and $\underline{Y}_{\operatorname{supp}(X,Y)} = \underline{Y}_{\operatorname{supp}(X)}$); one name each would be enough.

#### S5. (Optional) $(\dagger)$ is closed under composition directly; "top" is redundant in Definition 14

*Direct proof of Claim 15.* Let $\hat f : \hat X \to \hat Y$ and $\hat g : \hat Y \to \hat Z$ (with $\hat Z = \{\vec c\} \times Z$) satisfy $(\dagger)$, all three objects in one orbit, and put $T = \operatorname{supp}(X, f, Y, g, Z)$. For $x \in \underline{X}_{T}$: $x f = x^{\vec a \mapsto \vec b}$ by $(\dagger)$ for $f$; this point lies in $\underline{Y}_{T}$ by (A5); so $x f g = (x^{\vec a \mapsto \vec b})^{\vec b \mapsto \vec c} = x^{\vec a \mapsto \vec c}$ by $(\dagger)$ for $g$ (the two renamings compose correctly because $\operatorname{supp}_X(x)$ avoids $\operatorname{supp}(X,Y,Z)$). For an arbitrary $x \in \underline{X}_{\operatorname{supp}(X, fg, Z)}$ choose $\tau \in \operatorname{Aut}_{\operatorname{supp}(X, fg, Z)}(\mathbb{A})$ with $x^{\tau} \in \underline{X}_{T}$; since $\tau$ fixes $fg$ and commutes with the renaming $\vec a \mapsto \vec c$ on $x$, we get $x (fg) = x^{\vec a \mapsto \vec c}$. Identities satisfy $(\dagger)$ trivially.

*Consequence.* If $\hat f$ satisfies $(\dagger)$ then $X f \supseteq \underline{Y}_{\operatorname{supp}(X,f,Y)}$ by (A5), and this set has measure $\mu(Y)$ by Claim 10; so $\mu(Xf) = \mu(Y) = \mu(\Delta)$. Hence in Definition 14 "top" follows from "named, one orbit, $(\dagger)$ on generators".

*Assessment.* Longer than the functorial proof, so I would not replace it; it is useful only if one wants Section 5 to be independent of $(-)^{\ast}$. S1 is the cheaper way to remove G1.

---

## 3. Step-by-step verification (coverage)

Everything in this section was checked and found correct.

### 3.1 Standing assumptions

"Throughout this section and the next, $\Delta$ is pumpless and generically trivial, its objects form the orbit $[\{\vec s\} \times Z]_\varnothing$, and $\mu(\Delta) = (r,d)$. In particular Section 4 applies to $\Sigma = \Delta$."

- Section 4 needs $\Sigma$ to be an equivariant orbit-finite set that is top (opening of Section 4) and named (from the sentence after Lemma B on). Definition 14 contains all of this, so Claims 9 to 13 hold for $\Sigma = \Delta$.
- $\Delta \ne \varnothing$ (its objects form an orbit), all objects have measure $(r,d)$, and all objects are strong.
- The assumptions match what Lemma C and Section 7 deliver: a generically trivial $\Delta \subseteq \langle \widetilde{\Sigma}_{\mathrm{top}} \rangle$, pumpless because $\langle\Delta\rangle \subseteq \langle\Sigma\rangle$.

### 3.2 Claim 15 ("Every morphism of $\langle\Delta\rangle$ satisfies $(\dagger)$")

- Claims 12 and 13 apply with $\Sigma = \Delta$ (3.1), and with $W = \{\vec s\} \times Z$, which is an object of $\langle\Delta\rangle$ as Claim 13 requires.
- Generators: domain and codomain lie in $[W]_\varnothing$ (one orbit) and $(\dagger)$ holds (Definition 14), so $\hat f^{\ast} = \mathrm{id}_{W^{\ast}}$ by the direction of Claim 13 discussed in G1.
- Composites: $(f_1 \cdots f_m)^{\ast} = f_1^{\ast} \cdots f_m^{\ast} = \mathrm{id}_{W^{\ast}}$ by Claim 12.
- Identities: $(\mathrm{id}_{\hat X})^{\ast} = \mathrm{id}_{\hat X^{\ast}} = \mathrm{id}_{W^{\ast}}$, using $\hat X^{\ast} = W^{\ast}$ for $\hat X \in [W]_\varnothing$. (Also directly: $(\dagger)$ for an identity reads $x = x^{\vec a \mapsto \vec a}$, and the renaming $\vec a \mapsto \vec a$ is the identity permutation.)
- Back to $(\dagger)$: the proved direction of Claim 13, which is stated for all morphisms of $\langle\Sigma\rangle$, identities included.
- Pumplessness is not used.

### 3.3 Claim 16 (endomorphisms fix all generic points)

Statement. The identification $\underline{X}_{\operatorname{supp}(X)} = \underline{X}_\varnothing$ is correct by (A1). The parenthetical remark is correct: $\operatorname{supp}(X,f,X) = \operatorname{supp}(f)$ by (A4), and for $\vec a = \vec b$ the renaming is the identity, so Claim 15 gives $xf = x$ on $\underline{X}_{\operatorname{supp}(f)}$.

Proof: the alleged pump against Definition 2, item by item. Let $\hat x_0 = (\vec a, x_0)$ with $x_0 \in \underline{X}_\varnothing$, $x_0 f \ne x_0$, and $S = \operatorname{supp}(\hat X)$.

| Definition 2 requires | Check |
|---|---|
| an endomorphism | $\hat f : \hat X \to \hat X$, a morphism of $\langle\Delta\rangle$. |
| a witness in the object | $\hat x_0 \in \hat X$. |
| a finite $S \supseteq \operatorname{supp}$ of the object | $S = \operatorname{supp}(\hat X) = \operatorname{supp}(\vec a) = \operatorname{supp}(X)$, with equality. |
| item 1, first half: identity on the relatives of the witness over $S$ that are fresh for the support of the endomorphism itself | The set in question is $\underline{[\hat x_0]_S}_{\operatorname{supp}(\hat f)}$. Since $\operatorname{Aut}_S(\mathbb{A})$ fixes $\vec a$, $[\hat x_0]_S = \{\vec a\} \times [x_0]_S$; $\operatorname{supp}_S((\vec a,y)) = \operatorname{supp}_S(y)$; $\operatorname{supp}(\hat f) = \operatorname{supp}(f)$. So the set equals $\{\vec a\} \times \underline{[x_0]_S}_{\operatorname{supp}(f)}$, as the first bullet claims. For $y$ in $\underline{[x_0]_S}_{\operatorname{supp}(f)}$: $y = x_0^{\sigma}$ with $\sigma \in \operatorname{Aut}_S(\mathbb{A})$, so $y \in X$, $\lvert \operatorname{supp}_X(y) \rvert = \lvert \operatorname{supp}_X(x_0) \rvert = \dim X$, and $\operatorname{supp}_X(y) = \operatorname{supp}_S(y)$ avoids $\operatorname{supp}(f)$. So $y \in \underline{X}_{\operatorname{supp}(f)}$ and $yf = y$ by Claim 15. |
| item 1, second half: the witness is moved | $\hat x_0 \hat f = (\vec a, x_0 f) \ne \hat x_0$. |
| item 2, Loss | Equivalent to the text's "$\operatorname{supp}_S(x_0) \not\subseteq \operatorname{supp}_S(x_0 f)$" (N2). |
| item 2, Trap, if Loss fails | Then $\operatorname{supp}_S(x_0) \subseteq \operatorname{supp}_S(x_0 f)$. $\lvert \operatorname{supp}_S(x_0) \rvert = \dim X$ because $x_0 \in \underline{X}_\varnothing$ and $S = \operatorname{supp}(X)$; $\lvert \operatorname{supp}_S(x_0 f) \rvert \le \dim X$ by (A2), since $x_0 f \in X$. So the two sets are equal and $x_0 f \in \underline{X}_\varnothing$. "Similarly as above": the computation of the first-half row with $x_0 f$ in place of $x_0$ (it only used that the point is in $\underline{X}_\varnothing$) shows that $\underline{[\hat x_0 \hat f]_S}_{\operatorname{supp}(\hat f)} = \{\vec a\} \times \underline{[x_0 f]_S}_{\operatorname{supp}(f)} \subseteq \{\vec a\} \times \underline{X}_{\operatorname{supp}(f)}$ is fixed pointwise. |

So $\hat f$ would be a pump in $\langle\Delta\rangle$, contradicting pumplessness. The restriction to $x_0 \notin \underline{X}_{\operatorname{supp}(f)}$ in the first sentence of the proof is harmless (the other points are fixed by Claim 15) and is not needed by the argument.

Where the hypotheses enter: generic triviality only through Claim 15 (first-half row and Trap row); pumplessness only in the final contradiction.

### 3.4 Claim 17 (opposite morphism)

- Meaning of the statement: $\operatorname{supp}_{(X,Y)}$ of the morphism is $\operatorname{supp}(g_S) \setminus \operatorname{supp}(X,Y)$ (N5).
- Existence of a finitary $\pi$ with $\hat X^{\pi} = \hat Y$, and $\pi^n = \mathrm{id}$ for some $n \ge 1$: G2, item 1.
- Each displayed morphism is $(\hat X \xrightarrow{\hat f} \hat Y)^{\pi^k}$, $k = 1, \dots, n-1$; its label $\{\vec a^{\pi^k} \mapsto \vec a^{\pi^{k+1}}\} \times f^{\pi^k}$ and its endpoints are as displayed; it lies in $\langle\Delta\rangle$; consecutive morphisms are composable; the composite goes from $\hat Y$ to $\hat X$ (G2, item 2).
- Case $n = 1$: then $\pi = \mathrm{id}$, $\hat Y = \hat X$, the chain is empty, and the identity of $\hat Y$ is a morphism of $\langle\Delta\rangle$ because $\hat Y$ is an object. Case $n = 2$: the chain is the single morphism $\hat f^{\pi} : \hat X^{\pi} \to \hat X$. If $\hat X = \hat Y$ but a non-trivial $\pi$ fixing $\operatorname{supp}(X)$ was chosen, the chain consists of conjugates of $\hat f$ that are endomorphisms of $\hat X$; still fine.
- $g_S$: G2, item 3. The support condition in the statement holds by the definition of the notation $\underline{[\,\cdot\,]_{\operatorname{supp}(X,Y)}}_{S}$. It does not matter whether $S$ meets $\operatorname{supp}(X,Y)$.
- Only finite order of $\pi$ is used, more precisely only $\hat X^{\pi^n} = \hat X$.
- The construction cannot be shortened by choosing $\pi$ to be an involution: for $\vec a = (1,2,3)$, $\vec b = (2,3,1)$ every permutation with $\vec a^{\pi} = \vec b$ restricts to the 3-cycle on $\{1,2,3\}$, so the least $n$ with $\hat X^{\pi^n} = \hat X$ is $3$. So powers of $\pi$ are really needed.

### 3.5 Claim 18 (general morphisms)

Statement.
- $\underline{X}_{\operatorname{supp}(X,Y)} = \underline{X}_{\operatorname{supp}(Y)}$: correct by (A1). Likewise $\underline{Y}_{\operatorname{supp}(X,Y)} = \underline{Y}_{\operatorname{supp}(X)}$.
- $x^{\vec a \mapsto \vec b}$ is defined exactly for the $x$ in question ($\operatorname{supp}_X(x) \cap \operatorname{supp}(Y) = \varnothing$).
- Parenthetical remark: $\underline{X}_{\operatorname{supp}(f,Y)} = \underline{X}_{\operatorname{supp}(X,f,Y)}$ by (A4), so this is Claim 15.
- Bijectivity and inverse: true, by (A5); see G3.

Proof.
- "Then $x^{\vec a \mapsto \vec b} \in \underline{Y}_{\operatorname{supp}(X)}$: observe that $\operatorname{supp}_Y(x^{\vec a \mapsto \vec b}) = \operatorname{supp}_X(x)$ is disjoint from $\operatorname{supp}(X,Y)$, and recall that $\dim(Y) = \dim(X) = \lvert \operatorname{supp}_X(x) \rvert$": correct, by (A5); $\dim Y = \dim X$ because $Y = X^{\rho}$.
- "Put $S = \operatorname{supp}_Y(x^{\vec a \mapsto \vec b})$": a finite set, equal to $\operatorname{supp}_X(x)$. Claim 17 then gives $\hat g_S : \hat Y \to \hat X$ in $\langle\Delta\rangle$ with $(\operatorname{supp}(g_S) \setminus \operatorname{supp}(X,Y)) \cap S = \varnothing$.
- The composite $\hat g_S \hat f$ is an endomorphism of $\hat Y$ in $\langle\Delta\rangle$, and $x^{\vec a \mapsto \vec b} \in \underline{Y}_{\operatorname{supp}(X)} \subseteq \underline{Y}_\varnothing$; so Claim 16 (with $\vec b, Y, g_S f$ in place of $\vec a, X, f$) gives $x^{\vec a \mapsto \vec b} (g_S f) = x^{\vec a \mapsto \vec b}$.
- Freshness for $g_S$: $S$ is disjoint from $\operatorname{supp}(X,Y)$ and from $\operatorname{supp}(g_S) \setminus \operatorname{supp}(X,Y)$, and $\operatorname{supp}(g_S)$ is contained in the union of these two sets; so $S \cap \operatorname{supp}(Y, g_S, X) = \varnothing$ and $x^{\vec a \mapsto \vec b} \in \underline{Y}_{\operatorname{supp}(Y, g_S, X)}$. Claim 15 for the morphism $\hat g_S : \hat Y \to \hat X$ (renaming $\vec b \mapsto \vec a$) gives $x^{\vec a \mapsto \vec b} g_S = (x^{\vec a \mapsto \vec b})^{\vec b \mapsto \vec a} = x$; the last equality holds because $\rho^{-1}$ is an admissible permutation for the renaming $\vec b \mapsto \vec a$.
- Conclusion $x^{\vec a \mapsto \vec b} = (x^{\vec a \mapsto \vec b} g_S) f = x f$: correct (diagrammatic composition).

---

## 4. Answers to the specific questions in the brief

1. *Do Claims 12 and 13 apply with $\Sigma = \Delta$? Is $(\dagger)$ proved for every morphism, identities included?* Yes and yes (3.1, 3.2). The only weak point is that the first step uses the half of Claim 13 that has no written proof (G1).
2. *Claim 16: does the alleged pump satisfy Definition 2 exactly as written?* Yes; table in 3.3. The identification $\underline{X}_{\operatorname{supp}(X)} = \underline{X}_\varnothing$ is correct (A1). Generic triviality is used (through Claim 15) for the identity on the fresh relatives of $x_0$ and, in the Trap case, of $x_0 f$; pumplessness is used once, for the contradiction.
3. *Claim 17.* A finitary $\pi$ exists and has finite order; each $f^{\pi^k}$ is a morphism of $\langle\Delta\rangle$ from $\hat X^{\pi^k}$ to $\hat X^{\pi^{k+1}}$ because $\langle\Delta\rangle$ is closed under permutations and $\hat Y^{\pi^k} = \hat X^{\pi^{k+1}}$; the chain composes; $n = 1$ is handled correctly; $g_S$ is well defined and satisfies the support claim (G2, 3.4). $\operatorname{supp}_{(X,Y)}$ of the morphism means $\operatorname{supp}(g_S) \setminus (\operatorname{supp}(X) \cup \operatorname{supp}(Y))$ (N5).
4. *Claim 18.* Every step is valid (3.5). $x^{\vec a \mapsto \vec b}$ is in the stated generic set; the choice of $S$ is legitimate; Claim 16 applies to $g_S f$; the freshness needed to apply Claim 15 to $g_S$ holds; $\underline{X}_{\operatorname{supp}(X,Y)} = \underline{X}_{\operatorname{supp}(Y)}$ is right; the bijectivity statement is true but not proved in the text (G3).
5. *Degenerate cases.* All four claims hold in each of them (Section 5).

---

## 5. Degenerate cases

- **Rank $r = 0$.** Then $\operatorname{supp}_X(x) = \varnothing$ for all $x \in X$, so $\underline{X}_{T} = X$ for every $T$. $(\dagger)$ says that every generator is the renaming on all of $X$; Claim 15 says the same for all morphisms; Claims 16 and 18 are then immediate from Claim 15 and do not need pumplessness (in Claim 16, $\underline{X}_\varnothing \setminus \underline{X}_{\operatorname{supp}(f)} = \varnothing$; in Claim 18, $S = \varnothing$). In particular $\langle\Delta\rangle$ has at most one morphism for each ordered pair of objects, in agreement with Lemma D(a).
- **$X = Y$ and $\vec a = \vec b$.** Claim 18 reduces to Claim 16: $\underline{X}_{\operatorname{supp}(X,X)} = \underline{X}_\varnothing$ and $x^{\vec a \mapsto \vec a} = x$. In the proof, Claim 17 with $\pi = \mathrm{id}$ gives $g = \mathrm{id}$, whose $\operatorname{supp}(X,Y)$-orbit is a singleton, so $g_S = \mathrm{id}$ and $g_S f = f$.
- **$X = Y$ as sets, $\vec a \ne \vec b$** (two enumerations of the same support, both named objects in one orbit; Example E5). Then $\operatorname{supp}(X,Y) = \operatorname{supp}(X)$, so $\underline{X}_{\operatorname{supp}(Y)} = \underline{X}_\varnothing$ and Claim 18 determines $f$ on all generic points; the renaming is in general not the identity. The proofs go through unchanged ($\pi$ permutes $\operatorname{supp}(X)$).
- **Objects with empty support.** Then $\vec a = ()$, the orbit of objects is a single object, every morphism is an endomorphism, $S = \varnothing$ in Claim 16, $\pi = \mathrm{id}$ in Claim 17, and Claim 18 coincides with Claim 16.
- **Partially overlapping names**, e.g. $\vec a = (1,2)$, $\vec b = (2,3)$: $\pi$ is forced to be the 3-cycle on $\{1,2,3\}$, $n = 3$, the chain has two morphisms. Fine.
- **Degree $d > 1$**, several generic orbits: nothing changes; $(\dagger)$ forbids permuting the generic orbits.

---

## 6. Examples and stress tests

All objects below are named; I describe $X$ and the function $f$ and leave the tags $\{\vec a\} \times$ implicit when convenient.

**E1 (the Trap clause is needed for Claim 16).** $X = \mathbb{A}^{(2)}$ (empty support, $\vec a = ()$, $\dim 2$, $\deg 1$). For an atom $c$ let $f_c$ swap $(c,d) \leftrightarrow (d,c)$ for all $d \ne c$ and fix all other pairs; $\operatorname{supp}(f_c) = \{c\}$. $\Delta = \{f_c : c \in \mathbb{A}\}$ is generically trivial ($f_c$ is a bijection and is the identity on $\underline{X}_{\{c\}}$). $f_c$ moves the generic point $x_0 = (c,d)$. With $S = \varnothing$: no Loss ($\operatorname{supp}(x_0 f_c) = \{c,d\}$), but Trap holds, exactly as in the second bullet of the proof of Claim 16. Every morphism of $\langle\Delta\rangle$ preserves the set of atoms of each pair, so Loss never holds for any witness: with a Loss-only definition of pump this $\Delta$ would be "pumpless" while Claim 16 fails for it. $\langle\Delta\rangle$ is orbit-infinite ($f_{c_1} \cdots f_{c_n}$ has support $\{c_1, \dots, c_n\}$), consistent with Claim 4.

**E2 (pumpless; generic to non-generic; Claim 18 is sharp).** $X_a = \{a\} \times \mathbb{A}$, $f_{ab} : (a,c) \mapsto (b,c)$ for all $c \in \mathbb{A}$, $\Delta = \{f_{ab} : a \ne b\}$. Then $f_{ab} f_{bc} = f_{ac}$ and $f_{ab} f_{ba} = \mathrm{id}$, so $\langle\Delta\rangle$ is orbit-finite and pumpless. Claim 18 holds on $\underline{X_a}_{\{b\}} = \{(a,c) : c \ne a, b\}$. The point $(a,b)$ is generic in $X_a$ but is sent to $(b,b)$, which is not generic in $X_b$; and the non-generic point $(a,a)$ is sent to the generic point $(b,a)$. So Claim 18 cannot be extended to $\underline{X}_\varnothing$ (N9), while Claim 16 does hold on all of $\underline{X_a}_\varnothing$ for the endomorphism $f_{ab} f_{ba}$.

**E3 (pumpless; not injective; support larger than the names).** $X_a = \{a\} \times (\mathbb{A} \sqcup \{\bot\})$; for distinct $a, b, e$ let $f_{ab,e}$ send $(a,c) \mapsto (b,c)$ for all atoms $c$ and $(a,\bot) \mapsto (b,e)$; $\operatorname{supp}(f_{ab,e}) = \{a,b,e\}$. $\langle\Delta\rangle$ consists of the identities and the maps of the same shape with arbitrary $a, b$ and $e \ne a$ (three orbits); its endomorphisms move only $(a,\bot)$, whose orbit over any $S$ is a singleton, so there is no pump. Here $x = (a,e)$ lies in $\underline{X_a}_{\operatorname{supp}(Y)}$ but not in $\underline{X_a}_{\operatorname{supp}(f,Y)}$: $(\dagger)$ is silent about it, and Claim 18 correctly predicts $x f = (b,e)$. In the proof, $S = \{e\}$ and $g_S = f_{ba,e''}$ with $e'' \ne e$. Also $(a,\bot) \mapsto (b,e)$, so $f$ is not injective and $f^{-1}(\underline{Y}_{\operatorname{supp}(X,Y)})$ is strictly larger than $\underline{X}_{\operatorname{supp}(X,Y)}$ (N8).

**E4 (Loss).** $X_a = \{a\} \times \mathbb{A}$; $f_{ab} : (a,c) \mapsto (b,c)$ for $c \ne a$ and $(a,a) \mapsto (b,b)$. Generically trivial. The endomorphism $f_{ab} f_{ba}$ of $\hat X_a$ sends the generic point $(a,b) \mapsto (b,b) \mapsto (a,a)$: by the proof of Claim 16 it is a pump with Loss (the atom $b$ is lost). Similarly, if $f_{ab}$ is the action of the transposition $(a\ b)$, so that $(a,b) \mapsto (b,a)$ and $(a,a) \mapsto (b,b)$, then $f_{ab} f_{ba} = \mathrm{id}$ but $f_{ab} f_{bc} f_{ca}$ swaps the generic points $(a,b)$ and $(a,c)$ of $X_a$: again a pump with Loss. Both categories are orbit-infinite (the first contains maps killing arbitrarily many atoms, the second all finitary permutations fixing $a$).

**E5 (same set, different names).** $X_{ab} = \{a,b\} \times \mathbb{A}$, with the two named objects $\{(a,b)\} \times X_{ab}$ and $\{(b,a)\} \times X_{ab}$ (same orbit). The action of the transposition $(a\ b)$ is a morphism between them that satisfies $(\dagger)$, and Claim 18 says that every morphism between them in a pumpless generically trivial $\Delta$ must swap the first coordinate on all generic points $(u,c)$, $c \notin \{a,b\}$. The identity function of the set $X_{ab}$, viewed as a morphism between these two named objects, violates $(\dagger)$; viewed as an endomorphism of either, it satisfies it. So the renaming depends on the enumerations, as it should, and the proofs handle $\operatorname{supp}(X) = \operatorname{supp}(Y)$ correctly ($\pi = (a\ b)$, $n = 2$).

**6.6 Mechanical test of Claims 17 and 18.** I wrote a small exact (symbolic, infinite atom set) checker for the following family.

- Objects: $\hat X_{\vec a} = \{\vec a\} \times X_{\vec a}$ with $X_{\vec a} = \{\vec a\} \times (\mathbb{A} \sqcup B)$, where $\vec a$ has length 1 or 2 and $B$ is a set of one or two equivariant extra points. Dimension 1; the generic points are $(\vec a, c)$ with $c \notin \vec a$.
- A morphism $\hat X_{\vec a} \to \hat X_{\vec b}$ is a finite exception table $E$: $(\vec a, p) \mapsto (\vec b, E(p))$ for $p$ in the table and $(\vec a, p) \mapsto (\vec b, p)$ otherwise. Its least support consists of the atoms occurring in $\vec a$, $\vec b$ and $E$; it satisfies $(\dagger)$ and is top. Composition and the action of permutations are computed exactly.
- In this family Definition 2 specialises (for arbitrary $S$, derived by hand) to: an endomorphism is a pump if and only if its table has an atom key outside $\vec a$. Indeed a witness must be a generic point outside $S$, its fresh relatives are fixed automatically, and Loss is then automatic.
- For each $\Delta$ (the orbit of one generator, or of one generator between distinct objects together with one endomorphism generator) $\langle\Delta\rangle$ is computed up to orbits by breadth-first search, with limits on the support size and on the number of orbits; the result is exact whenever the search closes within the limits, and the search stops as soon as a pump is found.

Generator shapes: $(0) \to (1)$ with one or two extra atoms and one or two extra points; $(0) \to (0)$; pairs of the two; and $(0,1) \to \vec b$ for $\vec b \in \{(1,0), (1,2), (2,0), (0,2), (2,1), (2,3)\}$. The shapes $(0,1) \to (1,2)$ and $(0,1) \to (2,0)$ are the ones where the chain of Claim 17 needs $n = 3$.

Result: 29 555 categories. 29 114 contain a pump (for 12 of them, all of shape $(0,1) \to (1,2)$ or $(0,1) \to (2,0)$, the pump was found only after raising the search limits). The other 441 are orbit-finite and pumpless, and in every one of them (i) every morphism has an opposite morphism, as in Claim 17, and (ii) no morphism has an exception at an atom outside $\vec a \cup \vec b$, which is Claim 18. In 238 of the 441 some generator does act non-canonically on a generic point of its domain, always one of the form $(\vec a, c)$ with $c \in \vec b \setminus \vec a$; this is the sharpness of N9. In the shape $(0,1) \to (1,0)$, where $\operatorname{supp}(X) = \operatorname{supp}(Y)$, none of the 64 pumpless categories has such an exception, as Claim 18 predicts. For the first shape I also ran the search without stopping at the first pump: none of the orbit-finite categories contains a pump (consistent with Claim 4).

Limits of this test: dimension 1 only, so Trap never occurs and the statement of Claim 16 is tautological in the family (that is what the specialisation of Definition 2 says); E1 covers Trap by hand. The script is in the temporary location `/private/tmp/claude-501/s/270017679149/scratchpad/sec5/stress.py` (it is not part of the repository and may be cleaned up).

---

## 7. What I relied on from outside my part, and what I did not verify

Relied on, and re-derived:
- Claim 11: that $f^{\ast}$ is a well-defined function on all of $X^{\ast}$, and the fact from its third item that $\operatorname{supp}_{(X,f,Y)}(xf) = \operatorname{supp}_{(X,f,Y)}(x)$ for $x \in \underline{X}_{\operatorname{supp}(X,f,Y)}$ (this is where "top" is used). Correct.
- Claim 12 (functoriality and invariance). Correct. Its proof silently uses that for $x \in \underline{X}_{\operatorname{supp}(X,f,Y,g,Z)}$ the point $xf$ lies in $\underline{Y}_{\operatorname{supp}(Y,g,Z)}$ with $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$; this follows from the fact just quoted together with (A2) and $\dim Y = \dim X$. I mention it for the referee of Section 4; it is not an error.
- Claim 13, direction from $\hat f^{\ast} = \mathrm{id}_{W^{\ast}}$ to $(\dagger)$: correct as written. The other direction: true, proof missing (G1).
- Definition 14, the notation $x^{\vec a \mapsto \vec b}$ (well defined; (A5)) and $\underline{X}_{T}$; Claim 10 (used only in S5).
- Definition 2, exactly as written. I did not use Remark 3.

Interface with Section 6 (statements only): Claim 19 invokes Claim 18 as "$f_1 \cdots f_n$ maps $\{\vec a_0\} \times \underline{X_0}_{\vec a_n}$ bijectively to $\{\vec a_n\} \times \underline{X_n}_{\vec a_0}$ via $x \mapsto x^{\vec a_0 \mapsto \vec a_n}$", and Claim 20 invokes Claim 18 for a morphism $\hat X_i^{\pi} \to \hat X_i$ and Claim 16 for an endomorphism $\lambda$. In each case the statement of Section 5 has the form that is invoked. Claim 17 is not used outside the proof of Claim 18.

Not verified (outside my part): Lemma 1, Remark 3, Claim 4, Sections 3, 6 and 7, Lemma B, Lemma C, and the proofs of Claims 19 and 20. Within my part there is nothing that I left unverified.
