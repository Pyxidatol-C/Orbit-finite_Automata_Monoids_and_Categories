import sys
sys.path.insert(0, '.')
from stress import *

cases = [
 ((0, 1), (1, 2), ((0, 2), (1, 3), (2, 0), ('B', 1))),
 ((0, 1), (1, 2), ((0, 2), (1, 'B'), (2, 0), ('B', 3))),
 ((0, 1), (1, 2), ((0, 3), (2, 0), ('B', 2))),
 ((0, 1), (1, 2), ((0, 3), (1, 'B'), (2, 0), ('B', 1))),
 ((0, 1), (1, 2), ((0, 'B'), (2, 0), ('B', 3))),
 ((0, 1), (1, 2), ((0, 'B'), (1, 3), (2, 0), ('B', 2))),
 ((0, 1), (2, 0), ((1, 3), (2, 1), ('B', 2))),
 ((0, 1), (2, 0), ((1, 'B'), (2, 1), ('B', 3))),
 ((0, 1), (2, 0), ((0, 3), (1, 2), (2, 1), ('B', 0))),
 ((0, 1), (2, 0), ((0, 3), (1, 'B'), (2, 1), ('B', 2))),
 ((0, 1), (2, 0), ((0, 'B'), (1, 2), (2, 1), ('B', 3))),
 ((0, 1), (2, 0), ((0, 'B'), (1, 3), (2, 1), ('B', 0))),
]
for g in cases:
    g = mk(g[0], g[1], dict(g[2]))
    for cs, co in [(8, 3000), (9, 6000)]:
        reps, status = closure([g], cap_supp=cs, cap_orb=co, stop_on_pump=True)
        if status in ('ok', 'pump'):
            break
    msg = ''
    if status == 'ok':
        msg = 'pumpless closed: orbits=%d maxsupp=%d c17=%s c18=%s' % (
            len(reps), max(len(supp(m)) for m in reps), claim17_ok(reps), all(claim18_ok(m) for m in reps))
    elif status == 'pump':
        p = [m for m in reps if is_pump(m)][0]
        msg = 'pump found: %s' % (p,)
    else:
        msg = 'inconclusive (%s): orbits=%d' % (status, len(reps))
    print(g, '->', status, msg, flush=True)
