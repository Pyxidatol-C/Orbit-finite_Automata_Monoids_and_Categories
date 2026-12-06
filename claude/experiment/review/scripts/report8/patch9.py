import sys, re, glob, collections
p = '/Users/jingjieyang/Desktop/PAPERS/claude-monoids/claude/experiment/review/8-assembly.md'
s = open(p).read()
# ---- numbers from the runs
c3 = [l.split() for f in glob.glob('closeall3_*.txt') for l in open(f) if not l.startswith('SUMMARY')]
n3 = len(c3); assert all(l[-6] == 'finite' and l[-3] == 'no' for l in c3), 'closeall3 anomaly'
max3 = max(int(l[-5]) for l in c3); sup3 = sorted(set(int(l[-4]) for l in c3))
d = [l.split() for f in glob.glob('deep54_*.txt') for l in open(f) if not l.startswith('SUMMARY')]
nd = len(d); dfin = [l for l in d if l[0] == 'finite']; dund = [l for l in d if l[0] == 'undecided']; dpump = [l for l in d if l[0] == 'PUMP']
print('family 3 closed:', n3, 'max orbits', max3, 'supports', sup3)
print('deep54:', nd, 'finite', len(dfin), 'undecided', len(dund), 'pump', len(dpump))
print('deep finite orbits/supp:', sorted((int(l[3]), int(l[4])) for l in dfin))
print('deep undecided max supp:', collections.Counter(int(l[4]) for l in dund))

