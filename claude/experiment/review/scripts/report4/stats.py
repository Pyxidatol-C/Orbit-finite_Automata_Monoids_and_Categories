import random, sys
sys.argv = ['x']
src = open('factorisation_check2.py').read().split("rng = random.Random(4)")[0]
exec(src)
rng = random.Random(11)
hist = {}
big = 0
maxK = 0
nontriv_delta = 0
for trial in range(1500):
    n_obj = rng.randint(1, 4)
    n_orb = rng.randint(1, min(2, n_obj))
    orb = [rng.randrange(n_orb) for _ in range(n_obj)]
    osizes = [rng.randint(1, 3) for _ in range(n_orb)]
    csize = rng.randint(1, 3)
    gens = make_instance(rng, n_obj, orb, osizes, csize, rng.randint(1, 5))
    if not gens:
        continue
    objs = sorted({g[0] for g in gens} | {g[1] for g in gens})
    allm = generated(gens, objs, orb, osizes, csize)
    K = len({star(f, orb, osizes, csize) for f in allm})
    M = levels(gens, objs, orb, osizes, csize, K)
    # smallest k with M_k = everything
    kk = min(k for k in range(K + 1) if M[k] == allm)
    hist[kk] = hist.get(kk, 0) + 1
    maxK = max(maxK, K)
    if len(allm) > 50: big += 1
    ok, k = check_global(gens, orb, osizes, csize)
    assert ok
    # count instances where some Delta generates more than itself plus identities
    S = set(gens); ids = {identity(i, orb, osizes, csize) for i in objs}
    for k in range(K):
        MkS = prod(M[k], S)
        for o in sorted({orb[i] for i in objs}):
            idstar = (o, o, tuple(range(osizes[o])))
            Delta = {h for h in MkS if star(h, orb, osizes, csize) == idstar}
            if Delta:
                dobjs = sorted({h[0] for h in Delta} | {h[1] for h in Delta})
                G = generated(list(Delta), dobjs, orb, osizes, csize)
                if len(G) > len(Delta | ids) :
                    nontriv_delta += 1
print("histogram of least k with <Sigma>_{<=k} = <Sigma>:", sorted(hist.items()))
print("max K:", maxK, " instances with >50 morphisms:", big, " (level,orbit) pairs with <Delta> strictly bigger than Delta+ids:", nontriv_delta)
