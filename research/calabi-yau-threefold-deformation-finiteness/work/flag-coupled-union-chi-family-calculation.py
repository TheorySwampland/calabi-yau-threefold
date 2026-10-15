"""Only the new chi extension of the accepted r,s,t,rho family.

Run: uv run --no-project --with sympy python <path> [--mixed-only].
Default: dependency-select the coefficients involving chi, without computing
any old critical-pair remainder. No parameter truncation is used. The old
four-parameter flat family and central monomial order are accepted inputs.
"""

import argparse
import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "accepted", unit / "work/flag-coupled-union-unsquared-family-calculation.py"
)
accepted = importlib.util.module_from_spec(spec)
spec.loader.exec_module(accepted)
s, base, z, mon, pretty = accepted.s, accepted.base, accepted.z, accepted.mon, accepted.pretty
zero = (0, 0, 0, 0)


def add_to(polynomial, key, coefficient):
    if coefficient:
        polynomial[key] = polynomial.get(key, 0) + coefficient
        if not polynomial[key]:
            del polynomial[key]


def add_exponents(first, second):
    return tuple(a + b for a, b in zip(first, second))


def chi_tails():
    """The coefficient of chi, indexed by ordinary r,s,t,rho powers."""
    tails = defaultdict(list)
    for n in range(18):
        tails[mon(s.x, z[n + 1])].append(
            ((n, n, 0, 0), mon(s.E, z[0]), Fraction((-1) ** n)))
    for n in range(1, 18):
        for j in range(n + 1, 19):
            tails[mon(s.x, z[j])].append(
                ((n - 1, n, 0, 0), mon(s.E, z[j - n]), Fraction((-1) ** (n - 1))))
    for variable in (s.v, s.b, s.x):
        tails[mon(variable, z[18])].append(
            ((0, 1, 1, 0), mon(s.E, variable), Fraction(1)))
    return dict(tails)


def accepted_tails():
    tails = {head: [(zero, term, Fraction(c)) for c, term in terms]
             for head, terms in s.boundary.tail.items()}
    for exponent, lift in accepted.closed_family().items():
        for head, terms in lift.items():
            for term, coefficient in terms.items():
                tails.setdefault(head, []).append(((*exponent, 0), term, coefficient))
    for variable, coefficient in ((s.A, 1), (s.x, -1), (s.y, Fraction(1, 2))):
        tails.setdefault(mon(s.y, s.B), []).append(
            ((0, 0, 0, 1), mon(variable, z[0]), Fraction(coefficient)))
    return tails


def exact_extension():
    old, new = accepted_tails(), chi_tails()
    ell = (0, 0, -2, 33, 30)
    variable_weight = {
        v: 31 + sum(a * b for a, b in zip(ell, s.newdegree[v]))
        for v in base.vertices}
    for head, terms in new.items():
        for exponent, term, coefficient in terms:
            assert sum(variable_weight[v] for v in head) == (
                sum(variable_weight[v] for v in term)
                + sum(exponent[:3]) + 62 * exponent[3] + 31)

    @lru_cache(None)
    def head_of(term):
        return next((head for head in base.generators
                     if base.quotient(term, head) is not None), None)

    @lru_cache(None)
    def chi_bound(term):
        """Maximum chi insertions along every possible reduction branch."""
        head = head_of(term)
        if head is None:
            return 0
        multiplier = base.quotient(term, head)
        return max((bit + chi_bound(base.multiply(multiplier, tail))
                    for bit, source in ((0, old), (1, new))
                    for exponent, tail, coefficient in source.get(head, [])), default=0)

    @lru_cache(None)
    def normal(term, chi_degree):
        """Only one specified chi coefficient; old powers remain untruncated."""
        if chi_degree < 0 or chi_bound(term) < chi_degree:
            return {}
        head = head_of(term)
        if head is None:
            return {(zero, term): Fraction(1)} if chi_degree == 0 else {}
        multiplier = base.quotient(term, head)
        out = {}
        for bit, source in ((0, old), (1, new)):
            if bit > chi_degree:
                continue
            for exponent, tail, coefficient in source.get(head, []):
                for (power, standard), value in normal(
                        base.multiply(multiplier, tail), chi_degree - bit).items():
                    add_to(out, (add_exponents(exponent, power), standard), coefficient * value)
        return out

    selected = defaultdict(list)
    pair_terms = {}
    for index, (first, second) in enumerate(s.pairs):
        common = set(first) & set(second)
        left = tuple(v for v in second if v not in common)
        right = tuple(v for v in first if v not in common)
        terms = [(first, left, -1), (second, right, 1)]
        pair_terms[index] = terms
        bound = max((bit + chi_bound(base.multiply(multiplier, tail))
                     for head, multiplier, sign in terms
                     for bit, source in ((0, old), (1, new))
                     for exponent, tail, coefficient in source.get(head, [])), default=0)
        for chi_degree in range(1, bound + 1):
            selected[chi_degree].append(index)

    assert {degree: len(indices) for degree, indices in selected.items()} == {1: 850, 2: 49}
    residual = []
    for chi_degree, indices in sorted(selected.items()):
        count = 0
        for index in indices:
            out = {}
            for head, multiplier, sign in pair_terms[index]:
                for bit, source in ((0, old), (1, new)):
                    for exponent, tail, coefficient in source.get(head, []):
                        for (power, standard), value in normal(
                                base.multiply(multiplier, tail), chi_degree - bit).items():
                            add_to(out, (add_exponents(exponent, power), standard),
                                   sign * coefficient * value)
            count += len(out)
            residual.extend([index, [*power, chi_degree], pretty(term), str(coefficient)]
                            for (power, term), coefficient in out.items())
        print("NEW_CHI_DEGREE", chi_degree, "SELECTED_PAIRS", len(indices),
              "REMAINDERS", count, flush=True)
    assert not residual
    return {
        "base": "Q[r,s,t,rho,chi]",
        "scope": "Only coefficients of positive chi degree; old certification is an input.",
        "parameter_weights": [1, 1, 1, 62, 31],
        "maximum_possible_chi_degree": max(selected),
        "selected_pair_count_by_chi_degree": {degree: len(indices) for degree, indices in selected.items()},
        "unchanged_pair_count": len(s.pairs) - len(selected[1]),
        "dependency_monomial_count": chi_bound.cache_info().currsize,
        "new_tail_term_count": sum(map(len, new.values())),
        "new_remainder_count": len(residual),
        "new_tails": [[pretty(head), [*exponent, 1], pretty(term), str(coefficient)]
                      for head, terms in new.items() for exponent, term, coefficient in terms],
    }


