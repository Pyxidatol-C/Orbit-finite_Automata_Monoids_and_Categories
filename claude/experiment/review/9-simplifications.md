# Referee 9: simplifications of "Which automata are monoids? -- no pumps"

Reviewed file: `MT26-review-copy.tex` only. Results are numbered as in the `% [[...]]` comments.
Conventions as in the notes: permutations and functions act on the right, composition is diagrammatic.

## 0. Summary

I found no error in the argument. The architecture (induction on $\mu$; low/top; naming; germ functor and factorisation; canonical action on one orbit; quotient) is sound, and I could not remove any of its steps: Section 1 below gives, for each step, a small example showing why it is there. The proof can nevertheless be made markedly shorter and easier to check, mainly by stating four small lemmas once and by lighter notation. There is also one genuinely different way to organise the induction (proposal 4).

Ranked proposals (details in Sections 2 to 4):

| # | Proposal | Replaces | Label |
|---|----------|----------|-------|
| 1 | Independence lemma (Lemma I: existence, uniqueness, some/any) and the predicate "$f$ generically fixes $x$ over $S$" | the four-remark footnote of Section 1, footnote of Remark 3, the unproved step of Claim 4, most of Claim 7, items 1-2 of Claim 11, the $\zeta$ step of Claim 20 | VERIFIED |
| 2 | Pump transfer lemma (Lemma T): pumps pull back along support-preserving injections that intertwine the two endomorphisms | proof of Claim 7, the omitted proof of Lemma B(b), "it is easy to check" in Claim 20 | VERIFIED |
| 3 | Section 5 as one proposition with a 12-line proof; "strong objects" and the canonical renaming $x^{X \to Y}$ instead of carrying $\{\vec a\} \times X$ and $\{\vec a \mapsto \vec b\} \times f$ everywhere | Claims 15-18 and most tags in Sections 4-6 | VERIFIED |
| 4 | Alternative architecture: one factorisation-forest induction over a *partial* germ functor defined for all morphisms; at an idempotent node one either quotients, restricts, or is already in lower rank | top/low split, $\Gamma$, Lemma A(a),(c), Claim 9, Lemma C, the ordering Step 1 / Step 2 | SKETCHED |
| 5 | Lemma G: a top morphism induces a bijection between top orbits and preserves free supports | Claim 9 (only sketched in the notes), Claim 10, item 3 of Claim 11 | VERIFIED |
| 6 | Lemma C as an abstract statement about a functor to a finite category of epimorphisms, with a 12-line "first-return" proof (or 8 lines citing Simon's theorem) | the proof of Lemma C | VERIFIED |
| 7 | Claim 20 in three named steps (dichotomy; non-exit case by Lemma T; exit case as a "no escape" lemma with $G$, $H$, $\lambda = H F^\pi G$) | proof of Claim 20 | VERIFIED |
| 8 | Claim 19: count jumps by orbits of $\langle\Delta'\rangle$; state "orbits are antichains" once (Lemma F) | middle of the proof of Claim 19, part of Claim 17 | VERIFIED |
| 9 | Rank $0$ as the base case of the induction, before any construction | Lemma D(a), the case split in Step 1, half of Remark 21 | VERIFIED |
| 10 | Notation: one definition of "generic part"; a tagged-set convention; another symbol for $(-)^*$; words versus their evaluations | scattered | VERIFIED |
| 11 | The three "(c)" parts as equivariant images of orbit-finite sets | support computations in Claim 8, Lemma B(c), end of Claim 19 | VERIFIED |
| 12 | Question: is "loss" redundant in Definition 2? | Definition 2 | SPECULATIVE |

Unused material: the second bullet of Remark 3 and remark 4 of the first footnote of Section 1 are not used anywhere in the proof; "top" is redundant in Definition 14; Lemma B does not need its hypothesis "top" except to conclude "top".

Gaps in exposition (not errors) are listed in Section 6. Ideas that I tried and that fail are in Section 5.

## 1. Architecture: is each step needed?

Dependency chain as I understand it. Theorem 5 is proved by induction on $\mu(\Sigma) = (r,d)$. Lemma A cuts composites at low generators and restricts what follows to images (first use of the inductive hypothesis, for $\Gamma'$). For top $\Sigma$: Lemma B makes objects rigid; the functor $(-)^*$ records the action on generic points; Lemma C removes everything except families $\Delta$ living on one orbit of objects and acting on generic points by renaming; Section 5 upgrades "generic points fresh for the morphism" to "generic points fresh for the target"; Section 6 kills these points and applies the inductive hypothesis a second time (for $\Delta'$).

**The degree.** Needed. With rank alone, the generator $(a,i) \mapsto (a,0)$ on $\mathbb A \times \{0,1\}$ keeps the rank of its image, so restriction to images does not decrease the invariant. The degree is used exactly twice: for $\mu(\Gamma') < \mu(\Sigma)$, and to make top morphisms act bijectively on top orbits (Lemma G below), which is what makes $f^*$ surjective and hence makes every idempotent of the target category an identity.

**Naming.** Needed for $f^*$ to be single-valued. Example: $X = \{p,q\} \times (\mathbb A \setminus \{p,q\})$, $Y = \mathbb A \sqcup \mathbb A'$ (two copies of the atoms), $f : (p,a) \mapsto a$, $(q,a) \mapsto a'$. The transposition $(p\ q)$ fixes $X$, so $[(X,(p,a),a)]_\varnothing = [(X,(q,a),a)]_\varnothing$, but $[(Y,a,a)]_\varnothing \neq [(Y,a',a)]_\varnothing$. What is used later is only that objects are *strong*; see proposal 3.

**The enumeration $\vec a$ inside $X^*$.** Needed. On $X = \mathbb A^{(2)}$ the swap $(a,b) \mapsto (b,a)$ maps the only top orbit to itself, but it is not a renaming; $X^*$ has two elements and $\mathrm{swap}^*$ exchanges them.

**Surjections, not bijections.** The forgetful map $\mathbb A^{(2)} \to \binom{\mathbb A}{2}$ is top and its germ is the surjection from a 2-element set to a 1-element set. So the target of $(-)^*$ cannot be taken to be a groupoid.

**Lemma C / reduction to one orbit.** Needed, because the conclusion of Claim 18 is false for "transient" generators. Example: $X = \mathbb A$, $Y = \mathbb A'$, $\Sigma$ the orbit of $g_{a,b} : a \mapsto b'$, $x \mapsto x'$ otherwise. Here $\Sigma$ is top, and $\langle\Sigma\rangle$ has no non-identity endomorphism, hence no pump. The germ of $g_{a,b}$ says $x \mapsto x'$ on generic points, but the generic point $a$, which is fresh for $\operatorname{supp}(Y) = \varnothing$, goes to $b'$. So "the germ determines the action on all generic points fresh for the target" (the content of Claim 18) fails without a way back (Claim 17), and the way back comes from having a single orbit of objects.

**The tag $\vec c$ and the non-functoriality of the quotient.** Let $X_a = (\mathbb A \setminus \{a\}) \sqcup \{0_a\}$ (named by $a$) and $g_{a,b} : X_a \to X_b$, $b \mapsto 0_b$, $0_a \mapsto a$, identity on the other atoms. Then $g_{a,b} g_{b,e} = g_{a,e}$ and $g_{a,b} g_{b,a} = \mathrm{id}$, so $\langle\Delta\rangle = \Delta \cup \{\text{identities}\}$ is orbit-finite, pumpless and generically trivial. The generic point $b \in X_a$ is sent to the non-generic point $0_b$, and $0_a$ is sent to the generic point $a$ and comes back under $g_{b,a}$. So: (i) Claim 18 cannot be improved beyond "fresh for the target"; (ii) no choice of "zone" is closed under all morphisms, so $f \mapsto f_{\vec c}$ is not a functor on $\langle\Delta\rangle$; (iii) the hard case of Claim 20 (a point that exits and returns) really occurs, and only the hypothesis on generic relatives excludes it. I tried several ways to make the zone absorbing and they all fail (Section 5).

**Two uses of the inductive hypothesis.** They are different in nature (restriction to a subset; quotient by a subset) and I do not see a single construction covering both. Proposal 4 puts them side by side as two cases of one dichotomy, which is the closest to a unification that I can verify.

**Order of the steps.** Naming cannot be moved to the very beginning: the objects $Xf \times \{Y\}$ of $\Gamma'$ are not strong even if $Y$ is (for $Y = \mathbb A$ and $Xf = \mathbb A \setminus \{p,q\}$, the transposition $(p\ q)$ fixes $Xf \times \{Y\}$ but not its support pointwise), and the inductive hypothesis is applied to $\Gamma'$ and $\Delta'$ as general sets of morphisms anyway. The rank-0 case can be moved to the front (proposal 9).

## 2. Four preliminary lemmas (proposals 1, 2, 5, 8)

These would form a short section before Definition 2 (Lemmas I, F) and at the start of Sections 3 and 4 (Lemmas T, G). Together they take about one page and remove about three.

### 2.1 Proposal 1: independence and "generically fixes" (VERIFIED)

**Notation.** For finitely supported $u, v$ and a finite $S \subseteq \mathbb A$ write

- $u \equiv_S u'$ if $u' \in [u]_S$;
- $u \perp_S v$ ("$u$ is independent from $v$ over $S$") if $\operatorname{supp}(u) \cap \operatorname{supp}(v) \subseteq S$; for a set $T$ of atoms, $u \perp_S T$ means $\operatorname{supp}(u) \cap T \subseteq S$.

Then $\underline{[x]_S}_T = \{x' \equiv_S x : x' \perp_S T\}$, and "$x'$ is a generic relative of $x$ over $S$, fresh for $T$" is "$x' \equiv_S x$ and $x' \perp_S T$".

**Lemma I (independence).** Let $S \subseteq \mathbb A$ be finite and $u, v$ finitely supported.

1. (Existence) There is $u' \equiv_S u$ with $u' \perp_S v$.
2. (Uniqueness) If $u' \equiv_S u''$, $u' \perp_S v$ and $u'' \perp_S v$, then $u'' = u'^{\tau}$ for some finitary $\tau \in \operatorname{Aut}_{S \cup \operatorname{supp}(v)}(\mathbb A)$.
3. (Some/any) Hence, if a property $P$ is supported by $S \cup \operatorname{supp}(v)$, then $P$ holds for some $u' \equiv_S u$ with $u' \perp_S v$ if and only if it holds for all of them.

*Proof.* (1) Choose $\sigma \in \operatorname{Aut}_S(\mathbb A)$ sending $\operatorname{supp}(u) \setminus S$ outside $\operatorname{supp}(v)$. (2) Let $u'' = u'^{\sigma}$ with $\sigma \in \operatorname{Aut}_S(\mathbb A)$. Define $\tau_0$ on $\operatorname{supp}(u') \cup S \cup \operatorname{supp}(v)$ as $\sigma$ on $\operatorname{supp}(u')$ and the identity on $S \cup \operatorname{supp}(v)$. It is well defined: the two parts overlap inside $\operatorname{supp}(u') \cap (S \cup \operatorname{supp}(v)) \subseteq S$, where $\sigma$ is the identity. It is injective: an atom $t \in \operatorname{supp}(u') \setminus S$ goes to $t^\sigma \in \operatorname{supp}(u'') \setminus S$, which is outside $\operatorname{supp}(v)$ because $u'' \perp_S v$. Extend the finite partial injection $\tau_0$ to a finitary permutation $\tau$; it fixes $S \cup \operatorname{supp}(v)$ and agrees with $\sigma$ on $\operatorname{supp}(u')$, so $u'^{\tau} = u'^{\sigma} = u''$. (3) is immediate from (2). $\square$

This is the some/any property of the freshness quantifier (Gabbay-Pitts; Pitts, *Nominal Sets*, the "some/any theorem" of Chapter 3), for several atoms at once and relative to $S$. In model-theoretic words it is existence and stationarity of independent extensions in the theory of an infinite set. The four remarks in the first footnote of Section 1 are covered: that $\underline{[x]_S}_T$ is a single $(S \cup T)$-orbit is parts (1)-(2); remark 3 is part (3); remarks 1, 2 and 4 are immediate from the definition once it is written with $\perp_S$.

**Definition (replaces condition 1 of Definition 2).** Let $f : X \to X$, $S \supseteq \operatorname{supp}(X)$ finite, $x \in X$. Say that *$f$ generically fixes $x$ over $S$* if $x' f = x'$ for some, equivalently every, $x' \equiv_S x$ with $x' \perp_S f$.

By Lemma I(3) (with $v = f$; the property "$x'f = x'$" is supported by $\operatorname{supp}(f)$), this is exactly "$\mathrm{id}_{\underline{[x]_S}_{\operatorname{supp}(f)}} f = \mathrm{id}_{\underline{[x]_S}_{\operatorname{supp}(f)}}$", and one may test it on a single $x'$ that is fresh for any finite set containing $\operatorname{supp}(f)$. Definition 2 becomes:

> $(f, x, S)$ is a pump if $f$ generically fixes $x$ over $S$, $xf \neq x$, and either $\operatorname{supp}(x) \not\subseteq \operatorname{supp}(xf) \cup S$ (loss) or $f$ generically fixes $xf$ over $S$ (trap).

Three immediate corollaries, each currently costing a paragraph or left unproved:

- (C1, second bullet of Remark 3, with "iff") *$f$ generically fixes $x$ over $S$ iff it does so over $S_0 = S \cap \operatorname{supp}(f)$.* Proof: take $x'' \equiv_S x$ with $x'' \perp_S f$. Then $x'' \equiv_{S_0} x$ and $\operatorname{supp}(x'') \cap \operatorname{supp}(f) \subseteq S \cap \operatorname{supp}(f) = S_0$, so $x''$ is a legitimate test point for both notions. The footnote of Remark 3 ("Whether $\pi$ fixes ... or maps those atoms elsewhere ...") can go.
- (C2, symmetric form) *$f$ generically fixes $x$ over $S$ iff $x f' = x$ for some/every $f' \equiv_S f$ with $f' \perp_S x$.* Proof: $x^\tau f = x^\tau$ iff $x f^{\tau^{-1}} = x$, and $x^\tau \perp_S f$ iff $f^{\tau^{-1}} \perp_S x$. This is the form used in Claim 4, where both $x$ and $f$ are moved.
- (C3, the unproved sentence in Claim 4, "one can show that $f_1 \cdots f_n$ is the identity on $\underline{[x]_S}_{\operatorname{supp}(f_1 \cdots f_n)}$") Take $x'' \equiv_S x$ with $x'' \perp_S (f_1, \dots, f_n)$. Each $f_i$ generically fixes $x_i \equiv_S x$ over $S$ (first bullet of Remark 3), so $x'' f_i = x''$; hence $x'' f_1 \cdots f_n = x''$, and $x'' \perp_S f_1 \cdots f_n$. Apply some/any.

*Check.* Besides the proof above, I tested (I.3), (C1) and (C2) by brute force on a finite model (7 atoms; $X = \mathbb A \sqcup \mathbb A^{(2)} \sqcup \binom{\mathbb A}{2} \sqcup \{p, q\}$; 25 random finitely supported endofunctions with supports of size at most 2; all $x$; four choices of $S$): 7200 instances, no failure; all 431 pumps found remained pumps after replacing $S$ by $S \cap \operatorname{supp}(f)$.

*Cost.* One new symbol ($\perp_S$). *Saving.* About 60 source lines directly, and every later "choose $\pi$ fixing ... and sending ... outside ..." becomes a citation of Lemma I.

### 2.2 Proposal 8 (first half): Lemma F

**Lemma F.** (1) If $y \equiv_S x$ then $y = x^\sigma$ for a finitary $\sigma \in \operatorname{Aut}_S(\mathbb A)$, which has finite order. (2) If $\preceq$ is an $S$-supported partial order and $x \preceq x^\sigma$ for some $\sigma \in \operatorname{Aut}_S(\mathbb A)$, then $x = x^\sigma$. In particular $E \subsetneq E^\pi$ is impossible for a finitely supported set $E$.

*Proof.* (1) Only the restriction of a permutation to $\operatorname{supp}(x) \cup S$ matters; extend this finite partial injection to a finitary permutation. (2) By (1) assume $\sigma^n = \mathrm{id}$; then $x \preceq x^\sigma \preceq \cdots \preceq x^{\sigma^n} = x$. $\square$

It is used twice in the notes, each time re-proved inline: Claim 17 ("which can furthermore be taken to be finitary -- so $\pi^n = \mathrm{id}$") and Claim 19 ("$E_i \subsetneq E_{i+1} = E_i^\pi \subsetneq \cdots$").

### 2.3 Proposal 2: pumps transfer along injections (VERIFIED)

**Lemma T.** Let $f' : X' \to X'$ and $f : X \to X$ be finitely supported, $S \supseteq \operatorname{supp}(X') \cup \operatorname{supp}(X)$ finite, $D \subseteq X'$ an $S$-supported subset and $\varphi : D \to X$ an $S$-supported injection such that

$$(u f')\varphi = (u\varphi) f \quad \text{whenever } u \in D \text{ and } u f' \in D.$$

If $(f', x', S)$ is a pump with $x' \in D$ and $x' f' \in D$, then $(f, x'\varphi, S)$ is a pump, of the same kind (loss or trap).

*Proof.* An $S$-supported injection preserves supports modulo $S$: $\operatorname{supp}(u\varphi) \cup S = \operatorname{supp}(u) \cup S$ (use $\varphi$ and its partial inverse). Also $D$ is a union of $S$-orbits. Put $x = x'\varphi$.

- *Moved:* $x f = (x' f')\varphi \neq x'\varphi$ as $\varphi$ is injective.
- *Generically fixed:* by Lemma I(1) pick $x'' \equiv_S x'$ with $x'' \perp_S (f', f)$. Then $x'' \in D$ and $x'' f' = x''$, so $(x''\varphi) f = x''\varphi$. Moreover $x''\varphi \equiv_S x$ and $x''\varphi \perp_S f$. Conclude by some/any.
- *Loss:* an atom $a \in \operatorname{supp}(x') \setminus S$ with $a \notin \operatorname{supp}(x' f')$ lies in $\operatorname{supp}(x) \setminus S$ and not in $\operatorname{supp}((x'f')\varphi) \subseteq \operatorname{supp}(x'f') \cup S$.
- *Trap:* repeat the second item with $x'f' \in D$ in place of $x'$. $\square$

Three uses:

1. **Claim 7.** $f' = g \times \{X_1 \mapsto X_1\}$ on $W_1 \times \{X_1\}$, $f = f_1 \cdots f_n$ on $X_1$, $D$ everything, $\varphi : (w, X_1) \mapsto w$ (supported by $\operatorname{supp}(W_1, X_1) \subseteq S$). The intertwining condition is the commuting diagram of Section 3. The whole proof of Claim 7 (about 45 source lines, with the red footnote "With better notations or some basic Morley ... all this should become obvious") becomes these two lines.
2. **Lemma B(b)**, whose proof is currently "Similarly to Claims 7 and 8 but much more straightforwardly, we can show": $\varphi : (\vec a, x) \mapsto x$.
3. **Claim 20, non-exit case** ("then it is easy to check that $(f_1 \cdots f_n, (\vec a_0, x), S)$ is a pump"): $D$ is the object without $\bot$, $\varphi$ forgets the tag $\vec c$; the condition "whenever $u, uf' \in D$" is exactly the dichotomy stated just before in that proof.

*Checked on:* tagging ($\varphi$ a bijection), restriction to an invariant subset, and the quotient of $\mathbb A^{(2)} \sqcup \mathbb A \sqcup \mathbb A'$ by its generic part with $f_a : a \mapsto a'$ (trap pump upstairs and downstairs).

*Risk.* None that I see; the statement is elementary.

**Remark T' (push-forward without injectivity).** Only the "generically fixed" item survives, with a larger base: let $E : X \to X$, $G : X \to Y$, $E' : Y \to Y$ with $G E' = E G$ and $S \supseteq \operatorname{supp}(X)$. If $E$ generically fixes $x'$ over $S$ and $x' \perp_S G$, then $E'$ generically fixes $x'G$ over $S' = S \cup \operatorname{supp}(G)$. Proof: take $\zeta \in \operatorname{Aut}_{S'}(\mathbb A)$ sending $\operatorname{supp}(x') \setminus S'$ to fresh atoms; then $x'' = x'^{\zeta}$ satisfies $x'' \equiv_S x'$ and $x'' \perp_S E$ (here $x' \perp_S G$ is used), so $x''E = x''$ and $(x''G)E' = x''G$; and $x''G = (x'G)^\zeta$ is a relative of $x'G$ over $S'$ that is independent from $E'$. This covers the third bullet of the exit case of Claim 20.

