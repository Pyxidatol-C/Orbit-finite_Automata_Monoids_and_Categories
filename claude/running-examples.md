# Other global running examples for MT26 (investigation, 2026-12-09)

Workflow wf_b11b7b0d-ee3: five proposers (automata, richer symmetry, minimality, higher dimension, literature), one adversarial brute-force verifier per candidate, and a judge. The judge's report follows, lightly edited (the letter u for line labels replaced by explicit points). Scripts: scratchpad r16/examples (temporary).


## Short answer

Yes, a few. None is better overall, and I would not switch.

Every candidate that exercises all of §4–§6 at the top level turns out to be a variant of two lines: k labelled copies of a base set, relabelled by bijections that keep the passenger. That is forced. A single equivariant state set (an automaton in the usual sense) gives one object at the top level. That object is strong, and renaming Q → Q is the identity by Lemma 9(b). So §6 and a nontrivial renaming can only appear after §7 has restricted to images that are not equivariant.

- The one genuine automaton that works globally (the marked-pair automaton, below) does exactly this: its Γ' generates two lines.
- Four automaton-flavoured candidates either fail §5–§6 or are two lines in disguise: a write-once cell, a two-place queue, "first letter in the window", and a language reading of two lines.
- Two survivors add something real: **two lines with a lock** and **three lines**.

## Comparison

Every C1 claim below has a proof: the closure has an explicit normal form. The verifiers also brute-forced each closure at 6–11 atoms. Trapless and leakless follow from Lemma 6, and the verifiers also checked them directly from the definitions in §2.

| Example | C1: max support | C2: compared with two lines | C3: margin | C4 | C5 |
|---|---|---|---|---|---|
| **Two lines (current)** | 4 | Every item. But Step 1 of Lemma 14 has nothing to do, (−)^* is only keep/swap (K = 2), the exit chain has 2 steps, and Γ is closed | fits; p. 10 margin already full | toy | not built in; del_abc works (bonus) |
| **Two lines with a lock** | 6 | Every item, plus a block on which Step 1 does real work, and up to 4 strict exits. Still keep/swap; Γ still closed | +1 point per line, +1 generator family; f/Z figure +2 rows per side; supports 4 → 6 in two notes | invented story (two processes, one lock) | release-on-exit: trap and leak, del on the lock |
| **Three lines (S_3)** | 6 | Every item, plus (−)^* onto S_3 (K = 6) and 3 strict exits. Step 1 still idle; Γ closed | +1 row per object in every sketch; p. 10 overruns by about 60pt (measured); f/Z figure 13/10 rows; six atoms (clashes with f) | obvious generalisation | fall_abcd: trap and leak |
| Three lines with fold (T_3) | 6 | As three lines, plus in §7 the degree drops ((1,3) → (1,2)), Γ is not closed, and Γ' has objects that are not strong. The base case comes only two rounds later | as three lines; §7 no longer fits one note | End(X_abc) = T_3; Morley degree = rank of φ | (c,d) ↦ (c,a): trap and leak |
| Marked-pair automaton | 4 | One object, all generators low, Γ not closed. Γ' generates two lines, and from there on everything is as now | §3 note +4–5 lines; A^(2) × A cannot be drawn | a genuine automaton, but artificial | lazy letters: trap and leak |
| Two lines, one shift (no s_ab) | 4 | Same category as now; nothing added | neutral; X^* figure must change | as now | del_abc |
| Two planes ({a,b} × A^2) | 4 | X^* has 4 elements, so the r! factor is used. But the quotient only reaches dimension 1: Δ' at (1,18) reruns §5–§7 | heavy: squares, 4 generators, 14–18 lines | 2-register reading | p_abc: trap and leak |

## Best candidate 1: two lines with a lock

