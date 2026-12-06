# Example F (rank 0, two named objects in one orbit) and Examples A, G: which permutation of X^* is f^*?
import itertools
N = 5
ATOMS = list(range(N))
PERMS = list(itertools.permutations(ATOMS))
def act(p, x):
    if isinstance(x, int): return p[x]
    if isinstance(x, tuple): return tuple(act(p, y) for y in x)
    if isinstance(x, frozenset): return frozenset(act(p, y) for y in x)
    return x
def key(x):
    if isinstance(x, int): return (0, x)
    if isinstance(x, str): return (1, x)
    if isinstance(x, tuple): return (2, tuple(key(y) for y in x))
    return (3, tuple(sorted(key(y) for y in x)))
def canon(X, x, a):
    return min(key((act(p, X), act(p, x), act(p, a))) for p in PERMS)
c, e = 0, 1
F  = frozenset([((c, e), c), ((c, e), e)])
F2 = frozenset([((e, c), c), ((e, c), e)])
u = canon(F, ((c, e), c), ()); v = canon(F, ((c, e), e), ())
print("F* has 2 elements:", u != v, "; F'* == F*:", {canon(F2, y, ()) for y in F2} == {u, v})
fin    = {((c, e), c): ((e, c), e), ((c, e), e): ((e, c), c)}
fin_id = {((c, e), c): ((e, c), c), ((c, e), e): ((e, c), e)}
for name, f in [("fin (x -> x^{a->b})", fin), ("fin_id (identity on second components)", fin_id)]:
    star = {canon(F, x, ()): canon(F2, y, ()) for x, y in f.items()}
    print(name, ": f^* is identity:", all(k == w for k, w in star.items()),
          "; is transposition:", star.get(u) == v and star.get(v) == u)
# Example A: swap on P = {()} x A^(2)
P = frozenset(((), (a, b)) for a in ATOMS for b in ATOMS if a != b)
x = ((), (2, 3))
p1 = canon(P, x, (2, 3)); p2 = canon(P, x, (3, 2))
print("P* has 2 elements:", p1 != p2)
sw = lambda z: ((), (z[1][1], z[1][0]))
print("swap^*: p1 -> p2:", canon(P, sw(x), (2, 3)) == p2, "; p2 -> p1:", canon(P, sw(x), (3, 2)) == p1)
U = frozenset(((), frozenset(z[1])) for z in P)
un = lambda z: ((), frozenset(z[1]))
print("unorder^*: both elements of P* go to the same element of U*:", canon(U, un(x), (2, 3)) == canon(U, un(x), (3, 2)))
# Example G: flip on D = {()} x (A x {L,R}) away from c
D = frozenset(((), (a, s)) for a in ATOMS for s in "LR")
dL = canon(D, ((), (2, 'L')), (2,)); dR = canon(D, ((), (2, 'R')), (2,))
print("D* has 2 elements:", dL != dR, "; flip^* exchanges them:", canon(D, ((), (2, 'R')), (2,)) == dR and dL != dR)