### 2.4 Proposal 5: top morphisms (VERIFIED)

**Lemma G.** Let $f : X \to Y$ with $\mu(X) = \mu(Xf) = \mu(Y) = (r,d)$ and let $T \supseteq \operatorname{supp}(X, f, Y)$ be finite. Then $O \mapsto Of$ is a bijection from the $T$-orbits of $X$ of rank $r$ to the $T$-orbits of $Y$ of rank $r$, and $\operatorname{supp}(xf) \setminus T = \operatorname{supp}(x) \setminus T$ for every $x$ in such an orbit.

*Proof.* $f$ maps $T$-orbits onto $T$-orbits and $\operatorname{supp}(xf) \setminus T \subseteq \operatorname{supp}(x) \setminus T$. The set $Xf \subseteq Y$ has $d$ orbits of rank $r$; each is the image of an orbit of rank at least $r$, hence of one of the $d$ orbits of rank $r$ of $X$. So $O \mapsto Of$ is a surjection between two $d$-element sets, and the $d$ orbits of rank $r$ of $Xf$ are all those of $Y$. Equality of the supports follows from the inclusion and equal cardinality $r$. $\square$

Consequences, with $\underline{X}_T$ as in Section 4 (for $T \supseteq \operatorname{supp}(X,f,Y)$ it is the union of the $T$-orbits of rank $r$):

