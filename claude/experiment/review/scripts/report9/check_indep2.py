# Sanity checks for the proposed preliminary lemmas (finite-universe simulation).
# Elements: ('a',x) atoms; ('p',x,y) ordered pairs of distinct atoms; ('s',frozenset{x,y}); ('c',k) constants.
import itertools, random
N = 7
ATOMS = list(range(N))
def supp(e):
    if e[0] == 'a': return frozenset([e[1]])
    if e[0] == 'p': return frozenset(e[1:])
    if e[0] == 's': return e[1]
    return frozenset()
def act(e, pi):
    if e[0] == 'a': return ('a', pi[e[1]])
    if e[0] == 'p': return ('p', pi[e[1]], pi[e[2]])
    if e[0] == 's': return ('s', frozenset(pi[t] for t in e[1]))
    return e
X = [('a', x) for x in ATOMS] + [('p', x, y) for x in ATOMS for y in ATOMS if x != y] \
    + [('s', frozenset(c)) for c in itertools.combinations(ATOMS, 2)] + [('c', 0), ('c', 1)]
PERMS = list(itertools.permutations(ATOMS))
_ST={}
def stab(S):
    S=frozenset(S)
    if S not in _ST: _ST[S]=[p for p in PERMS if all(p[s] == s for s in S)]
    return _ST[S]
def random_fs_function(T, rng):
    """random T-supported function X->X: choose images of T-orbit representatives equivariantly."""
    G = stab(T)
    f, done = {}, set()
    for x in X:
        if x in done: continue
        allowed = supp(x) | T
        cands = [y for y in X if supp(y) <= allowed]
        # image must be fixed by every pi in Aut_T fixing x (matters for 's' elements)
        fixers = [p for p in G if act(x, p) == x]
        cands = [y for y in cands if all(act(y, p) == y for p in fixers)]
        y = x if rng.random() < 0.45 else rng.choice(cands)
        for p in G:
            xp = act(x, p)
            if xp not in done:
                f[xp] = act(y, p); done.add(xp)
    return f
def least_support(f, T):
    # T supports f; drop atoms one at a time when f is still supported
    S = set(T)
    for t in list(T):
        S2 = S - {t}
        if all(f[act(x, p)] == act(f[x], p) for p in stab(S2)[:400] for x in X[:0] or X) if False else \
           all(f[act(x, p)] == act(f[x], p) for p in transps(S2) for x in X):
            S = S2
    return frozenset(S)
def transps(S):
    out = []
    free = [a for a in ATOMS if a not in S]
    for i, j in itertools.combinations(free, 2):
        p = list(ATOMS); p[i], p[j] = j, i; out.append(tuple(p))
    return out
def generic_relatives(x, S, T):
    return {act(x, p) for p in stab(S) if not ((supp(act(x, p)) - S) & T)}
def GI(f, sf, x, S):
    R = generic_relatives(x, S, sf)
    vals = {f[y] == y for y in R}
    assert R, "no relatives: universe too small"
    return vals
def pump(f, sf, x, S):
    g = GI(f, sf, x, S)
    if g != {True} or f[x] == x: return False
    loss = not ((supp(x) - S) <= supp(f[x]))
    trap = GI(f, sf, f[x], S) == {True}
    return loss or trap
rng = random.Random(1)
n_some_any = n_r3 = n_sym = n_pumps = 0
for trial in range(25):
    T = frozenset(rng.sample(ATOMS[:3], rng.choice([1, 2])))
    f = random_fs_function(T, rng)
    sf = least_support(f, T)
    for S in [frozenset(), frozenset([0]), frozenset([0, 3]), frozenset([3])]:
        if len(S | sf) > N - 3: continue
        for x in X:
            g = GI(f, sf, x, S)
            assert len(g) == 1, ("some/any fails", f, x, S)          # Lemma I(3)
            n_some_any += 1
            # symmetric form: x fixed by S-conjugates of f that are fresh for x
            sym = set()
            for p in rng.sample(stab(S), 40):
                sfp = frozenset(p[t] for t in sf)
                if (sfp - S) & (supp(x) - S): continue
                inv = [0] * N
                for i, v in enumerate(p): inv[v] = i
                # f^p maps y -> (f(y^{p^-1}))^p
                sym.add(act(f[act(x, inv)], p) == x)
            if sym:
                assert sym == g, ("symmetric form differs", x, S); n_sym += 1
            # Remark 3, second bullet, and its converse for the GI part
            S0 = S & sf
            assert GI(f, sf, x, S0) == g, ("GI depends on S beyond S&supp f", x, S)
            if pump(f, sf, x, S):
                n_pumps += 1
                assert pump(f, sf, x, S0); n_r3 += 1
print("some/any checks:", n_some_any, " symmetric-form checks:", n_sym, " pumps found:", n_pumps, " Remark-3 checks:", n_r3)
