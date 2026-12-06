# Review 7: Claim 20 - the quotient $\Delta'$ has no pumps

**Scope.** Section 6, Claim 20 ("Since $\langle\Delta\rangle$ has no pumps, neither does $\langle\Delta'\rangle$") and its proof, only.
Taken as given: Definition 2 (pump), Remark 3, the four remarks in the footnote at the start of Section 1, the standing assumptions of Section 5, Claims 15, 16 and 18, the definition of $\Delta'$ and of the maps $f_{\vec c}$ at the start of Section 6, and the exit sets $E_i$ from the proof of Claim 19.

Contents: 1. Verdict. 2. Notation and standard facts. 3. Sentence-by-sentence check. 4. Degenerate cases. 5. Findings (ERROR / GAP / NOTE). 6. Stress tests. 7. Simplifications. 8. Suggested edits to the text. 9. Coverage.

---

## 1. Verdict

- **No ERROR found.** I checked every sentence of the proof and re-derived every equality. Under the standing assumptions of Section 5, Claim 20 is proved by the argument in the text. Confidence: high (about 95%; the residual doubt is the usual one for a hand check, not a specific suspicion).
- **Four GAPs**, all small and all closed below by one or two sentences each. GAPs 1 and 4 are the same missing step: an appeal to the third remark of the footnote in Section 1 ("$X \xrightarrow{f} X$ fixes some $y \in \underline{[x]_S}_{T \cup \mathrm{supp}(f)}$ iff it fixes all of them"), which is needed whenever the proof passes from one "freshness set" to another. GAP 2 is the "it is easy to check" in the non-$\bot$ case, which I carried out in full (loss case and trap case; the trap case needs the same remark once more). GAP 3 is the justification of "hence fixed by $f_1 \cdots f_n$ and by $(f_1 \cdots f_n)^\pi$" in the bullet "Generic identity".
- **NOTES**: ordering of two sentences, a few abuses of notation, and the observation that the triple $(\lambda, (\vec a_i, z), S')$ is a pump only inside the proof by contradiction (this is fine, but see Example C).
- **SIMPLIFICATIONS**: an explicit choice of $\zeta$ that makes "fixed by $(f_1 \cdots f_n)^\pi$" a one-line computation; a corollary of Claim 16 that merges the bullets "$z\lambda \neq z$" and "Trap"; a transfer lemma that replaces "it is easy to check" here and also most of the proofs of Claim 7 and Lemma B(b).
- The stress test (Example B in Section 6) shows that the conjugation by $\pi$ and the move of the loop from $X_0$ to $X_i$ cannot be dropped: there the obvious triple $(f_1 \cdots f_n, (\vec a_0, x), S)$ is not a pump, while the triple of the proof is.

---

## 2. Notation and standard facts

### 2.1 Notation used in this report

The proof considers a composite of generators of $\Delta'$ with common tag $\vec c$, coming from generators $(\{\vec a_{j-1}\} \times X_{j-1} \xrightarrow{\cdots \times f_j} \{\vec a_j\} \times X_j) \in \Delta$, $j = 1, \dots, n$, with $\vec a_0 = \vec a_n$ and $X_0 = X_n$. I write:

- $F = f_1 \cdots f_n : X_0 \to X_0$, and $G = \{\vec a_0 \mapsto \vec a_0\} \times F$ for the corresponding endomorphism of $\{\vec a_0\} \times X_0$ in $\langle\Delta\rangle$. Note $\mathrm{supp}(G) = \mathrm{supp}(F)$, since the support of the graph of $F$ contains $\mathrm{supp}(X_0) = \mathrm{supp}(\vec a_0)$.
- $F_{\vec c} = f_{1,\vec c} \cdots f_{n,\vec c}$, and $F' = \{(\vec a_0,\vec c) \mapsto (\vec a_0,\vec c)\} \times F_{\vec c}$ for the endomorphism of $\langle\Delta'\rangle$ that is assumed to be a pump. **Warning:** $F_{\vec c}$ is the composite of the quotiented generators; in general it is not $(F)_{\vec c}$ (see Note 3).
- $W_0 = X_0 \setminus \underline{X_0}_{\vec c}$, so the object of $\langle\Delta'\rangle$ in question is $\{(\vec a_0,\vec c)\} \times (W_0 \sqcup \{\bot\})$.
- In the main case: $u = f_1 \cdots f_i : X_0 \to X_i$ and $v = f_{i+1} \cdots f_n : X_i \to X_0$, so $F = uv$ and $\lambda = v\,F^\pi\,u$; and $A = \mathrm{supp}(x) \setminus S$.
- $B^\pi$ denotes the image of a set of atoms $B$ under $\pi$ (the text writes $\pi(B)$).

### 2.2 Standard facts about nominal sets that I use

- (N1) $\mathrm{supp}(x^\pi) = \mathrm{supp}(x)^\pi$; $(xf)^\pi = x^\pi f^\pi$; $\mathrm{supp}(xf) \subseteq \mathrm{supp}(x) \cup \mathrm{supp}(f)$; $f^\tau = f$ whenever $\tau$ fixes $\mathrm{supp}(f)$ pointwise; the support of a composite is contained in the union of the supports of the factors.
- (N2) $\mathrm{supp}(\{t\} \times W) = \mathrm{supp}(t) \cup \mathrm{supp}(W)$ for $W \neq \varnothing$, and the support of a tuple is the union of the supports of its entries.
- (N3) Homogeneity of $(\mathbb{A}, =)$: every injection between finite sets of atoms extends to a permutation of $\mathbb{A}$. Consequently, for finite $S, T$, the set $\underline{[x]_S}_T$ is non-empty and is a single orbit under $\mathrm{Aut}_{S \cup T}(\mathbb{A})$.
- (N4) The third remark of the footnote in Section 1. I re-derived it: let $y_1, y_2 \in \underline{[x]_S}_{T \cup \mathrm{supp}(f)}$; by (N3) there is $\tau \in \mathrm{Aut}_{S \cup T \cup \mathrm{supp}(f)}(\mathbb{A})$ with $y_1^\tau = y_2$; if $y_1 f = y_1$ then $y_2 f = y_1^\tau f^\tau = (y_1 f)^\tau = y_2$. I use it in the following form (take $T = \varnothing$, and note $\underline{[x]_S}_{T'} \subseteq \underline{[x]_S}_{\mathrm{supp}(f)}$ for $T' \supseteq \mathrm{supp}(f)$):

  > **(R3)** If $f$ fixes one element of $\underline{[x]_S}_{T'}$ for some finite $T' \supseteq \mathrm{supp}(f)$, then $f$ is the identity on $\underline{[x]_S}_{\mathrm{supp}(f)}$.

---

## 3. Sentence-by-sentence check of the proof of Claim 20

### 3.1 "Any composition in $\langle\Delta'\rangle$ must be of the form ... composable generators of $\Delta'$ agree on their tags, so $\vec c$ is the same throughout."

Correct.

- *Common tag.* The codomain of a generator of $\Delta'$ is $\{(\vec b,\vec c)\} \times ((Y \setminus \underline{Y}_{\vec c}) \sqcup \{\bot\})$. It is non-empty (it contains $\bot$), so it determines its tag $(\vec b, \vec c)$. If it equals the domain $\{(\vec a',\vec c')\} \times (\cdots)$ of the next generator, then $(\vec b,\vec c) = (\vec a',\vec c')$. There is no ambiguity between "pair of tuples" and "concatenation": all names of objects of $\Delta$ have the same length, because the objects form one orbit. So $\vec b = \vec a'$ and $\vec c = \vec c'$.
- *Composable generators of $\Delta$.* From $\vec b = \vec a'$ we get $Y = X'$: both $\{\vec b\} \times Y$ and $\{\vec a'\} \times X'$ are $\{\vec s^\sigma\} \times Z^\sigma$ and $\{\vec s^{\sigma'}\} \times Z^{\sigma'}$ with $\vec s^\sigma = \vec s^{\sigma'}$; then $\sigma'\sigma^{-1}$ fixes $\vec s$, which enumerates $\mathrm{supp}(Z)$, so $Z^{\sigma'} = Z^{\sigma}$. This is the sentence "Each such object determines its tag $(\vec a, \vec c)$, and hence also $X$" after the definition of $\Delta'$. So the generators $f_j$ of $\Delta$ underlying consecutive generators of $\Delta'$ are composable.
- *Choice of the $f_j$.* A generator of $\Delta'$ may come from several generators of $\Delta$ (they may differ on $\underline{X}_{\vec c}$ or on points sent into $\underline{Y}_{\vec c}$). Any choice will do; the proof uses only one fixed choice.
- *Identities.* The identities of $\langle\Delta'\rangle$ are the case $n = 0$ of the display; they are not pumps (Definition 2 asks $x f \neq x$), and the rest of the proof makes sense only for $n \geq 1$. See Note 1.

### 3.2 "Suppose this were a pump, as witnessed by $\alpha$ in this object and $S \supseteq$ the support of this object. As domain and codomain coincide, $\vec a_0 = \vec a_n$, hence $X_0 = X_n$; and $S \supseteq \mathrm{supp}(\vec a_0, \vec c) = \mathrm{supp}(X_0, \vec c)$."

Correct. Equal objects have equal tags, so $\vec a_0 = \vec a_n$, and then $X_0 = X_n$ as in 3.1. By (N2) the support of the object is $\mathrm{supp}(\vec a_0,\vec c) \cup \mathrm{supp}(W_0 \sqcup \{\bot\})$; the second set is contained in $\mathrm{supp}(X_0) \cup \mathrm{supp}(\vec c)$, and $\mathrm{supp}(\vec a_0) = \mathrm{supp}(X_0)$ because $\vec a_0$ enumerates $\mathrm{supp}(X_0)$. So the support of the object is exactly $\mathrm{supp}(X_0) \cup \mathrm{supp}(\vec c)$, and Definition 2 gives $S \supseteq \mathrm{supp}(X_0,\vec c)$. In particular the atoms of $\vec c$ always lie in $S$.

Two consequences used silently later:

- (C1) $\mathrm{Aut}_S(\mathbb{A})$ fixes the tag and preserves $W_0$. Hence for $\alpha = ((\vec a_0,\vec c),x)$ with $x \in W_0$ and any finite $T$: $\underline{[\alpha]_S}_T = \{(\vec a_0,\vec c)\} \times \underline{[x]_S}_T$ and $[x]_S \subseteq W_0$.
- (C2) $\mathrm{supp}_S(\alpha) = \mathrm{supp}(x) \setminus S$.

### 3.3 "For $w \in X_0 \setminus \underline{X_0}_{\vec c}$, either $w f_1 \cdots f_j \notin \underline{X_j}_{\vec c}$ for all $j$ and then $w f_{1,\vec c} \cdots f_{n,\vec c} = w f_1 \cdots f_n$, or $w f_{1,\vec c} \cdots f_{n,\vec c} = \bot$."

Correct, by induction on $j$: as long as $w f_1 \cdots f_k \notin \underline{X_k}_{\vec c}$ for all $k \leq j$, we have $w f_{1,\vec c} \cdots f_{j,\vec c} = w f_1 \cdots f_j$; at the first $j$ with $w f_1 \cdots f_j \in \underline{X_j}_{\vec c}$ the map $f_{j,\vec c}$ produces $\bot$, which every later $f_{k,\vec c}$ fixes. I use it in the form:

> **(D)** If $w \in W_0$ and $w F_{\vec c} \neq \bot$, then $w f_1 \cdots f_j \notin \underline{X_j}_{\vec c}$ for every $j$, and $w F = w F_{\vec c}$.

### 3.4 "Since $S \supseteq \mathrm{supp}(X_0, \vec c)$, the generic relatives of $\alpha$ over $S$ (fresh for the supports of both functions) are fixed by $f_{1, \vec c} \cdots f_{n, \vec c}$, hence also by $f_1 \cdots f_n$."

Correct for $\alpha \neq \bot$ (for $\alpha = \bot$ the last part has no meaning; see Note 2), but this is where the proof is too quick (GAP 1).

*Which generic set does Definition 2 give?* Condition 1 for the pump $(F', \alpha, S)$ says that $F'$ is the identity on $\underline{[\alpha]_S}_{\mathrm{supp}(F')}$: the relatives of $\alpha$ over $S$ that are fresh for the support of the composite **in $\langle\Delta'\rangle$**. By the first remark of the footnote, the atoms of $S$ in $\mathrm{supp}(F')$ (tag, $\mathrm{supp}(X_0)$) play no role, so this is "fresh for $\mathrm{supp}(F_{\vec c})$". Definition 2 says nothing about $\mathrm{supp}(F)$.

*Does the "hence" follow?* Yes. Let $\alpha = ((\vec a_0,\vec c),x)$ with $x \in W_0$. By (C1), every element of $\underline{[\alpha]_S}_{\mathrm{supp}(F')}$ is $((\vec a_0,\vec c),x')$ with $x' \in \underline{[x]_S}_{\mathrm{supp}(F')} \subseteq W_0$, and $x' F_{\vec c} = x' \neq \bot$. So (D) applies and gives:

> **(E)** For every $x' \in \underline{[x]_S}_{\mathrm{supp}(F')}$: $x' f_1 \cdots f_j \notin \underline{X_j}_{\vec c}$ for all $j$, and $x' F = x' F_{\vec c} = x'$.

So $F$ is the identity on $\underline{[x]_S}_{\mathrm{supp}(F')}$, without any freshness for $\mathrm{supp}(F)$. The parenthesis "(fresh for the supports of both functions)" restricts to the smaller set $\underline{[x]_S}_{\mathrm{supp}(F') \cup \mathrm{supp}(F)}$, which is harmless.

*What is missing.* A pump of $\langle\Delta\rangle$ with endomorphism $G$ needs the identity on $\underline{[x]_S}_{\mathrm{supp}(F)}$, which is a different set: $\mathrm{supp}(F')$ and $\mathrm{supp}(F)$ are not comparable in general, even modulo $S$ (Note 3 gives examples in both directions). The step is (R3): $F$ fixes the elements of the non-empty set $\underline{[x]_S}_{\mathrm{supp}(F') \cup \mathrm{supp}(F)}$, hence

> **(E')** $F$ is the identity on $\underline{[x]_S}_{\mathrm{supp}(F)}$.

The text never states (E'). It is needed for "it is easy to check" (3.6), and it is the cleanest justification of "hence fixed by $f_1 \cdots f_n$ and by $(f_1 \cdots f_n)^\pi$" in the bullet "Generic identity" (3.10).

### 3.5 "Firstly, we cannot have $\alpha = \bot$ as it is fixed."

Correct: $\bot f_{j,\vec c} = \bot$ for all $j$, so $((\vec a_0,\vec c),\bot) F' = ((\vec a_0,\vec c),\bot)$, while Definition 2 asks $\alpha F' \neq \alpha$.

### 3.6 "Also, if $\alpha = ((\vec a_0, \vec c), x)$ and $\alpha f_{1, \vec c} \cdots f_{n, \vec c} \neq \bot$ then it is easy to check that $(f_1 \cdots f_n, (\vec a_0, x), S)$ is a pump in $\langle\Delta\rangle$."

Correct. The complete argument (GAP 2) is as follows. The endomorphism is $G = \{\vec a_0 \mapsto \vec a_0\} \times F \in \langle\Delta\rangle$, the witness is $(\vec a_0,x) \in \{\vec a_0\} \times X_0$, and $S \supseteq \mathrm{supp}(X_0) = \mathrm{supp}(\{\vec a_0\} \times X_0)$ is finite. Recall $\mathrm{supp}(G) = \mathrm{supp}(F)$ and $\underline{[(\vec a_0,x)]_S}_T = \{\vec a_0\} \times \underline{[x]_S}_T$.

1. *Condition 1.* By (E'), $F$ is the identity on $\underline{[x]_S}_{\mathrm{supp}(F)}$. And $x F_{\vec c} \neq \bot$ by the case assumption, so (D) gives $x F = x F_{\vec c}$, which differs from $x$ because $\alpha F' \neq \alpha$.
2. *Condition 2, loss case of the given pump.* The hypothesis is $\mathrm{supp}_S(\alpha) \not\subseteq \mathrm{supp}(\alpha F')$. By (C2), $\mathrm{supp}_S(\alpha) = \mathrm{supp}_S(x) = \mathrm{supp}_S((\vec a_0,x))$, a set disjoint from $S$. And $\mathrm{supp}(\alpha F') = \mathrm{supp}(\vec a_0,\vec c) \cup \mathrm{supp}(xF)$, where $\mathrm{supp}(\vec a_0,\vec c) \subseteq S$. So the hypothesis is equivalent to $\mathrm{supp}_S(x) \not\subseteq \mathrm{supp}(xF)$, which is equivalent to $\mathrm{supp}_S((\vec a_0,x)) \not\subseteq \mathrm{supp}((\vec a_0, xF))$: a loss for $(G, (\vec a_0,x), S)$.
3. *Condition 2, trap case of the given pump.* The hypothesis is that $F'$ is the identity on $\underline{[\alpha F']_S}_{\mathrm{supp}(F')}$. Put $x_1 = x F_{\vec c} = xF$. By the case assumption $x_1 \neq \bot$, so $x_1 \in W_0$, and by (C1) the hypothesis says $x_1' F_{\vec c} = x_1'$ for all $x_1' \in \underline{[x_1]_S}_{\mathrm{supp}(F')} \subseteq W_0$. These points are not $\bot$, so (D) gives $x_1' F = x_1'$. Hence $F$ is the identity on $\underline{[x_1]_S}_{\mathrm{supp}(F')}$, and by (R3) on $\underline{[xF]_S}_{\mathrm{supp}(F)}$: a trap for $(G,(\vec a_0,x),S)$.

*On the question "the relatives of the image might be sent to $\bot$ or not".* The relatives of $xF$ that the trap hypothesis speaks about (fresh for $\mathrm{supp}(F')$) are fixed by $F_{\vec c}$, so they are not sent to $\bot$, and (D) applies to them. But the trap condition for $G$ concerns the relatives fresh for $\mathrm{supp}(F)$, and some of these may meet $\mathrm{supp}(F') \setminus (\mathrm{supp}(F) \cup S)$; such a relative can be sent to $\bot$ by $F_{\vec c}$ and still be fixed by $F$ (it leaves and comes back). The argument covers them, but only through (R3), not through (D). This is the second place where the text needs the footnote remark.

This case does not use pumplessness of $\Delta$, nor Claims 15-18.

### 3.7 "So suppose that $\alpha = ((\vec a_0, \vec c), x)$ for some $x \in E_i \setminus E_{i-1}$ (...); then $y = x f_1 \cdots f_i \in \underline{X_i}_{\vec c}$."

Correct. With $\vec c$ in place of $\vec a_n$, $E_j = \{w \in W_0 : w f_{1,\vec c} \cdots f_{j,\vec c} = \bot\}$, so $E_0 = \varnothing$, $E_{j-1} \subseteq E_j$, and the remaining case $x F_{\vec c} = \bot$ is $x \in E_n$. Hence there is a unique $i \in \{1, \dots, n\}$ with $x \in E_i \setminus E_{i-1}$. Then $x f_{1,\vec c} \cdots f_{i-1,\vec c} = x f_1 \cdots f_{i-1} \in X_{i-1} \setminus \underline{X_{i-1}}_{\vec c}$, and $f_{i,\vec c}$ sends this point to $\bot$, which by definition of $f_{i,\vec c}$ means $y = x f_1 \cdots f_i \in \underline{X_i}_{\vec c}$.

Remark: in this case condition 2 of the given pump carries no information (the trap at $\bot$ holds trivially), and the proof indeed never uses it; only condition 1 is used.

### 3.8 "Let $\pi$ swap each atom of $\mathrm{supp}(x) \setminus S$ with a fresh atom, outside $C = S \cup \mathrm{supp}(x) \cup \mathrm{supp}(f_1, X_1) \cup \cdots \cup \mathrm{supp}(f_n, X_n)$. As $\pi$ fixes $S \supseteq \mathrm{supp}(X_0)$, $(f_1 \cdots f_n)^\pi$ is again an endomorphism of $\{\vec a_0\} \times X_0$; and $x^\pi$ is a generic relative of $x$ over $S$, so $x^\pi f_{1,\vec c} \cdots f_{n,\vec c} = x^\pi f_1 \cdots f_n = x^\pi$, and in particular $z = x^\pi f_1 \cdots f_i \in X_i \setminus \underline{X_i}_{\vec c}$."

Correct.

- *$\pi$ and $C$.* $\pi = \prod_{a \in A} (a\ a')$ with pairwise distinct $a' \notin C$; it is an involution, fixes $C \setminus A$ pointwise (in particular $S$ and $\mathrm{supp}(\vec c)$), and $A^\pi \cap C = \varnothing$. The set $C$ contains $S$, $\mathrm{supp}(\vec c)$, $\mathrm{supp}(X_j)$ for all $j$, $\mathrm{supp}(F)$, $\mathrm{supp}(u)$, $\mathrm{supp}(v)$ and $\mathrm{supp}(y)$ by (N1). It also contains $\mathrm{supp}(F')$: each $f_{j,\vec c}$ is defined from $f_j$, $X_{j-1}$, $X_j$ and $\vec c$, hence is supported by $\mathrm{supp}(f_j, X_j) \cup \mathrm{supp}(\vec c)$, and the tag is supported by $S$. The last inclusion is what the next step needs, and the text does not say it.
- *$(f_1 \cdots f_n)^\pi$.* It is $f_1^\pi \cdots f_n^\pi$ with $f_j^\pi \in \Delta$ ($\Delta$ is equivariant), so it is a morphism of $\langle\Delta\rangle$; its domain and codomain are $\{\vec a_0^\pi\} \times X_0^\pi = \{\vec a_0\} \times X_0$ since $\pi$ fixes $\mathrm{supp}(X_0) = \mathrm{supp}(\vec a_0)$ pointwise. The text says "endomorphism of $\{\vec a_0\} \times X_0$"; "of $\langle\Delta\rangle$" should be added, since this is what is used.
- *"$x^\pi$ is a generic relative of $x$ over $S$".* For the next equalities, "generic relative" must mean: fresh for $\mathrm{supp}(F')$, i.e. $x^\pi \in \underline{[x]_S}_{\mathrm{supp}(F')}$. This holds: $\pi \in \mathrm{Aut}_S(\mathbb{A})$ and $\mathrm{supp}_S(x^\pi) = A^\pi$ is disjoint from $C \supseteq \mathrm{supp}(F')$. Then (E) gives, in this order: $x^\pi F_{\vec c} = x^\pi$ (condition 1 of the given pump); hence $x^\pi F = x^\pi F_{\vec c}$ and $x^\pi f_1 \cdots f_j \notin \underline{X_j}_{\vec c}$ for all $j$ (by (D), because $x^\pi \neq \bot$). The case $j = i$ is $z \in X_i \setminus \underline{X_i}_{\vec c}$. Freshness for $\mathrm{supp}(F)$ is not needed here.

### 3.9 "We claim that $(\lambda, (\vec a_i, z), S')$ is a pump in $\langle\Delta\rangle$, where $\lambda = (f_{i+1} \cdots f_n)(f_1 \cdots f_n)^\pi (f_1 \cdots f_i) \in \mathrm{End}(\{\vec a_i\} \times X_i)$, $S' = S \cup \mathrm{supp}(f_1 \cdots f_i, X_i)$."

The data are well defined.

- $\lambda = v\,F^\pi\,u$ is composable: $X_i \xrightarrow{v} X_n = X_0 \xrightarrow{F^\pi} X_0 \xrightarrow{u} X_i$, and $\{\vec a_i \mapsto \vec a_i\} \times \lambda$ is a composite of the generators $f_{i+1}, \dots, f_n, f_1^\pi, \dots, f_n^\pi, f_1, \dots, f_i$ of $\Delta$ (for $i = n$, $v$ is the identity of $X_0$ and $\lambda = F^\pi F$). So it is an endomorphism of $\{\vec a_i\} \times X_i$ in $\langle\Delta\rangle$. As for $G$, its support equals $\mathrm{supp}(\lambda)$.
- $S'$ is finite and contains $\mathrm{supp}(X_i) = \mathrm{supp}(\{\vec a_i\} \times X_i)$, as Definition 2 requires. Whether "$f_1 \cdots f_i$" in $S'$ is read as the composite or as the list of factors makes no difference below; in both readings $\mathrm{supp}(u) \subseteq S' \subseteq C$.
- $\mathrm{supp}(\lambda) \subseteq \mathrm{supp}(v) \cup \mathrm{supp}(F)^\pi \cup \mathrm{supp}(u) \subseteq C \cup C^\pi$.

### 3.10 Bullet "$z\lambda \neq z$"

> "we have $z f_{i+1} \cdots f_n = x^\pi f_1 \cdots f_n = x^\pi$ and $x^\pi (f_1 \cdots f_n)^\pi = (x f_1 \cdots f_n)^\pi = y^\pi (f_{i+1} \cdots f_n)^\pi$, so $z \lambda = y^\pi (f_{i+1} \cdots f_n)^\pi (f_1 \cdots f_i)$."

Correct: $z v = x^\pi u v = x^\pi F = x^\pi$ by 3.8; $x^\pi F^\pi = (xF)^\pi$ by definition of $F^\pi$; $(xF)^\pi = (yv)^\pi = y^\pi v^\pi$. Hence $z\lambda = x^\pi F^\pi u = y^\pi\,(v^\pi u)$. (For $i = n$: $v^\pi$ is the identity of $X_0$ and $z\lambda = y^\pi F$.)

> "The free atoms of $y^\pi$ in $X_i^\pi$ are $(\mathrm{supp}_{X_i}(y))^\pi$; like those of $y$, they avoid $\mathrm{supp}(X_i, \vec c)$, as $\pi$ sends the atoms of $\mathrm{supp}(x) \setminus S$ outside $C$ and fixes the other atoms of $\mathrm{supp}(y) \subseteq C$."

Correct. $\mathrm{supp}_{X_i^\pi}(y^\pi) = (\mathrm{supp}(y) \setminus \mathrm{supp}(X_i))^\pi = (\mathrm{supp}_{X_i}(y))^\pi$ by (N1). Take $a \in \mathrm{supp}_{X_i}(y)$. If $a \in A$, then $a^\pi \notin C \supseteq \mathrm{supp}(X_i,\vec c)$. If $a \notin A$, then $a \in \mathrm{supp}(y) \subseteq C$ is not moved by $\pi$ (which moves only $A \cup A^\pi$, and $A^\pi \cap C = \varnothing$), so $a^\pi = a \notin \mathrm{supp}(X_i,\vec c)$ because $y \in \underline{X_i}_{\vec c}$.

> "So by Claim 18, $z \lambda = (y^\pi)^{\vec a_i^\pi \mapsto \vec a_i} \in \underline{X_i}_{\vec c} \not\ni z$."

Correct. Claim 18 is applied to the morphism
$$h = v^\pi u : \{\vec a_i^\pi\} \times X_i^\pi \to \{\vec a_i\} \times X_i ,$$
which lies in $\langle\Delta\rangle$ (it is $X_i^\pi \xrightarrow{v^\pi} X_0^\pi = X_0 \xrightarrow{u} X_i$). Its hypothesis is $y^\pi \in \underline{X_i^\pi}_{\mathrm{supp}(X_i^\pi, X_i)}$: indeed $|\mathrm{supp}_{X_i^\pi}(y^\pi)| = |\mathrm{supp}_{X_i}(y)| = r = \dim(X_i^\pi)$, and these atoms avoid $\mathrm{supp}(X_i)$ by the previous sentence (and $\mathrm{supp}(X_i^\pi)$ by definition). So $z\lambda = y^\pi h = (y^\pi)^{\rho}$ where $\rho$ maps $\vec a_i^\pi \mapsto \vec a_i$ and fixes the atoms outside $\mathrm{supp}(X_i^\pi, X_i)$. Since $\rho$ fixes each atom of $(\mathrm{supp}_{X_i}(y))^\pi$ and maps $\mathrm{supp}(X_i^\pi)$ onto $\mathrm{supp}(X_i)$, the free atoms of $(y^\pi)^\rho$ in $X_i$ are again $(\mathrm{supp}_{X_i}(y))^\pi$: there are $r$ of them and they avoid $\mathrm{supp}(\vec c)$. So $z\lambda \in \underline{X_i}_{\vec c}$, while $z \notin \underline{X_i}_{\vec c}$ by 3.8. Hence $z\lambda \neq z$.

This is the only use of Claim 18 in the proof: one morphism, one point.

### 3.11 Bullet "Generic identity"

> "the atoms of $z$ outside $S'$ lie in $\pi(\mathrm{supp}(x) \setminus S)$, which is disjoint from $C \supseteq S'$."

Correct: $\mathrm{supp}(z) \subseteq \mathrm{supp}(x^\pi) \cup \mathrm{supp}(u)$, $\mathrm{supp}(u) \subseteq S'$, and $\mathrm{supp}(x^\pi) = (\mathrm{supp}(x) \cap S) \cup A^\pi$.

> "Let $\zeta$ fix $S'$ and send every atom of $\pi(\mathrm{supp}(x) \setminus S)$ - not only those of $z$ - to an atom outside $C \cup \pi(C)$; note $C \cup \pi(C)$ contains $\mathrm{supp}(f_1 \cdots f_n)$, $\mathrm{supp}((f_1 \cdots f_n)^\pi)$ and $\mathrm{supp}(\lambda)$."

Correct: such a permutation exists by (N3) because $A^\pi \cap S' = \varnothing$; the inclusions were checked in 3.8 and 3.9. Note that $C \cup C^\pi$ also contains $\mathrm{supp}(F')$ and $\mathrm{supp}(F')^\pi$; this is what is really used below.

> "Then $z^\zeta = x^{\pi\zeta} f_1 \cdots f_i$ is a generic relative of $z$ over $S'$ fresh for $\mathrm{supp}(\lambda)$,"

Correct: $z^\zeta = (x^\pi u)^\zeta = x^{\pi\zeta} u^\zeta = x^{\pi\zeta} u$ because $\zeta$ fixes $S' \supseteq \mathrm{supp}(u)$ pointwise. And $\zeta \in \mathrm{Aut}_{S'}(\mathbb{A})$ with $\mathrm{supp}_{S'}(z^\zeta) \subseteq (A^\pi)^\zeta$, which is disjoint from $C \cup C^\pi \supseteq \mathrm{supp}(\lambda)$. So $z^\zeta \in \underline{[z]_{S'}}_{C \cup C^\pi} \subseteq \underline{[z]_{S'}}_{\mathrm{supp}(\lambda)}$.

> "and $x^{\pi\zeta}$ is a generic relative over $S$ of both $x$ and $x^\pi$, fresh for $\mathrm{supp}(f_1 \cdots f_n) \cup \mathrm{supp}((f_1 \cdots f_n)^\pi)$, hence fixed by $f_1 \cdots f_n$ and by $(f_1 \cdots f_n)^\pi$."

The conclusion is correct; the stated reason is incomplete (GAP 3). What is true: $\pi\zeta \in \mathrm{Aut}_S(\mathbb{A})$ and $\mathrm{supp}_S(x^{\pi\zeta}) = (A^\pi)^\zeta$ is disjoint from $C \cup C^\pi$.

- *Fixed by $F$.* Freshness for $\mathrm{supp}(F)$ alone is not what Definition 2 provides. Either use (E'), which says exactly that relatives of $x$ over $S$ fresh for $\mathrm{supp}(F)$ are fixed by $F$; or note that $x^{\pi\zeta}$ is fresh for $C \supseteq \mathrm{supp}(F')$ and use (E).
- *Fixed by $F^\pi$.* $F^\pi$ fixes $w^\pi$ iff $F$ fixes $w$, so one needs $F$ to fix $x^{\pi\zeta\pi^{-1}}$. This is a relative of $x$ over $S$ (as $\pi\zeta\pi^{-1} \in \mathrm{Aut}_S(\mathbb{A})$) whose free atoms over $S$ are $((A^\pi)^\zeta)^{\pi^{-1}}$, disjoint from $(C \cup C^\pi)^{\pi^{-1}} = C \cup C^\pi \supseteq \mathrm{supp}(F')$ (using $\pi^{-1} = \pi$). So (E) applies to it. Equivalently: conjugate (E') by $\pi$, which gives that $F^\pi$ is the identity on $\underline{[x^\pi]_S}_{\mathrm{supp}(F^\pi)} = \underline{[x]_S}_{\mathrm{supp}(F^\pi)}$.

With the explicit $\zeta$ of Simplification 2 this becomes a one-line computation.

> "So $z^\zeta \lambda = x^{\pi\zeta}\, (f_1 \cdots f_n)(f_1 \cdots f_n)^\pi (f_1 \cdots f_i) = x^{\pi\zeta} f_1 \cdots f_i = z^\zeta$."

Correct: $z^\zeta\lambda = x^{\pi\zeta}\,u\,v\,F^\pi\,u = x^{\pi\zeta}\,F\,F^\pi\,u = x^{\pi\zeta} u = z^\zeta$.

*From one relative to all of them (GAP 4).* The bullet shows that $\lambda$ fixes the single element $z^\zeta$ of $\underline{[z]_{S'}}_{\mathrm{supp}(\lambda)}$. Definition 2 asks that $\lambda$ be the identity on the whole set. This follows from (R3), which is applicable: $z^\zeta \in \underline{[z]_{S'}}_{C \cup C^\pi}$ and $C \cup C^\pi \supseteq \mathrm{supp}(\lambda)$. The text does not say so. The precaution "not only those of $z$" shows why (R3) cannot be avoided: an arbitrary element of $\underline{[z]_{S'}}_{\mathrm{supp}(\lambda)}$ is $z^\sigma$ for some $\sigma \in \mathrm{Aut}_{S'}(\mathbb{A})$ that is constrained only on the atoms of $z$; if $u$ has forgotten some atoms of $A^\pi$, then $\sigma$ may send them anywhere, and $x^{\pi\sigma}$ need not be fresh for $\mathrm{supp}(F') \cup \mathrm{supp}(F')^\pi$. So the computation $z^\zeta\lambda = z^\zeta$ is available for well-chosen relatives only, and the passage to all relatives goes through (R3).

### 3.12 Bullet "Trap"

> "$z\lambda$ is a generic point of $X_i$, so its generic relatives over $S' \supseteq \mathrm{supp}(X_i)$ are generic points of $X_i$, which $\lambda$ fixes by Claim 16."

Correct. $z\lambda \in \underline{X_i}_{\vec c} \subseteq \underline{X_i}_\varnothing$ by 3.10. The set $\underline{X_i}_\varnothing$ is supported by $\mathrm{supp}(X_i) \subseteq S'$, so the whole orbit $[z\lambda]_{S'}$ lies in it (not only the generic relatives). Claim 16 applies to every endomorphism of $\langle\Delta\rangle$, in particular to $\{\vec a_i \mapsto \vec a_i\} \times \lambda$, and says that $\lambda$ is the identity on $\underline{X_i}_\varnothing$. Hence $\lambda$ is the identity on $\underline{[z\lambda]_{S'}}_{\mathrm{supp}(\lambda)}$.

### 3.13 Does $(\lambda, (\vec a_i, z), S')$ satisfy Definition 2 exactly as written?

Yes. The endomorphism is $\Lambda = \{\vec a_i \mapsto \vec a_i\} \times \lambda \in \langle\Delta\rangle$ on $\{\vec a_i\} \times X_i$, with $\mathrm{supp}(\Lambda) = \mathrm{supp}(\lambda)$; the witness is $(\vec a_i, z)$; $S'$ is finite and contains $\mathrm{supp}(\{\vec a_i\} \times X_i) = \mathrm{supp}(X_i)$; and $\underline{[(\vec a_i,w)]_{S'}}_T = \{\vec a_i\} \times \underline{[w]_{S'}}_T$ because $\mathrm{supp}(\vec a_i) \subseteq S'$.

- Condition 1: $\Lambda$ is the identity on $\{\vec a_i\} \times \underline{[z]_{S'}}_{\mathrm{supp}(\lambda)}$ (3.11 and (R3)), and $(\vec a_i,z)\Lambda = (\vec a_i,z\lambda) \neq (\vec a_i,z)$ (3.10).
- Condition 2, trap: $\Lambda$ is the identity on $\{\vec a_i\} \times \underline{[z\lambda]_{S'}}_{\mathrm{supp}(\lambda)}$ (3.12).

### 3.14 "This contradicts the assumption that $\langle\Delta\rangle$ has no pumps."

Correct. Pumplessness is used here, in 3.6, and through Claims 16 and 18.

---

## 4. Degenerate cases

- **$i = n$.** Then $v = \mathrm{id}_{X_0}$, $z = x^\pi$, $\lambda = F^\pi F$, $h = F$, and $y^\pi \in \underline{X_0}_{\vec c}$ is fixed by $F$ (Claim 16, or Claim 18 with $\vec a_i^\pi = \vec a_i = \vec a_0$). All formulas of the proof remain valid. In this case the triple $(F,(\vec a_0,x),S)$ is already a pump (see Simplification 6).
- **$i = 1$.** Nothing special: $u = f_1$, $z = x^\pi f_1$.
- **$\mathrm{supp}(x) \setminus S = \varnothing$.** Impossible for a pump witness: then $[\alpha]_S = \{\alpha\}$, and condition 1 of Definition 2 would say both $\alpha F' = \alpha$ and $\alpha F' \neq \alpha$. The proof does not need this remark: with $A = \varnothing$ one gets $\pi = \mathrm{id}$ and the sentence "$x^\pi f_{1,\vec c} \cdots f_{n,\vec c} = x^\pi$" contradicts $x F_{\vec c} = \bot$ at once.
- **$z$ has fewer atoms outside $S'$ than $x^\pi$** (the map $u$ may forget atoms of $A^\pi$). Handled by the text's "not only those of $z$": $\zeta$ moves all of $A^\pi$, so that $x^{\pi\zeta}$ is generic for $F$ and $F^\pi$. In the extreme case $\mathrm{supp}(z) \subseteq S'$ we get $z^\zeta = z$; then 3.11 gives $z\lambda = z$ and 3.10 gives $z\lambda \neq z$, a contradiction without any pump. This is consistent: the argument is by contradiction, and each condition of Definition 2 has been derived.
- **$z$ generic but meeting $\vec c$** (i.e. $z \in \underline{X_i}_\varnothing \setminus \underline{X_i}_{\vec c}$). Then Claim 16 gives $z\lambda = z$, against 3.10. Again a contradiction is reached before the pump; no problem.
- **$xF = x$.** Then $z\lambda = (xF)^\pi u = x^\pi u = z$, against 3.10: Claim 18 is contradicted directly (Example C shows what this means when $\Delta$ is not pumpless).
- **Atoms of $\vec c$.** They always lie in $S$ (3.2). The proof uses this three times: relatives over $S$ stay in $W_0$; $\pi$ fixes $\vec c$, so the free atoms of $y^\pi$ still avoid $\mathrm{supp}(\vec c)$; and $\mathrm{supp}(F') \subseteq C$.
- **Atoms of $A$ inside some $\mathrm{supp}(X_j)$ or $\mathrm{supp}(f_j)$.** Allowed; then $X_j^\pi \neq X_j$, which is why Claim 18 (and not Claim 16) is needed for $h : X_i^\pi \to X_i$.
- **$r = 0$.** Then $\underline{X}_{\vec c} = X$, every object of $\Delta'$ is $\{\bot\}$ with a tag, and there is no pump. Claim 20 does not need $r \geq 1$.
- **$n = 0$.** Identities are not pumps.

---

## 5. Findings

### ERROR

None.

### GAP 1 - the generic set changes between $F'$ and $F$ (first paragraph of the proof)

*Where:* "Since $S \supseteq \mathrm{supp}(X_0, \vec c)$, the generic relatives of $\alpha$ over $S$ (fresh for the supports of both functions) are fixed by $f_{1, \vec c} \cdots f_{n, \vec c}$, hence also by $f_1 \cdots f_n$."

*Problem:* Definition 2 for the given pump speaks about relatives fresh for $\mathrm{supp}(F')$; a pump in $\langle\Delta\rangle$ with endomorphism $F$ needs the relatives fresh for $\mathrm{supp}(F)$. The two supports are not comparable (Note 3). The sentence only yields that $F$ fixes the relatives fresh for both.

*Missing argument:* by the third remark of the footnote in Section 1 (form (R3) above), an endomorphism that fixes one relative of $x$ over $S$ that is fresh for a set containing its support fixes all relatives of $x$ over $S$ that are fresh for its support. Hence $F$ is the identity on $\underline{[x]_S}_{\mathrm{supp}(F)}$. Details in 3.4.

### GAP 2 - "it is easy to check that $(f_1 \cdots f_n, (\vec a_0, x), S)$ is a pump in $\langle\Delta\rangle$"

*Problem:* no argument is given. The statement is true.

*Missing argument:* 3.6 above: condition 1 from GAP 1 and (D); the loss case because the tag is supported by $S$; the trap case by (D) applied to the relatives of $xF$ fresh for $\mathrm{supp}(F')$, followed by (R3) once more. The trap case is the delicate one: relatives of $xF$ that are fresh for $\mathrm{supp}(F)$ but not for $\mathrm{supp}(F')$ may be sent to $\bot$ by $F_{\vec c}$, and are covered only by (R3).

### GAP 3 - bullet "Generic identity": "hence fixed by $f_1 \cdots f_n$ and by $(f_1 \cdots f_n)^\pi$"

*Problem:* the reason given is freshness for $\mathrm{supp}(f_1 \cdots f_n) \cup \mathrm{supp}((f_1 \cdots f_n)^\pi)$. For $F$ this is sufficient only after GAP 1 is closed. For $F^\pi$ no argument is given.

*Missing argument:* 3.11: $x^{\pi\zeta}$ and $x^{\pi\zeta\pi^{-1}}$ are both relatives of $x$ over $S$ fresh for $C \cup C^\pi \supseteq \mathrm{supp}(F')$, so $F$ fixes both by (E); and $F^\pi$ fixes $x^{\pi\zeta} = (x^{\pi\zeta\pi^{-1}})^\pi$ because $F$ fixes $x^{\pi\zeta\pi^{-1}}$. With the explicit $\zeta$ of Simplification 2, $x^{\pi\zeta}$ is itself fixed by $\pi$ and the second claim is immediate.

### GAP 4 - bullet "Generic identity": one relative versus all relatives

*Problem:* the bullet proves $z^\zeta\lambda = z^\zeta$ for one $\zeta$; Definition 2 requires $\lambda$ to be the identity on all of $\underline{[z]_{S'}}_{\mathrm{supp}(\lambda)}$.

*Missing argument:* (R3), which applies because $z^\zeta$ is fresh for $C \cup C^\pi \supseteq \mathrm{supp}(\lambda)$.

### NOTES

1. **First sentence.** "Any composition in $\langle\Delta'\rangle$ must be of the form ..." also covers identities ($n = 0$), which are not pumps; from "Suppose this were a pump" on, $n \geq 1$. The composability of the underlying generators of $\Delta$ rests on the sentence "Each such object determines its tag $(\vec a, \vec c)$, and hence also $X$" after the definition of $\Delta'$; a back-reference would help. A generator of $\Delta'$ can come from several generators of $\Delta$; the proof fixes one choice.
2. **Order of sentences.** The sentence "... are fixed by $f_{1, \vec c} \cdots f_{n, \vec c}$, hence also by $f_1 \cdots f_n$" comes before "we cannot have $\alpha = \bot$". For $\alpha = \bot$ the phrase "fixed by $f_1 \cdots f_n$" has no meaning. Swap the two sentences.
3. **$F_{\vec c}$ is not $(F)_{\vec c}$, and $\mathrm{supp}(F')$, $\mathrm{supp}(F)$ are not comparable.** Take $X_s = \{s\} \times \mathbb{A}^{(2)}$ and let $\iota_{s,t} : X_s \to X_t$ be the identity on the second component; this $\Delta$ is generically trivial and $\langle\Delta\rangle$ is orbit-finite. For $F = \iota_{s,t}\iota_{t,s} = \mathrm{id}_{X_s}$ and a tag $c \notin \{s,t\}$: $(F)_{c}$ is an identity, but $F_{c} = \iota_{s,t,c}\,\iota_{t,s,c}$ sends $(a,s) \mapsto \bot$ for $a \notin \{t,c\}$ and fixes $(t,s)$. So $t \in \mathrm{supp}(F') \setminus \mathrm{supp}(F)$. Conversely $F$ may differ from an identity only on points that leave (for instance, on a single equivariant object $\mathbb{A}^{(2)} \sqcup \mathbb{A}$, the map $a \mapsto (a,d)$ for $a \neq d$, $d \mapsto (d,d')$, identity on pairs, has support $\{d,d'\}$ while its quotient sends everything to $\bot$ and is equivariant). The proof does not confuse the two composites, but the phrase "the supports of both functions" deserves one more word.
4. **"generic relative" without a freshness set.** In "$x^\pi$ is a generic relative of $x$ over $S$" the set must be $\mathrm{supp}(F')$ (true, as $x^\pi$ is fresh for $C$); in "$x^{\pi\zeta}$ is a generic relative over $S$ of both $x$ and $x^\pi$" it must contain $\mathrm{supp}(F')$ and $\mathrm{supp}(F')^\pi$ (true, as it is fresh for $C \cup C^\pi$). Saying "fresh for $C$" and "fresh for $C \cup \pi(C)$", and noting once that $C \supseteq \mathrm{supp}(F')$, removes the ambiguity.
5. **Abuses of notation.** "$(f_1 \cdots f_n, (\vec a_0, x), S)$" and "$\lambda \in \mathrm{End}(\{\vec a_i\} \times X_i)$" stand for the endomorphisms $\{\vec a_0 \mapsto \vec a_0\} \times f_1 \cdots f_n$ and $\{\vec a_i \mapsto \vec a_i\} \times \lambda$ of $\langle\Delta\rangle$. "$(f_1 \cdots f_n)^\pi$ is again an endomorphism of $\{\vec a_0\} \times X_0$" should say "of $\langle\Delta\rangle$" (equivariance of $\Delta$).
6. **$S'$.** "$\mathrm{supp}(f_1 \cdots f_i, X_i)$" can be read as the support of the composite or of the list; both work. The inclusion $C \supseteq S'$ is used and is true in both readings.
7. **$\pi(\cdot)$ versus exponents.** The proof writes $\pi(\mathrm{supp}(x) \setminus S)$ and $\pi(C)$ for images of sets of atoms, while the convention of the note is the exponent notation. Harmless ($\pi$ is an involution).
8. **Bullet "Trap".** All relatives of $z\lambda$ over $S'$ are generic points of $X_i$, not only the generic relatives; the word "generic" in "its generic relatives" can be dropped.
9. **Unused hypotheses.** In the main case, condition 2 (loss/trap) of the pump of $\langle\Delta'\rangle$ is not used; it holds trivially there. Nowhere does the proof use that $\vec c$ is the name of an object: any finite tuple would do.
10. **Status of the triple.** "We claim that $(\lambda, (\vec a_i, z), S')$ is a pump in $\langle\Delta\rangle$" is a statement inside a proof by contradiction: its verification uses Claims 16 and 18, which hold because $\Delta$ is pumpless. For a generically trivial $\Delta$ that is not pumpless, the triple need not be a pump (Example C); a pump then comes from the proof of Claim 16. This is not a defect, but a reader who wants to "see" the pump should be aware of it.
11. **Indices.** Claim 19 uses $E_{i+1} \setminus E_i$, Claim 20 uses $E_i \setminus E_{i-1}$. One can avoid the exit sets here altogether: "let $i$ be the least index with $x f_1 \cdots f_i \in \underline{X_i}_{\vec c}$".

---

## 6. Stress tests

**Rank 1 cannot be used.** If $r = 1$, every point of $X_0 \setminus \underline{X_0}_{\vec c}$ is supported by $\mathrm{supp}(X_0,\vec c) \subseteq S$ (a generic point outside $\underline{X_0}_{\vec c}$ has its single free atom in $\mathrm{supp}(\vec c)$). So $[\alpha]_S = \{\alpha\}$ and $\langle\Delta'\rangle$ has no pump at all. In particular the orbit of a named version of $\mathbb{A}$ plus finitely many points gives no test. Examples need $r \geq 2$.

**Two kinds of test.** A test can either look for a counterexample to the statement (a pumpless generically trivial $\Delta$ whose quotient has a pump), or run the construction of the proof on a generically trivial $\Delta$ that is not pumpless and compare the result with what is true.

For the first kind I found nothing. A pumpless example with a non-trivial quotient is $X_s = \{s\} \times \mathbb{A}^{(2)}$ with the maps $\iota_{s,t} : X_s \to X_t$, $s \neq t$, that are the identity on the second component (so $\langle\Delta\rangle$ is orbit-finite): for a tag $c$, a composite $\iota_{s_0,s_1,c} \cdots \iota_{s_{n-1},s_n,c}$ is the identity on the pairs containing $c$, keeps $(s_0,s_1)$ and $(s_1,s_0)$ if and only if all $s_j$ lie in $\{s_0,s_1\}$, and sends every other point to $\bot$; it is supported by $\{s_0,s_1,c\}$ together with the two tags, so $\langle\Delta'\rangle$ is orbit-finite and has no pump, as Claim 20 says. Each local modification of such a family that I tried, designed to create a pump of the quotient, also created a pump of $\langle\Delta\rangle$: Examples B and C below are two of them. This is not a systematic search.

For the second kind, the triple of the proof must be a pump whenever the conclusions of Claims 16 and 18 hold for the two morphisms that the proof uses ($\lambda$ and $h$); Examples A and B are such cases, and Example C is a case where they fail.

In Examples B and C the objects are $\{(s)\} \times X_s$ with $X_s = \{s\} \times M$ for an equivariant set $M$ and $s \in \mathbb{A}$; I write the points of $X_s$ as points of $M$. Then $\mathrm{supp}(X_s) = \{s\}$.

### Example A (single object)

$X = \mathbb{A}^{(2)} \sqcup \mathbb{A}$ (equivariant, name $()$, $r = 2$, $d = 1$). Generators $f_{c,d}$ for $c \neq d$: $c \mapsto (c,d)$, identity elsewhere. Generically trivial. Tag $()$; $X \setminus \underline{X}_{()} = \mathbb{A}$ and $f_{c,d,()}$ sends $c \mapsto \bot$, $a \mapsto a$ for $a \neq c$. Pump of $\langle\Delta'\rangle$: witness $c$, $S = \varnothing$; main case with $n = i = 1$, $y = (c,d)$.

Proof: $\pi = (c\ c')$, $z = c'$, $\lambda = f_{c',d}\,f_{c,d}$, $S' = \{c,d\}$; $z\lambda = (c',d) = y^\pi$; the relatives $c''$ of $z$ are fixed; trap at $(c',d)$. The triple is a pump. Here $(f_{c,d}, c, \varnothing)$ is already a pump, as always when $i = n$.

### Example B (the direct triple fails, the triple of the proof is a pump)

$M = \{P(a,b) : a \neq b\} \sqcup \{Q(a)\} \sqcup \{Q'(a)\} \sqcup \{W(a)\}$ with $a, b \in \mathbb{A}$. The generic points of $X_s$ are the $P(a,b)$ with $a,b \neq s$; $r = 2$, $d = 1$. Generators, for pairwise distinct $s,t,e$:

- $u_{s,t,e} : X_s \to X_t$: $Q(e) \mapsto P(e,s)$; $Q'(a) \mapsto P(a,s)$ and $W(a) \mapsto P(a,s)$ for $a \neq s$; identity on all other points;
- $v_{t,s,e} : X_t \to X_s$: $P(e,s) \mapsto Q'(e)$; $P(a,s) \mapsto W(a)$ for $a \neq e$; identity on all other points.

This $\Delta$ is equivariant, orbit-finite, top, named, with one orbit of objects, and every generator is the identity on $P(a,b)$ for $a,b \notin \{s,t\}$, so $(\dagger)$ holds: $\Delta$ is generically trivial.

Take $F = u_{s,t,e}\,v_{t,s,e}$ (so $n = 2$), a tag $c \notin \{s,t,e\}$, $x = Q(e)$ and $S = \{s,c\}$.

- *Pump in $\langle\Delta'\rangle$.* $x\,u_{s,t,e} = P(e,s) \in \underline{X_t}_{c}$, so $x F_{c} = \bot$; and $Q(a) \mapsto Q(a) \mapsto Q(a)$ for $a \neq e$, never generic. So $(F', x, S)$ is a pump: main case with $i = 1$, $y = P(e,s)$. Note $\mathrm{supp}_{X_t}(y) = \{e,s\}$ meets $\mathrm{supp}(X_s)$.
- *The direct triple $(F, x, S)$ is not a pump.* $xF = Q'(e) \neq x$ and the relatives $Q(a)$ are fixed, but there is no loss ($e \in \mathrm{supp}(Q'(e))$) and no trap ($Q'(a) F = W(a) \neq Q'(a)$ for $a \neq e, s$).
- *The triple of the proof.* $\pi = (e\ e')$, $z = Q(e')\,u_{s,t,e} = Q(e') \in X_t$, $\lambda = v_{t,s,e}\,u_{s,t,e'}\,v_{t,s,e'}\,u_{s,t,e}$, $S' = \{s,c,t,e\}$, $\mathrm{supp}(\lambda) = \{s,t,e,e'\}$. Then
  $$z\lambda :\quad Q(e') \mapsto Q(e') \mapsto P(e',s) \mapsto Q'(e') \mapsto P(e',s) = y^\pi ,$$
  a generic point of $X_t$ avoiding $c$, as bullet 1 predicts (here $(y^\pi)^{\vec a_i^\pi \mapsto \vec a_i} = y^\pi$). The relatives $Q(a)$ of $z$ ($a$ fresh) are fixed by all four factors. The relatives $P(a,s)$ of $z\lambda$ go $P(a,s) \mapsto W(a) \mapsto P(a,s) \mapsto W(a) \mapsto P(a,s)$: fixed (trap). So $(\lambda, z, S')$ is a pump of $\langle\Delta\rangle$.

So the conjugation by $\pi$ and the passage to a loop at $X_i$ are needed: the endomorphism $F$ with witness $x$ does not work in general.

### Example C (the triple of the proof is not a pump; Claim 16 fails instead)

$M = \mathbb{A}^{(2)}$. Generators, for pairwise distinct $s,t,e$: $\psi_{s,t,e} : X_s \to X_t$, $m \mapsto m^{(s\ t)}$ if $e \notin \mathrm{supp}(m)$ and $m \mapsto m$ otherwise. Generically trivial.

Take $F = \psi_{s,t,e}\,\psi_{t,s,e} = \mathrm{id}_{X_s}$, a tag $c \notin \{s,t,e\}$, $x = (e,s)$, $S = \{s,c\}$. Then $x\,\psi_{s,t,e} = (e,s)$ is generic in $X_t$ and avoids $c$, so $x F_c = \bot$; the relatives $(a,s)$ go to $(a,t)$, not generic in $X_t$, and back. So $\langle\Delta'\rangle$ has a pump whose underlying composite in $\langle\Delta\rangle$ is an identity.

The construction gives $\lambda = \psi_{t,s,e}\,\psi_{s,t,e'}\,\psi_{t,s,e'}\,\psi_{s,t,e} = \mathrm{id}_{X_t}$, which is not a pump. The step of the proof that fails is the appeal to Claim 18 for $h = \psi_{t,s,e'}\,\psi_{s,t,e}$: it sends the generic point $y^\pi = (e',s)$ of $X_t$ to the non-generic point $(e',t)$. And $h$ is a pump of $\langle\Delta\rangle$ (witness $(e',s)$, $S = \{t\}$, loss of $s$), exactly as the proof of Claim 16 predicts. So the statement of Claim 20 is confirmed on this example, with the pump coming from Claim 16 and not from $\lambda$ (Note 10).

I confirmed the computations of Examples B and C by brute force on a model with 11 atoms (two throwaway scripts, `/private/tmp/claude-501/s/270017679149/scratchpad/exB.py` and `/private/tmp/claude-501/s/270017679149/scratchpad/exC.py`; the hand computations above do not depend on them).

---

## 7. Simplifications

### Simplification 1 - promote the third footnote remark to a numbered lemma

*What:* state (R3) as a lemma in Section 1: "if an endomorphism $f$ fixes one element of $\underline{[x]_S}_{T}$ for some finite $T \supseteq \mathrm{supp}(f)$, then it is the identity on $\underline{[x]_S}_{\mathrm{supp}(f)}$".

*Replaces:* the three silent uses in the proof of Claim 20 (GAPs 1, 2, 4). Outside my part: the proof of Claim 7 carries out the same step by hand (the passage with the footnote "With better notations or some basic Morley for $(\mathbb{N}, =)$ lemma, all this should become obvious"), and the same step seems to be what "one can show that $f_1 \cdots f_n$ is the identity on ..." in the proof of Claim 4 amounts to.

*Why still correct:* it is the footnote remark; proof in (N4).

### Simplification 2 - an explicit $\zeta$: two fresh copies of $A$

*What:* choose, for each $a \in A = \mathrm{supp}(x) \setminus S$, two fresh atoms $a', a'' \notin C$, all pairwise distinct; put $\pi = \prod_{a \in A} (a\ a')$ and $\zeta = \prod_{a \in A} (a'\ a'')$. Then $\zeta$ fixes $C \supseteq S'$ pointwise and sends $A^\pi$ outside $C \cup C^\pi$, so it is a legitimate choice for the $\zeta$ of the text. Put $x_1 = x^\pi$ and $x_2 = x^{\pi\zeta}$; these are two relatives of $x$ over $S$ whose free atoms $A'$, $A''$ are fresh for $C$.

*Replaces:* the sentence "$x^{\pi\zeta}$ is a generic relative over $S$ of both $x$ and $x^\pi$, fresh for ..., hence fixed by $f_1 \cdots f_n$ and by $(f_1 \cdots f_n)^\pi$" (GAP 3).

*Why still correct:* $x_2 F = x_2$ by (E), as $x_2$ is fresh for $C \supseteq \mathrm{supp}(F')$. And $\pi$ fixes $\mathrm{supp}(x_2) \subseteq (\mathrm{supp}(x) \cap S) \cup A''$ pointwise, so $x_2^\pi = x_2$ and $x_2 F^\pi = (x_2 F)^\pi = x_2^\pi = x_2$. Finally $z^\zeta = x_1^\zeta u^\zeta = x_2 u$.

### Simplification 3 - take $S' = C$

*What:* replace $S' = S \cup \mathrm{supp}(f_1 \cdots f_i, X_i)$ by $S' = C$.

*Why still correct:* $C$ is finite and contains $\mathrm{supp}(X_i)$; the atoms of $z$ outside $C$ lie in $A^\pi$; $\zeta$ can be taken to fix $C$; the trap bullet only needs $S' \supseteq \mathrm{supp}(X_i)$. It removes the need for "$C \supseteq S'$" and the question of how to read $\mathrm{supp}(f_1 \cdots f_i, X_i)$ (Note 6).

### Simplification 4 - a corollary of Claim 16 that merges the bullets "$z\lambda \neq z$" and "Trap"

*What:* state after Claim 16:

> **Corollary.** Let $\{\vec a \mapsto \vec a\} \times \lambda$ be an endomorphism of $\{\vec a\} \times X$ in $\langle\Delta\rangle$, let $z \in X$ and let $S' \supseteq \mathrm{supp}(X)$ be finite. If $\lambda$ fixes one relative of $z$ over $S'$ that is fresh for $\mathrm{supp}(\lambda)$, and $z\lambda \in \underline{X}_\varnothing$, then $z\lambda = z$.

*Proof.* Otherwise $(\lambda, (\vec a, z), S')$ is a pump: condition 1 by (R3); trap because $[z\lambda]_{S'} \subseteq \underline{X}_\varnothing$ (this set is supported by $\mathrm{supp}(X) \subseteq S'$) and $\lambda$ is the identity on $\underline{X}_\varnothing$ by Claim 16.

*Replaces:* the claim "$(\lambda, (\vec a_i, z), S')$ is a pump" and its third bullet. The main case then ends: "$z\lambda \in \underline{X_i}_{\vec c}$ by Claim 18, and $\lambda$ fixes $z^\zeta$; by the Corollary $z = z\lambda \in \underline{X_i}_{\vec c}$, contradicting $z \notin \underline{X_i}_{\vec c}$." The logic becomes: non-generic points with a fixed generic relative cannot be sent to generic points by a loop.

### Simplification 5 - a transfer lemma for the case $\alpha f_{1,\vec c} \cdots f_{n,\vec c} \neq \bot$

*What:*

> **Lemma (transfer of pumps).** Let $(X' \xrightarrow{g} X', \alpha, S)$ be a pump. Let $X \xrightarrow{f} X$ be an endomorphism with $\mathrm{supp}(X) \subseteq S$, let $U \subseteq X'$ be a subset supported by $S$ with $\alpha, \alpha g \in U$, and let $\theta : U \to X$ be an injective function supported by $S$ such that $\theta(\beta g) = \theta(\beta) f$ whenever $\beta \in U$ and $\beta g \in U$. Then $(X \xrightarrow{f} X, \theta(\alpha), S)$ is a pump.

*Proof.* As $\theta$ is injective and supported by $S$: $\theta(\beta^\sigma) = \theta(\beta)^\sigma$ for $\sigma \in \mathrm{Aut}_S(\mathbb{A})$, and $\mathrm{supp}(\theta(\beta)) \cup S = \mathrm{supp}(\beta) \cup S$. So $\theta$ maps $\underline{[\beta]_S}_T$ onto $\underline{[\theta(\beta)]_S}_T$ for every finite $T$. If $\beta \in \underline{[\alpha]_S}_{\mathrm{supp}(g)}$ then $\beta g = \beta \in U$, so $\theta(\beta) f = \theta(\beta)$: thus $f$ is the identity on $\underline{[\theta(\alpha)]_S}_{\mathrm{supp}(g)}$, and by (R3) on $\underline{[\theta(\alpha)]_S}_{\mathrm{supp}(f)}$. Also $\theta(\alpha) f = \theta(\alpha g) \neq \theta(\alpha)$. Loss transfers because $\mathrm{supp}_S(\theta(\alpha)) = \mathrm{supp}_S(\alpha)$ and $\mathrm{supp}(\theta(\alpha) f) \cup S = \mathrm{supp}(\alpha g) \cup S$. Trap transfers by the first argument applied to $\alpha g$.

*Replaces:* "it is easy to check" in Claim 20, with $U = \{(\vec a_0,\vec c)\} \times W_0$, $\theta((\vec a_0,\vec c),w) = (\vec a_0,w)$ and compatibility given by (D). The same lemma gives Claim 7 ($U = W_1 \times \{X_1\}$, $\theta(w, X_1) = w$) and Lemma B(b) ($\theta(\vec a, x) = x$), whose proofs repeat this argument.

### Simplification 6 - when the direct triple works (a remark, not a shortcut)

If $\mathrm{supp}_{X_i}(y) \cap \mathrm{supp}(X_0) = \varnothing$ (for instance if $i = n$, or if all objects coincide, or if $\mathrm{supp}(\vec c) \supseteq \mathrm{supp}(X_0)$), then $(F, (\vec a_0,x), S)$ is already a pump: by Claim 18 applied to $v$, $xF = yv = y^{\vec a_i \mapsto \vec a_0} \in \underline{X_0}_{\vec c} \not\ni x$; condition 1 is (E'); the trap holds by Claim 16. So the construction with $\pi$ is needed only when a free atom of $y$ lies in $\mathrm{supp}(X_0)$, and Example B shows that in this situation it can really be needed. I do not see how to reduce the general case to this one more cheaply than the text does: a loop that keeps the exit point generic must be based at an object whose support avoids the free atoms of that point, which forces the base $X_i$ (or $X_i^\pi$), and the second copy $F^\pi$ is what brings the relatives of $z$ back. One sentence explaining this would help the reader.

### Simplification 7 - other choices of the loop

I looked for a shorter loop and found none. Writing $\lambda = (v u^\pi)(v^\pi u)$: the first factor sends $z \mapsto y^\pi$; any morphism $X_i^\pi \to X_i$ of $\langle\Delta\rangle$ would then send $y^\pi$ to a generic point by Claim 18, but the first factor sends the relative $x_2 u$ of $z$ to $x_2 u^\pi$, and only $v^\pi u$ is known to send $x_2 u^\pi$ back to $x_2 u$ (notation of Simplification 2). Loops at $X_0$ such as $F F^\pi$ or $F^\pi F$ fail for the reason given in Simplification 6. The conjugate choice (loop $v^\pi F u^\pi$ at $X_i^\pi$ with witness $x u^\pi$) is the same pump transported by $\pi$ (first bullet of Remark 3).

---

## 8. Suggested edits to the text

The text of the proof is kept; additions are marked **[+ ... +]**, and one sentence is moved.

1. Move "Firstly, we cannot have $\alpha = \bot$ as it is fixed" before the sentence "Since $S \supseteq \mathrm{supp}(X_0, \vec c)$, ...", and continue: "**[+ So $\alpha = ((\vec a_0, \vec c), x)$ with $x \in X_0 \setminus \underline{X_0}_{\vec c}$. +]** Since $S \supseteq \mathrm{supp}(X_0, \vec c)$, the generic relatives of $\alpha$ over $S$ (fresh for the supports of both functions) are fixed by $f_{1, \vec c} \cdots f_{n, \vec c}$, hence also by $f_1 \cdots f_n$. **[+ By the third remark of the footnote in Section 1, $f_1 \cdots f_n$ then fixes all generic relatives of $(\vec a_0, x)$ over $S$ that are fresh for $\mathrm{supp}(f_1 \cdots f_n)$. +]**"

2. Replace "then it is easy to check that $(f_1 \cdots f_n, (\vec a_0, x), S)$ is a pump in $\langle\Delta\rangle$" by: "then $(f_1 \cdots f_n, (\vec a_0, x), S)$ is a pump in $\langle\Delta\rangle$**[+ : we have $x f_1 \cdots f_n = x f_{1, \vec c} \cdots f_{n, \vec c} \neq x$; a loss is inherited because the tag is supported by $S$; and in the trap case the generic relatives of $x f_1 \cdots f_n$ over $S$ (fresh for the supports of both functions) are fixed by $f_{1, \vec c} \cdots f_{n, \vec c}$, hence by $f_1 \cdots f_n$, and we conclude by the same footnote remark +]**." (Or cite the transfer lemma of Simplification 5.)

3. In "Let $\pi$ swap each atom ... outside $C = \ldots$", add: "**[+ Note that $C$ contains the support of $f_{1, \vec c} \cdots f_{n, \vec c}$. +]**" In the next sentence write "$(f_1 \cdots f_n)^\pi$ is again an endomorphism of $\{\vec a_0\} \times X_0$ **[+ in $\langle\Delta\rangle$ +]**" and "$x^\pi$ is a generic relative of $x$ over $S$ **[+ fresh for $C$ +]**".

4. In the bullet "Generic identity", replace "and $x^{\pi\zeta}$ is a generic relative over $S$ of both $x$ and $x^\pi$, fresh for $\mathrm{supp}(f_1 \cdots f_n) \cup \mathrm{supp}((f_1 \cdots f_n)^\pi)$, hence fixed by $f_1 \cdots f_n$ and by $(f_1 \cdots f_n)^\pi$" by: "and $x^{\pi\zeta}$ is a generic relative of $x$ over $S$ fresh for $C$, hence fixed by $f_1 \cdots f_n$**[+ ; the same holds for $x^{\pi\zeta\pi}$, so $x^{\pi\zeta} = (x^{\pi\zeta\pi})^\pi$ is fixed by $(f_1 \cdots f_n)^\pi$ +]**." (With the $\zeta$ of Simplification 2: "**[+ and $\pi$ fixes $x^{\pi\zeta}$, so $x^{\pi\zeta} (f_1 \cdots f_n)^\pi = (x^{\pi\zeta} f_1 \cdots f_n)^\pi = x^{\pi\zeta}$ +]**".)

5. At the end of the bullet "Generic identity", add: "**[+ By the third remark of the footnote in Section 1, $\lambda$ fixes every generic relative of $z$ over $S'$ fresh for $\mathrm{supp}(\lambda)$. +]**"

---

## 9. Coverage

### Checked and found correct

- The statement of Claim 20 under the standing assumptions of Section 5 (it does not need $r \geq 1$).
- Every sentence of the proof (3.1 to 3.14): the form of composites in $\langle\Delta'\rangle$, including identities, the common tag and the composability of the underlying generators; the support of the object and $S \supseteq \mathrm{supp}(X_0,\vec c)$; the dichotomy; the exclusion of $\alpha = \bot$; the case $\alpha F' \neq \bot$ in full (condition 1, loss, trap); the definitions of $i$, $y$, $\pi$, $C$, $z$, $\lambda$, $S'$, $\zeta$; that $F^\pi$ and $\lambda$ are endomorphisms in $\langle\Delta\rangle$ of the stated objects; every equality in the three bullets; the application of Claim 18 (to $h = v^\pi u : \{\vec a_i^\pi\} \times X_i^\pi \to \{\vec a_i\} \times X_i$ at the point $y^\pi$, with renaming $\vec a_i^\pi \mapsto \vec a_i$) and of Claim 16 (to $\lambda$); and that the triple satisfies Definition 2 as written.
- The degenerate cases of Section 4.
- The third footnote remark of Section 1 (re-derived in (N4)), in the forms used.
- Three worked examples (Section 6), two of them also by brute force.

### Relied on without refereeing

- Claims 15, 16 and 18 as stated. I read the proofs of Claims 16, 17 and 18 to make sure the statements say what Claim 20 needs, and noticed nothing wrong, but I did not referee them.
- The definition of $\Delta'$: I did not check that $\Delta'$ is orbit-finite, nor $\mu(\Delta') < \mu(\Delta)$, nor Claim 19. Claim 20 uses none of these.
- Remark 3 is not used in the proof of Claim 20.

### Not verified

- No step inside my part is left unverified.
- The search for a counterexample to the statement (Section 6) was by hand and not systematic. Examples A, B and C test the construction on sets $\Delta$ that are not pumpless; they are not independent confirmations of the statement.