- **Claim 9** (whose proof is one sentence, "look at the orbits ... and induct"): for composable top $f, g$ and $T \supseteq \operatorname{supp}(f, g)$, the composite of the two bijections shows that $Xfg$ contains $d$ orbits of rank $r$.
- **Claim 10** is the definition of $\mu$ computed over $\operatorname{supp}(X) \cup T$.
- **Claim 11**: $f$ restricts to a surjection $\underline{X}_T \to \underline{Y}_T$ with $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$. With this and Lemma I the proof of Claim 11 is: *total* by I(1) over the base $\operatorname{supp}(X)$; *single-valued* by I(2) (two fresh representatives $(x, \vec a)$, $(x_1, \vec a_1)$ of one class are conjugate under $\operatorname{Aut}_{\operatorname{supp}(X)}$ because $X$ is strong, hence under $\operatorname{Aut}_T$, and such $\tau$ maps $(Y, xf, \vec a)$ to $(Y, x_1 f, \vec a_1)$); *into and onto $Y^*$* by Lemma G and I(1) for $Y$. About 10 lines instead of 50, and the red footnote "This should be trivial with a better notation/setup" disappears.

*Checked on:* $\mathbb A^{(2)} \to \binom{\mathbb A}{2}$ (one top orbit on each side, supports preserved); the swap on $\mathbb A^{(2)}$; $(a,i) \mapsto (a,0)$ on $\mathbb A \times \{0,1\}$, which is not top and indeed merges two top orbits.

