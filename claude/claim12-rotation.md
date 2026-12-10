# Claim 12: the rotation-fact version (2026-12-08)

**Status (2026-12-09):** applied to v5/MT26.tex in the twelfth round, at the user's request ("put them in the main text"). The live file differs from the text below in three ways:
- Fixing Lemma (c) is now the same-dimension statement (both directions), not "larger S";
- the proof of (d) and Claim 12's first bullet each carry a zigzag margin sketch (Cantor–Bernstein style: each generic point returns along the second factor);
- Claim 12's Transfer Lemma note uses the triangle diagram of the twelfth round, not the cube.
See v5/README.md, "Twelfth round". The text below is the draft as written on 2026-12-08.

**Update (2026-12-09, thirteenth round):** (d) was restated without a fresh x: for S ⊇ supp(g) ∪ supp(Y), if gh generically fixes Orbit_S(x), then hg generically fixes Orbit_S(xg). The proof picks a separate generic point x′ ∈ #_T Orbit_S(x), T = supp(gh) ∪ supp(hg), and uses the Morley-measure lemma (b). The old (d) is the new (d) plus (c). Claim 12's first bullet now cites (b), then (c) for Orbit_{S′}(x^π), then (d). Claim 12's Transfer Lemma note uses the cube again, with the red path; its staircase sketch is now two cylinders glued along X_0 (f and f^π), with g a figure eight. See v5/README.md, "Thirteenth round".

Claim 12 is "As ⟨Δ⟩ is trapless and leakless, so is ⟨Δ′⟩", in §4.1 of v5/MT26.tex.

The scratch build of the draft: /private/tmp/claude-501/s/570068356735/scratchpad/r13/rot.tex and r13/brot/rot.pdf.

## Idea

In the hard case, ⌜x⌝h = ⌜⊥⌝, the trap is
g = (f_{i+1} ⋯ f_n) f^π (f_1 ⋯ f_i) on X_i.
This is f f^π rotated so that it starts at X_i. Two of the proof's three bullets about g are instances of general facts:
- **Fact A.** An endomorphism that acts canonically fixes every generic point. This gives bullet 3 (g generically fixes Orbit(zg)).
- **Fact B, rotation.** Rotating a composite keeps generic fixing, carried along the first factor. This gives bullet 2 (g generically fixes Orbit(z)), so the second permutation σ and the set T′ = T ∪ T^π disappear from Claim 12.

Two smaller changes:
- i comes straight from the dichotomy. Nothing used the "least" in "let i be least".
- The witness is (z, S′) with S′ = S ∪ supp(f_1 ⋯ f_i) ∪ supp(X_i), which is what Fact B produces, instead of (z, T).

## Fact A: one sentence in §4, right after the canonical-action display

```latex
An endomorphism $X \xrightarrow{f} X$ that acts canonically fixes every generic point of $X$,
as $\Gen{\supp(X)} X = \Gen{\varnothing} X$, and renaming from $X$ to $X$ is the identity there, by Lemma~\ref{lem:renaming}(b).
```

Lemma 14, Step 1 opens with the same fact, derived from (†). With this sentence in place, it could cite it.

## Fact B: Fixing Lemma (d)

Statement, as a new item after (c). The x and S are the lemma's own ("as above", S ⊇ supp(X)). The letters g and h are local to (d), since the lemma's f is the endomorphism. u and v are ruled out by the naming guideline.

```latex
        \item (Rotation) Let $X \xrightarrow{g} Y \xrightarrow{h} X$ be morphisms
        such that $g h$ generically fixes $\Orbit_S(x)$ and $x \in \Gen{\supp(g) \cup \supp(Y)} \Orbit_S(x)$.
        Then $h g$ generically fixes $\Orbit_{S'}(x g)$, where $S' = S \cup \supp(g) \cup \supp(Y)$.
```

Proof, after (c):

