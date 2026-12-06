"""
Sanity checks (finite models of equality atoms) for the referee report on
Definition 2 (pump), Remark 3, the four footnote remarks and Claim 4.

X = {0,1} x (tuples of atoms of length <= 2, repetitions allowed); supp(X) = {}.
A finitely supported f : X -> X with support inside A is given by a table
"A-pattern of the argument -> pattern of the value".
"""
import itertools, random, sys

def pattern(elem, A):
    tag, t = elem
    vs, out = [], []
    for a in t:
        if a in A:
            out.append(('c', a))
        else:
            if a not in vs:
                vs.append(a)
            out.append(('v', vs.index(a)))
    return (tag, tuple(out)), vs

def all_patterns(A):
    A = sorted(A)
    res = []
    for tag in (0, 1):
        res.append(((tag, ()), 0))
        for a in A:
            res.append(((tag, (('c', a),)), 0))
        res.append(((tag, (('v', 0),)), 1))
        for a in A:
            for b in A:
                res.append(((tag, (('c', a), ('c', b))), 0))
            res.append(((tag, (('c', a), ('v', 0))), 1))
            res.append(((tag, (('v', 0), ('c', a))), 1))
        res.append(((tag, (('v', 0), ('v', 0))), 1))
        res.append(((tag, (('v', 0), ('v', 1))), 2))
    return res

class Fn:
    def __init__(self, A, table):
        self.A = frozenset(A)
        self.table = table
    def __call__(self, elem):
        pat, vs = pattern(elem, self.A)
        tag2, out = self.table[pat]
        return (tag2, tuple(e[1] if e[0] == 'c' else vs[e[1]] for e in out))
    def rename(self, pi):
        r = lambda a: pi.get(a, a)
        ren = lambda tup: tuple(('c', r(e[1])) if e[0] == 'c' else e for e in tup)
        return Fn({r(a) for a in self.A},
                  {(tag, ren(tp)): (tag2, ren(out)) for (tag, tp), (tag2, out) in self.table.items()})

def random_fn(A, rng, p_id_generic=0.85, p_id_other=0.45):
    table = {}
    for pat, k in all_patterns(A):
        tag, tp = pat
        has_const = any(e[0] == 'c' for e in tp)
        if rng.random() < (p_id_other if has_const else p_id_generic):
            table[pat] = (tag, tp)
            continue
        choices = [('c', a) for a in sorted(A)] + [('v', i) for i in range(k)]
        L = rng.choice([0, 1, 2]) if choices else 0
        table[pat] = (rng.choice([0, 1]), tuple(rng.choice(choices) for _ in range(L)))
    return Fn(A, table)

def universe(N):
    X = []
    for tag in (0, 1):
        X.append((tag, ()))
        for a in range(N):
            X.append((tag, (a,)))
        for a in range(N):
            for b in range(N):
                X.append((tag, (a, b)))
    return X

def act(elem, pi):
    tag, t = elem
    return (tag, tuple(pi.get(a, a) for a in t))

def esupp(elem):
    return frozenset(elem[1])

def explicit(f, X):
    return {x: f(x) for x in X}

def compose(F, G):
    return {x: G[F[x]] for x in F}

def supp_explicit(F, B, c):
    """least support of the explicit function F, knowing that B supports it and c is fresh"""
    res = set()
    for b in B:
        tau = {b: c, c: b}
        if any(F[act(x, tau)] != act(F[x], tau) for x in F):
            res.add(b)
    return frozenset(res)

def orbit(x, S, X):
    p = pattern(x, S)[0]
    return [y for y in X if pattern(y, S)[0] == p]

def generic(x, S, T, X):
    return [y for y in orbit(x, S, X) if not ((esupp(y) - S) & T)]

def pump_def2(F, T, x, S, X):
    """Definition 2 verbatim; returns (is_pump, cond1, loss, trap)"""
    G = generic(x, S, T, X)
    assert G, "generic set empty in the finite model: enlarge N"
    cond1 = all(F[y] == y for y in G) and F[x] != x
    loss = not ((esupp(x) - S) <= esupp(F[x]))
    G2 = generic(F[x], S, T, X)
    assert G2
    trap = all(F[y] == y for y in G2)
    return (cond1 and (loss or trap), cond1, loss, trap)