if len(sys.argv) > 1 and sys.argv[1] == 'apply':
    assert nd == 54 and not dpump
    def rep(old, new):
        global s
        assert s.count(old) == 1, (s.count(old), old[:70])
        s = s.replace(old, new)
    nfin, nund = len(dfin), len(dund)
    und_final = 54 - nfin                    # still undecided in family 8
    fin8 = 1510 + nfin                       # decided orbit-finite by enumeration
    maxsup_und = max(int(l[4]) for l in dund) if dund else 0
    fin_orbs = sorted(int(l[3]) for l in dfin)
    def img(pos, c):
        t = [dict(sa='(a)', sb='(b)', sc='(c)', k='k'),
             dict(id='*', swap='(b,c)', sb='(b)', sc='(c)', k='k'),
             dict(id='*', swap='(c,a)', sa='(a)', sc='(c)', k='k'),
             dict(ac='(a,c)', ca='(c,a)'),
             dict(id='*', k='k'),
             dict(id='*', sc='(c)')][pos]
        return t[c]
    undlist = '; '.join('[' + ', '.join(img(i, c) for i, c in enumerate(l[1].split(','))) + ']' for l in sorted(dund, key=lambda l: l[1]))
    undlist = '$' + undlist.replace('; ', '$; $') + '$'
    # ---- table rows
    rep("| 5832 | 3702 | 1884 | 246 (all orbit-finite by a hand argument, see below) | 0 |", "| 5832 | 3948 | 1884 | 0 | 0 |")
    row7 = "generators $p_c : X \\to Y_c$, $q_c : Y_c \\to X$, $e_c : X \\to X$ (all tables) | 1728 | 1360 | 368 | 0 | 0 |\n"
    row8 = ("| One object $\\mathbb{A}^{(2)} \\sqcup \\mathbb{A} \\sqcup \\{k\\}$ (rank 2), generator $f_c$ that moves the pairs avoiding $c$ (all remaining tables) | 3500 | %d | 1888 | %d (48 orbit-finite by a hand argument; %d not decided; see below) | 0 |\n" % (fin8, 102 - nfin, und_final))
    rep(row7, row7 + row8)
    # ---- reading block
    i = s.index("**Reading of the table.**"); j = s.index("**What these tests do not show.**")
    block = f"""**Reading of the table.** The table has 24,385 systems (families 4 and 8 together are all 4000 tables of one shape). The enumeration was run with a support threshold of 5 to 8 and a cap of 1500 to 6000 orbits, and rerun with larger values on the systems that it left undecided; the columns give the final state.
- *Claim 4.* The last column is empty: no system is orbit-finite with a pump.
- *Theorem 5.* A counterexample would have to be among the systems on which the enumeration does not terminate and finds no pump. After the reruns these are 1 system of family 6 and {102 - nfin} systems of family 8. Of these, 49 are orbit-finite by the hand arguments below, and **{und_final} systems of family 8 remain undecided**. No system is known to contradict the theorem.
- *Family 3.* The first pass (threshold 5, cap 1500) left 246 systems undecided. All of them terminate with threshold 8 and cap 600,000: they are orbit-finite, with up to {max3:,} orbits and supports of size at most 6, and contain no pump. This agrees with a hand argument. In this family $f_c$ sends $(a,l)$ with $a \\neq c$ either to $(a, l')$ ("keep") or to $(c, l')$ ("replace"), depending on the level $l$, and sends $(c,l)$ to some $(c,l')$. If the "keep" transitions contain no cycle of levels, no point keeps its atom through three consecutive "keep" steps; so along a word $f_{{c_1}} \\cdots f_{{c_n}}$ the atom of the current point is one of the last three letters, an input atom outside $\\{{c_1,c_2,c_3\\}}$ is replaced within three steps, and the composite is supported by $\\{{c_1, c_2, c_3, c_{{n-2}}, c_{{n-1}}, c_n\\}}$. Of the 5832 systems, 2916 satisfy this condition: exactly the 246 above and 2670 systems that the first pass had already found orbit-finite; the other 2916 split into 1032 orbit-finite and 1884 with a pump.
- *Family 6.* The single undecided system is orbit-finite: along a path $c_0, \\dots, c_n$ of names, pairs are preserved; a point that is not a pair is $k$, a generic $[u]$, $[c_0]$ or $[c_1]$, and its image is $k$, some $[c_j]$ or a pair of names; so every morphism is determined by at most nine atoms.
- *Family 8.* Here $f_c$ is given by six independent choices: the image of a pair $(a,b)$ avoiding $c$ (one of $(b,a)$, $(a,c)$, $(c,b)$, $(a)$, $(b)$, $(c)$, $k$; the eighth choice, $(a,b)$ itself, is family 4), of a pair $(c,b)$, of a pair $(a,c)$, of a single $(a)$ with $a \\neq c$ (one of $(a)$, $(c)$, $(a,c)$, $(c,a)$, $k$), of $(c)$, and of $k$. With threshold 8 and cap 6000 the enumeration left 102 systems undecided. They all have the same shape: on reading a fresh letter a pair drops to a single or to $k$, and a single grows into a pair by the letter just read, so that the points behave like stacks of height at most 2.
  - *48 of the 102 are orbit-finite.* Call a system of this family *age-monotone* if (i) a letter that is not an atom of the current point always changes the set of atoms of a pair or of a single, and (ii) whenever a step drops one atom of a pair and keeps the other, the atom that is dropped is the one that entered the point earlier (the two atoms of an input pair count as equally old). Condition (ii) is a property of a transition graph on five shapes ($k$; single; pair with the newer atom first; pair with the older atom first; input pair) and I checked it mechanically: 1096 of the 3500 systems are age-monotone, among them 48 of the 102. In an age-monotone system, follow one input through a word. The set of atoms of the current point changes only by dropping its oldest atoms or by adding the current letter as the newest atom, and a letter that does not change it is one of its atoms (unless the point is $k$). Hence the atoms of the input have disappeared after at most three letters that were not atoms of the current point, so while at most five distinct letters have been read; and if a letter $q$ is an atom of the final point, at most four distinct letters occur in the word from the step where $q$ entered. So every composite is supported by the first five and the last four distinct letters of the word, supports have size at most 9, and $\\langle \\Sigma \\rangle$ is orbit-finite by Lemma 1. As a check of this argument against the computation: of the 1096 age-monotone systems, the enumeration finds 1048 orbit-finite (supports of size at most 6), leaves these 48 undecided, and finds a pump in none.
  - *The other 54* are not age-monotone: a newer atom can be dropped while an older one is kept (for instance $(u) \\mapsto (c,u) \\mapsto (u)$ under $f_c f_c$), so an atom can survive an arbitrarily long word. I reran them with threshold 12 and cap 40,000: {nfin} terminate (orbit-finite, between {fin_orbs[0]:,} and {fin_orbs[-1]:,} orbits, supports of size at most {max(int(l[4]) for l in dfin)}, no pump); the other {und_final} reach the cap with supports of size at most {maxsup_und} and no pump among the 40,000 orbits. I examined one of them informally ($k \\mapsto (c)$, $(c) \\mapsto k$, $(u) \\mapsto (u,c)$, $(u,c) \\mapsto (u)$, a pair avoiding $c$ goes to $k$) and believe that it is orbit-finite, because only inputs involving the first few letters of the word are treated specially; but I have no proof, and **these {und_final} systems are not decided**: each is either orbit-finite with more than 40,000 orbits, or orbit-infinite with a pump that only appears among longer composites, or a counterexample to Theorem 5. For reproducibility, here they are, written as the six images (of $(a,b)$, $(c,b)$, $(a,c)$, $(a)$, $(c)$, $k$) with $*$ for "unchanged": {undlist}.
- *Length of the shortest pump.* In families 1-7 the systems with a pump have one among the composites of length at most 4 (usually 1 or 2; the minimal length is at least 2 when the generators are not endomorphisms). In family 8 the minimal length is at most 4 except for 14 systems, where it is 6.
- *Size of the orbit-finite examples.* Among the orbit-finite systems the largest support of a morphism has size {max([7] + [int(l[4]) for l in dfin])} and the largest number of orbits is {max([max3] + [int(l[3]) for l in dfin]):,}, so the families do contain orbit-finite categories that are far from trivial.
- *Kinds of witnesses (for S6 and S7).* For families 1-5 and 8, and for a separate random sample of 287 pumped systems of the type of family 6, I recorded which kinds of witnesses occur among the pumps found during the enumeration (7078 systems with a pump). Every one of them has a pump with Trap. In families 1-5 and in the sample, every one has a pump witnessed with $S = \\mathrm{{supp}}(X)$; in family 8, 1102 of the 1888 do, and for the other 786 every witness found has $S \\supsetneq \\mathrm{{supp}}(X)$ (compare Example E9).

"""
    s = s[:i] + block + s[j:]
    open(p, 'w').write(s)
    print('applied; undecided left:', und_final)