```latex
    (d) As $\supp_S(x)$ avoids $S'$,
    some $\sigma \in \Aut_{S'}(\A)$ sends it outside $\supp(g h) \cup \supp(h g)$.
    Then $x^\sigma \in \Gen{\supp(g h)} \Orbit_S(x)$, so $x^\sigma g h = x^\sigma$;
    and $(x g)^\sigma = x^\sigma g$, as $\sigma$ fixes $\supp(g)$.
    So $(x g)^\sigma h g = x^\sigma g h g = x^\sigma g = (x g)^\sigma$.
    Also $S' \supseteq \supp(g)$ and $\supp(x) \cup \supp(g) \supseteq \supp(x g)$, so $\supp_S(x) \supseteq \supp_{S'}(x g)$;
    hence $(x g)^\sigma \in \Gen{\supp(h g)} \Orbit_{S'}(x g)$,
    and $h g$ generically fixes $\Orbit_{S'}(x g)$, by~(a).
```


In words: a fresh copy x^σ is fixed by gh. Carried along g, it gives a fresh copy (xg)^σ of xg, and (xg)^σ is fixed by hg, because (xg)^σ hg = x^σ ghg = x^σ g. The hypothesis on x makes sure that g sees none of x's free atoms, so pushing x along g creates no new ones.

## The proof of Claim 12, case ⌜x⌝h = ⌜⊥⌝

Everything before this case stays as it is: the opening, the cube note, the dichotomy, and the case ⌜x⌝h ≠ ⌜⊥⌝. Both margin notes, the staircase of g and the π sketch, also stay. Only their anchors are shown here.

```latex
    So suppose that $\ulcorner x \urcorner h = \ulcorner \bot \urcorner$.
    As $\ulcorner x f \urcorner \neq \ulcorner \bot \urcorner$, the dichotomy gives an $i \geq 1$ with
    \[
        y = x f_1 \cdots f_i \in \Gen{\supp(Z)} X_i.
    \]
    Let $T = S \cup \supp(x) \cup \supp(h) \cup \supp(f_1) \cup \cdots \cup \supp(f_n)$.
    It contains
    \begin{itemize}
        \item $\supp(X_j)$ for every $j$: for $j < n$ as $X_j$ is the domain of $f_{j+1}$, and $X_n = X_0$;
        \item $\supp(f)$ and $\supp(f_1 \cdots f_i)$;
        \item $\supp(y)$, as $y = x f_1 \cdots f_i$.
    \end{itemize}
    Let $\pi \in \Aut_S(\A)$ swap the atoms of $\supp_S(x)$ with distinct atoms outside $T$, fixing all other atoms,
    so that $x^\pi \in \Gen{T} \Orbit_S(x)$.
    Then $\ulcorner x^\pi \urcorner \in \Gen{\supp(h)} \Orbit_S(\ulcorner x \urcorner)$,
    as $S$ supports the tagging;
    so $\ulcorner x^\pi \urcorner h = \ulcorner x^\pi \urcorner \neq \ulcorner \bot \urcorner$,
    as $h$ generically fixes $\Orbit_S(\ulcorner x \urcorner)$.
    By the dichotomy, $x^\pi f = x^\pi$, and $x^\pi f_1 \cdots f_j \notin \Gen{\supp(Z)} X_j$ for every $j$;
    in particular
    \[
        z = x^\pi f_1 \cdots f_i \in X_i \setminus \Gen{\supp(Z)} X_i.
    \]
    As $f$ fixes $x^\pi \in \Gen{T} \Orbit_S(x)$ and $T \supseteq \supp(f)$,
    it generically fixes $\Orbit_S(x)$, by the \FixL~(a);
    and so does the endomorphism $f^\pi$ of $X_0$ in $\gen{\Delta}$, by equivariance.
    We show that the endomorphism \marginnote{% the staircase note of g, unchanged }%
    \[
        g = (f_{i+1} \cdots f_n) f^\pi (f_1 \cdots f_i) \quad \text{of $X_i$}
    \]
    in $\gen{\Delta}$ is a trap, witnessed by $(z, S')$, where $S' = S \cup \supp(f_1 \cdots f_i) \cup \supp(X_i)$.
    \begin{itemize}
    \item $g$ generically fixes $\Orbit_{S'}(z)$,
    by the \FixL~(d), applied to $x^\pi$, $X_0 \xrightarrow{f_1 \cdots f_i} X_i$
    and $X_i \xrightarrow{(f_{i+1} \cdots f_n) f^\pi} X_0$:
    their composite $f f^\pi$ generically fixes $\Orbit_S(x^\pi) = \Orbit_S(x)$, by the \FixL~(b),
    and $x^\pi \in \Gen{T} \Orbit_S(x)$, with $T \supseteq \supp(f_1 \cdots f_i) \cup \supp(X_i)$.
    \item $z g \neq z$.\marginnote{% the pi note, unchanged }
    We have $z f_{i+1} \cdots f_n = x^\pi f = x^\pi$ and
    $x^\pi f^\pi = (x f)^\pi = y^\pi (f_{i+1} \cdots f_n)^\pi$; so
    \[
        z g = y^\pi \, (f_{i+1} \cdots f_n)^\pi (f_1 \cdots f_i).
    \]
    As $y \in \Gen{\supp(Z)} X_i$,
    the atoms $\supp_{X_i}(y)$ of $y$ outside $\supp(X_i)$ avoid $\supp(X_i) \cup \supp(Z)$.
    Now $\pi$ fixes those that are not in $\supp_S(x)$, as they lie in $\supp(y) \subseteq T$,
    and sends those in $\supp_S(x)$ outside $T \supseteq \supp(X_i) \cup \supp(Z)$.
    So $\supp_{X_i^\pi}(y^\pi) = \supp_{X_i}(y)^\pi$, of size $\dim(X_i^\pi)$, still avoids $\supp(X_i) \cup \supp(Z)$, and
    \[
        y^\pi \in \Gen{\supp(X_i) \cup \supp(Z)} X_i^\pi.
    \]
    As $X_i^\pi \xrightarrow{(f_{i+1} \cdots f_n)^\pi (f_1 \cdots f_i)} X_i$ acts canonically,
    $z g = (y^\pi)^{X_i^\pi \to X_i}$, which lies in $\Gen{\supp(Z)} X_i$ by Lemma~\ref{lem:renaming}(a);
    but $z \notin \Gen{\supp(Z)} X_i$.
    \item $g$ generically fixes $\Orbit_{S'}(z g)$:
    as $z g \in \Gen{\varnothing} X_i$ and $S' \supseteq \supp(X_i)$, we have $\Orbit_{S'}(z g) \subseteq \Gen{\varnothing} X_i$,
    and $g$ fixes every point of $\Gen{\varnothing} X_i$, as it acts canonically.
    \end{itemize}
    This again contradicts the assumption that $\gen{\Delta}$ is trapless.
    Therefore $h$ is neither a trap nor a leak, and $\gen{\Delta'}$ is trapless and leakless.
```

