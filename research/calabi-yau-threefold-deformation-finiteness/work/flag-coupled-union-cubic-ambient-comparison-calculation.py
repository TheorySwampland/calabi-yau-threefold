"""Fourth detecting output and the ambient witness's quadratic leading term.

Run with uv run --no-project --with sympy python <path> --stage <stage>.
Only the new output D=[(xz1,xz18);y*A*z1] and four ambient witness rows
are traced. Accepted full tangent quotient caches are read, not recomputed.
The partial 48-character export is applied only to its exact feature IDs.
"""

import argparse
import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "direct_driver", unit / "work/flag-coupled-union-cubic-direct-calculation.py"
)
driver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(driver)
output = unit / "temp/section-ring"


def read(name):
    return json.loads((output / name).read_text())


def write(name, data):
    (output / name).write_text(json.dumps(data, indent=2) + "\n")


class Normalization:
    """Apply the same accepted section to additional coefficient polynomials."""

    def __init__(self, engine):
        self.engine = engine
        self.features, self.seed_parameter = {}, {}
        self.head, self.full_head, self.negative = defaultdict(dict), defaultdict(dict), defaultdict(dict)
        self.indices, self.slot_cache = {}, {}
        s, mon = engine.s, engine.mon
        for label, weight, lift in engine.head_representatives():
            index = int(label == "kappa_A")
            variable = "head:" + driver.weight_text(weight) + ":" + str(index)
            self.seed_parameter[label] = variable
            self.features[variable] = {
                "kind": "head", "label": label, "weight": weight, "basis_index": index,
                "representative": [[engine.pretty(g), engine.pretty(m), str(c)]
                                   for g, terms in lift.items() for m, c in terms.items()],
            }
            for g, terms in lift.items():
                for m, coefficient in terms.items():
                    self.full_head[engine.pretty(g), engine.pretty(m)][variable] = coefficient
                    if g in engine.heads:
                        self.head[g, m][variable] = coefficient
        for j, z in enumerate(engine.z):
            wz = defaultdict(Fraction)
            for v, c in [(s.A, 1), (s.x, -1), (s.y, Fraction(1, 2))]:
                for m, value in engine.normal(mon(v, z)).items():
                    wz[m] += c * value
            representatives = [
                ("r", 0, {mon(s.y, s.B): driver.clean(wz)}),
                ("s", 0, {mon(s.a, s.E): {mon(s.u, z): Fraction(1)},
                           mon(s.u, s.E): {mon(s.c, z): Fraction(1)}}),
                ("t", 1, {mon(s.B, s.E): {mon(s.C, z): Fraction(1)}}),
            ]
            for label, index, lift in representatives:
                g = next(iter(lift))
                m = next(iter(lift[g]))
                weight = engine.slot_weight((g, m))
                variable = "negative:" + driver.weight_text(weight) + ":" + str(index)
                self.features[variable] = {
                    "kind": "negative", "label": f"{label}{j}", "weight": weight,
                    "basis_index": index,
                }
                for g, terms in lift.items():
                    for m, coefficient in terms.items():
                        self.negative[g, m][variable] = coefficient
        self.covered = {tuple(row["weight"]): row["quotient_dimension"]
                        for row in read("coupled-union-zero-head-basis-plan.json")["character"]}
        self.zero = defaultdict(dict)
        for row in read("coupled-union-zero-head-basis.json")["character"]:
            weight = tuple(row["weight"])
            assert len(row["quotient_basis"]) == self.covered[weight]
            for index, representative in enumerate(row["quotient_basis"]):
                variable = "zero:" + driver.weight_text(weight) + ":" + str(index)
                self.features[variable] = {
                    "kind": "zero", "weight": weight, "basis_index": index,
                    "representative": representative,
                }
                for g, m, coefficient in representative:
                    self.zero[g, m][variable] = Fraction(coefficient)
        self.covered[(-2, 1, -1, -1, 3)] = 0
        known = {}
        for relative in ["temp/section-ring/integrated-full-image.json",
                         "temp/transverse-local/detecting-head-image.json",
                         "temp/transverse-local/union-pair-support.json",
                         "temp/transverse-local/negative-support.json"]:
            data = json.loads((unit / relative).read_text())
            rows = data.get("result", data) if isinstance(data, dict) else data
            for row in rows:
                weight = tuple(row["weight"])
                dimension = row.get("T1dim", row.get("Homdim", 0) - row.get("Derrank", 0))
                assert weight not in known or known[weight] == dimension
                known[weight] = dimension
        assert known[(-2, 1, -1, -1, 3)] == 0
        self.zero_weights = {w for w, d in known.items() if d == 0} | {(17, 0, -16, -1, 0)}

    def slot_image(self, slot):
        if slot not in self.slot_cache:
            engine = self.engine
            weight = engine.slot_weight(slot)
            head, tail = slot
            if weight[1] < 0:
                result = dict(self.negative.get(slot, {}))
            elif head in engine.heads:
                result = dict(self.head.get(slot, {}))
            else:
                if weight not in self.indices:
                    self.indices[weight] = {entry: i for i, entry in enumerate(engine.s.groups[weight])}
                index = self.indices[weight][slot]
                variable = "cochain:" + driver.weight_text(weight) + ":" + str(index)
                self.features[variable] = {
                    "kind": "cochain", "weight": weight, "slot_index": index,
                    "head": engine.pretty(head), "tail": engine.pretty(tail),
                }
                result = {variable: Fraction(1)}
            self.slot_cache[slot] = result
        return self.slot_cache[slot]

    def normalize(self, rows):
        """Each row has a serialized slot-pair polynomial and optional seed."""
        first = defaultdict(Fraction)
        for row in rows:
            for pair, coefficient in row["polynomial"]:
                (g1, m1), (g2, m2) = pair
                left = self.slot_image((self.engine.decode(g1), self.engine.decode(m1)))
                right = self.slot_image((self.engine.decode(g2), self.engine.decode(m2)))
                prefix = (self.seed_parameter[row["seed"]],) if "seed" in row else ()
                for a, x in left.items():
                    for b, y in right.items():
                        first[tuple(sorted((*prefix, a, b)))] += Fraction(coefficient) * x * y
        first = driver.clean(first)
        substitution = {}
        for variable, feature in list(self.features.items()):
            if feature["kind"] != "cochain":
                substitution[variable] = {variable: Fraction(1)}
                continue
            weight = tuple(feature["weight"])
            slot = feature["head"], feature["tail"]
            expression = defaultdict(Fraction, self.full_head.get(slot, {}))
            if weight in self.covered:
                for basis_variable, c in self.zero.get(slot, {}).items():
                    expression[basis_variable] += c
            else:
                new_variable = variable.replace("cochain:", "zero-cochain:", 1)
                expression[new_variable] += 1
                self.features[new_variable] = {**feature, "kind": "zero-cochain"}
            substitution[variable] = driver.clean(expression)
        second = driver.substitute(first.items(), substitution)
        removed = {v for v, f in self.features.items()
                   if f["kind"] == "zero-cochain" and tuple(f["weight"]) in self.zero_weights}
        third = {key: c for key, c in second.items() if not set(key).intersection(removed)}
        image = read("coupled-union-cubic-feature-image.json")
        # Deliberately do not substitute any newly encountered slot merely
        # because its character occurs in the partial feature-image cache.
        substitution = {
            v: {p: Fraction(c) for p, c in image["feature_substitution"][v]}
            if v in image["feature_substitution"] else {v: Fraction(1)}
            for key in third for v in key
        }
        fourth = driver.substitute(third.items(), substitution)
        self.features.update({v: {**f, "kind": "zero-extra"}
                              for v, f in image["new_parameters"].items()})
        record = driver.polynomial_report("comparison", fourth, self.features, "zero-cochain")
        features = driver.retain_features([record], self.features)
        return {
            "stage_term_count": [len(first), len(second), len(third), len(fourth)],
            "feature": features, "polynomial": record["polynomial"],
            "unknown_character_features": driver.character_features(features, "zero-cochain"),
        }