def mixed_systems():
    definitions = unit / "work/flag-coupled-union-r0-mixed-calculation.py"
    scope = {"__file__": str(definitions), "__name__": "mixed_definitions"}
    exec(definitions.read_text().split("\n# Prior secondary-local")[0], scope)
    stratum, make_mon, path = scope["s"], scope["mon"], scope["z"]
    chi = {make_mon(stratum.x, path[1]): {make_mon(stratum.E, path[0]): Fraction(1)}}
    records = []
    for label in ("kappa_A", "eta"):
        residual = scope["remainder"]({1: chi, 2: scope["seeds"][label]})
        assert all(mask == 3 for index, mask, term in residual)
        column = {(index, term): c for (index, mask, term), c in residual.items()}
        weight = base.add((17, 1, -16, -1, -1), scope["weights"][label])
        record = scope["solve_with_witness"](weight, column)
        record.update(pair=["chi", label], weight=weight, mixed_residual_count=len(column))
        records.append(record)
    return {"scope": "Only the two new mixed systems; chi*r0 and chi*zeta_W are prior inputs.",
            "pair": records}


def chart_source():
    sub={v:pretty((v,)) for v in base.vertices}
    sub.update({getattr(s,v):'0_R' for v in ['u','a','c','b','v','d','p','q','T']})
    sub[s.A]='AA';sub[s.E]='j*C^2';sub.update({v:f'zz#{i}' for i,v in enumerate(z)})
    mt=lambda m:'*'.join('('+sub[v]+')' for v in m) or '1_R'
    pt=lambda e:'*'.join(f'{v}^{n}' for v,n in zip(['r','s','t','rho'],e) if n) or '1'
    old,new=accepted_tails(),chi_tails();F=[]
    for h in base.generators:
     rhs=[f'({c})*({pt(e)})*({mt(m)})' for e,m,c in old.get(h,[])]+[f'chiParam*({c})*({pt(e)})*({mt(m)})' for e,m,c in new.get(h,[])]
     F.append('('+mt(h)+')-('+('+'.join(rhs) or '0_R')+')')
    source='''K=frac(QQ[r,s,t,rho,chiParam]);
    R=K[x,w,y,B,C,j];
    h=r*s;
    AA=x*w-chiParam/r*j*C^2;
    zz=join({1_R,r*w},apply(2..17,i->r*(w-1)*h*w*(h*(w-1))^(i-2)),
    {r*(w-1)*h*w*(h*(w-1))^16+r*s*t*((w-1)*AA+w*y/2)});
    unitB=j*B-1;
    qchi=y*(B-rho/2)-rho*x*(w-1)+rho*chiParam/r*j*C^2;
    J=ideal(unitB,qchi,y*C);
    F={
    '''+',\n'.join(F)+'''
    };
    bad=select(toList(0..((#F)-1)),i->((F#i)%J)!=0_R);
    assert(#bad==0);
    print("NEW_CHI_BUNIT_EQUATION_COUNT "|toString(#F));
    print("NEW_CHI_BUNIT_NONZERO_RESIDUALS "|toString bad);
    assert(ideal(F)+ideal(unitB)==J);
    print("NEW_CHI_BUNIT_IMAGE_EQUALS_J true");
    P1=ideal(unitB,C,y*(B-rho/2)-rho*x*(w-1));
    P2=ideal(unitB,y,B*x*(w-1)-chiParam/r*C^2);
    assert(J==intersect(P1,P2));
    print("NEW_CHI_BUNIT_TWO_PRIME_INTERSECTION true");
    print("NEW_CHI_BUNIT_DIMENSIONS "|toString {dim(R/P1),dim(R/P2)});
    exit 0;
    '''
    return source


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mixed-only", action="store_true")
    parser.add_argument("--chart", action="store_true")
    args = parser.parse_args()
    if args.chart:
        target = unit / "temp/section-ring/coupled-union-chi-chart34.m2"
        target.write_text(chart_source())
        print("OUTPUT", target, flush=True)
        raise SystemExit(0)
    result = mixed_systems() if args.mixed_only else exact_extension()
    suffix = "mixed" if args.mixed_only else "family"
    target = unit / f"temp/section-ring/coupled-union-chi-{suffix}34.json"
    target.write_text(json.dumps(result, indent=2) + "\n")
    print("OUTPUT", target, flush=True)