## What changes, compared with the current proof

1. **"Let i be least such that …"** becomes "As ⌜xf⌝ ≠ ⌜⊥⌝, the dichotomy gives an i ≥ 1 with …". The added clause says why the first case of the dichotomy cannot apply.
2. **The list of what T contains** also names supp(f_1 ⋯ f_i), which Fact B needs.
3. **π** swaps supp_S(x) with *distinct* atoms outside T. The current wording leaves "distinct" implicit, and without it π need not be a permutation.
4. **f^π** is said once to generically fix Orbit_S(x) (by equivariance), right where it first appears.
5. **The bullets now follow the order of the trap definition:** generically fixes Orbit(z); zg ≠ z; generically fixes Orbit(zg).
6. **Bullet 2** is one citation of Fixing Lemma (d), in place of eleven lines with σ, T′ and x^{πσ}.
7. **Bullet "zg ≠ z"** is unchanged, except that it now says y^π has dim(X_i^π) generic atoms, so that y^π is actually generic.
8. **Bullet 3** uses Fact A and the witness set S′ instead of T.

## Length

Source lines, margin notes excluded:

| version | proof of Claim 12 | case ⌜x⌝h = ⌜⊥⌝ | added elsewhere |
|---|---|---|---|
| current | 105 | 76 | none |
| workflow judge's tidy-up (below) | 101 | 72 | none |
| rotation | 89 | 60 | 13 (Fixing Lemma (d): 3 + 8; Fact A: 2) |

So the total length is about the same; in words it is slightly longer. The gain is in what the reader has to check inside Claim 12: the case ⌜x⌝h = ⌜⊥⌝ drops by 16 lines, and its fiddliest step becomes a fact that can be checked on its own.