def quadratic_row(engine, first, second, target):
    common = set(first) & set(second)
    left = tuple(v for v in second if v not in common)
    right = tuple(v for v in first if v not in common)
    central = defaultdict(Fraction)
    for head, multiplier, sign in [(first, left, -1), (second, right, 1)]:
        for coefficient, monomial in engine.tail.get(head, []):
            central[engine.base.multiply(multiplier, monomial)] += sign * coefficient
    residue, instructions = engine.trace(driver.clean(central))
    assert not residue
    instructions = defaultdict(Fraction, instructions)
    instructions[first, left] -= 1
    instructions[second, right] += 1
    return engine.from_instructions(driver.clean(instructions), target)


def mu_stage(engine):
    polynomial, rows = defaultdict(Fraction), []
    for witness in read("coupled-union-cubic-ambient-witness.json")["mu"]:
        first, second = map(engine.decode, witness["pair"])
        row = quadratic_row(engine, first, second, engine.decode(witness["output"]))
        for key, c in row.items():
            polynomial[key] += Fraction(witness["coefficient"]) * c
        rows.append({**witness, "monomial_count": len(row), "polynomial": engine.serialize(row)})
    polynomial = driver.clean(polynomial)
    normalized = Normalization(engine).normalize([{"polynomial": engine.serialize(polynomial)}])
    assert len(polynomial) == 105
    assert normalized["stage_term_count"] == [9, 0, 0, 0]
    write("coupled-union-cubic-ambient-muB.json", {
        "row": rows, "raw_term_count": len(polynomial),
        "polynomial": engine.serialize(polynomial), "normalized": normalized,
    })
    print("Ambient mu(B): 105 raw terms -> 9 -> 0 on the complete normalized tangent section.")


