# Referee report 2: Section 3 "Low morphisms" (Lemma A, Claims 7 and 8)

Reviewed file: `MT26-review-copy.tex`. Part reviewed: all of Section 3, that is, the definition of top and low morphisms with its footnote, the sets $\Sigma_{\mathrm{top}}$, $\Sigma_{\mathrm{low}}$, $\Gamma$, $\Gamma'$, the commuting diagram, Lemma A, Claim 7, Claim 8 and the closing sentence. Result numbers are those of the compiled PDF. I read the whole file once and no other file.

## 1. Verdict

**No ERROR was found.** Lemma A (a), (b), (c), Claim 7 and Claim 8 are correct as stated, and they follow in the way the text says. The only literally false formula is the equation $\mu(\Sigma_{\mathrm{top}}) = \mu(\Sigma)$, which is asserted one sentence before the proviso "if nonempty" (see G2); nothing depends on it in the empty case. The section uses neither pumplessness nor an inductive hypothesis, except as the explicit hypothesis of Lemma A(b) and Claim 7. Confidence: high. I re-derived every step from the definitions.

What I did find:

- five small GAPs (G1 to G5): true statements whose justification is missing or only hinted at. The missing arguments are supplied below. Only G5 (proof of Claim 7) needs more than a few lines: an element $y$ is used without being introduced, and two inferences are left unexplained;
- eight NOTEs (N1 to N8). The most useful is N1: the tags $\times \{Y\}$ in $\Gamma'$ are essential for Claim 7, but the text never says what they are for. I give a counterexample to the untagged variant;
- five SIMPLIFICATIONs (S1 to S5). The main one (S1) is a proof of Claim 7 in a few lines that removes $y$, the sets with two freshness conditions, and the red footnote.

## 2. Notation, and facts used from outside the part

Notation of this report. For a morphism $(X \xrightarrow{f} Y)$, $\mathrm{supp}(f)$ is the support of the graph of $f$. It contains $\mathrm{supp}(X)$ and $\mathrm{supp}(Xf)$, because the domain and the image are obtained from the graph by equivariant operations; it need not contain $\mathrm{supp}(Y)$. I use the following principle without further comment: if $z = \phi(z_1, \dots, z_k)$ for an equivariant operation $\phi$, then $\mathrm{supp}(z) \subseteq \mathrm{supp}(z_1) \cup \dots \cup \mathrm{supp}(z_k)$. For a set $\Lambda$ of morphisms, a product such as $\langle \Sigma_{\mathrm{top}} \rangle \Sigma_{\mathrm{low}}$ is read as the set of composites of composable pairs.

Facts from outside Section 3 that the section relies on. I checked each of them; all are true and say what is needed.

