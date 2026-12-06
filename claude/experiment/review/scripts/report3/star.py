# Finite-universe sanity checks for Section 4 (Claims 9-12, named objects, Lemma B).
# Atoms are 0..N-1; Sym(N) stands in for Aut(A).  This is only a sanity check of my reading of the
# definitions on small examples; supports are kept small relative to N so that "fresh atoms" exist.
import itertools, sys
from math import factorial

N = 7
ATOMS = list(range(N))
PERMS = list(itertools.permutations(ATOMS))

def act(p, x):
    if isinstance(x, int):
        return p[x]
    if isinstance(x, tuple):
        return tuple(act(p, y) for y in x)
    if isinstance(x, frozenset):
        return frozenset(act(p, y) for y in x)
    if isinstance(x, str):
        return x
    raise TypeError(type(x))

def atoms_of(x):
    if isinstance(x, int):
        return {x}
    if isinstance(x, str):
        return set()
    s = set()
    for y in x:
        s |= atoms_of(y)
    return s

def key(x):
    if isinstance(x, int):
        return (0, x)
    if isinstance(x, str):
        return (1, x)
    if isinstance(x, tuple):
        return (2, tuple(key(y) for y in x))
    if isinstance(x, frozenset):
        return (3, tuple(sorted(key(y) for y in x)))
    raise TypeError(type(x))

def transp(a, b):
    p = list(ATOMS)
    p[a], p[b] = p[b], p[a]
    return tuple(p)

def supp_set(X):
    """least support of a (truncated) set, by the 'cofinitely many transpositions move it' criterion"""
    out = set()
    for a in ATOMS:
        moved = sum(1 for b in ATOMS if b != a and act(transp(a, b), X) != X)
        if moved > (N - 1) / 2:
            out.add(a)
    return out

class Obj:
    def __init__(self, elems, label=""):
        self.X = frozenset(elems)
        self.label = label
        self.supp = supp_set(self.X)
        self.stab = [p for p in PERMS if act(p, self.X) == self.X]
        self.dim = max(len(atoms_of(x) - self.supp) for x in self.X)
    def rsupp(self, x):
        return atoms_of(x) - self.supp
    def generic(self, T=()):
        T = set(T)
        return [x for x in self.X if len(self.rsupp(x)) == self.dim and not (self.rsupp(x) & T)]
    def orbits(self, S):
        """S-orbits of the object, S a superset of supp"""
        S = set(S)
        G = [p for p in PERMS if all(p[a] == a for a in S)]
        seen, orbs = set(), []
        for x in self.X:
            if x in seen:
                continue
            o = frozenset(act(p, x) for p in G)
            assert o <= self.X, "S does not support X"
            seen |= o
            orbs.append(o)
        return orbs
    def mu(self, S=None):
        S = set(self.supp) if S is None else set(S)
        orbs = self.orbits(S)
        dims = [len(atoms_of(next(iter(o))) - S) for o in orbs]
        r = max(dims)
        return (r, dims.count(r))
    def strong(self):
        return all(all(p[a] == a for a in self.supp) for p in self.stab)
    def canon(self, x, a):
        """canonical representative of [(X, x, a)] among triples with first component X"""
        return min(key((act(p, x), act(p, a))) for p in self.stab)
    def star(self):
        out = set()
        for x in self.generic():
            for a in itertools.permutations(sorted(self.rsupp(x))):
                out.add(self.canon(x, a))
        return out

def mu_of_set(elems, S):
    elems = frozenset(elems)
    S = set(S)
    G = [p for p in PERMS if all(p[a] == a for a in S)]
    seen, dims = set(), []
    for x in elems:
        if x in seen:
            continue
        o = frozenset(act(p, x) for p in G)
        assert o <= elems
        seen |= o
        dims.append(len(atoms_of(x) - S))
    r = max(dims)
    return (r, dims.count(r))

