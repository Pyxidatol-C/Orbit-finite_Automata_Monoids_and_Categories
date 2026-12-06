# Is Loss redundant in the definition of a pump? (re MT26, Definition 2)

Answer: not for a single triple or morphism, but yes for categories. Every ⟨Σ⟩ that contains a Loss pump also contains a Trap pump, so "⟨Σ⟩ contains a pump" does not change if Loss is deleted. Trap is not redundant.

## 1. Loss is needed for a single morphism

Let $Q = \mathbb{A} \sqcup \{\bot, \top\}$, and let $Q \xrightarrow{f_a} Q$ send $a \mapsto \bot$ and $\bot \mapsto \top$ and fix everything else. Then $\mathrm{supp}(f_a) = \{a\}$.

- $(f_a, a, \emptyset)$ is a pump by Loss: fresh atoms are fixed, $a f_a = \bot \neq a$, and $a \notin \mathrm{supp}(\bot)$.
- $f_a$ is a Trap pump for no witness $(x, S)$:
  - Only $a$ and $\bot$ move.
  - At $x = \bot$, condition 1 fails, because the generic relatives of $\bot$ are just $\bot$.
  - At $x = a$ with $a \in S$, condition 1 fails in the same way.
  - At $x = a$ with $a \notin S$, the trap clause asks for $\bot f_a = \bot$, which is false.
- $f_a f_a$ and $f_a f_b$ both send $a \mapsto \top$, which is fixed, so $(f_a f_a, a, \emptyset)$ and $(f_a f_b, a, \emptyset)$ are Trap pumps.

## 2. Loss is redundant for categories

Proposition. Let $(X \xrightarrow{f} X, x, S)$ be a pump of $\langle\Sigma\rangle$ satisfying Loss. Then there are $n \ge 1$, permutations $\pi_2, \dots, \pi_n \in \mathrm{Aut}_S(\mathbb{A})$ and a finite set $U$ disjoint from $\mathrm{supp}(x)$ such that $(g, x, S \cup U)$ is a pump satisfying Trap, where
$$g = f\, f^{\pi_2} \cdots f^{\pi_n} \in \langle\Sigma\rangle .$$

Setup.
- Let $B = \mathrm{supp}(f) \setminus S$.
- Choose $\pi_j \in \mathrm{Aut}_S(\mathbb{A})$ so that the blocks $B_j = \pi_j(B)$, for $j \ge 2$, are pairwise disjoint and disjoint from $\mathrm{supp}(x) \cup \mathrm{supp}(f)$. Put $B_1 = B$.
- Put $f_1 = f$ and $f_j = f^{\pi_j}$. Each $f_j$ is an endomorphism of $X$, because $\pi_j$ fixes $S \supseteq \mathrm{supp}(X)$.
- Put $g_n = f_1 \cdots f_n$, the composite of Claim 4, and $u_n = x g_n$.