## 3. Proposals inside the present architecture

### 3.1 Proposal 3: strong objects, canonical renaming, and Section 5 in one proposition (VERIFIED)

**(a) Drop the explicit names after Lemma B.** Sections 4-6 write every object as $\{\vec a\} \times X$ and every morphism as $\{\vec a \mapsto \vec b\} \times f$. The only property used is that objects are strong. I suggest: after Lemma B, assume "every object is strong", write objects as $X$ and morphisms as $f$, and define the renaming without tuples.

> For strong $X, Y$ in the same orbit, all $\pi$ with $X^\pi = Y$ have the same restriction $\rho_{X,Y} : \operatorname{supp}(X) \to \operatorname{supp}(Y)$ (two of them differ by a permutation fixing $X$, hence fixing $\operatorname{supp}(X)$ pointwise). For $u$ with $(\operatorname{supp}(u) \setminus \operatorname{supp}(X)) \cap \operatorname{supp}(Y) = \varnothing$ put $u^{X \to Y} = u^\pi$ for any $\pi$ that extends $\rho_{X,Y}$ and fixes $\operatorname{supp}(u) \setminus \operatorname{supp}(X)$ pointwise.

Such $\pi$ exists (the two parts of the partial map have disjoint images) and any two agree on $\operatorname{supp}(u)$. One gets for free: $x \in X \Rightarrow x^{X \to Y} \in Y$; $(u^{X \to Y})^{Y \to X} = u$; $\operatorname{supp}(u^{X\to Y}) \setminus \operatorname{supp}(Y) = \operatorname{supp}(u) \setminus \operatorname{supp}(X)$; equivariance. In the named presentation $\rho_{X,Y}$ is $\vec a \mapsto \vec b$, so nothing changes mathematically. In the language of nominal sets, $u^{X \to Y}$ is the concretion $(\langle \vec a \rangle u) \mathbin{@} \vec b$ of a name abstraction (Gabbay-Pitts; Pitts, *Nominal Sets*, Chapter 4, in the version for tuples of distinct atoms), and the side condition is the usual freshness condition $\vec b \mathrel{\#} \langle \vec a\rangle u$; citing this makes the sentence "the choice of $\pi$ does not matter ..." unnecessary.

The tuples are then needed only in the proof of Lemma B and in the tags of $\Delta'$, where $(\vec a, \vec c)$ can be replaced by the pair of objects $(X, C)$.

**(b) Merge Claims 15-18.** They occupy about 110 source lines, most of it displays of tagged morphisms. With (a):

> **Proposition (canonical action).** Let $\Delta$ be pumpless and generically trivial. For every $F : X \to Y$ in $\langle\Delta\rangle$ and every $x \in \underline{X}_{\operatorname{supp}(Y)}$ we have $xF = x^{X \to Y}$.
>
> *Proof.* (1) Every morphism of $\langle\Delta\rangle$ satisfies $(\dagger)$, by Claim 13 and functoriality. (2) *Endomorphisms fix all generic points.* Let $F : X \to X$ and $x_0 \in \underline{X}_\varnothing$ with $x_0 F \neq x_0$, and put $S = \operatorname{supp}(X)$. By (1), $F$ generically fixes every generic point over $S$. If $\operatorname{supp}_S(x_0) \not\subseteq \operatorname{supp}(x_0F)$ we have a loss; otherwise $x_0 F$ is again a generic point and we have a trap; either way $(F, x_0, S)$ is a pump, which is excluded. (3) *General $F$.* Since $Y = X^\pi$ for a finitary $\pi$ of some order $n$ (Lemma F), $G_0 = F^\pi F^{\pi^2} \cdots F^{\pi^{n-1}} : Y \to X$ is a morphism of $\langle\Delta\rangle$ (the identity if $n = 1$). By Lemma I(1) choose $G \equiv_{\operatorname{supp}(X,Y)} G_0$ with $G \perp_{\operatorname{supp}(X,Y)} x$; it is again a morphism $Y \to X$ of $\langle\Delta\rangle$. The point $y = x^{X \to Y}$ is generic in $Y$ and its free atoms $\operatorname{supp}(x) \setminus \operatorname{supp}(X)$ avoid $\operatorname{supp}(X, Y)$ and $\operatorname{supp}(G)$. So $yG = y^{Y \to X} = x$ by (1), and $y(GF) = y$ by (2). Hence $xF = yGF = y$. $\square$

This is the argument of the notes, only without the intermediate statements. I re-checked each step; on the example $g_{a,b}$ of Section 1 it gives exactly "atoms other than $a, b$ are fixed" and nothing about $b$ or $0_a$, as it should.

*Saving:* about 90 source lines in Section 5 and a visible simplification of every display in Sections 4 and 6. *Cost:* the reader must accept the definition of $u^{X \to Y}$ once.

### 3.2 Proposal 6: Lemma C, statement and proof (VERIFIED)

**(a) Abstract statement.** Nothing in the proof of Lemma C uses atoms beyond equivariance. I suggest stating:

> **Lemma C'.** Let $\Phi : \langle\Sigma\rangle \to \mathcal C$ be a functor to a finite category in which every morphism is an epimorphism ($pq = pq'$ implies $q = q'$), with $\Phi(f^\pi) = \Phi(f)$. Call $\Delta \subseteq \langle\Sigma\rangle$ *$\Phi$-trivial* if it is equivariant, orbit-finite and $\Phi$ maps all of $\Delta$ to one identity. If $\langle\Delta\rangle$ is orbit-finite for every $\Phi$-trivial $\Delta$, then $\langle\Sigma\rangle$ is orbit-finite.

For $\Phi = (-)^*$, "$\Phi$-trivial and non-empty" is "generically trivial" by Claims 9 and 13. This separates the combinatorics from the nominal part and answers the red footnote ("distinguish between a free $\Sigma^*$ and an evaluated $\langle\Sigma\rangle$").

**(b) A 12-line proof (first-return decomposition).** A *path* is a non-empty composable word $w = s_0 s_1 \cdots s_n$ over $\Sigma$; $\mathrm{ev}(w)$ is its composite; $V(w) = \{\Phi(\mathrm{ev}(s_0 \cdots s_i)) : 0 \le i \le n\}$. Let $P_k$ be the set of identities together with all $\mathrm{ev}(w)$ with $|V(w)| \le k$. It is equivariant, $P_0$ is the set of identities, and $P_K = \langle\Sigma\rangle$ for $K$ the number of morphisms of $\mathcal C$. Assume $P_k$ is orbit-finite and let $|V(w)| \le k+1$, $p = \Phi(s_0)$. Let $0 = i_0 < i_1 < \cdots < i_m$ be the indices $i$ with $\Phi(\mathrm{ev}(s_0 \cdots s_i)) = p$, and write

$$w = s_0 \, u_1 \cdots u_m \, v, \qquad u_j = s_{i_{j-1}+1} \cdots s_{i_j}, \quad v = s_{i_m+1} \cdots s_n .$$

Then: (i) $p\,\Phi(\mathrm{ev}(u_j)) = p$, so $\Phi(\mathrm{ev}(u_j))$ is an identity because $p$ is epi; (ii) for every non-empty proper prefix $u$ of some $u_j$, and every non-empty prefix $u$ of $v$, the value $p\,\Phi(\mathrm{ev}(u))$ lies in $V(w) \setminus \{p\}$, and $q \mapsto pq$ is injective; so $u_j$ without its last letter, and $v$, have at most $k$ prefix values. Hence $\mathrm{ev}(u_j) \in \Delta_k := \{h \in P_k \Sigma : \Phi(h) \text{ is an identity}\}$ and $\mathrm{ev}(v) \in P_k$. The set $\Delta_k$ is equivariant and orbit-finite and splits into finitely many $\Phi$-trivial pieces, one for each object of $\mathcal C$; all $u_j$ lie in the same piece. Therefore $P_{k+1} \subseteq \{\text{identities}\} \cup \Sigma \cdot (\{\text{identities}\} \cup \bigcup_c \langle \Delta_k \cap \Phi^{-1}(\mathrm{id}_c)\rangle) \cdot P_k$ (composable products) is orbit-finite. $\square$

This is the proof in the notes with the indices $i_j$ confined to one display. I checked (i) and (ii) by machine on 20000 random paths of surjections between sets of size at most 4 (49069 return segments, no violation).

**(c) Or cite Simon.** If you prefer a citation: by the Factorisation Forest Theorem (I. Simon, *Factorization forests of finite height*, TCS 1990; height bound $3|S|$ by Kufleitner, MFCS 2008), applied to the finite semigroup $\mathrm{Mor}(\mathcal C) \cup \{0\}$ and the alphabet $\mathrm{Mor}(\mathcal C)$, every path has a forest of height at most $H = 3(K+1)$ whose nodes are binary or have children with one common idempotent value $e \neq 0$. Idempotent epimorphisms are identities. Let $Q_h$ be the set of evaluations of paths with a forest of height at most $h$; then $Q_0 = \Sigma$ and $Q_{h+1} \subseteq Q_h \cup Q_h Q_h \cup \bigcup_c \langle Q_h \cap \Phi^{-1}(\mathrm{id}_c) \rangle$. Eight lines, at the price of a heavier prerequisite. The remark before Lemma C ("an easy variant of Simon's Factorisation Theorem") suggests the authors prefer (b); I agree, unless proposal 4 is adopted, in which case the full theorem is needed anyway.

*Not possible:* a Schreier-type argument ("the kernel is generated by boundedly many short elements"). Already for the free monoid on $\{a, b\}$ mapping onto $\mathbb Z/2$ with $a$ odd, the kernel needs the generators $a b^n a$ for all $n$; the nested structure of (b) is necessary.

### 3.3 Proposal 9: rank 0 first (VERIFIED)

If $\dim(\Sigma) = 0$, then for every object $X$ all elements are supported by $\operatorname{supp}(X)$, so every morphism $(X, F, Y)$ of $\langle\Sigma\rangle$ is supported by $\operatorname{supp}(X) \cup \operatorname{supp}(Y)$ and $\langle\Sigma\rangle$ is orbit-finite by Lemma 1. This needs neither pumplessness nor any of the constructions. Stating it as the base case at the start of Section 7 removes Lemma D(a), the case distinction in Step 1, and the second sentence of Remark 21; Lemma D becomes a single statement for $r \ge 1$.

### 3.4 Proposal 10: notation (VERIFIED, cosmetic but cumulative)

- **One notion of generic part.** $\underline{[x]_S}_T$ (Section 1) and $\underline{X}_T$ (Section 4) are defined separately, the second by two conditions. Both are instances of: *for finite $U \supseteq \operatorname{supp}(X)$, $\operatorname{gen}_U(X)$ is the union of the $U$-orbits of $X$ of rank $\dim X$.* Indeed $\underline{[x]_S}_T = \operatorname{gen}_{S \cup T}([x]_S)$ and $\underline{X}_T = \operatorname{gen}_{\operatorname{supp}(X) \cup T}(X)$: for $x \in X$, $|\operatorname{supp}(x) \setminus (\operatorname{supp}(X) \cup T)| = \dim X$ iff $|\operatorname{supp}_X(x)| = \dim X$ and $\operatorname{supp}_X(x) \cap T = \varnothing$. Claim 10 is then the definition of $\mu$.
- **Tagged sets.** Three constructions use tags: $Xf \times \{Y\}$, $\{\vec a\} \times X$, $\{(\vec a, \vec c)\} \times (\cdots)$, with the tag on different sides and maps written $\mathrm{id}_{Xf}\, g \times \{Y \mapsto Z\}$, $\{\vec a \mapsto \vec b\} \times f$. One convention would do: "for a set $W$ and a finitely supported $t$ let $W@t = W \times \{t\}$; a function $g : W \to W'$ induces $W@t \to W'@t'$, still written $g$; we identify $w$ with $(w,t)$". All tag bookkeeping in pump arguments is then absorbed by Lemma T. (The tags exist only because objects are required to be sets. If objects were abstract "states" $q$ carrying a set $X_q$, as in an automaton, no tag would be needed at all; this is a larger change of setting and I only mention it. SPECULATIVE.)
- **The symbol $(-)^*$** collides with the free monoid $\Sigma^*$ that the red footnote in Lemma C wants to introduce, and "$*$-prefixes" is hard to read. Any other symbol will do (for instance $X^\natural$, $f^\natural$, "germ of $f$").
- **Definition 14.** "Top" is implied by the other conditions: if $X, Y$ lie in one orbit and $f$ satisfies $(\dagger)$, then $f$ maps $\underline{X}_T$ bijectively onto $\underline{Y}_T$ for $T = \operatorname{supp}(X,f,Y)$, so $\mu(Xf) = \mu(Y)$.

### 3.5 Proposal 11: the "(c)" parts as equivariant images (VERIFIED)

Each reduction ends by bounding the support of a morphism of the old category in terms of the new one. In all three cases there is a shorter argument: the old morphism is the value of an equivariant function on an orbit-finite set.

- Claim 8: $(f_0, g \times \{X_1 \mapsto X_{n+1}\}) \mapsto (X_0, f_0 g, X_{n+1})$ on the composable pairs in $\Gamma \times \langle\Gamma'\rangle$; its image is $\langle\Gamma\rangle \setminus \Gamma$ up to identities.
- Lemma B(c): forgetting tags is an equivariant surjection $\langle\widetilde\Sigma\rangle \to \langle\Sigma\rangle$.
- Claim 19: see Section 4.2.

Then Lemma 1 ($\Leftarrow$) is needed only for the rank-0 base case.

## 4. The quotient proofs, and an alternative architecture

Notation for 4.1 and 4.2 (I use the unnamed style of proposal 3; add tags as you prefer). A path $f_1 \cdots f_n$ of generators of $\Delta$ goes through $X_0, \dots, X_n$; $F = f_1 \cdots f_n$; $\vec c$ is a tag; $Z_j = \underline{X_j}_{\vec c}$ is the *zone* and $N_j = X_j \setminus Z_j$; $g_j = f_{1,\vec c} \cdots f_{j,\vec c} \in \langle\Delta'\rangle$ ($g_0$ an identity).

**Dichotomy (state it once; both claims use it).** For $x \in N_0$: either $x f_1 \cdots f_j \in N_j$ for all $j \le n$, and then $x g_n = xF$; or there is a least $i \ge 1$ (the *exit time*) with $x f_1 \cdots f_i \in Z_i$, and then $x g_{i-1} = x f_1 \cdots f_{i-1}$ and $x g_j = \bot$ for all $j \ge i$.

### 4.1 Proposal 7: Claim 20 in three steps (VERIFIED)

The proof in the notes is correct as far as I can check (I re-derived it), but it is the hardest page to read: the two halves $f_1 \cdots f_i$ and $f_{i+1} \cdots f_n$ have no names, the set $C$ and the permutations $\pi$, $\zeta$ are introduced on the fly, and the key fact is not isolated. Suggested structure:

*Step 1 ($\alpha = \bot$)*: fixed, so not a pump witness.

*Step 2 (no exit)*: if $\alpha = x$ and $x g_n \neq \bot$, apply Lemma T with $D$ = the object minus $\bot$ and $\varphi$ = "forget the tag"; the intertwining condition is the dichotomy. This replaces "it is easy to check".

*Step 3 (exit)*: here $x g_n = \bot \neq x$, so we must show that $g_n$ does not generically fix $x$ over $S$. This is the following statement about $\langle\Delta\rangle$ alone, applied to $G = f_1 \cdots f_i$ and $H = f_{i+1} \cdots f_n$ with $i$ the exit time: if $g_n$ generically fixed $x$, then so would $F$ (a test point $x'$ fresh for both satisfies $x' g_n = x' \neq \bot$, hence $x'F = x'$), the lemma would give $x'G \in Z_i$, so $x'$ exits and $x' g_n = \bot$, a contradiction.

> **Lemma N (no escape).** Let $\Delta$ be pumpless and generically trivial, $G : X \to Y$ and $H : Y \to X$ in $\langle\Delta\rangle$, $F = GH$, $\vec c$ a tuple of atoms, $S \supseteq \operatorname{supp}(X) \cup \operatorname{supp}(\vec c)$ finite, and $x \in X$ such that $F$ generically fixes $x$ over $S$. If $xG \in \underline{Y}_{\vec c}$, then $x'G \in \underline{Y}_{\vec c}$ for every $x' \equiv_S x$ with $x' \perp_S (x, G, H)$.
>
> *Proof.* By some/any (the property "$x'G \in \underline{Y}_{\vec c}$" is supported by $S \cup \operatorname{supp}(G)$) it suffices to treat $x' = x^\pi$, where $\pi$ exchanges each atom of $\operatorname{supp}(x) \setminus S$ with an atom outside $S \cup \operatorname{supp}(x, G, H)$ and fixes all other atoms. Put $y = xG$, $z = x'G$, and suppose $z \notin \underline{Y}_{\vec c}$. Consider
> $$\lambda = H\,F^\pi\,G = H\,G^\pi H^\pi\,G \in \operatorname{End}_{\langle\Delta\rangle}(Y), \qquad S' = S \cup \operatorname{supp}(G).$$
> (a) *$z\lambda \neq z$.* We have $zH = x'F = x'$ and $x'F^\pi = (xF)^\pi = y^\pi H^\pi$, so $z\lambda = y^\pi (H^\pi G)$. The free atoms of $y^\pi$ in $Y^\pi$ are the $\pi$-images of the free atoms of $y$ in $Y$; each is either unmoved or new, hence outside $\operatorname{supp}(Y) \cup \operatorname{supp}(\vec c)$. By the canonical action of $H^\pi G : Y^\pi \to Y$, $z\lambda = (y^\pi)^{Y^\pi \to Y} =: w$, which has the same free atoms, so $w \in \underline{Y}_{\vec c} \not\ni z$.
> (b) *Trap.* $w$ is a generic point of $Y$ and $S' \supseteq \operatorname{supp}(Y)$; endomorphisms fix all generic points.
> (c) *$\lambda$ generically fixes $z$ over $S'$.* $G\lambda = (F F^\pi) G$; $F F^\pi$ generically fixes $x'$ over $S$ (a relative of $x$ over $S$ that is fresh for $F$ and $F^\pi$ is fixed by both, as $F^\pi$ generically fixes $x^\pi \equiv_S x$); and $x' \perp_S G$. Apply Remark T'.
> So $(\lambda, z, S')$ is a pump in $\langle\Delta\rangle$. $\square$

Same idea as in the notes ($\lambda$, $z$ and $S'$ are theirs), about 15 lines, and the reader sees what is being proved: the image of a point under $G$ cannot be in the zone unless the images of its generic relatives are. The example $g_{a,b}$ of Section 1 shows that the hypothesis on generic relatives cannot be dropped ($0_a$ exits and returns, but $[0_a]_S$ is a singleton).

### 4.2 Proposal 8: Claim 19 (VERIFIED)

Take $\vec c$ = the name of $X_n$ and let $E_j = \{x \in N_0 : x g_j = \bot\}$, so $E_0 = \varnothing \subseteq E_1 \subseteq \cdots \subseteq E_n$. By the dichotomy and the canonical action (applied to $F$ on $Z_0$ and to $f_{j+1} \cdots f_n : X_j \to X_n$ on $Z_j$):

$$xF = \begin{cases} x^{X_0 \to X_n} & x \in Z_0, \\ (x\, g_{j-1} f_j)^{X_j \to X_n} & x \in E_j \setminus E_{j-1}, \\ x\, g_n & x \in N_0 \setminus E_n. \end{cases}$$

Let $J = \{j : E_j \neq E_{j-1}\}$. *Claim: $|J| \le m$, the number of orbits of $\langle\Delta'\rangle$.* Indeed $E_j$ is the value at $g_j$ of the equivariant function $g \mapsto g^{-1}(\bot) \setminus \{\bot\}$; two different members of a chain cannot lie in one orbit (Lemma F(2)); so the $g_j$ with distinct $E_j$ lie in distinct orbits.

Hence $F$ is the value of an equivariant function at the tuple $(g_n, (g_{j-1}, f_j)_{j \in J})$, which ranges over an orbit-finite subset of $\langle\Delta'\rangle \times (\langle\Delta'\rangle \times \Delta)^{\le m}$. (Or: $\operatorname{supp}(F)$ is contained in the union of the supports of these at most $2m+1$ morphisms.)

Compared with the notes: the display replaces three paragraphs; the count of jumps no longer needs "the subsets of $E_n$ of a bounded support size is orbit-finite" (true, but unproved, and "of $E_n$" is not the right ambient set); and the notes exclude one orbit only for consecutive $E_i \subsetneq E_{i+1}$, whereas the count needs it for all pairs (the same argument gives it).

### 4.3 Proposal 4: one forest induction, with a partial germ functor (SKETCHED)

**Idea.** The low/top split is a hand-made first layer of a factorisation: it isolates the generators that decrease $\mu$ of the image. If the germ is defined for *all* morphisms, as a partial function, then a single application of the Factorisation Forest Theorem does both jobs, and the two uses of the inductive hypothesis become two cases of a trichotomy at idempotent nodes.

**Setting.** $\Sigma$ pumpless, $\mu(\Sigma) = (R, D)$ with $R \ge 1$ (rank 0 is proposal 9), Theorem 5 assumed below $(R,D)$. By Lemma B, whose proof does not use "top", all objects are strong.

**Partial germs.** For an object $X$ let $X^\natural = X^*$ (as in the notes) if $\dim X = R$, and $X^\natural = \varnothing$ otherwise. For $f : X \to Y$ in $\langle\Sigma\rangle$ let $f^\natural : X^\natural \rightharpoonup Y^\natural$ be the partial function
$$[(X, x, \vec e)]_\varnothing \mapsto [(Y, xf, \vec e)]_\varnothing,$$
defined at a class iff, for one (equivalently every) representative with $x \perp_{\operatorname{supp}(X)} (X,f,Y)$, we have $\operatorname{supp}_Y(xf) = \operatorname{supp}_X(x)$.

*Lemma 4.3.1. $(-)^\natural$ is a functor from $\langle\Sigma\rangle$ to finite sets and partial functions, and $(f^\pi)^\natural = f^\natural$.* Proof. Well defined by Lemma I(2), as in Claim 11. For $X \xrightarrow{f} Y \xrightarrow{g} Z$ take a representative $(x, \vec e)$ fresh for $\operatorname{supp}(X,f,Y,g,Z)$ and let $E$ be the set of entries of $\vec e$, so $|E| = R$. If $f^\natural$ and then $g^\natural$ are defined, so is $(fg)^\natural$, with the same value. Conversely, if $\operatorname{supp}_Z(xfg) = E$, then $E \subseteq \operatorname{supp}(xf) \cup \operatorname{supp}(g)$ and $E \cap \operatorname{supp}(g) = \varnothing$, so $E \subseteq \operatorname{supp}_Y(xf)$; as $|\operatorname{supp}_Y(xf)| \le \dim Y \le R$, equality holds, so $f^\natural$ is defined at the class, and then $g^\natural$ at its image. $\square$

(The rank must be the global $R$: with the rank of each object, take $X = Z = \mathbb A$, $Y = \mathbb A^{(2)}$, $f : a \mapsto (a,b)$ for $a \neq b$, $g$ the first projection; then $(fg)^\natural$ is defined where $f^\natural$ is not. Surjectivity, the hard item 3 of Claim 11, is no longer needed.)

**Forest induction.** Let $\Phi(f) = ([X], f^\natural, [Y])$ in the finite semigroup of such triples with a zero. By Simon's theorem every path has a forest of height at most some $H$. Let $Q_h$ be the set of evaluations of paths with a forest of height at most $h$; then $Q_0 = \Sigma$ and
$$Q_{h+1} \subseteq Q_h \cup Q_h Q_h \cup \bigcup_e \langle \Gamma_e \rangle, \qquad \Gamma_e = Q_h \cap \Phi^{-1}(e),$$
over the idempotents $e = (o, p, o)$. Each $\Gamma_e$ is equivariant, orbit-finite (induction on $h$), pumpless (it lies in $\langle\Sigma\rangle$), its objects lie in the single orbit $o$, and all its morphisms have germ $p$.

**Trichotomy.**

1. $\dim o < R$. Then $\mu(\Gamma_e) < \mu(\Sigma)$; apply the inductive hypothesis to $\Gamma_e$.
2. $\dim o = R$ and $p$ is the identity of $o^\natural$. Then every generator of $\Gamma_e$ satisfies $(\dagger)$ (the argument of Claim 13), so $\Gamma_e$ is generically trivial ("top" is automatic, see 3.4). Sections 5 and 6 and the inductive hypothesis for $\Gamma_e'$ (the $\Delta'$ of the notes) give that $\langle\Gamma_e\rangle$ is orbit-finite.
3. $\dim o = R$ and $p$ is not the identity. *Then every $F : X \to Y$ in $\Gamma_e$ has $\mu(XF) < \mu(Y)$.* Proof: $\operatorname{Sym}(R)$ acts on $o^\natural$ by permuting the enumeration $\vec e$; its orbits are the top orbits of $X$; $p$ commutes with the action. So $p$ induces a partial function $\bar p$ on the set of top orbits, and maps the classes over $O$ onto the classes over $\bar p(O)$ (an equivariant map between transitive $\operatorname{Sym}(R)$-sets is onto). If $\bar p$ were a permutation, $p$ would be a total surjection of a finite set, hence a bijection, hence the identity, being idempotent. So the image of $\bar p$ misses a top orbit. As in the proof of Lemma G, for $T \supseteq \operatorname{supp}(F)$ every $T$-orbit of rank $R$ of $Y$ contained in $XF$ is the image of a $T$-orbit of rank $R$ of $X$ with the free support preserved, i.e. it corresponds to an element of the image of $\bar p$. So $XF$ contains fewer top orbits than $Y$. $\square$ Now form the restricted generators of $\Gamma_e$ exactly as $\Gamma'$ is formed from $\Gamma$ in Section 3; their objects $XF \times \{Y\}$ have measure below $\mu(o) \le \mu(\Sigma)$; Claims 7 and 8 never use how $\Gamma$ was obtained; apply the inductive hypothesis.

So every $Q_h$ is orbit-finite and $\langle\Sigma\rangle = \{\text{identities}\} \cup Q_H$.

**What disappears:** "top" and "low" generators, $\Sigma_{\mathrm{top}}$, $\Gamma = \Sigma_{\mathrm{low}} \cup \langle\Sigma_{\mathrm{top}}\rangle \Sigma_{\mathrm{low}}$ and the identity $\langle\Sigma\rangle = \langle\Sigma_{\mathrm{top}}\rangle \cup \langle\Gamma\rangle \cup \langle\Gamma\rangle\langle\Sigma_{\mathrm{top}}\rangle$, Lemma A(a),(c), Claim 9, item 3 of Claim 11, Lemma C, and the ordering "Step 1 before Step 2" in Section 7. **What stays:** Lemma B, Claims 7-8 (as a "restriction lemma" about an arbitrary $\Gamma$), Claims 12-13, Sections 5-6. **What is added:** Lemma 4.3.1 and the trichotomy (about 30 lines), and the statement of Simon's theorem.

**Checks.** Functoriality and case 3 are proved above. Examples: for the swap on $\mathbb A^{(2)}$ the germ is a transposition and idempotent nodes have identity germ (case 2); for $(a,i) \mapsto (a,0)$ on $\mathbb A \times \{0,1\}$ the germ is a non-identity idempotent (case 3) and the restricted object $\mathbb A \times \{0\}$ has measure $(1,1) < (1,2)$; for $\mathbb A^{(2)} \to \binom{\mathbb A}{2}$ the two objects lie in different orbits, so this generator never sits under an idempotent node.

**Costs and risks.** (1) The full Factorisation Forest Theorem is needed (idempotents are no longer identities), not the "easy variant"; the note stops being self-contained at this point. (2) The inductive hypothesis is used in three places instead of two, though in one paragraph. (3) I have not written the complete proof: that Sections 5-6 apply verbatim to $\Gamma_e$ in case 2 rests on my reading that they use only Definition 14 and pumplessness. Hence SKETCHED. My estimate is a net saving of 80 to 100 source lines and a main proof that fits on one page: name; germ functor; forest induction; trichotomy.

## 5. Ideas that I tried and that fail

I record these because each failure explains a feature of the present proof.

1. **A zone closed under all morphisms (so that the quotient is a functor and Claim 20 is trivial).** Impossible already for the example $g_{a,b}$ of Section 1: any set of generic points of $X_a$ with complement of lower rank contains an atom $b \neq a$, and $g_{a,b}$ sends it to the non-generic point $0_b$. Variants also fail: "generic points fresh for the names of all reachable objects" is empty there; tags that contain the names of all objects on the path are unbounded; restricting $\Delta'$ to tags $\vec c$ naming an object reachable from the current one is harmless for Claim 19 but does not shorten the exit case of Claim 20 (I could not make $(F, x, S)$ itself a pump; the conjugate $F^\pi$ seems necessary).
2. **Adding the canonical renamings as morphisms, or transporting a one-orbit category to a single object.** This creates pumps: for $X_a = \mathbb A \setminus \{a\}$ and $\rho_{a,b} : x \mapsto x^{(a\ b)}$, the composite $\rho_{a,b}\rho_{b,e}\rho_{e,a}$ is the transposition $(b\ e)$ on $X_a$.
3. **Reducing a one-orbit category to its endomorphism monoids.** The loops at one object that do not pass through it in between are unboundedly long, so the local monoid has no evident orbit-finite generating set.
4. **Dropping the naming, or the enumeration $\vec a$ in $X^*$.** Examples in Section 1.
5. **Dropping the tag $\{Y\}$ in $\Gamma'$.** Two generators with different codomains can have the same image set; untagged restricted generators could then be composed although the originals cannot, and such a composite is not the restriction of any morphism of $\langle\Gamma\rangle$, so there is nothing to transfer a pump to.
6. **Induction on the rank alone.** Example in Section 1 (degree drops, rank does not).
7. **A germ functor recording all types, not only generic ones, as total functions.** The generic image $xf$ may contain parameters of $f$ (for a constant map $x \mapsto b$ the image is the atom $b \in \operatorname{supp}(f)$), so the target is not finite. With partial functions and the rank of each object, functoriality fails (example in 4.3). The version with the global rank is proposal 4.
8. **A Schreier-type argument for Lemma C.** See 3.2.
9. **One construction for both uses of the inductive hypothesis.** The quotient cannot be replaced by a restriction because neither the zone nor its complement is invariant ($g_{a,b}$ again); the restriction cannot be replaced by a quotient because low generators act canonically nowhere.

## 6. Gaps in exposition (I found no mathematical error)

1. **Claim 4**: "On the other hand, one can show that $f_1 \cdots f_n$ is the identity on $\underline{[x]_S}_{\operatorname{supp}(f_1 \cdots f_n)}$" is not proved. It is corollary C3 of Lemma I (Section 2.1).
2. **Lemma B**: the proof is "Similarly to Claims 7 and 8 but much more straightforwardly, we can show ...". Part (b) is Lemma T with $\varphi$ = forget the tag; part (c): forgetting tags is an equivariant surjection $\langle\widetilde\Sigma\rangle \to \langle\Sigma\rangle$.
3. **Claim 9** is proved by one sentence, and item 3 of Claim 11 cites Claim 9 while containing ("So we must have $Xf = \dots$") the orbit count that Claim 9 itself needs. That count uses the degree silently: the $d$ top orbits of $X$ must have $d$ distinct top images. Lemma G states and proves this once.
4. **Claim 7**: the symbol $y$ in "$= [y]_{S \cup \operatorname{supp}(g \times \{X_1 \mapsto X_1\}) \cup \operatorname{supp}(f_1 \cdots f_n)}$" is never introduced, and the trap case is "similarly as in the item above".
5. **Claim 13**: the converse is "easy to check".
6. **Claim 19**: "the subsets of $E_n$ of a bounded support size is orbit-finite" is unproved and not quite the right statement (the ambient set varies with the path); only consecutive $E_i \subsetneq E_{i+1}$ are shown to lie in different orbits, while all pairs are needed. Both points are repaired in 4.2.
7. **Claim 20**: "then it is easy to check that $(f_1 \cdots f_n, (\vec a_0, x), S)$ is a pump" (it is Lemma T).
8. **Lemma C**: the conventions "$n = -1$", "$i_{m+1} = n$" and the name $\Delta_{X^*}$ (which also depends on $k$) make the proof hard to follow; paths are indexed from 0 here and from 1 in Claims 19-20.
9. **Unused statements**: the second bullet of Remark 3 (normalising $S$ to $S \cap \operatorname{supp}(f)$) and remark 4 of the first footnote of Section 1 are never invoked later. If they are kept for another purpose (for instance decidability of pumplessness), it is worth saying so.

## 7. A question about Definition 2: is "loss" redundant? (SPECULATIVE)

Where the two alternatives are used in the hard direction: transfers (Claim 7, Lemma B, non-exit case of Claim 20) preserve the kind of pump; the exit case of Claim 20 produces a trap; only step (2) of the canonical action (Claim 16) produces a loss, and only when the image $x_0 f$ of a generic point is not generic. So Theorem 5 would hold with "trap-only" pumps (that is, with Definition 2 shortened to "$f$ generically fixes $x$ and $xf$ over $S$, but $xf \neq x$") if in that one sub-case a trap could be found elsewhere in $\langle\Delta\rangle$. Claim 4 does not care.

Evidence, from examples only. (a) $X = \mathbb A \sqcup \mathbb Z_3$, $f_a : a \mapsto 0$, $i \mapsto i+1$: loss at $a$, no trap for $f_a$, but $f_a f_b f_c$ has a trap at $a$. (b) $X = \mathbb A \sqcup \{p\}$, $f_a$ exchanging $a$ and $p$: loss at $a$; $f_a f_b$ has a trap at $a$. (c) $X = \mathbb A^{(2)} \sqcup \mathbb A$, $f_b : t \mapsto b$ for atoms $t$, $(b,c) \mapsto c$, other pairs fixed: the only pump witness for $f_b$ is $((b,c), \varnothing)$, a loss and not a trap; but $(f_{b_1} f_{b_2}, (b_1, c), \{b_2\})$ is a trap. In (c) the trap needs both a composite and a larger $S$, so a proof would not be a one-liner. I have neither a proof nor a counterexample. If true, the main definition loses a case and the hard direction becomes stronger; I would not change the definition before this is settled.

## 8. Verification log

- Lemma I(3), corollaries C1 and C2, and "pump over $S$ implies pump over $S \cap \operatorname{supp}(f)$": brute force on a finite model, described in 2.1. Script: `/private/tmp/claude-501/s/270017679149/scratchpad/ref9/check_indep2.py` (temporary location).
- First-return decomposition of 3.2(b), facts (i) and (ii): 20000 random paths. Script: `/private/tmp/claude-501/s/270017679149/scratchpad/ref9/check_first_return.py` (temporary location).
- By hand, on the examples named in the text: $f_a : a \mapsto \bot$ on $\mathbb A \sqcup \{\bot\}$ and transpositions on $\mathbb A$ (pumps; Lemma I, C2, C3); swap on $\mathbb A^{(2)}$ and $\mathbb A^{(2)} \to \binom{\mathbb A}{2}$ (Lemma G, germs, proposal 4); $\mathbb A \times \{0,1\}$ with $(a,i) \mapsto (a,0)$ (degree; case 3 of the trichotomy); $g_{a,b}$ on $(\mathbb A \setminus \{a\}) \sqcup \{0_a\}$ (canonical action, Lemma N, failure of functoriality of the quotient); the transient $g_{a,b} : \mathbb A \to \mathbb A'$ (need for Lemma C); $\{p,q\} \times \mathbb A$ (need for naming); the three examples of Section 7.
- Lemma T, Lemma G, Lemma N, the merged proposition of 3.1, the formula of 4.2, Lemma 4.3.1 and case 3 of the trichotomy: proofs written out above and checked line by line. Proposal 4 as a whole is only SKETCHED, for the reason given in 4.3.

## 9. Ranked list

1. **Lemma I and "generically fixes"** (VERIFIED). Highest payoff for readability: it removes every ad hoc choice of a permutation and closes the unproved step of Claim 4.
2. **Lemma T, pump transfer** (VERIFIED). One 12-line lemma replaces Claim 7's proof, supplies Lemma B(b), and the "easy to check" of Claim 20.
3. **Strong objects, $x^{X \to Y}$, and Section 5 as one proposition** (VERIFIED). Removes about 90 lines and most tags.
4. **Forest induction with partial germs** (SKETCHED). Removes the low/top split, Lemma A's bookkeeping, Claim 9 and Lemma C; needs the full Factorisation Forest Theorem.
5. **Lemma G** (VERIFIED). Makes Claims 9, 10, 11 short and rigorous.
6. **Lemma C': abstract statement, first-return proof** (VERIFIED), or Simon's theorem as a citation.
7. **Claim 20 via the dichotomy, Lemma T and Lemma N** (VERIFIED).
8. **Claim 19 via the displayed formula and the orbit count; Lemma F** (VERIFIED).
9. **Rank 0 first** (VERIFIED).
10. **Notation: $\operatorname{gen}_U(X)$, tagged sets, another symbol for $(-)^*$, "top" redundant in Definition 14** (VERIFIED).
11. **"(c)" parts as equivariant images** (VERIFIED).
12. **Is loss redundant?** (SPECULATIVE); **abstract states instead of tagged sets** (SPECULATIVE).