**Definition.** For a ≠ b, let X_ab = {a,b} × (A ⊔ {∘}). In (a, y) or (b, y), the first coordinate is the running process, and the lock is either free (y = ∘) or held by y. Then μ(X_ab) = (1,2), and (a b) fixes X_ab. For distinct a, b, c the generators are:
- **s_ab, m_abc:** as now, carrying y along.
- **acq_ab : X_ab → X_ab:** (a,∘) ↦ (a,a) and (b,∘) ↦ (b,b), all else fixed. The running process takes a free lock.
- **rel_ab : X_ab → X_ab:** (a,y) ↦ (a,∘) and (b,y) ↦ (b,∘). This replaces const_ab.

No generator compares atoms. A composite moves lines by a bijection. On each line it either fixes A and sends ∘ to ∘ or to one name, or it is constant. So supports have at most 4 + 2 = 6 atoms; the proposer's bound of 8 was loose.

**What each margin note would say** (the verifiers' corrections are folded in):
- **§3 overview.** Definitions as above; "supports ≤ 6". In the reverse plan:
  - §7: the rel-composites, restricted to the free-lock points {(c,∘),(d,∘)}, are maps between two points. For example, m_abc rel_bc restricts to the base-case map g_abc.
  - §6 and §5: as now; acq keeps the lines.
  - §4: blocks rename (a,y) ↦ (c,y) for generic y, and may take free locks.
- **§4, Δ note.** Blocks N_ab → N_cd send (a,y) ↦ (c,y) and (b,y) ↦ (d,y) for y ∈ A. The points (a,∘), (b,∘) stay free or acquire names. Examples: acq_ab, and s acq s, which sends (a,∘) ↦ (a,b) and (b,∘) ↦ (b,a). ⟨Δ⟩ = Δ, with supports ≤ 6: {a,b,c,d} plus the names that took the locks.
- **§4, canonical action.** As now, adding: "(a,∘) is not generic either. acq_ab is a block that is not the identity: (a,∘) ↦ (a,a)."
- **New note at Lemma 14, Step 1.** Take g = m_abc acq_bc m_bca m_cab : N_ab → N_ab.
  - g is a block with supp(g) = {a,b,c}. It sends (a,∘) ↦ (a,b) and (b,∘) ↦ (b,c), and fixes every (a,y) and (b,y) with y ∈ A.
  - (†) gives xg = x only for y ∉ {a,b,c}; Step 1 extends it to (a,c) and (b,c).
  - Use g, not acq_ab: supp(acq_ab) = supp(X), so (†) alone already covers acq_ab.
- **§4.1, quotient.** Block m_abc : N_ab → N_bc, Z = N_bc. Everything is as now, plus ⌜(a,∘)⌝ ↦ ⌜(b,∘)⌝ and ⌜(b,∘)⌝ ↦ ⌜(c,∘)⌝. Each X/Z has ≤ 2·5 + 1 = 11 points, so μ(Δ') = (0,11) < (1,2). The figure grows from 7 → 5 rows to 9 → 7 rows.
- **Claim 11.** Two options.
  - Keep the current chain: free locks never exit along m's.
  - Or use the blocks m_abc, m_bcd, acq_cd, m_cde, m_deg, i.e. N_ab → N_bc → N_cd → N_cd → N_de → N_eg (skipping f). The exits are:
    - Y_1 = {(a,a),(b,a)};
    - Y_2 = Y_1 ∪ {(a,b),(b,b)} = Y_3 (a stall);
    - Y_4 = Y_3 ∪ {(a,∘)};
    - Y_5 = Y_4 ∪ {(b,∘)}.

    "A lock exits when its holder leaves; a free lock exits once it is taken and its taker leaves." That is four strict increases, the maximum for this example. My hand check agrees with the verifier.
- **§5, top/low.** s, m and acq are top (image both lines, (1,2)). rel is low: its image {(a,∘),(b,∘)} has measure (0,2).
- **§5, X^* and keep/swap.** Unchanged; acq_ab^* = id.
- **§6.** Unchanged ("the named version of {s, m, acq}").
- **§7, Γ.** Σ_top = {s, m, acq} and Σ_low = {rel}. Γ consists of the maps X_ab → X_cd, (a,y) ↦ (φ(a), ∘) and (b,y) ↦ (φ(b), ∘), with φ : {a,b} → {c,d} a bijection. Their images are two points, (0,2) < (1,2). Γ is still closed.
- **§7, Γ'.** Bijections between tagged two-point sets {(a,∘),(b,∘)} × {X_ab} → {(c,∘),(d,∘)} × {X_cd}: μ(Γ') = (0,2), the base case.

**Cost compared with two lines.**
- One more generator family, two more points per object, and supports 6 instead of 4.
- The f/Z figure grows by 2 rows per side, and the full p. 10 margin gains a generator line.
- (−)^* is still only keep/swap, Γ is still closed, and the story is invented rather than taken from the literature.
- What it buys is real: two lines cannot illustrate Step 1 at all. Suppose an endomorphism of {a,b} × A fixes the generic points but moves some point (a,y) or (b,y) with y ∈ {a,b}. Conjugating by a label bijection X_cd → X_ab with c, d fresh moves the generic point (·,v) of X_cd while fixing the other generic points: a trap or a leak. The constant point ∘ is exactly what escapes this argument.

## Best candidate 2: three lines

**Definition.** For distinct a, b, c, let X_abc = {a,b,c} × A, with μ = (1,3). For distinct a, b, c, d the generators are:
- **s_abc:** swaps lines a and b, and fixes line c.
- **m_abcd : X_abc → X_bcd:** a, b, c ↦ b, c, d, keeping x.
- **const_abc:** the constant (a,b).

Composites are bijective line maps or constants, so supports are ≤ 6. Six atoms are needed; write a, b, c, d, e, g to avoid f.

**What each margin note would say.**
- **§3 overview.** The three generators; "supports ≤ 6". In the reverse plan:
  - §7: as now.
  - §6: all six permutations of {a,b,c} fix X_abc.
  - §5: named, s_abc : N_abc → N_abc is (1 2), s_bca is (2 3), and m_abcd : N_abc → N_dbc is (1 2 3). So (−)^* is onto S_3. m_abcd : N_abc → N_bcd keeps the lines.
  - §4: a block N_abc → N_deg renames (a,x) ↦ (d,x).
- **§4, Δ and canonical action.** The blocks N_abc → N_deg; ⟨Δ⟩ = Δ, with supports ⊆ 6 atoms. The block does not rename (a,a): it sends (a,a) ↦ (d,a).
- **§4.1, quotient.** Block m_abcd : N_abc → N_bcd, Z = N_bcd. f/Z sends ⌜(a,a)⌝, ⌜(b,a)⌝, ⌜(c,a)⌝ ↦ ⌜⊥⌝. |N_abc/Z| = 13 and |N_bcd/Z| = 10. In general |X/Z| ≤ 3·6 + 1 = 19, so μ(Δ') = (0,19).
- **Claim 11.** For N_abc → N_bcd → N_cde → N_deg: Y_1 = {(·,a)}, Y_2 = Y_1 ∪ {(·,b)}, Y_3 = Y_2 ∪ {(·,c)}. Three strict increases.
- **§5, top/low.** s and m are top, (1,3); const is low, (0,1).
- **§5, X^*.** N_abc^* = {line 1, 2, 3}. K = 6, so the 1-2-3 labels in the Factorisation sketch become realisable.
- **§5, blocks.** After f_0 = s_abc, a block is s_abc m_bacd : N_abc → N_abc → N_acd, acting as a ↦ a, b ↦ c, c ↦ d.
- **§6.** X_abc has six strong named versions; the sketch shows one pair under (a b).
- **§7.** Γ = the constants X_abc → X_deg with value (p,q), where p ≠ q lie in {d,e,g}. Γ is closed, and Γ' is maps between tagged points: the base case.

**Variant (T_3).** Replace const_abc by fold_abc : (c,x) ↦ (b,x), fixing lines a and b. Then ⟨Σ⟩ is all line maps φ × id_A, i.e. 3-element sets of atoms with all functions between them. End(X_abc) = T_3, with maps written on the right. In §7, fold is low with image two lines, (1,2): the degree drops, not the dimension. Γ (the rank-2 maps) is not closed. Γ' is a tagged copy of two lines with a fold, and its objects are not strong. The base case is reached only via (1,2) → (1,1) → points.

**Cost.** One more row per object in every sketch, about 60pt of overflow on p. 10, a 13/10-row f/Z figure, six atom names, and 19 in place of 9. The proof never uses that S_3 is non-abelian. Step 1 stays idle and Γ stays closed.

## An automaton on top: the marked-pair automaton

- **States:** Q = A^(2) × A. A state (p,q,x) is a pair marked at p, carrying a passenger x.
- **Letters:** one orbit, δ_bc for b ≠ c:
  - (p,b,x) ↦ (b,c,x);
  - (b,q,x) ↦ (c,b,x);
  - (p,q,x) ↦ (b,c,c) if b ∉ {p,q} (a reset).
- **Restrictions:** on X_ab, δ_bc is m_abc; on X_bc it is s_bc; on pairs avoiding b it is constant.
- **The descent:** μ(Q) = (3,1). Every δ is low (image X_bc, (1,2)), and Γ = Σ is not closed. Γ' generates exactly ⟨s, m, const⟩ (checked at 6 atoms). But its low generators are constants into X_{b'c'} with b' new, not const_ab. So §4–§6 are two lines verbatim, §7 runs twice, and the descent is (3,1) → (1,2) → base.
- **Cost:** the three-case rule adds 4–5 lines to the §3 note on a full p. 10, Q cannot be drawn, and const_ab disappears from the §3 and §5 notes. It answers the title literally, but the rule is artificial.

## Would I switch?

No. Two lines is the smallest example that exercises every stage at the top level, and every candidate that adds something pays for it on p. 10 and in figure rows. Cheap borrowings, if wanted:
- **§5 note, one sentence:** "With three lines {a,b,c} × A, (−)^* would be onto S_3: s_abc ↦ (1 2), s_bca ↦ (2 3), m_abcd : N_abc → N_dbc ↦ (1 2 3)."
- **Lemma 14:** a remark that two lines cannot illustrate Step 1 (argument above). Only the lock version can, via g.
- **§7, "Γ happens to be closed":** replace const_ab by fold_ab : (a,x) ↦ (a,b), (b,x) ↦ (a,a), whose image is two points, (0,2).
  - Then ⟨Σ⟩ is orbit-finite with supports ≤ 5, and no endomorphism is a trap or a leak.
  - Γ is not closed: fold, then a bijection, then fold, is constant.
  - Γ' consists of constant maps between tagged two-point sets, still the base case.
  - Only one verifier checked this. It costs "right absorbing" and changes the §3, §5 and §7 notes.

## Candidates that failed

- **Language reading of two lines** (stutter-free words whose first letter equals the letter at the last odd position, with states sorted by the last two letters).
  - It is correct, but it is not a new example: ⟨δ_abc⟩ = ⟨s_ab, m_abc⟩ (computed).
  - The letter reading exists only after naming: on X_ab, the letter a is either the identity or the stutter.
  - The window automaton is not the minimal automaton.
  - "(−)^* = parity" holds only for the automaton's own naming, and then every block has length 2.
  - §7 degenerates: Γ' is a single identity on the sink.
  - At most a one-line gloss at §6: named, the top part of two lines generates the same category as the transitions δ_abc : N_ab → N_bc.
- **Write-once cell** (put top, get low).
  - One equivariant object, so §6 is vacuous and renaming is the identity. Q^* is a point, and there is a single exit.
  - The proposer cited a "lemma in the notes" forcing this; no such lemma exists.
  - Useful only as a §1 gloss (bonus).
- **First letter in the window** (registers (x; y, z)).
  - Σ_top = ∅, and every object at every level is strong.
  - The claims "⟨Δ⟩ = Δ" and "(−)^* trivial, one block" were wrong.
  - The automaton is not minimal. The minimal one is A × {0,1,2}, with constant labels and one object.
- **Two-place queue with rotation.**
  - One equivariant object again, and the quotient only reaches dimension 1.
  - The claim that Step 1 becomes non-vacuous was overstated: blocks fix every length-2 queue by uniformity.
  - The claim that later objects stay strong was false: {(c),(d)} is not strong.
- **Not recommended, though correct:**
  - *One shift:* the same category with nothing gained. Relabelling the X^* figure's double arrow as m_abc would be false. Its proposed third generator e_ab creates a trap.
  - *Two planes:* Δ' at (1,18) has both top and low generators, so the induction hypothesis there is a full rerun of §5–§7.

## Bonus: trap/leak variants linking to §1–§2

- **Inside two lines (one-generator change).** Replace const_ab by del_abc : X_ab → X_ab, (a,c) ↦ (a,b), fixing all else; del_abc is top.
  - It is a trap and a leak, witnessed by ((a,c), {a,b}).
  - supp(del_{abc_1} ⋯ del_{abc_n}) = {a, b, c_1, ..., c_n}.
  - It is del_c on line a, with (a,b) playing ⊥. The mirror is with del_a only: p. 1's const_a is not constant.
  - Also, t_abc, which swaps (a,c) and (b,c), is a trap: the line version of §2's transposition example.
- **Lock, release on exit.** Replace m by m'_abc, under which a leaving process frees the lock it holds: (a,a) ↦ (b,∘) and (b,a) ↦ (c,∘).
  - f = m'_abc m'_bca m'_cab : X_ab → X_ab frees the locks held by a, b and c, so it is del_a del_b del_c on each lock.
  - It is a trap and a leak, witnessed by ((a,c), {a,b}); chains of conjugates have supports k + 2.
  - It is the only generator in the family that tests equality (y = a).
- **§1 gloss (zero cost).** X = A ⊔ {⊥} is the automaton of "the first letter appears again": state a means "waiting for a", ⊥ means "seen", and letter c acts by del_c. Its syntactic monoid is orbit-infinite. Likewise, read X as a memory cell with ⊥ an error state: const_a overwrites the cell with a, and h_a is a read that must return a.
- **Marked pair, lazy letters.** Let δ'_bc fix the states avoiding b (no reset). It is a trap and a leak, witnessed by ((a,b,e), ∅). As with del_a, ignoring the letters that are not about you is what breaks orbit-finiteness.

## Computations

Everything is in /private/tmp/claude-501/s/570068356735/scratchpad/r16/examples/. Each verifier used its own toolkit, independent of the proposers' scripts:
- Lock: /private/tmp/claude-501/s/570068356735/scratchpad/r16/examples/verify-literature-lock/ (c1.py, c2.py, c5.py, blocks.py).
- Three lines: /private/tmp/claude-501/s/570068356735/scratchpad/r16/examples/verify-symmetric-3lines/
- T_3: /private/tmp/claude-501/s/570068356735/scratchpad/r16/examples/verify-symmetric-T3fold/
- Marked pair: /private/tmp/claude-501/s/570068356735/scratchpad/r16/examples/verify-minimal-markedpair/verify.py
- One shift, del_abc, the two-point fold and e_ab: /private/tmp/claude-501/s/570068356735/scratchpad/r16/examples/verify-minimal-oneshift/
- Language reading of two lines, including t_abc: /private/tmp/claude-501/s/570068356735/scratchpad/r16/examples/verify-automata-game/run_all.sh
- The cell, window and queue verifiers sit in the sibling folders verify-automata-cell/, verify-dimension-window/ and verify-literature-queue/.

Nothing under the project folder was edited.