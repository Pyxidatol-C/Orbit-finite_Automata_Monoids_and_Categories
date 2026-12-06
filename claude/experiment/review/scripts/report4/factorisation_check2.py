"""
Variant of factorisation_check.py in which several objects may share the same
*-object (objects in one "orbit" have the same X^*), as in the notes.
Objects i = 0..n_obj-1, orbit label orb[i]; A-size depends on the orbit only.
star(f) = (orb[dom], orb[cod], sigma).
"""
import random, sys

def compose(f, g):
    assert f[1] == g[0]
    return (f[0], g[1], tuple(g[2][y] for y in f[2]))

def make_instance(rng, n_obj, orb, osizes, csize, n_gen):
    gens = []
    tries = 0
    while len(gens) < n_gen and tries < 1000:
        tries += 1
        i = rng.randrange(n_obj); j = rng.randrange(n_obj)
        si, sj = osizes[orb[i]], osizes[orb[j]]
        if si < sj:
            continue
        while True:
            sig = [rng.randrange(sj) for _ in range(si)]
            if set(sig) == set(range(sj)):
                break
        phi = [[rng.randrange(csize) for _ in range(csize)] for _ in range(si)]
        m = [sig[a] * csize + phi[a][c] for a in range(si) for c in range(csize)]
        gens.append((i, j, tuple(m)))
    return gens

def star(f, orb, osizes, csize):
    i, j, m = f
    return (orb[i], orb[j], tuple(m[a * csize] // csize for a in range(osizes[orb[i]])))

def identity(i, orb, osizes, csize):
    return (i, i, tuple(range(osizes[orb[i]] * csize)))

def generated(gens, objs, orb, osizes, csize):
    ids = {identity(i, orb, osizes, csize) for i in objs}
    seen = set(gens); frontier = list(seen)
    while frontier:
        new = []
        for f in frontier:
            for g in gens:
                if f[1] == g[0]:
                    h = compose(f, g)
                    if h not in seen:
                        seen.add(h); new.append(h)
        frontier = new
    return ids | seen

def levels(gens, objs, orb, osizes, csize, K):
    ids = {identity(i, orb, osizes, csize) for i in objs}
    states = set(); frontier = []
    for g in gens:
        s = (g, frozenset([star(g, orb, osizes, csize)]))
        if s not in states:
            states.add(s); frontier.append(s)
    while frontier:
        new = []
        for (f, P) in frontier:
            for g in gens:
                if f[1] == g[0]:
                    h = compose(f, g)
                    s = (h, P | {star(h, orb, osizes, csize)})
                    if s not in states:
                        states.add(s); new.append(s)
        frontier = new
    return [ids | {f for (f, P) in states if len(P) <= k} for k in range(K + 1)]

def prod(A, B):
    return {compose(f, g) for f in A for g in B if f[1] == g[0]}

def check_global(gens, orb, osizes, csize):
    objs = sorted({g[0] for g in gens} | {g[1] for g in gens})
    allm = generated(gens, objs, orb, osizes, csize)
    K = len({star(f, orb, osizes, csize) for f in allm})
    M = levels(gens, objs, orb, osizes, csize, K)
    assert M[K] == allm
    ids = {identity(i, orb, osizes, csize) for i in objs}
    assert M[0] == ids
    S = set(gens)
    for k in range(K):
        MkS = prod(M[k], S)
        mid = set(ids)
        for o in sorted({orb[i] for i in objs}):
            idstar = (o, o, tuple(range(osizes[o])))
            Delta = {h for h in MkS if star(h, orb, osizes, csize) == idstar}
            if Delta:
                dobjs = sorted({h[0] for h in Delta} | {h[1] for h in Delta})
                assert all(orb[i] == o for i in dobjs)
                mid |= generated(list(Delta), dobjs, orb, osizes, csize)
        rhs = ids | prod(prod(S, mid), M[k])
        if not M[k + 1] <= rhs:
            return False, k
    return True, K

rng = random.Random(4)
n = 0
for trial in range(600):
    n_obj = rng.randint(1, 4)
    n_orb = rng.randint(1, min(2, n_obj))
    orb = [rng.randrange(n_orb) for _ in range(n_obj)]
    osizes = [rng.randint(1, 3) for _ in range(n_orb)]
    csize = rng.randint(1, 2)
    gens = make_instance(rng, n_obj, orb, osizes, csize, rng.randint(1, 4))
    if not gens:
        continue
    ok, k = check_global(gens, orb, osizes, csize)
    n += 1
    if not ok:
        print("FAIL", k, orb, osizes, csize, gens); sys.exit(1)
print("instances checked:", n, "- formula of Lemma C holds in all")
