# Check the description of composites iota_{s0,s1,c} ... iota_{s_{n-1},s_n,c} given in the report (Section 6).
import itertools, random
N=7; ATOMS=range(N)
M=[(a,b) for a in ATOMS for b in ATOMS if a!=b]
BOT='BOT'
def run(path,c,m):
    # path = [s0,...,sn], consecutive distinct; m in X_{s0} minus generic part avoiding c
    for t in path[1:]:
        if t not in m and c not in m: return BOT   # m generic in X_t and avoids c
    return m
def predicted(path,c,m):
    s0,s1=path[0],path[1]
    if c in m: return m
    if set(m)=={s0,s1} and all(s in (s0,s1) for s in path): return m
    return BOT
ok=True
random.seed(1)
for n in range(1,6):
    for _ in range(4000):
        path=[random.choice(ATOMS)]
        while len(path)<n+1:
            t=random.choice(ATOMS)
            if t!=path[-1]: path.append(t)
        c=random.choice(ATOMS)
        for m in M:
            if path[0] in m or c in m:          # m not in the generic part of X_{s0} avoiding c
                if run(path,c,m)!=predicted(path,c,m): ok=False; print('MISMATCH',path,c,m)
print('description of the iota composites confirmed:',ok)