## What the search for a simpler proof found (workflow wf_1578b90d-f87)

- **Setup.** Five designers worked independently on five angles:
  - streamline the current proof;
  - find a different trap or leak;
  - give one argument for both cases;
  - change the setup of §4.1;
  - reduce to the tag Z = X_0.

  Each candidate got a correctness refuter and a simplicity referee. A judge then picked a recommendation, and two final refuters checked it.
- **No structurally simpler proof was found.**
  - All five candidates were confirmed correct.
  - All five, independently, came back with "local simplifications only", scoring 5.5–6 out of 10 against the current proof's 5.
  - The judge recommends keeping the proof with local tweaks.
  - The two final refuters found no gap, only wording nits.
- **Why the trap g on X_i seems forced.** Let B be the generic atoms of y = x f_1 ⋯ f_i (in X_i) that lie in supp(X_0).
  - B ⊆ S, so every permutation allowed for a witness of h fixes B.
  - Renaming keeps generic atoms, so B stays in every point reachable from S-copies of x.
  - So nothing on X_0 can be shown to rename such a point, and the loop has to go round through X_i, whose support avoids B.
  - A model "E2" satisfies every standing assumption except traplessness, and in it f, the plain rotation (f_{i+1} ⋯ f_n)(f_1 ⋯ f_i), and (f_1/X_0)(f_2/X_0) are all neither traps nor leaks, while g is a trap. A designer checked E2 by hand; the judge did not re-check it.
- **Why there is no uniform Transfer-style argument.** An injection supported by S preserves supp_S. But ⌜⊥⌝ has no atoms outside S, while the points it stands for have r ≥ 1 of them.
- **Why changing the setup doesn't help.** Claims 10 and 11 force collapsing exactly #_{supp Z} X, with one fixed tag along a chain. Restricting Δ′ to tags reachable from the codomain is valid, but such tags still include Z with supp(X_0) ⊄ supp(Z). The running example has such cycles: L_abc → L_bde → L_dae′ → L_abc, with Z reachable.
- **Fixing Lemma (d) as a lemma.** One designer also proposed it. It was judged correct but no shorter overall, which matches the table above.
- **A correction to what I told the workflow.** In the case ⌜x⌝h = ⌜⊥⌝, x f ≠ x always holds: zg = (xf)^π f_1 ⋯ f_i and z = x^π f_1 ⋯ f_i, so xf = x would give zg = z. Even so, f itself need not be a trap (model E2).
- **One route is open.** f f^π on X_0, witnessed by (x, S), is a trap in E2. A general proof along that route meets the same obstacle, B, and was not found.
- **The judge's tidy-up** keeps the current structure, with four local changes:
  - i straight from the dichotomy;
  - the names f_{≤i} and f_{>i};
  - f^π's generic fixing stated once;
  - σ chosen directly in Aut_T(𝔸), so that T′ goes.

  Files, all in /private/tmp/claude-501/s/570068356735/scratchpad/r13/wf/judge/:
  - proof.tex
  - MT26new.tex (spliced)
  - bnew/MT26new.pdf
- **Wording points from the final refuters**, which also apply to the current proof:
  - π needs "distinct" atoms (now item 3 above);
  - the generic size of y^π (item 7);
  - why ⌜xf⌝ ≠ ⌜⊥⌝ (item 1);
  - the dichotomy is stated without proof (it follows by induction on n from the definition of f_j/Z);
  - in the case ⌜x⌝h ≠ ⌜⊥⌝, the Transfer Lemma's yf ∈ Y comes from the dichotomy at j = n;
  - the index i is used both as the running index in "(X_{i-1} → X_i) ∈ Δ" and as the fixed i of this case. Writing j in the first is a one-character fix.

## Options

1. **Rotation version (this file).** Add Fact A and Fixing Lemma (d), and replace the case ⌜x⌝h = ⌜⊥⌝ as above. Total length is the same. Claim 12 becomes easier to check, and the Fixing Lemma gains a fact that is clear on its own.
2. **Judge's tidy-up.** Smallest change, renders at exactly the same length, and touches nothing outside Claim 12.
3. **Keep the current proof**, and apply only the wording points above.