def fourth_direct_stage(engine):
    target = engine.mon(engine.s.y, engine.s.A, engine.z[1])
    result = []
    for seed in read("coupled-union-cubic-source.json"):
        instructions = {(engine.decode(g), engine.decode(mult)): Fraction(c)
                        for g, mult, c in seed["central_reduction"]}
        polynomial = engine.from_instructions(instructions, target)
        result.append({"seed": seed["name"], "target": "D", "seed_weight": seed["weight"],
                       "monomial_count": len(polynomial), "polynomial": engine.serialize(polynomial)})
    normalized = Normalization(engine).normalize(result)
    assert [r["monomial_count"] for r in result] == [36, 36, 36, 0, 0, 173, 287]
    assert normalized["stage_term_count"] == [454, 250, 0, 0]
    write("coupled-union-cubic-fourth-direct.json", {"direct": result, "normalized": normalized})
    print("Fourth direct source Q_D: 568 raw terms -> 454 -> 250 -> 0.")



def fourth_dependence_stage(engine):
    e = engine
    s, base, h1, h18, z = e.s, e.base, *e.heads, e.z
    mod = driver
    D=('D',(0,0,0,-1,1),e.mon(s.y,s.A,z[1]),Fraction(1));_,weight,out,norm=D
    clean=mod.clean

    def source(p):
     result=defaultdict(Fraction)
     for g,mult,sign in [(h18,(z[1],),1),(h1,(z[18],),-1)]:
      for m,c in p.get(g,{}).items():result[base.multiply(mult,m)]+=sign*c
     return clean(result)

    def first_variation(poly,lift):
     total=Fraction(0)
     for (g,mult),co in e.trace(poly)[1].items():
      for m,c in lift.get(g,{}).items():total+=co*c*e.normal(base.multiply(mult,m)).get(out,0)
     return total

    def serialize(f):return [[e.pretty(g),e.pretty(m),str(c)] for (g,m),c in sorted(f.items()) if c]
    headslots=[(g,m) for g in [h1,h18] for m in base.standard2 if e.outer.intersection(m)]
    rows=[]
    for head,quadratic in headslots:
     steps=e.trace(source({head:{quadratic:Fraction(1)}}))[1]
     functional=defaultdict(Fraction)
     for (g,mult),co in steps.items():
      if g in e.heads:continue
      for m,c in e.terminal(out,mult).items():
       if e.allowed(g,m):functional[g,m]+=co*c
     functional=clean(functional)
     if functional:
      second=e.slot_weight((head,quadratic));first=base.add(weight,base.negative(second))
      assert all(e.slot_weight(slot)==first for slot in functional)
      rows.append({'first_weight':first,'second_weight':second,'second_head':e.pretty(head),'second_tail':e.pretty(quadratic),'functional':serialize(functional)})
    plan=read('coupled-union-zero-head-basis-plan.json')
    basis=read('coupled-union-zero-head-basis.json')
    covered={tuple(x['weight']):x['quotient_dimension'] for x in plan['character']}
    basis_by={tuple(x['weight']):x['quotient_basis'] for x in basis['character']}
    assert all(len(basis_by.get(w,[]))==dim for w,dim in covered.items())
    nonzero=[];evaluations=[]
    for w,dim in covered.items():
     reps=basis_by.get(w,[]);active=[r for r in rows if tuple(r['first_weight'])==w]
     values=[]
     for index,rep in enumerate(reps):
      poly={(g,m):Fraction(c) for g,m,c in rep}
      for r in active:
       v=sum(Fraction(c)*poly.get((g,m),0) for g,m,c in r['functional'])
       if v:
        item={'weight':w,'basis_index':index,'second_head':r['second_head'],'second_tail':r['second_tail'],'value':str(v)}
        nonzero.append(item);values.append(item)
     evaluations.append({'weight':w,'basis_count':len(reps),'source_functional_count':len(active),'nonzero_count':len(values)})
    seeds=[]
    for label,w,lift in e.head_representatives():
     secondweight=base.add(weight,base.negative(w));poly=source(lift);res,steps=e.trace(poly);assert not res
     second=defaultdict(Fraction)
     for (g,mult),co in steps.items():
      for m,c in e.terminal(out,mult).items():
       if e.allowed(g,m) and e.slot_weight((g,m))==secondweight:second[g,m]+=co*c
     first=defaultdict(Fraction)
     for head,m in headslots:
      if e.slot_weight((head,m))!=secondweight:continue
      v=first_variation(source({head:{m:Fraction(1)}}),lift)
      if v:first[head,m]+=v
     combined=defaultdict(Fraction,second)
     for slot,c in first.items():combined[slot]+=c
     seeds.append({'name':label,'seed_weight':w,'companion_weight':secondweight,'N1_a_G_b':serialize(first),'N1_b_G_a':serialize(second),'D_a':serialize(clean(combined))})
    firstweights={tuple(r['first_weight']) for r in rows}
    summary={'head_slot_count':len(headslots),'source_functional_count':len(rows),'source_character_count':len(firstweights),'covered_character_count':len(covered),'covered_quotient_vector_count':sum(covered.values()),'uncovered_source_character':sorted(firstweights-set(covered)),'nonzero_basis_evaluation_count':len(nonzero),'nonzero_seed_count':sum(bool(r['D_a']) for r in seeds)}
    report={'output':e.pretty(out),'normalization':'1','target_weight':weight,'summary':summary,'source_map':rows,'basis_evaluation':evaluations,'nonzero_basis_evaluation':nonzero,'seed':seeds}
    assert not summary['uncovered_source_character']
    assert not nonzero
    assert (len(rows), len(firstweights)) == (66, 32)
    write('coupled-union-cubic-fourth-dependence.json', report)
    print('Fourth companion map: 66 functionals in 32 covered characters, zero image; two seed functionals.')


