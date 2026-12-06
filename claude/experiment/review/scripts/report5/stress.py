"""
Stress test for Section 5 (Claims 15-18) on a small symbolic family.

Objects:  X_a = {a} x (A + {B1, B2, ...}),  a a tuple of distinct atoms (the name).
          supp(X_a) = set(a); dim = 1; generic points = (a, c) with c an atom not in a.
Morphisms X_a -> X_b are represented EXACTLY (infinite atom set, symbolic) as
          (a, b, E), E a finite exception table p -> v (p, v atoms or bottoms, v != p);
          every point p not in E is sent to "the same" p, i.e. (a, p) -> (b, p).
          Such a map satisfies (dagger): it is the renaming on atoms fresh for its support.
Least support of (a, b, E) = set(a) | set(b) | atoms occurring in E   (checked by hand).

In this family (dimension 1) Definition 2 specialises to:
   an endomorphism (a, a, E) is a pump  iff  E has a key that is an atom outside a
(the witness must be a generic point outside S, and then Loss is automatic).

For every Delta = union of orbits of the chosen generators we compute <Delta> up to
orbits by BFS (exact if it terminates within the caps) and check
   Claim 4 consistency: closed (orbit-finite)  ==>  no pump
   Claim 16:  no pump  ==> endomorphisms fix all generic points (tautological here)
   Claim 17:  every morphism has an opposite morphism in <Delta>
   Claim 18:  no pump  ==> every morphism (a, b, E) has no atom key outside a | b
"""
import itertools, sys, random


def enc(p):
    return (0, p) if isinstance(p, int) else (1, p)


def supp(m):
    a, b, E = m
    s = set(a) | set(b)
    for k, v in E:
        if isinstance(k, int):
            s.add(k)
        if isinstance(v, int):
            s.add(v)
    return s


def mk(a, b, d):
    E = tuple(sorted(((k, v) for k, v in d.items() if k != v),
                     key=lambda kv: (enc(kv[0]), enc(kv[1]))))
    return (tuple(a), tuple(b), E)


def ap(m, p):
    for k, v in m[2]:
        if k == p:
            return v
    return p


def compose(m, k):
    assert m[1] == k[0]
    keys = {x for x, _ in m[2]} | {x for x, _ in k[2]}
    return mk(m[0], k[1], {p: ap(k, ap(m, p)) for p in keys})


def rename(m, s):
    r = lambda p: s.get(p, p) if isinstance(p, int) else p
    return mk([r(x) for x in m[0]], [r(x) for x in m[1]],
              {r(k): r(v) for k, v in m[2]})


def canon(m):
    a, b, E = m
    lab = {}
    for x in a + b:
        if x not in lab:
            lab[x] = len(lab)
    rest = sorted(supp(m) - set(lab))
    n0 = len(lab)
    best = None
    for perm in itertools.permutations(range(len(rest))):
        s = dict(lab)
        for i, x in enumerate(rest):
            s[x] = n0 + perm[i]
        c = rename(m, s)
        key = (c[0], c[1], tuple((enc(k), enc(v)) for k, v in c[2]))
        if best is None or key < best[0]:
            best = (key, c)
    return best[1]


def instances(h, f):
    """all conjugates f^sigma whose domain is the codomain of h, up to Aut_{supp(h)}"""
    a0, hb = f[0], h[1]
    if len(a0) != len(hb):
        return
    base = dict(zip(a0, hb))
    others = sorted(supp(f) - set(a0))
    sh = sorted(supp(h) - set(hb))
    fresh0 = max(supp(h) | supp(f) | {0}) + 1

    def rec(i, used, s, nfresh):
        if i == len(others):
            yield rename(f, s)
            return
        x = others[i]
        for t in sh:
            if t not in used:
                s2 = dict(s)
                s2[x] = t
                yield from rec(i + 1, used | {t}, s2, nfresh)
        s2 = dict(s)
        s2[x] = fresh0 + nfresh
        yield from rec(i + 1, used, s2, nfresh + 1)

    yield from rec(0, frozenset(), base, 0)


