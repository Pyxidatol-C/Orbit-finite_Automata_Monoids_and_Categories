# Example C: a generically trivial but NOT pumpless Delta in which the triple built in the proof of Claim 20
# is not a pump, because the conclusion of Claim 16/18 fails for the auxiliary morphism h.
import itertools
N = 11
ATOMS = list(range(N))
M = [('P',a,b) for a in ATOMS for b in ATOMS if a!=b]
BOT=('BOT',)
def supp(m): return set(m[1:])
def act(m,p): return (m[0],)+tuple(p.get(a,a) for a in m[1:])
def swap(a,b): return {a:b,b:a}
def psi(s,t,e):   # X_s -> X_t : m -> m^(s t) if e not in supp(m), else m
    def f(m): return m if e in supp(m) else act(m,swap(s,t))
    return f
def comp(*fs):
    def f(m):
        for g in fs: m=g(m)
        return m
    return f
def conj(f,p): return lambda m: act(f(act(m,p)),p)
def generic(m,base,avoid=()): return base not in supp(m) and not (supp(m)&set(avoid))
def fn_supp(f,fresh):
    out=set()
    for a in ATOMS:
        if a==fresh: continue
        p=swap(a,fresh)
        if any(act(f(act(m,p)),p)!=f(m) for m in M): out.add(a)
    return out
def generic_set(x,S,T):
    free=sorted(supp(x)-set(S)); targets=[a for a in ATOMS if a not in S and a not in T]
    return {act(x,dict(zip(free,img))) for img in itertools.permutations(targets,len(free))}
def is_pump(f,sf,x,S,name):
    g1=generic_set(x,S,sf); c1=all(f(w)==w for w in g1) and f(x)!=x
    loss=not((supp(x)-set(S))<=supp(f(x)))
    trap=all(f(w)==w for w in generic_set(f(x),S,sf))
    print(f'  {name}: generic identity & moved: {c1}; loss: {loss}; trap: {trap} => pump: {c1 and (loss or trap)}')
s,t,e,c,e1=0,1,2,3,4; FRESH=N-1
f1=psi(s,t,e); f2=psi(t,s,e); F=comp(f1,f2)
print('F is the identity of X_s:', all(F(m)==m for m in M))
def Fc(m):
    m1=f1(m)
    if generic(m1,t,[c]): return BOT
    m2=f2(m1)
    if generic(m2,s,[c]): return BOT
    return m2
x=('P',e,s); S={s,c}
print('x F_c =',Fc(x),'; relatives fixed by F_c:', all(Fc(w)==w for w in generic_set(x,S,{s,t,e,c})))
pi=swap(e,e1); y=f1(x); z=f1(act(x,pi))
lam=comp(f2,conj(F,pi),f1)
print('y =',y,' z =',z,' z lambda =',lam(z),' lambda = id:', all(lam(m)==m for m in M))
h=comp(conj(f2,pi),f1)   # X_t -> X_t
yp=act(y,pi)
print('y^pi =',yp,'(generic in X_t:',generic(yp,t),')  h(y^pi) =',h(yp),' -> Claim 16 fails for h')
is_pump(h, fn_supp(h,FRESH)|{t}, yp, {t}, 'h with witness y^pi, S={t}')
