# Check the "first-return decomposition" used in the proposed short proof of Lemma C.
# Target category: finite sets (as ranges) with surjections; a path is a composable list of surjections.
import random, itertools
rng = random.Random(7)
def rand_surj(m, n):  # surjection range(m)->range(n), m>=n
    while True:
        f = tuple(rng.randrange(n) for _ in range(m))
        if len(set(f)) == n: return f
def comp(f, g): return tuple(g[v] for v in f)          # diagrammatic order
def prefixes(path, sizes0):
    out, cur = [], tuple(range(sizes0))
    for s in path:
        cur = comp(cur, s); out.append(cur)
    return out
def nvals(path, m0): return len(set(prefixes(path, m0)))
bad = 0; tested = 0; maxk = 0
for trial in range(20000):
    L = rng.randrange(1, 14)
    sizes = [rng.randrange(1, 5)]
    path = []
    for i in range(L):
        n = rng.randrange(1, sizes[-1] + 1) if rng.random() < 0.25 else sizes[-1]
        path.append(rand_surj(sizes[-1], n)); sizes.append(n)
    P = prefixes(path, sizes[0]); p = P[0]
    k1 = len(set(P))                      # = k+1
    rets = [i for i in range(1, L) if P[i] == p]
    cuts = [0] + rets
    segs = [path[cuts[j] + 1: cuts[j + 1] + 1] for j in range(len(cuts) - 1)]
    tail = path[cuts[-1] + 1:]
    m1 = sizes[1]
    ident = tuple(range(m1))
    for u in segs:
        tested += 1
        val = ident
        for s in u: val = comp(val, s)
        if val != ident: bad += 1                       # (i) each return segment evaluates to an identity
        if u[:-1] and nvals(u[:-1], m1) > k1 - 1: bad += 1   # (ii) segment minus last letter has <= k prefix values
    if tail and nvals(tail, sizes[cuts[-1] + 1]) > k1 - 1: bad += 1  # (iii) tail has <= k prefix values
    maxk = max(maxk, k1)
print("segments tested:", tested, "violations:", bad, "max #prefix values:", maxk)
