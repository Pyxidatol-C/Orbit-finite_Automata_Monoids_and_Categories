# Finite sanity checks for Section 6 (Delta', exit sets) on thin-groupoid examples.
# Atoms = range(m). All definitions used here are syntactic (relative supports), so a finite
# atom set is a faithful model for the pointwise identities being tested.
import itertools, random

m = 9
A = list(range(m))
BOT = 'bot'

# ---------- Example A: Z_a = (A \ {a}) + {star};  f_{a,b} = phi_a ; phi_b^{-1}, phi_a(star) = a
def ZA(a): return [x for x in A if x != a] + ['star']
def phiA(a, z): return a if z == 'star' else z
def phiA_inv(a, w): return 'star' if w == a else w
def fA(a, b): return {z: phiA_inv(b, phiA(a, z)) for z in ZA(a)}
def suppA(z): return set() if z == 'star' else {z}
def genA(a, c):  # underline{Z_a}_c : rank 1 = |supp_X(x)|, fresh for c
    return {z for z in ZA(a) if len(suppA(z) - {a}) == 1 and not (suppA(z) - {a}) & {c}}

def quot(f, dom_obj_gen, cod_obj_gen, dom):
    """f_c : (X \ gen_c(X)) + bot -> (Y \ gen_c(Y)) + bot"""
    g = {BOT: BOT}
    for x in dom:
        if x in dom_obj_gen: continue
        y = f[x]
        g[x] = BOT if y in cod_obj_gen else y
    return g

def comp(f, g): return {x: g[f[x]] for x in f}

# non-functoriality: (f_{b,a})_c (f_{a,b})_c  vs  (f_{b,a} f_{a,b})_c  with a,b,c distinct
a, b, c = 0, 1, 2
fba, fab = fA(b, a), fA(a, b)
lhs = comp(quot(fba, genA(b, c), genA(a, c), ZA(b)), quot(fab, genA(a, c), genA(b, c), ZA(a)))
rhs = quot(comp(fba, fab), genA(b, c), genA(b, c), ZA(b))
print("Example A: f_{b,a} f_{a,b} is identity:", comp(fba, fab) == {z: z for z in ZA(b)})
print("Example A: (f_ba)_c (f_ab)_c =", lhs)
print("Example A: (f_ba f_ab)_c     =", rhs)
print("Example A: functorial for c not the target name?", lhs == rhs)
# with c = target name b it is functorial:
c2 = b
lhs2 = comp(quot(fba, genA(b, c2), genA(a, c2), ZA(b)), quot(fab, genA(a, c2), genA(b, c2), ZA(a)))
rhs2 = quot(comp(fba, fab), genA(b, c2), genA(b, c2), ZA(b))
print("Example A: functorial for c = target name?", lhs2 == rhs2, lhs2)

# ---------- Example B: rank 2.  W = A^(2);  Z_a = (A\{a})^(2) + {L,R} x (A\{a})
def ZB(a):
    return [(x, y) for x in A for y in A if x != y and a not in (x, y)] + \
           [('L', y) for y in A if y != a] + [('R', x) for x in A if x != a]
def phiB(a, z):
    if z[0] == 'L': return (a, z[1])
    if z[0] == 'R': return (z[1], a)
    return z
def phiB_inv(a, w):
    x, y = w
    if x == a: return ('L', y)
    if y == a: return ('R', x)
    return w
def fB(a, b): return {z: phiB_inv(b, phiB(a, z)) for z in ZB(a)}
def suppB(z): return {t for t in z if isinstance(t, int)}
def genB(a, c):
    return {z for z in ZB(a) if len(suppB(z) - {a}) == 2 and not (suppB(z) - {a}) & {c}}
def rename(z, a, c):   # z^{a -> c}: transposition (a c) (fixes atoms outside {a,c})
    t = {a: c, c: a}
    return tuple(t.get(u, u) for u in z)

# measure profile of Z_a \ underline{Z_a}_c over S = {a, c}
a, c = 0, 1
rest = [z for z in ZB(a) if z not in genB(a, c)]
prof = {}
for z in rest:
    prof.setdefault(len(suppB(z) - {a, c}), []).append(z)
print("Example B: ranks (over supp(X) u supp(c)) occurring in X \\ gen_c(X):", sorted(prof))
# count {a,c}-orbits of rank 1: orbit type = pattern with atoms outside {a,c} replaced by '*'
types = {tuple(u if (not isinstance(u, int) or u in (a, c)) else '*' for u in z) for z in prof[1]}
print("Example B: rank-1 {a,c}-orbit types:", sorted(map(str, types)), "-> degree", len(types))

# Claim 18 check on generators and the first-exit decomposition on random paths
random.seed(1)
max_exit_times = 0
for trial in range(3000):
    n = random.randint(0, 7)
    path = [random.choice(A)]
    for _ in range(n):
        path.append(random.choice([x for x in A if x != path[-1]]))
    c = path[-1]
    fs = [fB(path[i], path[i + 1]) for i in range(n)]
    X0 = ZB(path[0])
    # F = f_1 ... f_n and prefixes
    pref = [{z: z for z in X0}]
    for f in fs: pref.append(comp(pref[-1], f))
    F = pref[-1]
    # g_i = f_{1,c} ... f_{i,c}
    dom0 = [z for z in X0 if z not in genB(path[0], c)]
    g = [{**{z: z for z in dom0}, BOT: BOT}]
    for i, f in enumerate(fs):
        q = quot(f, genB(path[i], c), genB(path[i + 1], c), ZB(path[i]))
        g.append(comp(g[-1], q))
    # generic part: F(x) = x^{a_0 -> c}
    for x in genB(path[0], c):
        assert F[x] == rename(x, path[0], c), ("generic", path, x)
    E = [{x for x in dom0 if g[i][x] == BOT} for i in range(n + 1)]
    for i in range(n): assert E[i] <= E[i + 1]
    times = set()
    for x in dom0:
        js = [j for j in range(1, n + 1) if x in E[j] and x not in E[j - 1]]
        if js:
            j = js[0]; times.add(j)
            y = fs[j - 1][g[j - 1][x]]
            assert y in genB(path[j], c)
            assert F[x] == rename(y, path[j], c), ("exit", path, x, j)
            assert F[x] in genB(path[n], path[j])      # lands in underline{X_n}_{a_j}
        else:
            assert g[n][x] == F[x] and F[x] not in genB(path[n], c), ("stay", path, x)
    # g_n = F_c when c = a_n
    assert g[n] == quot(F, genB(path[0], c), genB(path[n], c), X0)
    max_exit_times = max(max_exit_times, len(times))
print("Example B: first-exit decomposition verified on 3000 random paths; max #distinct exit times:", max_exit_times)