Step 1 (as in Claim 4).
- (i) $g_n$ fixes the generic relatives of $x$ over $S$: each $f_j$ fixes those that are fresh for all the blocks, and Remark 4(3) then gives all of them.
- (i') The same holds over $S \cup U$ for every finite $U$ disjoint from $\mathrm{supp}(x)$. This is a twin of Remark 4(4): if $(S' \setminus S) \cap \mathrm{supp}(x) = \emptyset$, then $[x]^{S'}_T \subseteq [x]^S_T$, because a permutation fixing $S'$ pointwise sends the atoms of $x$ outside $S$ to atoms outside $S'$.
- (ii) $u_n \neq x$. The lost atom $a$ lies in $\mathrm{supp}_S(x)$ but not in $\mathrm{supp}(xf)$. It cannot return, because
$$\mathrm{supp}(u_n) \subseteq \mathrm{supp}(xf) \cup S \cup B_2 \cup \dots \cup B_n .$$

Step 2 (the chain is a finite-state process).
- We have $u_{j+1} = u_j f_{j+1}$, and $u_j$ avoids $B_{j+1}$, so every step is a generic step.
- List the atoms of $u_j$ outside $S$ in order of arrival. Survivors keep their order, and new atoms from $B_{j+1}$ are appended in a fixed order of $B$ transported by $\pi_{j+1}$.
- Let $\tau_j$ be the $\mathrm{Aut}_S(\mathbb{A})$-orbit of the pair $(u_j, \text{list})$.
- By conjugation, $\tau_{j+1}$ depends only on $\tau_j$, and so does which list slots survive the step.
- There are finitely many types, so $\tau_{j+p} = \tau_j$ for all $j \ge q$, for some $p$ and $q$.

Step 3 (persistent and transient atoms).
- From step $q$ on, the number of atoms that survive forever is constant.
- So every atom arriving after step $q$ dies; let $L$ bound how long such atoms live.
- Hence for $n \ge q + L$, the list of $u_n$ consists of:
  - the persistent atoms, which arrived by step $q$ and never die;
  - followed by the transient atoms, which come from the blocks $B_{n-L+1}, \dots, B_n$.

Step 4 (the witness).
- Take $n$ a multiple of $p$ with $n \ge q + 2L$.
- Let $U$ be the set of transient atoms of $u_n$. It is disjoint from $\mathrm{supp}(x)$.
- Over $S \cup U$, the free atoms of $u_n$ are the persistent ones. Let $v$ be $u_n$ with these atoms replaced by fresh atoms, keeping their slots.

Claim: $v g_n = v$.
- $v$ has type $\tau_n$ and avoids $B_1, \dots, B_m$, where $m = n - L$. So the first $m$ steps from $v$ are generic steps of the same process.
- They reach $w = v f_1 \cdots f_m$, of type $\tau_{n+m} = \tau_m$.
- In $w$:
  - the transient atoms of $v$ have died;
  - the persistent slots hold the fresh atoms;
  - the transient slots hold the atoms that arrived at steps $m-L+1, \dots, m$, from the same blocks and in the same slots as in $u_m$.
- So the permutation $\xi \in \mathrm{Aut}_S(\mathbb{A})$ taking $(u_m, \text{list})$ to $(w, \text{list})$:
  - fixes the transient atoms;
  - sends each persistent atom to the fresh atom in its slot;
  - can be chosen to fix $B_{m+1}, \dots, B_n$.
- Hence
$$v g_n = w\, f_{m+1} \cdots f_n = (u_m f_{m+1} \cdots f_n)^\xi = u_n^\xi = v .$$
- The last equality holds because the persistent atoms occupy the same initial slots in $u_m$ and $u_n$, and the transient atoms of $u_n$ lie in blocks that $\xi$ fixes.

Conclusion.
- $v$ is a generic relative of $u_n$ over $S \cup U$ that is fresh for $\mathrm{supp}(g_n)$. By Remark 4(3), $g_n$ fixes all such relatives, which is the trap clause.
- Step 1 supplies condition 1 and $u_n \neq x$. $\square$

## 3. Trap is not redundant

In the swap example ($Q = \mathbb{A}^{(2)}$, where $f_a$ swaps the pairs containing $a$), every morphism of $\langle\Sigma\rangle$ satisfies $\mathrm{supp}(y h) = \mathrm{supp}(y)$ for all points $y$. So no Loss pump exists, although $\langle\Sigma\rangle$ is orbit-infinite.

## 4. Where MT26 uses Loss

- Claim 4: the loss bullet. It becomes unnecessary.
- Claim 7(2), Lemma B and the transfer case of Claim 20: these only transport a loss alongside a trap.
- Claim 16: the one essential use. A loop that moves a generic point down in rank only gives a loss. With a Trap-only definition, this case would cite the Proposition.

## 5. Randomised check

The construction of Step 4 (with $n$, $U$ and $v$ exactly as above) was run on 4,900 random supp(f)-supported maps on sums of orbits $\mathbb{A}^{(k)}$, $k \le 4$. It gave a Trap pump every time. In about 36% of the cases, $f$ itself had no Trap witness at all.
