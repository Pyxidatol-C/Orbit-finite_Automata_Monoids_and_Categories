import sys
p = '/Users/jingjieyang/Desktop/PAPERS/claude-monoids/claude/experiment/review/8-assembly.md'
s = open(p).read()
und = int(sys.argv[1])
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)
rep("and 20,885 small systems in seven families checked by an exact computation (247 of them settled by an additional hand argument): in every case Definition 2, Claim 4 and Theorem 5 give consistent answers. No example contradicts the theorem.",
    "and 24,385 small systems in eight families checked by an exact computation, 49 of them settled by an additional hand argument. In every decided case Definition 2, Claim 4 and Theorem 5 give consistent answers; %d systems of one family (rank 2) remain undecided, because the enumeration of their orbits did not terminate within my limits and found no pump (Section 9). No example contradicts the theorem." % und)
rep("| Family | Systems | Orbit-finite, no pump | Pump found | Undecided | Orbit-finite with a pump |",
    "| Family (numbered 1 to 8 from top to bottom) | Systems | Orbit-finite, no pump | Pump found | Undecided | Orbit-finite with a pump |")
rep("**What these tests do not show.** They are tests on small families with one or two orbits of objects, objects of rank at most 2, and generators with at most two atom parameters.",
    "**What these tests do not show.** They are tests on small families with one or two orbits of objects, objects of rank at most 2, and generators with at most two atom parameters; %d systems are left undecided." % und)
s = s.rstrip() + "\n" + open('sec10.md').read()
open(p, 'w').write(s)
print('ok')