class Mor:
    def __init__(self, X, f, Y, label=""):
        self.X, self.Y, self.label = X, Y, label
        self.f = dict(f)
        assert set(self.f) == set(X.X), "not total"
        assert set(self.f.values()) <= set(Y.X), "not into Y"
        self.graph = frozenset(self.f.items())
        self.supp = supp_set(self.graph) | Y.supp
        assert X.supp <= self.supp
    def image(self):
        return frozenset(self.f.values())
    def is_top(self, mu):
        return self.X.mu() == mu and self.Y.mu() == mu and mu_of_set(self.image(), self.supp) == mu
    def star(self, T=None, report=None):
        """the relation f^* as a set of pairs, computed from ALL x generic and fresh for T (default supp f)"""
        T = self.supp if T is None else set(T)
        rel = set()
        ok_lists = True
        for x in self.X.generic(T):
            y = self.f[x]
            for a in itertools.permutations(sorted(self.X.rsupp(x))):
                if set(a) != self.Y.rsupp(y) or len(self.Y.rsupp(y)) != self.Y.dim:
                    ok_lists = False
                    rel.add((self.X.canon(x, a), ('BAD', key((y, a)))))
                else:
                    rel.add((self.X.canon(x, a), self.Y.canon(y, a)))
        if report is not None:
            report['lists'] = ok_lists
        return rel
    def then(self, other):
        assert self.Y.X == other.X.X
        return Mor(self.X, {x: other.f[y] for x, y in self.f.items()}, other.Y, self.label + ";" + other.label)

def check_star(m, verbose=True):
    rep = {}
    rel = m.star(report=rep)
    dom = {u for u, _ in rel}
    cod = {v for _, v in rel}
    functional = len(dom) == len(rel)
    total = dom == m.X.star()
    onto = cod == m.Y.star()
    if verbose:
        print(f"  {m.label}: supp={sorted(m.supp)} |X*|={len(m.X.star())} |Y*|={len(m.Y.star())} "
              f"a-lists-supp_Y(xf)={rep['lists']} functional={functional} total={total} onto={onto}")
    return rel, (rep['lists'] and functional and total and onto)

def compose_rel(r1, r2):
    d2 = dict(r2)
    return {(u, d2[v]) for u, v in r1}

# ---------------------------------------------------------------- example objects
def pairs(excl=()):
    return [(a, b) for a in ATOMS for b in ATOMS if a != b and a not in excl and b not in excl]

def named(name, base):
    return [(tuple(name), x) for x in base]

c, e, g = 0, 1, 2

P = Obj(named((), pairs()), "P={()}xA^(2)")
U = Obj(named((), [frozenset(p) for p in pairs()]), "U={()}x(A choose 2)")
def Q(c):  # {(c)} x ((A\{c})^(2) + {c})
    return Obj(named((c,), pairs(excl=(c,)) + [c]), f"Q_{c}")
Qc, Qe, Qg = Q(c), Q(e), Q(g)
D = Obj(named((), [(a, s) for a in ATOMS for s in "LR"]), "D={()}x(Ax{L,R})")
Fce = Obj(named((c, e), [c, e]), "F={(c,e)}x{c,e}")
Fec = Obj(named((e, c), [c, e]), "F'={(e,c)}x{c,e}")
W = Obj(named((c,), [a for a in ATOMS if a != c]), "W={(c)}x(A\\{c})")

print("== named objects: support, measure, strongness ==")
for O in [P, U, Qc, Qe, D, Fce, Fec, W]:
    print(f"  {O.label}: supp={sorted(O.supp)} mu={O.mu()} strong={O.strong()} |X*|={len(O.star())}")
    assert O.strong()

# measure independent of S (spot check) and Claim 10
print("== Definition 6 / Claim 10 spot checks ==")
for O in [P, U, Qc, D, W]:
    for T in [set(), {3}, {3, 4}, {c, 3}]:
        S = O.supp | T
        assert O.mu(S) == O.mu(), (O.label, T)
        gen = O.generic(T)
        assert mu_of_set(gen, S) == O.mu(), (O.label, T)
        # generic(T) is exactly the union of the top-rank (supp(X) u T)-orbits
        top = set().union(*[o for o in O.orbits(S) if len(atoms_of(next(iter(o))) - S) == O.dim])
        assert set(gen) == top, (O.label, T)
print("  ok")

# ---------------------------------------------------------------- example morphisms
nm = lambda name, x: (tuple(name), x)
f_un = Mor(P, {x: nm((), frozenset(x[1])) for x in P.X}, U, "unorder:P->U")
swap = Mor(P, {x: nm((), (x[1][1], x[1][0])) for x in P.X}, P, "swap:P->P")
swap_c = Mor(P, {x: (nm((), (x[1][1], x[1][0])) if c not in x[1] else x) for x in P.X}, P, "swap_except_c:P->P")
def into_Q(c, Qc, twist=False, label=""):
    f = {}
    for x in P.X:
        a, b = x[1]
        if c in (a, b):
            f[x] = nm((c,), c)
        else:
            f[x] = nm((c,), (b, a) if twist else (a, b))
    return Mor(P, f, Qc, label)
