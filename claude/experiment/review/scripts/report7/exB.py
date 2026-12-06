# Sanity check of the construction in the proof of Claim 20 on a hand-made example ("Example B").
# Atoms: 0..N-1.  Ambient equivariant set M = {P(a,b): a != b} + {Q(a)} + {Qp(a)} + {W(a)}.
# Objects X_s = {s} x M (support {s}); generic points of X_s: P(a,b) with a,b != s  (rank 2).
import itertools
N = 11
ATOMS = list(range(N))
M = [('P',a,b) for a in ATOMS for b in ATOMS if a!=b] + [(k,a) for k in ('Q','Qp','W') for a in ATOMS]
BOT = ('BOT',)

def supp(m): return set(m[1:])
def act(m, p):  # p: dict atom->atom (permutation), right action m^p
    return (m[0],) + tuple(p.get(a,a) for a in m[1:])
def swap(a,b): return {a:b, b:a}

def u(s,t,e):
    def f(m):
        k = m[0]
        if k=='Q':  return ('P',e,s) if m[1]==e else m
        if k in ('Qp','W'): return ('P',m[1],s) if m[1]!=s else m
        return m
    return f
def v(t,s,e):
    def f(m):
        if m[0]=='P' and m[2]==s:
            return ('Qp',e) if m[1]==e else ('W',m[1])
        return m
    return f
def comp(*fs):
    def f(m):
        for g in fs: m = g(m)
        return m
    return f
def conj(f, p):   # f^p : m^p -> (m f)^p ; p an involution here
    return lambda m: act(f(act(m,p)), p)

def generic(m, base, avoid=()):   # m in generic part of X_base avoiding 'avoid'
    return m[0]=='P' and base not in supp(m) and not (supp(m) & set(avoid))

def fn_supp(f, fresh):
    # atoms a such that swapping a with a fresh atom changes f
    out=set()
    for a in ATOMS:
        if a==fresh: continue
        p=swap(a,fresh)
        if any(act(f(act(m,p)),p)!=f(m) for m in M): out.add(a)
    return out

def generic_set(x, S, T):
    # underline{[x]_S}_T : relatives x^sigma (sigma fixes S) with supp(x^sigma)\S disjoint from T
    free = sorted(supp(x)-set(S))
    targets = [a for a in ATOMS if a not in S and a not in T]
    res=set()
    for img in itertools.permutations(targets, len(free)):
        res.add(act(x, dict(zip(free,img))))
    return res

def is_pump(f, sf, x, S, verbose=''):
    g1 = generic_set(x,S,sf)
    c1 = all(f(w)==w for w in g1) and f(x)!=x
    loss = not ((supp(x)-set(S)) <= supp(f(x)))
    g2 = generic_set(f(x),S,sf)
    trap = all(f(w)==w for w in g2)
    print(f'  {verbose}: |gen set|={len(g1)}, generic-identity & moved: {c1}; loss: {loss}; trap: {trap}  => pump: {c1 and (loss or trap)}')
    return c1 and (loss or trap)

s,t,e,c,e1,e2 = 0,1,2,3,4,5      # e1 = pi(e), e2 = zeta(e1); atoms 6.. are spare
FRESH = N-1
f1 = u(s,t,e); f2 = v(t,s,e)
F = comp(f1,f2)
print('supp f1, f2, F:', fn_supp(f1,FRESH), fn_supp(f2,FRESH), fn_supp(F,FRESH))

# --- quotient composite F_c on (X_s minus generic part avoiding c) + BOT
def Fc(m):
    if m==BOT: return BOT
    assert not generic(m,s,[c])
    m1 = f1(m)
    if generic(m1,t,[c]): return BOT
    m2 = f2(m1)
    if generic(m2,s,[c]): return BOT
    return m2
x = ('Q',e); S = {s,c}
suppFp = {s,t,e,c}     # an upper bound for supp(F') (contains supp of f1,f2, X_t, c)
print('x F_c =', Fc(x), '; x f1 =', f1(x), 'generic in X_t avoiding c:', generic(f1(x),t,[c]))
g = generic_set(x,S,suppFp)
print('Delta\'-pump condition 1 (relatives of x over S fresh for supp F\' fixed by F_c):', all(Fc(w)==w for w in g), len(g))

print('Direct triple (F, x, S) in <Delta>:')
print('  xF =', F(x))
is_pump(F, fn_supp(F,FRESH)|{s}, x, S, 'direct')

# --- the construction of the proof: i = 1, n = 2
pi = swap(e,e1)
C = {s,c,e,t}
y = f1(x)
xpi = act(x,pi)
print('x^pi F =', F(xpi), ' (should be x^pi =', xpi, ')')
z = f1(xpi)
print('z =', z, ' generic avoiding c in X_t?', generic(z,t,[c]))
Fpi = conj(F,pi)
lam = comp(f2, Fpi, f1)          # (f_{i+1}..f_n) (f_1..f_n)^pi (f_1..f_i), an endo of X_t
print('z lambda =', lam(z), '; y^pi =', act(y,pi), '; in generic part of X_t avoiding c:', generic(lam(z),t,[c]))
Sp = S | fn_supp(f1,FRESH) | {t}
sl = fn_supp(lam,FRESH) | {t}
print("S' =", Sp, ' supp(lambda) =', sl)
zeta = swap(e1,e2)
zz = act(z,zeta)
print('z^zeta =', zz, ' z^zeta lambda =', lam(zz))
print("Proof's triple (lambda, z, S') in <Delta>:")
is_pump(lam, sl, z, Sp, "proof's triple")
# Claim 16 for lambda on all generic points of X_t
print('lambda fixes all generic points of X_t:', all(lam(m)==m for m in M if generic(m,t)))
# Claim 18 for h = (f2)^pi f1 : X_t^pi = X_t -> X_t at y^pi
h = comp(conj(f2,pi), f1)
print('h(y^pi) =', h(act(y,pi)))