def main(seed, trials, N=13, Nbig=26):
    rng = random.Random(seed)
    X = universe(N)
    Xbig = universe(Nbig)
    S_pool = [0, 1, 2, 3, 4]
    x_atoms = [0, 1, 2, 3, 4, 5, 6]
    xs = [x for x in universe(7)]
    stats = dict(fns=0, triples=0, pumps=0, loss_only=0, trap_only=0, both=0,
                 cond1_nopump=0, claim4=0, some_all=0, rem4=0, norm=0)
    for _ in range(trials):
        A = frozenset(rng.sample([0, 1, 2], rng.choice([1, 2, 2, 3])))
        f = random_fn(A, rng)
        F = explicit(f, X)
        T = supp_explicit(F, A, N - 1)          # supp(f); atom N-1 is fresh
        stats['fns'] += 1
        for r in range(len(S_pool) + 1):
            for S in map(frozenset, itertools.combinations(S_pool, r)):
                # translate f' = f^rho, rho in Aut_S, moving A \ S to fresh atoms 7,8,9
                fresh = [7, 8, 9]
                rho = {}
                for a in sorted(A - S):
                    b = fresh.pop()
                    rho[a] = b; rho[b] = a
                Fp = explicit(f.rename(rho), X)
                for x in xs:
                    stats['triples'] += 1
                    is_pump, cond1, loss, trap = pump_def2(F, T, x, S, X)
                    # (1) footnote remark 3: "some iff all", also for larger T
                    for Tbig in (T, T | {3}, T | {3, 5}):
                        for base in (x, F[x]):
                            G = generic(base, S, Tbig, X)
                            fixed = [F[y] == y for y in G]
                            assert all(fixed) or not any(fixed), ("some/all fails", f.table, x, S, Tbig)
                            stats['some_all'] += 1
                    # (2) translate form of Definition 2
                    c1p = (Fp[x] == x) and (F[x] != x)
                    trapp = (Fp[F[x]] == F[x])
                    assert c1p == cond1, ("cond1 translate form", f.table, x, S)
                    assert trapp == trap, ("trap translate form", f.table, x, S)
                    # (3) Remark 3, second bullet: S -> S cap supp(f)
                    if is_pump:
                        stats['pumps'] += 1
                        stats['both' if (loss and trap) else ('loss_only' if loss else 'trap_only')] += 1
                        S0 = S & T
                        assert pump_def2(F, T, x, S0, X)[0], ("normalisation fails", f.table, x, S)
                        stats['norm'] += 1
                    elif cond1:
                        stats['cond1_nopump'] += 1
                    # (4) footnote remark 4 (sharp form): generic part over S' inside generic part over S
                    #     iff supp(x) cap (S' \ S) cap T = empty
                    if rng.random() < 0.02:
                        for extra in ([3], [0], [5], [0, 5], [1, 3]):
                            Sp = S | frozenset(extra)
                            Tt = frozenset(rng.sample(range(7), 3))
                            small = set(generic(x, Sp, Tt, X)); big = set(generic(x, S, Tt, X))
                            crit = not (esupp(x) & (Sp - S) & Tt)
                            assert (small <= big) == crit, ("remark 4", x, S, Sp, Tt)
                            if not crit:
                                assert not (small & big)
                            stats['rem4'] += 1
                    # (5) Claim 4 on a sample of pumps
                    if is_pump and rng.random() < 0.03:
                        n = 3
                        mov = sorted((A | esupp(x)) - S)
                        nxt = 10
                        pis = [dict()]
                        for i in range(1, n):
                            pi = {}
                            for a in mov:
                                pi[a] = nxt; pi[nxt] = a; nxt += 1
                            pis.append(pi)
                        assert nxt < Nbig - 3
                        fis = [explicit(f.rename(pi), Xbig) for pi in pis]
                        xi = [act(x, pi) for pi in pis]
                        Fc = fis[0]
                        for g in fis[1:]:
                            Fc = compose(Fc, g)
                        B = set()
                        for pi in pis:
                            B |= {pi.get(a, a) for a in A}
                        sF = supp_explicit(Fc, B, Nbig - 1)
                        for i in range(n):
                            assert Fc[xi[i]] != xi[i], ("x_i fixed by composite", f.table, x, S)
                            assert (esupp(xi[i]) - S) & sF, ("support misses supp_S(x_i)", f.table, x, S)
                        assert len(sF) >= n
                        # composite is generically the identity on [x]_S
                        G = generic(x, S, sF, Xbig)
                        assert G and all(Fc[y] == y for y in G), ("composite not generically id", f.table, x, S)
                        stats['claim4'] += 1
    return stats

if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    print(main(seed, trials))