g_c = into_Q(c, Qc, False, "g_c:P->Q_c")
g_c_tw = into_Q(c, Qc, True, "g_c_twisted:P->Q_c")
def QtoQ(c, e, Qc, Qe, twist=False, label=""):
    f = {}
    for x in Qc.X:
        v = x[1]
        if v == c:
            f[x] = nm((e,), e)
        else:
            a, b = v
            a2 = c if a == e else a
            b2 = c if b == e else b
            if e in (a, b):
                f[x] = nm((e,), (a2, b2))
            else:
                f[x] = nm((e,), (b, a) if twist else (a, b))
    return Mor(Qc, f, Qe, label)
h_ce = QtoQ(c, e, Qc, Qe, False, "h_ce:Q_c->Q_e")
h_ce_tw = QtoQ(c, e, Qc, Qe, True, "h_ce_twisted:Q_c->Q_e")
h_eg = QtoQ(e, g, Qe, Qg, False, "h_eg:Q_e->Q_g")
h_eg_tw = QtoQ(e, g, Qe, Qg, True, "h_eg_twisted:Q_e->Q_g")
h_ec = QtoQ(e, c, Qe, Qc, False, "h_ec:Q_e->Q_c")
# Q_c -> P needs the special point to go somewhere with support in {c}+...; send it to (c, e) (support {c,e})
back = Mor(Qc, {x: (nm((), x[1]) if x[1] != c else nm((), (c, e))) for x in Qc.X}, P, "back:Q_c->P")
# degree 2, rank 1: swap the two copies except at c
flip_c = Mor(D, {x: (nm((), (x[1][0], 'R' if x[1][1] == 'L' else 'L')) if x[1][0] != c else x) for x in D.X}, D, "flip_except_c:D->D")
# rank 0
fin = Mor(Fce, {nm((c, e), c): nm((e, c), e), nm((c, e), e): nm((e, c), c)}, Fec, "fin:F->F'")
fin_id = Mor(Fce, {nm((c, e), c): nm((e, c), c), nm((c, e), e): nm((e, c), e)}, Fec, "fin_id:F->F'")

mors = [f_un, swap, swap_c, g_c, g_c_tw, h_ce, h_ce_tw, h_eg, h_eg_tw, h_ec, back, flip_c, fin, fin_id]
print("== top-ness of the examples ==")
for m in mors:
    mu = m.X.mu()
    print(f"  {m.label}: top={m.is_top(mu)} mu={mu}")
    assert m.is_top(mu)

print("== Claim 11: f^* is a well-defined surjection X^* -> Y^* ==")
stars = {}
for m in mors:
    rel, ok = check_star(m)
    assert ok, m.label
    stars[m.label] = rel

print("== Claim 9 + Claim 12: composites are top, (fg)^* = f^* g^* ==")
comps = [(swap_c, f_un), (swap, swap_c), (swap_c, swap_c), (swap_c, g_c), (g_c, h_ce), (g_c_tw, h_ce_tw),
         (h_ce, h_eg), (h_ce_tw, h_eg_tw), (h_ce, h_ec), (h_ce_tw, h_ec), (g_c, back), (back, swap_c),
         (h_ce, h_eg_tw), (flip_c, flip_c), (back, g_c)]
for m1, m2 in comps:
    m12 = m1.then(m2)
    mu = m1.X.mu()
    assert m12.is_top(mu), m12.label
    rel12, ok = check_star(m12, verbose=False)
    assert ok, m12.label
    lhs = compose_rel(stars[m1.label], stars[m2.label])
    print(f"  {m12.label}: top=True functorial={lhs == rel12} supp(fg)={sorted(m12.supp)} "
          f"subset-of-union={m12.supp <= (m1.supp | m2.supp)}")
    assert lhs == rel12
    assert m12.supp <= (m1.supp | m2.supp)

print("== identities ==")
for O in [P, U, Qc, D, Fce]:
    idm = Mor(O, {x: x for x in O.X}, O, "id")
    rel, ok = check_star(idm, verbose=False)
    assert ok and all(u == v for u, v in rel)
print("  ok")

print("== f^* computed from a LARGER fresh set T gives the same function ==")
for m in [swap_c, g_c_tw, h_ce_tw, back]:
    T = m.supp | {5}
    assert m.star(T=T) == stars[m.label]
print("  ok")

print("== freshness is needed: using all of X_emptyset can break single-valuedness or membership ==")
for m in [swap_c, g_c, h_ce_tw, back]:
    rep = {}
    rel = m.star(T=set(), report=rep)
    dom = {u for u, _ in rel}
    print(f"  {m.label}: with T=emptyset  a-lists-supp_Y(xf)={rep['lists']}  functional={len(dom) == len(rel)}")