def fourth_adjoint_stage(engine):
    e = engine
    s, base, z, mon, clean = e.s, e.base, e.z, e.mon, driver.clean
    w=(-17,0,16,0,1);slots=[slot for slot in s.groups[w] if e.allowed(*slot)]

    def row(f,g,target):
     common=set(f)&set(g);left=tuple(v for v in g if v not in common);right=tuple(v for v in f if v not in common)
     central=defaultdict(Fraction)
     for head,mult,sign in [(f,left,-1),(g,right,1)]:
      for co,m in e.tail.get(head,[]):central[base.multiply(mult,m)]+=sign*co
     res,instructions=e.trace(clean(central));assert not res
     instructions=defaultdict(Fraction,instructions);instructions[f,left]-=1;instructions[g,right]+=1;instructions=clean(instructions)
     linear={}
     for h,m in slots:
      co=sum(c*e.normal(base.multiply(mult,m)).get(target,0) for (head,mult),c in instructions.items() if head==h)
      if co:linear[h,m]=co
     return linear,instructions

    def serialize(f):return [[e.pretty(g),e.pretty(m),str(c)] for (g,m),c in sorted(f.items())]

    data=read('coupled-union-cubic-fourth-dependence.json');results=[];rowcache={}
    for name,L,coeffs in [('kappa_y',s.A,[Fraction(1,2),Fraction(-1),Fraction(-1)]),('kappa_A',s.y,[Fraction(1,2),Fraction(-1,2),Fraction(-1)])]:
     specs=[(mon(s.v,z[0]),mon(s.v,z[17]),mon(L,z[0],z[1])),(mon(s.v,s.x),mon(s.v,z[17]),mon(s.A,L,z[1])),(mon(z[0],z[2]),mon(z[0],z[18]),mon(L,z[1],z[2]))]
     reproduced=defaultdict(Fraction);witness=[];quadratic=defaultdict(Fraction)
     for (f,g,target),co in zip(specs,coeffs):
      linear,instructions=row(f,g,target)
      for slot,c in linear.items():reproduced[slot]+=co*c
      qpoly=e.from_instructions(instructions,target)
      for mm,c in qpoly.items():quadratic[mm]+=co*c
      witness.append({'pair':[e.pretty(f),e.pretty(g)],'output':e.pretty(target),'coefficient':str(co),'d_row':serialize(linear)})
      rowcache[(f,g,target)]={'pair':[e.pretty(f),e.pretty(g)],'output':e.pretty(target),'polynomial':e.serialize(qpoly),'instructions':[[e.pretty(g),e.pretty(mult),str(c)] for (g,mult),c in instructions.items()]}
     expected={(e.decode(g),e.decode(m)):Fraction(c) for r in data['seed'] if r['name']==name for g,m,c in r['D_a']}
     assert clean(reproduced)==expected,(name,serialize(clean(reproduced)),serialize(expected))
     record={'name':name,'target':'D','weight':w,'functional':serialize(expected),'adjoint':witness,'lambdaB':e.serialize(clean(quadratic))}
     results.append(record);print('WITNESS',json.dumps({k:v for k,v in record.items() if k!='lambdaB'}),flush=True)
    write('coupled-union-cubic-fourth-adjoint.json', {'adjoint':results,'row':list(rowcache.values()),'global_solve_performed':False})


