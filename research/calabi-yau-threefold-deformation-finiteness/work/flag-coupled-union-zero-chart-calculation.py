"""Reduce the actual 55-record family on z0=1 and decompose its core ideal.

Run with uv run --no-project --with sympy python <path>, then M2 --script
on the printed .m2 path. This reads accepted lift records and does not rerun
the family's critical-pair certificate or any deformation solve.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "direct_definitions", unit / "work/flag-coupled-union-cubic-direct-calculation.py"
)
direct = importlib.util.module_from_spec(spec)
spec.loader.exec_module(direct)
engine = direct.Engine()
family_spec = importlib.util.spec_from_file_location(
    "closed_family", unit / "work/flag-coupled-union-unsquared-family-calculation.py"
)
family = importlib.util.module_from_spec(family_spec)
family_spec.loader.exec_module(family)
lifts = family.encode(family.closed_family())
tails = defaultdict(list)
for head, terms in engine.tail.items():
    for coefficient, monomial in terms:
        tails[head].append(((0, 0, 0), monomial, coefficient))
for lift in lifts:
    for head, monomial, coefficient in lift["correction"]:
        tails[engine.decode(head)].append(
            (tuple(lift["exponent"]), engine.decode(monomial), Fraction(coefficient))
        )

substitutions = {name: name for name in engine.inverse}
substitutions.update({name: "0_R" for name in ("b", "v", "d", "p", "q", "T")})
substitutions["A"] = "(x*w)"
substitutions.update({f"z{i}": f"zz#{i}" for i in range(19)})


def monomial_text(monomial):
    return "*".join(f"({substitutions[engine.names[v]]})" for v in monomial) or "1_R"


def parameter_text(exponent):
    return "*".join(f"{v}^{power}" for v, power in zip("rst", exponent) if power) or "1"


equations = []
for head in engine.base.generators:
    rhs = "+".join(
        f"({coefficient})*({parameter_text(exponent)})*({monomial_text(monomial)})"
        for exponent, monomial, coefficient in tails[head]
    ) or "0_R"
    equations.append(f"({monomial_text(head)})-({rhs})")

source = '''K=frac(QQ[r,s,t]);
R=K[u,a,c,x,w,y,B,C,E];
h=r*s;
f=x*(w-1);
L=f+y/2;
D=u+h*(w-1);
H=u+h*w;
zz=join({1_R,r*w},apply(2..17,i->r*(w-1)*H*D^(i-2)),
    {r*(w-1)*H*D^16+s*t*r*w*L});
I=ideal(u*y,u*f,u*B,u*C,u*E,a*L,a*B,a*C,a*E,
    a*c-u*(u+2*h*w),y*B,y*C,y*E,c*y,f*C,f*E,c*f,
    B*E-C^2,c*B,c*C);
P={
    ideal(y,x,B,C,E,a*c-u*(u+2*h*w)),
    ideal(y,w-1,B,C,E,a*c-u*(u+2*h)),
    ideal(u,c,B,C,E,y+2*x*(w-1)),
    ideal(u,a,y,x,B,C),
    ideal(u,a,y,w-1,B,C),
    ideal(u,a,c,B,C,E),
    ideal(u,a,c,y,x,B*E-C^2),
    ideal(u,a,c,y,w-1,B*E-C^2),
    ideal(u,a,c,y,C,E)
    };
print("LIFT_RECORDS ''' + str(len(lifts)) + '''");
assert(dim(R/I)==3);
print("CORE_DIMENSION "|toString dim(R/I));
print("CORE_PRIME_DIMENSIONS "|toString apply(P,J->dim(R/J)));
assert(all(P,J->dim(R/J)==3));
assert(I==intersect P);
print("CORE_INTERSECTION_EQUALS_I "|toString(I==intersect P));
F={
''' + ",\n".join(equations) + '''
};
bad=select(toList(0..((#F)-1)),i->((F#i)%I)!=0_R);
print("ACTUAL_EQUATIONS "|toString(#F));
assert(#bad==0);
print("NONZERO_CHART_RESIDUAL_INDICES "|toString bad);
assert(all(TRIANGULAR_INDICES,i->F#i==0));
print("TRIANGULAR_ROWS_IDENTICALLY_ZERO "|toString all(TRIANGULAR_INDICES,i->F#i==0));
assert(I==ideal apply(CORE,i->F#i));
print("CORE_IMAGE_EQUALS_I "|toString(I==ideal apply(CORE,i->F#i)));
exit 0;
'''
triangular = [
    i for i, head in enumerate(engine.base.generators)
    if engine.z[0] in head or head == engine.mon(engine.s.x, engine.z[1])
]
core = [
    i for i, head in enumerate(engine.base.generators)
    if not any(v in engine.z for v in head)
]
source = source.replace("TRIANGULAR_INDICES", "{" + ",".join(map(str, triangular)) + "}")
source = source.replace("CORE,i", "{" + ",".join(map(str, core)) + "},i")
destination = unit / "temp/section-ring/coupled-union-zero-chart.m2"
destination.write_text(source)
print(destination)
