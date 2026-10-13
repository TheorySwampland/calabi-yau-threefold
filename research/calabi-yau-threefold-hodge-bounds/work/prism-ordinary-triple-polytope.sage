"""Enumerate the proposed ordinary-triple prism and its polar in Sage.

This is a lattice calculation only. It does not certify the Hodge correction
terms, coherent partial fan, or global smoothness of the proposed transition.
"""

from sage.all import *

ineq = [(1,0,0,0,-1),(1,0,0,0,1),(1,1,0,0,-1),(1,-1,0,0,0),
        (1,0,1,0,-1),(1,0,0,1,-1),(1,0,-1,-1,0)]
P = Polyhedron(ieqs=ineq, base_ring=QQ)
Q = Polyhedron(vertices=[tuple(-x for x in row[1:]) for row in ineq], base_ring=QQ)
print('vertices', sorted(tuple(v) for v in P.vertex_generator()))
print('dual vertices', sorted(tuple(v) for v in Q.vertex_generator()))
print('lattice count', len(P.integral_points()))
print('dual lattice points', sorted(tuple(v) for v in Q.integral_points()))
print('facet inequalities', [tuple(h) for h in P.inequality_generator()])
print('top lattice points', [tuple(v) for v in P.integral_points() if v[3] == 1])
print('fvector', P.f_vector(), Q.f_vector())