def fourth_correction_stage(engine):
    data = read("coupled-union-cubic-fourth-adjoint.json")
    rows = [{"seed": row["name"], "polynomial": row["lambdaB"]} for row in data["adjoint"]]
    result = Normalization(engine).normalize(rows)
    assert result["stage_term_count"] == [653, 364, 102, 4]
    assert [(tuple(w), names) for w, names in result["unknown_character_features"]] == [((-18, 0, 17, 1, 0), [
        "zero-cochain:[-18,0,17,1,0]:1", "zero-cochain:[-18,0,17,1,0]:4"])]
    result["intrinsic_source_sign"] = "negative: Q_D is zero, so H3_D=-lambda_D_B"
    result["specified_tangent_restriction"] = "H3_D=-eta*(kappa_y*zeta_A+kappa_A*zeta_y)"
    result["global_feature_projection_complete"] = False
    write("coupled-union-cubic-fourth-correction.json", result)
    print("Fourth correction: four terms remain; two exact features are deliberately unresolved.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=["mu", "direct", "dependence", "adjoint", "correction", "all"], default="all")
    arguments = parser.parse_args()
    engine = driver.Engine()
    if arguments.stage in ("mu", "all"):
        mu_stage(engine)
    if arguments.stage in ("direct", "all"):
        fourth_direct_stage(engine)
    if arguments.stage in ("dependence", "all"):
        fourth_dependence_stage(engine)
    if arguments.stage in ("adjoint", "all"):
        fourth_adjoint_stage(engine)
    if arguments.stage in ("correction", "all"):
        fourth_correction_stage(engine)