- (O1) Lemma 1, both directions. ($\Rightarrow$): the size of the support is constant on orbits. ($\Leftarrow$): as in the text; the last step is that $(X \xrightarrow{f} Y) \mapsto (X, Y, \mathrm{supp}(X \xrightarrow{f} Y))$ is an equivariant, finite-to-one map into an orbit-finite set.
- (O2) Definition 6: $\mu(X)$ does not depend on the finite set $S \supseteq \mathrm{supp}(X)$. This matters here, because $\mu$ is applied to sets with nonempty support ($Xf$, $Xf \times \{Y\}$) and computed over convenient larger sets $S$.
- (O3) Section 1: $\underline{[x]_S}_{T}$ is a single, nonempty $(S \cup T)$-orbit; and the footnote with "Four remarks", of which I use remark 1 ($\underline{[x]_S}_{T'} \subseteq \underline{[x]_S}_{T} = \underline{[x]_S}_{T \setminus S}$ for $T' \supseteq T$) and remark 3 (an endomorphism $f$ fixes some point of $\underline{[x]_S}_{T \cup \mathrm{supp}(f)}$ iff it fixes all of them). To avoid confusion with Remark 3 of the PDF (normalised pumps), I call these "footnote remark 1" and "footnote remark 3".
- (O4) Definition 2 (pump). For an endomorphism, $\mathrm{supp}(f)$ and $\mathrm{supp}(X \xrightarrow{f} X)$ coincide.
- (O5) Standard facts about nominal sets over equality atoms: a finite product of orbit-finite sets is orbit-finite; equivariant subsets and equivariant images of orbit-finite sets are orbit-finite; the support of a pair is the union of the supports; a finite partial injection of atoms extends to a permutation.

## 3. GAPs

### G1 (GAP, minor). Footnote to the definition of "top", item 1: from orbits to $\mu(X) \geq \mu(Xf)$

Quoted: "1. $f$ maps the $\mathrm{supp}(f)$-orbits of $X$ to $\mathrm{supp}(f)$-orbits of $X f$, with $\dim([x]_{\mathrm{supp}(f)}) \geq \dim([x f]_{\mathrm{supp}(f)})$ since $\mathrm{supp}(x) \cup \mathrm{supp}(f) = \mathrm{supp}((x, f)) \supseteq \mathrm{supp}(x f)$."

Both assertions are true. Two things that are needed for the conclusion $\mu(X) \geq \mu(Xf)$ are not said: that $\mathrm{supp}(f)$ is an admissible base set for both $X$ and $Xf$, and how the degrees compare when the dimensions agree. The footnote compares dimensions of single orbits only, whereas $\mu$ is a lexicographic pair.

Complete argument. Put $S = \mathrm{supp}(f)$. Then $S \supseteq \mathrm{supp}(X) \cup \mathrm{supp}(Xf)$, so by Definition 6 both $\mu(X)$ and $\mu(Xf)$ can be computed from $S$-orbits. For $\pi \in \mathrm{Aut}_S(\mathbb{A})$ we have $f^\pi = f$, hence $(xf)^\pi = x^\pi f$ and $[x]_S f = [xf]_S$. So $O \mapsto Of$ is a surjection from the set of $S$-orbits of $X$ onto the set of $S$-orbits of $Xf$. As $\mathrm{supp}(xf) \subseteq \mathrm{supp}(x) \cup S$, we get $\mathrm{supp}_S(xf) \subseteq \mathrm{supp}_S(x)$, so $\dim(Of) \leq \dim(O)$. Hence $\dim(Xf) \leq \dim(X)$. If $\dim(Xf) = \dim(X) = r$, then every $S$-orbit of $Xf$ of dimension $r$ is $Of$ for some $S$-orbit $O$ of $X$ with $r = \dim(Of) \leq \dim(O) \leq r$; choosing one such $O$ for each top orbit of $Xf$ gives an injection from the top orbits of $Xf$ into the top orbits of $X$, so $\deg(Xf) \leq \deg(X)$. In both cases $\mu(Xf) \leq \mu(X)$.

Item 2 of the footnote ("If $W \subseteq Y$ then $\mu(W) \leq \mu(Y)$: look at $(\mathrm{supp}(W) \cup \mathrm{supp}(Y))$-orbits") is correct, and the hint is sufficient: with $S = \mathrm{supp}(W) \cup \mathrm{supp}(Y)$, the set $W$ is a union of $S$-orbits of $Y$, and the dimension of an $S$-orbit does not depend on the ambient set. So $\dim(W) \leq \dim(Y)$, and in case of equality the top orbits of $W$ are among the top orbits of $Y$. It needs $W$ nonempty and finitely supported, which holds for $W = Xf$.

Conclusion: the chain "$\mu(\Sigma) \geq \mu(X) \geq \mu(X f) \leq \mu(Y) \leq \mu(\Sigma)$" holds for every $(X \xrightarrow{f} Y) \in \langle \Sigma \rangle$. The two outer inequalities hold because $X$ and $Y$ are objects of $\langle \Sigma \rangle$. In particular a top morphism has $\mu(X) = \mu(Xf) = \mu(Y) = \mu(\Sigma)$, as Section 4 states.

### G2 (GAP, minor). "$\mu(\Sigma_{\mathrm{top}}) = \mu(\Sigma)$"

Quoted: "Then $\Sigma_{\mathrm{top}}$ is an orbit-finite set of morphisms that are all top (in $\Sigma$ and hence in $\Sigma_{\mathrm{top}}$, as $\mu(\Sigma_{\mathrm{top}}) = \mu(\Sigma)$); it is equivariant, as being top is an equivariant property. So $\Sigma_{\mathrm{top}}$, if nonempty, is top."

No reason is given for the equation, and as written it is false when $\Sigma_{\mathrm{top}} = \varnothing$: then $\mu(\Sigma_{\mathrm{top}}) = (-\infty, 0)$. This happens with $\Sigma \neq \varnothing$: for $\Sigma = \{ \mathbb{A} \to \{\ast\} \}$ the only generator has an image of measure $(0,1) < (1,1) = \mu(\Sigma)$. The proviso "if nonempty" comes only in the next sentence. In the empty case the parenthesis is vacuous, so nothing breaks.

Argument for $\Sigma_{\mathrm{top}} \neq \varnothing$. Every object of $\langle \Sigma_{\mathrm{top}} \rangle$ is an object of $\langle \Sigma \rangle$, so $\mu(\Sigma_{\mathrm{top}}) \leq \mu(\Sigma)$. For any $(X \xrightarrow{f} Y) \in \Sigma_{\mathrm{top}}$ the chain of G1 gives $\mu(X) \geq \mu(Xf) = \mu(\Sigma)$, and $X$ is an object of $\langle \Sigma_{\mathrm{top}} \rangle$, so $\mu(\Sigma_{\mathrm{top}}) \geq \mu(\Sigma)$. (In fact every object of $\langle \Sigma_{\mathrm{top}} \rangle$ has measure exactly $\mu(\Sigma)$.) Hence every generator of $\Sigma_{\mathrm{top}}$ satisfies $\mu(Xf) = \mu(\Sigma) = \mu(\Sigma_{\mathrm{top}})$, that is, it is top in $\Sigma_{\mathrm{top}}$.

The rest of the quoted passage is correct: "being top is an equivariant property" because $\mu(Z^\pi) = \mu(Z)$ and $(Xf)^\pi = X^\pi f^\pi$; so $\Sigma_{\mathrm{top}}$ and $\Sigma_{\mathrm{low}}$ are equivariant subsets of the orbit-finite set $\Sigma$, hence orbit-finite. So "$\Sigma_{\mathrm{top}}$, if nonempty, is top" is correct, with $\mu(\Sigma_{\mathrm{top}}) = \mu(\Sigma)$, and this is exactly the form in which Step 1 of Section 7 uses it.

### G3 (GAP, minor). Lemma A(a): "Part (a) was shown above"

"Above" consists of four assertions that are made without argument. All four are true. Throughout, $\langle \Sigma_{\mathrm{top}} \rangle$ is assumed orbit-finite, as in the text.

(i) "$\Gamma = \Sigma_{\mathrm{low}} \cup \langle \Sigma_{\mathrm{top}} \rangle \Sigma_{\mathrm{low}}$ is orbit-finite" (and equivariant, which Lemma A(a) needs). The composable pairs form an equivariant subset of $\langle \Sigma_{\mathrm{top}} \rangle \times \Sigma_{\mathrm{low}}$, which is orbit-finite; composition is equivariant; so the set of composites is equivariant and orbit-finite. If $\Sigma_{\mathrm{top}} = \varnothing$ then $\Gamma = \Sigma_{\mathrm{low}} = \Sigma$; if $\Sigma_{\mathrm{low}} = \varnothing$ then $\Gamma = \Gamma' = \varnothing$.

(ii) "note that every morphism $(X \xrightarrow{f} Y) \in \Gamma$ here satisfies $\mu(X f) < \mu(\Sigma)$". For $f \in \Sigma_{\mathrm{low}}$ this is the definition of "low" together with the chain of G1. For a composite $hf$ with $(X \xrightarrow{h} Y) \in \langle \Sigma_{\mathrm{top}} \rangle$ and $(Y \xrightarrow{f} Z) \in \Sigma_{\mathrm{low}}$ we have $X(hf) \subseteq Yf$, so $\mu(Xhf) \leq \mu(Yf) < \mu(\Sigma)$ by item 2 of the footnote.

(iii) "$\Gamma'$ ... which is still orbit-finite" (and equivariant). $\Gamma'$ is the image of the equivariant set of composable pairs of $\Gamma \times \Gamma$ under the equivariant map that sends $(f, g)$ to $(Xf \times \{Y\} \to Yg \times \{Z\})$. Its members are morphisms in the sense of the note: $Xf \times \{Y\}$ is nonempty, finitely supported and orbit-finite, and $w \in Xf \subseteq Y$ gives $wg \in Yg$, so the function is total and lands in the stated codomain.

(iv) "But importantly $\mu(Xf \times \{Y\}) = \mu(Xf) < \mu(\Sigma)$, so $\mu(\Gamma') < \mu(\Sigma)$." For nonempty $W$ we have $\mathrm{supp}(W \times \{Y\}) = \mathrm{supp}(W) \cup \mathrm{supp}(Y)$, because a permutation fixes $W \times \{Y\}$ iff it fixes both $W$ and $Y$. Take a finite $S \supseteq \mathrm{supp}(W) \cup \mathrm{supp}(Y)$. Then $[(w, Y)]_S = [w]_S \times \{Y\}$ and $\mathrm{supp}_S((w, Y)) = \mathrm{supp}_S(w)$. So $w \mapsto (w, Y)$ induces a dimension-preserving bijection between the $S$-orbits of $W$ and those of $W \times \{Y\}$, and $\mu(W \times \{Y\}) = \mu(W)$ by (O2). For the conclusion one also needs that every object of $\langle \Gamma' \rangle$, codomains included, has the form $Xf \times \{Y\}$ with $(X \xrightarrow{f} Y) \in \Gamma$: the codomain $Yg \times \{Z\}$ has this form for the member $g$ of $\Gamma$. If $\Gamma' = \varnothing$ then $\mu(\Gamma') = (-\infty, 0) < \mu(\Sigma)$ because $\Sigma \neq \varnothing$. This is the only place in the section where $\Sigma \neq \varnothing$ is used.

So Lemma A(a) holds.

Exactly which sets are objects of $\langle \Gamma' \rangle$: the sets $Xf \times \{Y\}$ with $(X \xrightarrow{f} Y) \in \Gamma$ such that $\Gamma$ contains a morphism with domain $Y$ (then $Xf \times \{Y\}$ is the domain of a generator) or a morphism with codomain $X$ (then it is the codomain of a generator). Not every $Xf \times \{Y\}$ with $f \in \Gamma$ is an object, and $\Gamma'$ can be empty although $\Gamma$ is not: for $\Sigma = \{ \mathbb{A} \to \{\ast\} \}$ we get $\Gamma = \Sigma$ and $\Gamma' = \varnothing$.

### G4 (GAP, minor). The decomposition $\langle \Sigma \rangle = \langle \Sigma_{\mathrm{top}} \rangle \cup \langle \Gamma \rangle \cup \langle \Gamma \rangle \langle \Sigma_{\mathrm{top}} \rangle$

It is asserted twice without proof (before the definition of $\Gamma'$ and in the closing sentence). It is correct, identities included.

($\supseteq$) $\Gamma \subseteq \langle \Sigma \rangle$, and the objects of $\langle \Gamma \rangle$, which are the domains and codomains of members of $\Gamma$, are objects of $\langle \Sigma \rangle$; so $\langle \Gamma \rangle \subseteq \langle \Sigma \rangle$. Likewise $\langle \Sigma_{\mathrm{top}} \rangle \subseteq \langle \Sigma \rangle$, and $\langle \Sigma \rangle$ is closed under composition.

($\subseteq$) Identities: an object $X$ of $\langle \Sigma \rangle$ is the domain or the codomain of some generator. If that generator is top, then $\mathrm{id}_X \in \langle \Sigma_{\mathrm{top}} \rangle$; if it is low, it belongs to $\Gamma$ and $\mathrm{id}_X \in \langle \Gamma \rangle$. Composites: consider $f_1 \cdots f_n$ with $n \geq 1$ and all $f_i \in \Sigma$. If no $f_i$ is low, the composite lies in $\langle \Sigma_{\mathrm{top}} \rangle$. Otherwise let $i_1 < \dots < i_k$ be the positions of the low generators and put $i_0 = 0$. Each block $f_{i_{j-1}+1} \cdots f_{i_j}$ is a low generator, possibly preceded by a nonempty composite of top generators, so it lies in $\Sigma_{\mathrm{low}} \cup \langle \Sigma_{\mathrm{top}} \rangle \Sigma_{\mathrm{low}} = \Gamma$. Hence $f_1 \cdots f_{i_k} \in \langle \Gamma \rangle$. If $i_k = n$ we are done; otherwise $f_{i_k + 1} \cdots f_n \in \langle \Sigma_{\mathrm{top}} \rangle$ and the composite lies in $\langle \Gamma \rangle \langle \Sigma_{\mathrm{top}} \rangle$.

Two remarks. The summand "$\Sigma_{\mathrm{low}} \cup$" in the definition of $\Gamma$ is needed: $\langle \Sigma_{\mathrm{top}} \rangle$ has identities only at objects of $\langle \Sigma_{\mathrm{top}} \rangle$, and a low generator may start at another object. And the orbit-finiteness of the union, given that of $\langle \Sigma_{\mathrm{top}} \rangle$ and $\langle \Gamma \rangle$, follows as in G3(i).

### G5 (GAP). Claim 7, proof: the element $y$, the step "But this means", and the trap case

Abbreviations for the objects of the proof. $F := f_1 \cdots f_n$, an endomorphism of $X_1$ in $\langle \Gamma \rangle$ (here $X_{n+1} = X_1$). $W := W_1 = X_0 f_0 = W_{n+1}$. $w := x_0 f_0 \in W$. $g = \mathrm{id}_W F$, and $G := g \times \{X_1 \mapsto X_1\}$, an endomorphism of $W \times \{X_1\}$. $S \supseteq \mathrm{supp}(W) \cup \mathrm{supp}(X_1)$. $T_G := \mathrm{supp}(G)$ and $T_F := \mathrm{supp}(F)$. The set-up of the proof is correct; N2 spells out the choices it involves.

(a) Quoted: "so on $\underline{[x_0 f_0]_S}_{\mathrm{supp}(g \times \{X_1 \mapsto X_1\}) \cup \mathrm{supp}(f_1 \cdots f_n)} = [y]_{S \cup \mathrm{supp}(g \times \{X_1 \mapsto X_1\}) \cup \mathrm{supp}(f_1 \cdots f_n)}$, which is a subset of $X_0 f_0$, both $g$ and $f_1 \cdots f_n$ act identically." The element $y$ is never introduced. The only reading that makes sense is: $y$ is an arbitrary element of $\underline{[w]_S}_{T_G \cup T_F}$. With this reading the equation holds, because $\underline{[x]_S}_{T}$ is a single nonempty $(S \cup T)$-orbit (O3).

(b) In the same sentence, "act identically" should read "act as the identity". This is true: $g$ is the identity there by the preceding display, and $F$ agrees with $g$ on $W$, which contains $[w]_S$ because $S \supseteq \mathrm{supp}(W)$.

(c) Quoted: "But this means that $f_1 \cdots f_n$ is the identity on $[y]_{S \cup \mathrm{supp}(f_1 \cdots f_n)} = \underline{[x_0 f_0]_S}_{\mathrm{supp}(f_1 \cdots f_n)}$." This passes from the orbit $[y]_{S \cup T_G \cup T_F}$ to the orbit $[y]_{S \cup T_F}$, which is a priori larger, and no reason is given (the red footnote acknowledges this). The inference is valid, for either of two reasons.

- By footnote remark 3, which is not cited here: $F$ fixes $y$, and $F^\pi = F$ for $\pi \in \mathrm{Aut}_{S \cup T_F}(\mathbb{A})$, so $y^\pi F = (yF)^\pi = y^\pi$. Moreover $[y]_{S \cup T_F} = \underline{[w]_S}_{T_F}$, because $y \in \underline{[w]_S}_{T_G \cup T_F} \subseteq \underline{[w]_S}_{T_F}$ and the latter is a single $(S \cup T_F)$-orbit.
- More directly, the two orbits are equal. The graph of $G$ is obtained equivariantly from $F$, $W$ and $X_1$, so $T_G \subseteq T_F \cup \mathrm{supp}(W) \cup \mathrm{supp}(X_1) \subseteq T_F \cup S$, and therefore $\underline{[w]_S}_{T_G \cup T_F} = \underline{[w]_S}_{T_F}$ by footnote remark 1.

(d) Trap case. Quoted: "then similarly as in the item above we can show that both $g$ and $f_1 \cdots f_n$ act identically on $\underline{[(x_0 f_0) g]_S}_{\dots}$ [...] -- i.e. $(\cdots \xrightarrow{f_1 \cdots f_n} X_1, x_0 f_0, S)$ is also a trap." The "i.e." hides the same step as in (c), now for the point $(x_0 f_0) g = wF$. One also needs $[wF]_S \subseteq W$; this holds since $wF = wg \in W_{n+1} = W$ and $S \supseteq \mathrm{supp}(W)$. With these two additions the argument is valid.

All other steps of the proof are correct as written. In detail:

- $\mathrm{supp}(W \times \{X_1\}) = \mathrm{supp}(W) \cup \mathrm{supp}(X_1)$, as $W \neq \varnothing$. So $S \supseteq \mathrm{supp}(X_1)$, and $S$ is an admissible base set for a pump on $X_1$ in Definition 2.
- $(w, X_1) G \neq (w, X_1)$ gives $wF = wg \neq w$.
- $\underline{[(w, X_1)]_S}_{T} = \underline{[w]_S}_{T} \times \{X_1\}$ for every finite $T$: since $\mathrm{supp}(X_1) \subseteq S$, we have $(w, X_1)^\pi = (w^\pi, X_1)$ for $\pi \in \mathrm{Aut}_S(\mathbb{A})$ and $\mathrm{supp}_S((w^\pi, X_1)) = \mathrm{supp}_S(w^\pi)$. This is the identification of generic sets of tagged and untagged elements; it would fail for an $S$ that does not contain $\mathrm{supp}(X_1)$, but Definition 2 excludes such $S$.
- The inclusion "$\supseteq$" in the display is footnote remark 1.
- Loss: $\mathrm{supp}_S((w, X_1)) = \mathrm{supp}_S(w)$ and $\mathrm{supp}((wg, X_1)) \supseteq \mathrm{supp}(wg) = \mathrm{supp}(wF)$. So an atom of $\mathrm{supp}_S((w, X_1))$ that is missing from $\mathrm{supp}((wg, X_1))$ is an atom of $\mathrm{supp}_S(w)$ that is missing from $\mathrm{supp}(wF)$.
- A pump is not an identity, so the composite in $\langle \Gamma' \rangle$ has $n \geq 1$ generators and $F$ is a morphism of $\langle \Gamma \rangle$.

So Claim 7 holds. A shorter proof is given in S1.

## 4. NOTEs

### N1 (NOTE). The role of the tags $\times \{Y\}$ in $\Gamma'$ is not explained, and they are essential

The text gives no reason for the tags. They do two things. Both are used in Claim 7; neither is needed for Claim 8.

1. Composability. Two generators of $\Gamma'$ are composable only if the codomain $Yg \times \{Z\}$ of the first equals the domain $X'f' \times \{Y'\}$ of the second. With the tags this forces $Z = Y'$, so the underlying morphisms $g$ and $g'$ of $\Gamma$ are composable. In particular, a composite in $\langle \Gamma' \rangle$ is an endomorphism only if the underlying composite in $\langle \Gamma \rangle$ is one. This is what makes the top row of the diagram a path in $\Gamma$ (N2 has the exact statement).
2. Supports. $\mathrm{supp}(W \times \{X_1\}) = \mathrm{supp}(W) \cup \mathrm{supp}(X_1)$, so every set $S$ that witnesses a pump on $W \times \{X_1\}$ contains $\mathrm{supp}(X_1)$ and is admissible for $X_1$ in Definition 2. This could not be repaired afterwards by enlarging $S$, because a pump witness is not stable under enlarging $S$. Example: on $P = \mathbb{A} \cup \{\bot\}$, with $\bot$ an equivariant extra point, let $h_a$ send $a \mapsto \bot$ and fix everything else. Then $(h_a, a, \varnothing)$ is a pump (loss). But for $S = \{a\}$ the orbit $[a]_S$ is $\{a\}$, which is its own generic part and is not fixed; and all other points are fixed, so $h_a$ has no witness with $a \in S$.

Counterexample to the untagged variant. Let $P = \mathbb{A} \cup \{\bot\}$ as above and $Y_j = P \cup (\{j\} \times \mathbb{A})$ for $j = 0, 1, 2$. These are three distinct equivariant sets with $\mu(Y_j) = (1,2)$, and $\mu(P) = (1,1)$. Let $\Sigma$ consist of

- $u : Y_0 \to Y_1$, which is the identity on $P$ and sends $(0, b) \mapsto b$;
- $v_a : Y_1 \to Y_2$ for each atom $a$, which sends $a \mapsto \bot$, is the identity on $P \setminus \{a\}$, and sends $(1, b) \mapsto b$ for all atoms $b$.

$\Sigma$ is equivariant with two orbits and $\mu(\Sigma) = (1,2)$. Both kinds of generators have image $P$, so all generators are low: $\Sigma_{\mathrm{top}} = \varnothing$ and $\Gamma = \Sigma$. The category $\langle \Sigma \rangle$ consists of $u$, the $v_a$, the composites $u v_a$ and three identities. It is orbit-finite and has no endomorphism other than identities, hence no pump. The only composable pairs in $\Gamma$ are the pairs $(u, v_a)$, so

$$\Gamma' = \{\, P \times \{Y_1\} \xrightarrow{h_a \times \{Y_1 \mapsto Y_2\}} P \times \{Y_2\} \;:\; a \in \mathbb{A} \,\}, \qquad h_a = \mathrm{id}_P v_a ,$$

and $\langle \Gamma' \rangle$ has no endomorphism other than identities either, in accordance with Claims 7 and 8. Without the tags, the generators would be the endomorphisms $P \xrightarrow{h_a} P$. Each of them is a pump, and $h_{a_1} \cdots h_{a_n}$ has support $\{a_1, \dots, a_n\}$. So the untagged analogue of Claim 7 is false, and the inductive hypothesis could not be applied in Step 2 of Section 7.

Suggestion: add one sentence after the definition of $\Gamma'$, for instance: "The tag records the ambient object. It makes two restricted generators composable only if the unrestricted ones are, and it puts $\mathrm{supp}(Y)$ into the support of the restricted object."

### N2 (NOTE). Claim 7, proof, first sentence: the choices behind "$W_{i+1} = X_i f_i$ necessarily"; the exact correspondence of composites

Quoted: "where $(X_i \xrightarrow{f_i} X_{i+1}) \in \Gamma$ for $i = 0, 1, \dots, n$ and $W_{i+1} = X_i f_i$ necessarily."

A generator of $\Gamma'$ does not determine the pair $(f, g)$ that it comes from; it determines only $Xf$, $Y$, $\mathrm{id}_{Xf} g$, $Yg$ and $Z$. So $f_0, f_1, \dots, f_n$ are chosen, not given; any choice works. "Necessarily" is accurate for $1 \leq i \leq n$, by composability and the tags. For $i = 0$ the equation $W_1 = X_0 f_0$ holds by the choice of $f_0$.

The precise statement behind the first sentences of the proofs of Claims 7 and 8, and behind the diagram, is the following. I checked both halves.

**Correspondence.** (K1) If $n \geq 1$ and $(X_i \xrightarrow{f_i} X_{i+1}) \in \Gamma$ for $0 \leq i \leq n$, then the morphisms $\gamma_i = (X_{i-1} f_{i-1} \times \{X_i\} \to X_i f_i \times \{X_{i+1}\})$, $1 \leq i \leq n$, given by $\mathrm{id}_{X_{i-1} f_{i-1}} f_i$, are composable generators of $\Gamma'$, and $\gamma_1 \cdots \gamma_n$ sends $(v, X_1) \mapsto (v f_1 \cdots f_n, X_{n+1})$. (K2) Every composable sequence of $n \geq 1$ generators of $\Gamma'$ arises in this way.

Proof of (K2). Let the $i$-th generator come from $(U_i \xrightarrow{e_i} Y_i), (Y_i \xrightarrow{g_i} Z_i) \in \Gamma$; its domain is $U_i e_i \times \{Y_i\}$ and its codomain is $Y_i g_i \times \{Z_i\}$. Composability says $Y_i g_i \times \{Z_i\} = U_{i+1} e_{i+1} \times \{Y_{i+1}\}$, that is, $Z_i = Y_{i+1}$ and $Y_i g_i = U_{i+1} e_{i+1}$. Put $X_0 = U_1$, $f_0 = e_1$, $X_i = Y_i$ and $f_i = g_i$ for $1 \leq i \leq n$, and $X_{n+1} = Z_n$. Then $f_i : X_i \to X_{i+1}$ for all $i$, and the domain of the $i$-th generator is $X_{i-1} f_{i-1} \times \{X_i\}$: for $i = 1$ by definition, for $i \geq 2$ by composability. The equation $Z_i = Y_{i+1}$ is where the tags are used.

So the composites in $\langle \Gamma' \rangle$ do correspond to composites in $\langle \Gamma \rangle$ in the way the diagram suggests: the non-identity morphisms of $\langle \Gamma' \rangle$ are exactly the restrictions of composites $f_1 \cdots f_n$ of $\Gamma$ to a set $X_0 f_0$, with codomain $X_n f_n \times \{X_{n+1}\}$. Claim 8 uses (K1) and Claim 7 uses (K2).

### N3 (NOTE). The commuting diagram

The diagram commutes; this is immediate, since $\mathrm{id}_{X_{i-1} f_{i-1}} f_i$ is a restriction of $f_i$ and maps $X_{i-1} f_{i-1}$ into $X_i f_i$. Three things could be said next to it. The bottom row suppresses the tags. Its first arrow $X_0 \xrightarrow{f_0} X_0 f_0$ is not a morphism of $\langle \Gamma' \rangle$; the generators of $\Gamma'$ are the arrows from the second one on. And the diagram shows direction (K1) of N2, from a path in $\Gamma$ to a path in $\Gamma'$, whereas Claim 7 needs direction (K2), which is true only because of the tags.

### N4 (NOTE). The footnote on total and partial functions is accurate

Quoted: "This last has domain $Xf$, and defines a morphism $Xf \xrightarrow{\mathrm{id}_{Xf} g} W$ given any $W$ that contains its image $Xf \mathrm{id}_{Xf} g$ -- e.g. $Z \supseteq Yg \supseteq Xfg$."

This is correct: $\mathrm{id}_{Xf} g$ is a total function on $Xf$ because $Xf \subseteq Y$. The footnote does not say that the choice of codomain matters, and it does. $\Gamma'$ uses $Yg$, which is again the image of a member of $\Gamma$; so codomains are objects of the same kind as domains, there are orbit-finitely many of them, and their measure is below $\mu(\Sigma)$. With the codomain $Xfg$ the objects would be images of arbitrary composites, whose orbit-finiteness is what is being proved. With the codomain $Z$ the measure would not drop.

Quoted: "Note that one should NOT compose these restrictions $\mathrm{id}_{Xf} g$ as graphs of partial functions: doing that may create smaller and smaller domains of unbounded support size."

The warning is justified. Example: let $P = \mathbb{A} \cup \{\bot\}$, $X = \{0\} \times \mathbb{A}$ and $Y = P \cup (\{1\} \times \mathbb{A})$. Let $f_a : X \to Y$ send $(0, b) \mapsto b$ for $b \neq a$ and $(0, a) \mapsto \bot$, with image $W_a = P \setminus \{a\}$; and let $g : Y \to Y$ be the identity on $P$ and send $(1, b) \mapsto \bot$. Then $\mu(\Sigma) = (1,2)$ and all generators are low. Since $f_a g = f_a$ and $gg = g$, we get $\langle \Sigma \rangle = \{ f_a : a \in \mathbb{A} \} \cup \{ g, \mathrm{id}_X, \mathrm{id}_Y \}$, which is orbit-finite and has no pump (the only non-identity endomorphism is $g$; it is equivariant, so $\underline{[x]_S}_{\mathrm{supp}(g)}$ is all of $[x]_S$ and contains $x$, and condition 1 of Definition 2 cannot hold). Composed as partial functions on $Y$, the restrictions $\mathrm{id}_{W_a} g$ give partial identities with domains $W_{a_1} \cap \dots \cap W_{a_n}$, of unbounded support. In $\langle \Gamma' \rangle$ nothing of the sort happens: the generators are the inclusions $W_a \times \{Y\} \to P \times \{Y\}$ and the identity of $P \times \{Y\}$, and generators are composed only along equal objects, so every morphism of $\langle \Gamma' \rangle$ is a total function.

### N5 (NOTE). Claim 8, proof: three loose ends, and the exact bound

The proof is correct. What is bounded by what: for a composite $f_0 f_1 \cdots f_n$ with $n \geq 1$,

$$|\mathrm{supp}(X_0 \xrightarrow{f_0 \cdots f_n} X_{n+1})| \;\leq\; |\mathrm{supp}(f_0)| + |\mathrm{supp}(g) \cup \mathrm{supp}(X_{n+1})| \;\leq\; N_\Gamma + N_{\Gamma'},$$

where $N_\Gamma$ is the largest support size of a member of $\Gamma$ and $N_{\Gamma'}$ is the largest support size of a morphism of $\langle \Gamma' \rangle$. The bound does not depend on $n$ or on the $f_i$. The steps: $f_0 f_1 \cdots f_n = f_0 g$ as graphs, because $x f_0 \in X_0 f_0$; composition of graphs is equivariant; and the support of the composite of $\langle \Gamma' \rangle$ is $\mathrm{supp}(g) \cup \mathrm{supp}(X_1) \cup \mathrm{supp}(X_n f_n) \cup \mathrm{supp}(X_{n+1})$, which contains $\mathrm{supp}(g) \cup \mathrm{supp}(X_{n+1})$.

Loose ends: (i) "$\langle \Gamma \rangle \setminus \Gamma$" also contains the identities of $\langle \Gamma \rangle$ that are not in $\Gamma$, and these need not be of the form $f_0 f_1 \cdots f_n$ with $n \geq 1$. For $\Sigma = \{ \mathbb{A} \to \{\ast\} \}$ the set $\langle \Gamma \rangle \setminus \Gamma$ consists of two identities and $\Gamma' = \varnothing$. Identities are harmless: $\mathrm{supp}(\mathrm{id}_X) = \mathrm{supp}(X)$ and there are orbit-finitely many objects. (ii) The bound on $\mathrm{supp}(f_0)$ comes from the orbit-finiteness of $\Gamma$, which is stated in the sentence before the claim but not in the claim or its proof. (iii) The proof ends with "also has bounded size"; the conclusion is by Lemma 1 ($\Leftarrow$) applied to $\Gamma$, and "has bounded support size" for $\langle \Gamma' \rangle$ is Lemma 1 ($\Rightarrow$).

### N6 (NOTE). Wording of the statements of Claims 7 and 8

"As $\langle \Gamma \rangle$ has no pumps, nor does $\langle \Gamma' \rangle$" and "As $\langle \Gamma' \rangle$ is orbit-finite, so is $\langle \Gamma \rangle$" read as assertions, but they are implications: "If ..., then ...". This matters for the announcement at the head of the section that pumplessness is not assumed. Claim 8 also needs "$\Gamma$ is orbit-finite" as a hypothesis; without it the claim is false (if $\Gamma$ is orbit-infinite and has no composable pairs, then $\Gamma' = \varnothing$).

### N7 (NOTE). Lemma A(b) does not need $\langle \Sigma_{\mathrm{top}} \rangle$ to be orbit-finite

Lemma A says "let $\Sigma_{\mathrm{top}}$, $\Gamma$ and $\Gamma'$ be as above", but $\Gamma$ and $\Gamma'$ are introduced after "Suppose that $\langle \Sigma_{\mathrm{top}} \rangle$ is orbit-finite". The definitions do not depend on this supposition, and neither does part (b): the proof of Claim 7 never uses orbit-finiteness, and Definition 2 makes sense for any endomorphism. So (b) is correct as stated, without that hypothesis. It would be cleaner to define $\Gamma$ and $\Gamma'$ before the supposition. This has no effect on Section 7, where (b) is applied to $\Gamma'$ after Step 1.

### N8 (NOTE). Small points of notation and wording

- The products $\langle \Sigma_{\mathrm{top}} \rangle \Sigma_{\mathrm{low}}$ and $\langle \Gamma \rangle \langle \Sigma_{\mathrm{top}} \rangle$ are not defined (sets of composites of composable pairs).
- "This means that $\Gamma$ [...] is orbit-finite": "It follows that".
- In the footnote to the definition of "top", $\mathrm{supp}(f)$ must be the support of the graph, and the argument uses $\mathrm{supp}(f) \supseteq \mathrm{supp}(X) \cup \mathrm{supp}(Xf)$ (see G1).
- The letter $W$ denotes a codomain in the footnote to $\Gamma'$ and a domain in the proof of Claim 7.
- "But $\mu(\Gamma)$ need not be smaller than $\mu(\Sigma)$: only the images of its morphisms are" is true; $\Sigma = \{ \mathbb{A} \to \{\ast\} \}$ is an example, with $\Gamma = \Sigma$.

## 5. SIMPLIFICATIONs

### S1 (SIMPLIFICATION). A short proof of Claim 7

This replaces item 1 of the proof from "On the other hand" onwards, and item 2. Notation as in G5: $F = f_1 \cdots f_n$, $W = X_0 f_0$, $w = x_0 f_0$, $g = \mathrm{id}_W F$, $G = g \times \{X_1 \mapsto X_1\}$, and $S \supseteq \mathrm{supp}(W) \cup \mathrm{supp}(X_1)$.

Key observation. The graph of $G$ is obtained equivariantly from $F$, $W$ and $X_1$, and $\mathrm{supp}(X_1) \subseteq \mathrm{supp}(F)$, so

$$\mathrm{supp}(G) \subseteq \mathrm{supp}(F) \cup \mathrm{supp}(W) \subseteq \mathrm{supp}(F) \cup S .$$

Consequently, for every $v \in W$,

$$\underline{[v]_S}_{\mathrm{supp}(F)} \times \{X_1\} \;\subseteq\; \underline{[(v, X_1)]_S}_{\mathrm{supp}(G)} . \qquad (*)$$

Indeed, let $v' = v^\pi$ with $\pi \in \mathrm{Aut}_S(\mathbb{A})$ and $\mathrm{supp}_S(v') \cap \mathrm{supp}(F) = \varnothing$. Then $(v', X_1) = (v, X_1)^\pi$, and $\mathrm{supp}_S((v', X_1)) = \mathrm{supp}_S(v')$ is disjoint from $\mathrm{supp}(F) \cup S$, which contains $\mathrm{supp}(G)$. Note also that the left-hand side of $(*)$ lies in $W \times \{X_1\}$, as $W$ is supported by $S$; so $G$ and $F$ agree there.

Now suppose that $(G, (w, X_1), S)$ is a pump.

1. $wF = wg \neq w$. By Definition 2, $G$ is the identity on the right-hand side of $(*)$ for $v = w$; so $F$ fixes $\underline{[w]_S}_{\mathrm{supp}(F)}$ pointwise.
2. Loss: an atom of $\mathrm{supp}_S((w, X_1)) = \mathrm{supp}_S(w)$ outside $\mathrm{supp}((wg, X_1)) \supseteq \mathrm{supp}(wF)$ witnesses a loss for $(F, w, S)$. Trap: $G$ is the identity on the right-hand side of $(*)$ for $v = wg = wF \in W$; so $F$ fixes $\underline{[wF]_S}_{\mathrm{supp}(F)}$ pointwise.

So $(F, w, S)$ is a pump in $\langle \Gamma \rangle$. This proof uses only the definition of $\underline{[x]_S}_{T}$. It removes the element $y$, the sets with the double subscript $\mathrm{supp}(g \times \{X_1 \mapsto X_1\}) \cup \mathrm{supp}(f_1 \cdots f_n)$, the appeal to the uniqueness of generic orbits, and the red footnote. The loss and trap cases are handled by the same inclusion $(*)$.

### S2 (SIMPLIFICATION). One lemma for restrictions and tags; it serves Claim 7 and Lemma B(b)

**Lemma R.** Let $X \xrightarrow{F} X$ be an endomorphism, $W \subseteq X$ a nonempty finitely supported subset with $WF \subseteq W$, $t$ a finitely supported element, and $G$ the endomorphism $(v, t) \mapsto (vF, t)$ of $W \times \{t\}$. Let $S \supseteq \mathrm{supp}(X) \cup \mathrm{supp}(W) \cup \mathrm{supp}(t)$ be finite and $w \in W$. If $(G, (w, t), S)$ is a pump, then $(F, w, S)$ is a pump.

The proof is S1 word for word, with $t$ in place of $X_1$. Claim 7 is the case $t = X_1$; then the condition $S \supseteq \mathrm{supp}(X)$ is automatic (role 2 of the tag in N1). The first half of the proof of Lemma B(b) ("Similarly to Claims 7 and 8 but much more straightforwardly") is the case $W = X$, $t = \vec a$, where $\mathrm{supp}(\{\vec a\} \times X) = \mathrm{supp}(X)$. So Lemma R would replace an unproved "similarly" by a citation. (The converse of Lemma R also holds, by footnote remark 3; it is not needed. I did not check Lemma B itself.)

A related reformulation answers the red footnote in the proof of Claim 7 ("With better notations or some basic Morley for $(\mathbb{N}, =)$ lemma, all this should become obvious"). Condition 1 of Definition 2 is robust in the following sense. For an endomorphism $f$ of $X$, a point $x \in X$ and a finite $S \supseteq \mathrm{supp}(X)$, the following are equivalent:

- (i) $f$ fixes $\underline{[x]_S}_{\mathrm{supp}(f)}$ pointwise;
- (ii) $f$ fixes $\underline{[x]_S}_{T}$ pointwise for some finite $T$;
- (iii) $f$ fixes some point of $\underline{[x]_S}_{\mathrm{supp}(f)}$.

Proof: (i) implies (ii) with $T = \mathrm{supp}(f)$. (ii) implies (iii) because $\underline{[x]_S}_{T \cup \mathrm{supp}(f)}$ is nonempty and contained in both $\underline{[x]_S}_{T}$ and $\underline{[x]_S}_{\mathrm{supp}(f)}$. (iii) implies (i) because $\underline{[x]_S}_{\mathrm{supp}(f)}$ is a single $(S \cup \mathrm{supp}(f))$-orbit and the set of fixed points of $f$ is closed under $\mathrm{Aut}_{\mathrm{supp}(f)}(\mathbb{A})$; this is footnote remark 3. With (ii) available, it is visible that restricting to an $S$-supported invariant subset and tagging preserve condition 1 and the trap condition, because they do not change which points are fixed. This is the argument of the text for Claim 7, with its missing step (G5(c)) supplied once and for all. Stating the equivalence after Definition 2 might also shorten other proofs that compare generic parts for two different supports; I have not checked those proofs.

### S3 (SIMPLIFICATION). State the correspondence between composites once

State (K1) and (K2) of N2 as a lemma next to the diagram. Then the first paragraph of the proof of Claim 7 becomes "by (K2)", the first two sentences of the proof of Claim 8 become "by (K1)", and the one place where the tags are used is visible. Claim 7 is then (K2) plus Lemma R, and Claim 8 is (K1) plus one support inclusion.

### S4 (SIMPLIFICATION). Collect the elementary facts about $\mu$

Section 3 uses four elementary facts about $\mu$, in four different places and forms:

- (M1) $\mu(X^\pi) = \mu(X)$: implicit in "being top is an equivariant property";
- (M2) $\mu(W) \leq \mu(Y)$ for nonempty finitely supported $W \subseteq Y$: footnote, item 2;
- (M3) $\mu(Xf) \leq \mu(X)$ for a finitely supported function $f$ on $X$: footnote, item 1, without the degree (G1);
- (M4) $\mu(X \times \{t\}) = \mu(X)$ for a finitely supported element $t$: running text, without proof (G3(iv)); used again in Section 4 for named objects, "$\mu(\{\vec a\} \times X) = \mu(X)$".

A lemma with these four items after Definition 6, with the proofs given in G1 and G3(iv), would let Section 3 cite them, and the definition of "top" could read: a morphism is top if $\mu(Xf) = \mu(\Sigma)$, in which case $\mu(X) = \mu(Y) = \mu(\Sigma)$ by (M2) and (M3).

### S5 (SIMPLIFICATION). Smaller points

- Lemma A(a) and Claim 8 use the hypothesis "$\langle \Sigma_{\mathrm{top}} \rangle$ is orbit-finite" only through "$\Gamma$ is orbit-finite". Part (a) could say: $\Gamma$ and $\Gamma'$ are equivariant, and $\mu(\Gamma') < \mu(\Sigma)$; if $\langle \Sigma_{\mathrm{top}} \rangle$ is orbit-finite, then $\Gamma$ and $\Gamma'$ are orbit-finite. Then (b) and (c) need no reference to the running text (compare N6 and N7).
- The footnote to the definition of $\Gamma'$ can be replaced by one sentence: "Here $\mathrm{id}_{Xf} g$ is the restriction of $g$ to $Xf \subseteq Y$, a total function from $Xf$ to $Yg$; generators of $\Gamma'$ are composed only when the codomain of one is the domain of the next, so all morphisms of $\langle \Gamma' \rangle$ are total functions."
- Claim 8 and the closing sentence can be merged into a single support bound, if a uniform treatment is preferred. Every non-identity morphism of $\langle \Sigma \rangle$ outside $\langle \Sigma_{\mathrm{top}} \rangle$ has a graph of the form $f_0 \, g \, h$, where $f_0 \in \Gamma$, where $g$ is the first component of a morphism of $\langle \Gamma' \rangle$ or is absent, and where $h \in \langle \Sigma_{\mathrm{top}} \rangle$ or is absent. So its support has size at most $N_\Gamma + N_{\Gamma'} + N_{\mathrm{top}}$, and Lemma 1 applies to $\Sigma$ directly. This is not shorter than the present text, and the present argument in two stages is fine.

## 6. Coverage: what was checked and found correct

In the order of the text. "Correct" means that I re-derived the statement; where the text gives no argument, the argument is in the item cited.

1. Opening sentence, "Throughout this section, $\Sigma \neq \varnothing$; we assume neither that it is pumpless nor the inductive hypothesis." Confirmed. Pumplessness occurs only as the hypothesis of Lemma A(b) and of Claim 7. No inductive hypothesis is used anywhere in the section. The hypothesis "$\langle \Sigma_{\mathrm{top}} \rangle$ is orbit-finite" of (a) and (c) is explicit; Section 7 discharges it in Step 1 without using $\Gamma$ or $\Gamma'$, so there is no circularity. $\Sigma \neq \varnothing$ is used once (G3(iv)).
2. Definition of top and low, and the chain of inequalities with both items of its footnote: correct (G1).
3. $\Sigma_{\mathrm{top}}$ and $\Sigma_{\mathrm{low}}$ are equivariant and orbit-finite; "$\Sigma_{\mathrm{top}}$, if nonempty, is top", with $\mu(\Sigma_{\mathrm{top}}) = \mu(\Sigma)$: correct (G2).
4. $\Gamma$ is equivariant and orbit-finite when $\langle \Sigma_{\mathrm{top}} \rangle$ is; all its members have an image of measure below $\mu(\Sigma)$; $\mu(\Gamma)$ itself need not drop: correct (G3, N8).
5. The decomposition of $\langle \Sigma \rangle$, both inclusions, with identities: correct (G4).
6. $\Gamma'$ is a set of morphisms, equivariant and orbit-finite; its objects (G3, last paragraph); $\mu(Xf \times \{Y\}) = \mu(Xf)$ and $\mu(\Gamma') < \mu(\Sigma)$: correct (G3). Footnote on total and partial functions: accurate (N4).
7. The diagram commutes, and composites of $\langle \Gamma' \rangle$ correspond to composites of $\langle \Gamma \rangle$ as it suggests: correct, thanks to the tags (N1, N2, N3).
8. Lemma A(a): correct, by items 4 and 6. Lemma A(b): correct; $\langle \Sigma_{\mathrm{top}} \rangle, \langle \Gamma \rangle \subseteq \langle \Sigma \rangle$ (G4), being a pump is a property of the endomorphism alone, and Claim 7. Lemma A(c): correct; $\Gamma$ is orbit-finite, Claim 8, and the decomposition.
9. Claim 7: correct. Every step of the proof was checked: the set-up (N2), the supports, the identification of generic sets of tagged and untagged elements, $y$ and the two unexplained steps, loss and trap (G5).
10. Claim 8: correct, with a bound that is uniform in the length of the composite (N5).
11. Closing sentence: correct (G4).
12. Use in Section 7: Steps 1 and 2 and the final sentence use exactly Lemma A(a), (b), (c) and "$\Sigma_{\mathrm{top}}$, if nonempty, is top with $\mu(\Sigma_{\mathrm{top}}) = (r,d)$". The outline in Section 2, item 1, agrees with Section 3.

## 7. Examples and edge cases tested

- Measures: $\mu(\mathbb{A}) = (1,1)$; $\mu(\mathbb{A}^{(2)}) = \mu(\mathbb{A}^2) = (2,1)$; $\mu$ of the set of 2-element subsets of $\mathbb{A}$ is $(2,1)$; $\mu(\{a\} \times \mathbb{A}) = (1,1)$; $\mu(\mathbb{A} \cup \{\ast\}) = (1,1)$; two disjoint copies of $\mathbb{A}$ have measure $(1,2)$; a finite set with $k$ elements has measure $(0,k)$.
- The chain of inequalities on: a projection $\mathbb{A}^{(2)} \to \mathbb{A}$; the fold map from two copies of $\mathbb{A}$ to $\mathbb{A}$ (the degree drops); constant maps; the inclusion $\{a\} \times \mathbb{A} \to \mathbb{A}^2$; the map $(a, b) \mapsto \{a, b\}$; a transposition of two atoms; the map $h_a$ of N1, which is the identity except at one point.
- $\Sigma_{\mathrm{top}} = \varnothing$ with $\Sigma \neq \varnothing$ ($\Sigma = \{\mathbb{A} \to \{\ast\}\}$; the constant maps on $\mathbb{A}$): then $\Gamma = \Sigma$. $\Sigma_{\mathrm{low}} = \varnothing$: then $\Gamma = \Gamma' = \varnothing$ and $\langle \Sigma \rangle = \langle \Sigma_{\mathrm{top}} \rangle$. $\Gamma' = \varnothing$ with $\Gamma \neq \varnothing$: G3.
- The constant maps $c_a : \mathbb{A} \to \mathbb{A}$: $\Gamma'$ consists of all maps $\{a\} \times \{\mathbb{A}\} \to \{b\} \times \{\mathbb{A}\}$, of measure $(0,1) < (1,1)$; $\langle \Gamma' \rangle = \Gamma'$; and $c_a c_b = c_a g$ with $g : \{a\} \to \{b\}$, as in Claim 8.
- Rank 0: if $\mu(\Sigma) = (0,d)$, all objects are finite with at most $d$ elements, and a generator is low iff its image has fewer than $d$ elements. If $d = 1$, all objects are singletons, every generator is top, and $\Gamma = \Gamma' = \varnothing$.
- Identity generators: a generator $\mathrm{id}_X$ is top iff $\mu(X) = \mu(\Sigma)$. A low identity gives the generator $\mathrm{id}$ of $X \times \{X\}$ in $\Gamma'$, of measure $\mu(X) < \mu(\Sigma)$.
- Lengths 0 and 1: identities of $\langle \Gamma' \rangle$ are not pumps; a single generator of $\Gamma'$ that is an endomorphism is the case $n = 1$ of Claim 7; the case $n = 1$ of Claim 8 is a single generator of $\Gamma'$; members of $\Gamma$ and identities are covered in N5.
- A pump that survives restriction: $X = P \cup (\{1\} \times \mathbb{A})$ with $P = \mathbb{A} \cup \{\bot\}$, and $f_a$ sending $a \mapsto \bot$, $(1, b) \mapsto \bot$ and fixing the rest. All generators are low, with image $W_a = P \setminus \{a\}$. The endomorphism of $W_a \times \{X\}$ given by $f_b f_a$ is a pump with witness $((b, X), \{a\})$, and $f_b f_a$ is a pump on $X$ with witness $(b, \{a\})$, as Claim 7 predicts; here $\mathrm{supp}(G) = \mathrm{supp}(F) = \{a, b\}$.
- The two counterexamples in N1 and N4 (the untagged variant; composition as partial functions).

## 8. Not verified, and what is taken as given

- Outside my part I rely on Lemma 1, on the independence of $\mu$ from the base set in Definition 6, on the description of $\underline{[x]_S}_{T}$ as a single orbit, and on footnote remarks 1 and 3 of Section 1. I re-derived each of them (Section 2), so none is taken on trust; but a full review of those parts belongs to other referees.
- I did not check Claim 4, Remark 3 of the PDF, or Sections 4 to 7, except for the way Section 7 invokes Lemma A, and except for the statement of Lemma B(b) as far as it is quoted in S2.
- The suggestion in S2 that the equivalence (i)-(iii) would shorten other proofs is a suggestion only; I verified the equivalence itself, not those proofs.
- The standard facts listed under (O5) are used without proof.
- All checks were done by hand; no computer verification was used.