def closure(gens, cap_supp=6, cap_orb=80, stop_on_pump=True):
    """BFS (FIFO).  Morphisms whose support exceeds cap_supp are not expanded
    (status becomes 'trunc' unless a pump is found); exact if status == 'ok'."""
    from collections import deque
    reps = {}
    queue = deque()
    truncated = False
    for g in gens:
        c = canon(g)
        if c not in reps:
            reps[c] = True
            queue.append(c)
            if stop_on_pump and is_pump(c):
                return list(reps), 'pump'
    gens_c = list(reps)
    while queue:
        h = queue.popleft()
        for f in gens_c:
            for fi in instances(h, f):
                hk = compose(h, fi)
                if len(supp(hk)) > cap_supp:
                    truncated = True
                    continue
                c = canon(hk)
                if c not in reps:
                    reps[c] = True
                    queue.append(c)
                    if stop_on_pump and is_pump(c):
                        return list(reps), 'pump'
                    if len(reps) > cap_orb:
                        return list(reps), 'orb'
    return list(reps), ('trunc' if truncated else 'ok')


def is_pump(m):
    a, b, E = m
    return a == b and any(isinstance(k, int) and k not in a for k, _ in E)


def claim18_ok(m):
    a, b, E = m
    return not any(isinstance(k, int) and k not in a and k not in b for k, _ in E)


def pattern(t):
    lab, out = {}, []
    for x in t:
        if x not in lab:
            lab[x] = len(lab)
        out.append(lab[x])
    return tuple(out)


def claim17_ok(reps):
    pats = {pattern(m[0] + m[1]) for m in reps}
    return all(m[0] == m[1] or pattern(m[1] + m[0]) in pats for m in reps)


def run(label, gen_sets, **caps):
    stats = dict(total=0, closed_pumpless=0, closed_pump=0, open_pump=0, open_nopump=0,
                 c17_fail=0, c18_fail=0, nontrivial=0)
    bad = []
    for gens in gen_sets:
        stats['total'] += 1
        reps, status = closure(gens, **caps)
        pump = any(is_pump(m) for m in reps)
        if status == 'ok':
            if pump:
                stats['closed_pump'] += 1          # would contradict Claim 4
                bad.append(('closed_pump', gens))
            else:
                stats['closed_pumpless'] += 1
                if not claim17_ok(reps):
                    stats['c17_fail'] += 1
                    bad.append(('c17', gens))
                if not all(claim18_ok(m) for m in reps):
                    stats['c18_fail'] += 1
                    bad.append(('c18', gens))
                # "nontrivial": some generator has an exception at a generic point of its domain
                if any(isinstance(k, int) and k not in g[0] for g in gens for k, _ in g[2]):
                    stats['nontrivial'] += 1
        else:
            if pump:
                stats['open_pump'] += 1
            else:
                stats['open_nopump'] += 1          # inconclusive (caps)
                bad.append(('open_nopump', gens))
            # Claim 17 does not need pumplessness, but reps is incomplete here
    print(label, stats, flush=True)
    for b in bad[:8]:
        print('   ', b, flush=True)
    return stats, bad


def all_gens(a, b, extras, bottoms):
    pts = sorted(set(a) | set(b) | set(extras)) + list(bottoms)
    for vals in itertools.product(pts, repeat=len(pts)):
        yield mk(a, b, dict(zip(pts, vals)))


if __name__ == '__main__':
    import sys
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'k1'):
        run('[no early exit] k=1, 0->1, extra {2}, bottoms {B}',
            ([g] for g in all_gens((0,), (1,), (2,), ('B',))), stop_on_pump=False, cap_supp=6, cap_orb=40)
        run('k=1, 0->1, extra {2}, bottoms {B}',
            ([g] for g in all_gens((0,), (1,), (2,), ('B',))))
        run('k=1, 0->1, extra {2}, bottoms {B,C}',
            ([g] for g in all_gens((0,), (1,), (2,), ('B', 'C'))))
        run('k=1, 0->1, extras {2,3}, bottoms {B}',
            ([g] for g in all_gens((0,), (1,), (2, 3), ('B',))))
        run('k=1, 0->0 (endo generator), extras {1,2}, bottoms {B}',
            ([g] for g in all_gens((0,), (0,), (1, 2), ('B',))))
        G1 = list(all_gens((0,), (1,), (2,), ('B',)))
        G2 = list(all_gens((0,), (0,), (1,), ('B',)))
        run('k=1, pairs (0->1 gen, 0->0 gen), all pairs',
            ([g, e] for g in G1 for e in G2))
    if which in ('all', 'k2'):
        for b in [(1, 0), (1, 2), (2, 0), (0, 2), (2, 1), (2, 3)]:
            ex = () if len(set((0, 1) + b)) == 4 else (max(b) + 1 if max(b) > 1 else 2,)
            run('k=2, (0,1)->%s, extra %s, bottoms {B}' % (b, ex),
                ([g] for g in all_gens((0, 1), b, ex, ('B',))), cap_supp=7, cap_orb=400)