print("== invariance (f^pi)^* = f^*: full-group canonical forms ==")
def full_canon(Xset, x, a):
    return min(key((act(p, Xset), act(p, x), act(p, a))) for p in PERMS)
def star_full(m, max_x=3):
    T = m.supp
    rel = set()
    xs = sorted(m.X.generic(T), key=key)
    # one representative per element of X^* suffices because f^* is a function (checked above)
    seen = set()
    for x in xs:
        for a in itertools.permutations(sorted(m.X.rsupp(x))):
            cx = m.X.canon(x, a)
            if cx in seen:
                continue
            seen.add(cx)
            rel.add((full_canon(m.X.X, x, a), full_canon(m.Y.X, m.f[x], a)))
    return rel
def act_mor(p, m):
    X2 = Obj(act(p, m.X.X)); Y2 = Obj(act(p, m.Y.X))
    return Mor(X2, {act(p, x): act(p, y) for x, y in m.f.items()}, Y2, m.label + "^pi")
pi = (3, 4, 0, 1, 2, 6, 5)
for m in [h_ce_tw, fin, fin_id]:
    r1 = star_full(m)
    r2 = star_full(act_mor(pi, m))
    print(f"  {m.label}: (f^pi)^* == f^* : {r1 == r2}  (|f^*|={len(r1)})")
    assert r1 == r2

print("== non-strong domain: f^* is not single-valued ==")
Xns = Obj([c, e], "{c,e}")
print(f"  X={Xns.label}: supp={sorted(Xns.supp)} strong={Xns.strong()} mu={Xns.mu()} |X*|={len(Xns.star())}")
bad = Mor(Xns, {c: nm((c, e), c), e: nm((c, e), e)}, Fce, "bad:{c,e}->F")
rel, ok = check_star(bad)
print("  claim-11 conclusion holds for the non-strong example:", ok)

print("== non-top: image leaves Y^* / not onto ==")
Dstar = Obj(named((), [(a, 'L') for a in ATOMS] + ['pt']), "{()}x(A+pt)")
const = Mor(P, {x: nm((), 'pt') for x in P.X}, Dstar, "const")
# need same measure for a meaningful test of 'lists'
A1 = Obj(named((), [(a, 'L') for a in ATOMS]), "{()}xA")
const1 = Mor(A1, {x: nm((), 'pt') for x in A1.X}, Dstar, "const:A->A+pt")
rep = {}
const1.star(report=rep)
print(f"  const:A->A+pt top={const1.is_top(A1.mu())} a-lists-supp_Y(xf)={rep['lists']}")
incl = Mor(A1, {x: x for x in A1.X}, D, "incl:A->A+A")
rel, ok = check_star(incl)
print(f"  incl:A->A+A top={incl.is_top(D.mu())} claim-11 conclusion={ok}")

print("== Lemma B: support of the named morphism equals supp(X -f-> Y); mu of {b} x W ==")
# un-named objects with non-trivial supports
X0 = frozenset([a for a in ATOMS if a != c])            # A \ {c}, support {c}
Y0 = frozenset([a for a in ATOMS if a not in (e,)])     # A \ {e}, support {e}
f0 = {a: (a if a != e else c) for a in X0}              # a |-> a, e |-> c
G0 = frozenset(f0.items())
s_f0 = supp_set(G0) | supp_set(Y0)
sX, sY = sorted(supp_set(X0)), sorted(supp_set(Y0))
for an in itertools.permutations(sX):
    for bn in itertools.permutations(sY):
        XX = Obj(named(an, X0)); YY = Obj(named(bn, Y0))
        F = Mor(XX, {nm(an, x): nm(bn, y) for x, y in f0.items()}, YY)
        assert F.supp == s_f0 and XX.supp == set(sX) and YY.supp == set(sY)
        assert XX.mu() == mu_of_set(X0, supp_set(X0))
print("  supp(named f) == supp(f):", sorted(s_f0))
# an object whose setwise stabiliser permutes its support: X1 = {c,e} u nothing ; named versions are in one orbit
X1 = frozenset([c, e])
n1 = Obj(named((c, e), X1)); n2 = Obj(named((e, c), X1))
print("  {(c,e)}x{c,e} and {(e,c)}x{c,e} in the same orbit:", any(act(p, n1.X) == n2.X for p in PERMS),
      "; strong:", n1.strong(), n2.strong())
print("ALL CHECKS PASSED")
