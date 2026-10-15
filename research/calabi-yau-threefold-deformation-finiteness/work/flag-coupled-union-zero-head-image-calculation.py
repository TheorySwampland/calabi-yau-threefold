"""Targeted source image for zero-head, union-preserving tangent representatives.

Run: uv run --with sympy python <path-to-this-file>
     [--cache-only | --basis-plan-only | --basis-export].
Requires the finite source-map and cache-manifest JSON records. Exactly the
uncached source characters are solved. Gauges preserve J and both zero heads.
"""

import json
import itertools
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
definition_file = unit / "work/flag-coupled-union-cubic-source-calculation.py"
scope = {"__file__": str(definition_file), "__name__": "central_definitions"}
exec(definition_file.read_text().split("\ndef adjoint_witnesses():")[0], scope)
s, base = scope["s"], scope["base"]
outer, pretty = scope["outer"], scope["pretty"]
heads = {scope["h1"], scope["h18"]}
s.boundary.tail = scope["tail"]
s.scroll.tail = {g: [(c, 0, m) for c, m in terms] for g, terms in scope["tail"].items()}
s.scroll.weight = scope["weights"]
s.normalcache = {}
s.syz = list(s.boundary.syzygies())
s.bygen = defaultdict(set)
for i, syzygy in enumerate(s.syz):
    for coefficient, multiplier, g in syzygy:
        s.bygen[g].add(i)

raw = json.loads((unit / "temp/section-ring/coupled-union-zero-head-source.json").read_text())
if "--cache-only" in sys.argv:
    wanted = {tuple(r["weight"]): r for r in raw["character"]}
    files = [
        "temp/transverse-local/support-certificate.json",
        "temp/transverse-local/tilted-support.json",
        "temp/transverse-local/union-pair-support.json",
        "temp/transverse-local/cubic-beta-core.json",
        "temp/section-ring/coupled-quadratic-union-persistence.json",
        "temp/section-ring/coupled-union-obstruction.json",
    ]
    found = defaultdict(list)

    def visit(value):
        if isinstance(value, dict):
            if isinstance(value.get("weight"), list) and tuple(value["weight"]) in wanted:
                hom = next((value[k] for k in ["global_Hom_dimension", "Homdim", "Hom_dimension"]
                            if k in value), None)
                der = next((value[k] for k in ["global_derivation_rank", "Derrank", "derivation_rank"]
                            if k in value), None)
                if hom is not None and der is not None:
                    yield value, hom, der
            for child in value.values():
                yield from visit(child)
        elif isinstance(value, list):
            for child in value:
                yield from visit(child)

    for filename in files:
        for row, hom, der in visit(json.loads((unit / filename).read_text())):
            basis = next((row[k] for k in ["basis", "representatives"]
                          if isinstance(row.get(k), list)), None)
            found[tuple(row["weight"])].append(
                {"file": filename, "hom": hom, "der": der, "basis": basis})
    manifest, counts = [], defaultdict(int)
    for weight, row in wanted.items():
        entries = found[weight]
        if not entries:
            status, chosen = "uncached", None
        elif entries[0]["hom"] == entries[0]["der"]:
            status, chosen = "cached_T1_zero", entries[0]
        else:
            chosen = next((r for r in entries if r["basis"] is not None
                           and len(r["basis"]) == r["hom"] - r["der"]), entries[0])
            status = ("cached_full_basis" if chosen["basis"] is not None
                      and len(chosen["basis"]) == chosen["hom"] - chosen["der"]
                      else "cached_dimension_only")
        counts[status] += 1
        manifest.append({"weight": weight, "status": status,
                         "unknowns": row["global_coefficient_count"], "cache": chosen})
    (unit / "temp/section-ring/coupled-union-zero-head-cache.json").write_text(
        json.dumps({"summary": counts, "character": manifest}, indent=2) + "\n")
    print("CACHE", json.dumps(counts), flush=True)
    raise SystemExit(0)

cache = json.loads((unit / "temp/section-ring/coupled-union-zero-head-cache.json").read_text())
byweight = defaultdict(list)
for row in raw["source_map"]:
    byweight[tuple(row["first_weight"])].append(row)
names = {pretty(m): m for m in [*base.generators, *base.standard2]}


def add_scaled(target, source, scale):
    for i, value in source.items():
        target[i] = target.get(i, 0) + scale * value
        if not target[i]:
            del target[i]


def intersection(vectors, forbidden):
    """Full vectors whose forbidden coordinates vanish, plus forbidden pivots."""
    pivots, allowed = {}, []
    for vector in vectors:
        full = {i: Fraction(c) for i, c in vector.items() if c}
        restricted = {i: c for i, c in full.items() if i in forbidden}
        for i, (pivot, lift) in sorted(pivots.items()):
            coefficient = restricted.get(i, 0)
            if coefficient:
                add_scaled(restricted, pivot, -coefficient)
                add_scaled(full, lift, -coefficient)
        if not restricted:
            if full:
                allowed.append(full)
            continue
        i = min(restricted)
        coefficient = restricted[i]
        pivots[i] = ({j: c / coefficient for j, c in restricted.items()},
                     {j: c / coefficient for j, c in full.items()})
    return allowed, pivots


if "--basis-plan-only" in sys.argv:
    old = json.loads((unit / "temp/section-ring/coupled-union-zero-head-image.json").read_text())
    plan = []
    for previous in old["character"]:
        weight = tuple(previous["weight"])
        row = {"weight": weight, "status": previous["status"]}
        if previous["status"] == "cached_T1_zero":
            row["quotient_dimension"] = 0
        elif previous["status"] == "cached_full_basis":
            row["quotient_dimension"] = 2
        else:
            unknowns = s.groups[weight]
            index = {slot: i for i, slot in enumerate(unknowns)}
            forbidden = {i for i, (g, m) in enumerate(unknowns) if g in heads}
            derivatives = [
                s.derivation(source, target, index)
                for source, target in itertools.product(base.vertices, repeat=2)
                if (source not in outer or target in outer)
                and base.add(s.newdegree[target], base.negative(s.newdegree[source])) == weight
            ]
            gauges, _ = intersection(derivatives, forbidden)
            rank = len(base.row_reduce(gauges, len(unknowns))[0])
            row.update({
                "zero_head_J_kernel_dimension": previous["zero_head_J_kernel_dimension"],
                "zero_head_gauge_dimension": rank,
                "quotient_dimension": previous["zero_head_J_kernel_dimension"] - rank,
                "unknowns": len(unknowns),
            })
        plan.append(row)
    positive = [r for r in plan if r["quotient_dimension"]]
    summary = {
        "positive_character_count": len(positive),
        "positive_uncached_count": sum(r["status"] == "uncached" for r in positive),
        "quotient_dimension": sum(r["quotient_dimension"] for r in positive),
        "new_export_coefficient_count": sum(r.get("unknowns", 0) for r in positive
                                          if r["status"] == "uncached"),
    }
    (unit / "temp/section-ring/coupled-union-zero-head-basis-plan.json").write_text(
        json.dumps({"summary": summary, "character": plan}, indent=2) + "\n")
    print("BASIS_PLAN", json.dumps(summary), flush=True)
    raise SystemExit(0)

export_basis = "--basis-export" in sys.argv
records = cache["character"]
if export_basis:
    plan = json.loads((unit / "temp/section-ring/coupled-union-zero-head-basis-plan.json").read_text())
    wanted = {tuple(r["weight"]) for r in plan["character"] if r["quotient_dimension"]}
    records = [r for r in records if tuple(r["weight"]) in wanted]
report = []
for number, record in enumerate(records, 1):
    weight = tuple(record["weight"])
    functionals = byweight[weight]
    if record["status"] == "cached_T1_zero":
        result = {"weight": weight, "status": record["status"],
                  "source_image_dimension": 0, "representative": [],
                  "cache_file": record["cache"]["file"]}
        report.append(result)
        continue
    unknowns = s.groups[weight]
    index = {slot: i for i, slot in enumerate(unknowns)}
    allowed = {i for i, (g, m) in enumerate(unknowns)
               if g not in heads and (not outer.intersection(g) or outer.intersection(m))}
    head_indices = {i for i, (g, m) in enumerate(unknowns) if g in heads}
    preserving_derivatives = []
    all_derivatives = []
    for source, target in itertools.product(base.vertices, repeat=2):
        if base.add(s.newdegree[target], base.negative(s.newdegree[source])) != weight:
            continue
        vector = s.derivation(source, target, index)
        all_derivatives.append(vector)
        if source not in outer or target in outer:
            preserving_derivatives.append(vector)
    gauges, _ = intersection(preserving_derivatives, head_indices)
    assert all(set(vector) <= allowed for vector in gauges)

    if record["status"] == "cached_full_basis":
        forbidden = set(range(len(unknowns))) - allowed
        _, normalization_pivots = intersection(all_derivatives, forbidden)
        kernel = []
        for encoded in record["cache"]["basis"]:
            polynomial = s.decode(encoded)
            vector = {index[g, m]: Fraction(c) for g, terms in polynomial.items()
                      for m, c in terms.items()}
            restricted = {i: c for i, c in vector.items() if i in forbidden}
            for i, (pivot, lift) in sorted(normalization_pivots.items()):
                coefficient = restricted.get(i, 0)
                if coefficient:
                    add_scaled(restricted, pivot, -coefficient)
                    add_scaled(vector, lift, -coefficient)
            assert not restricted
            kernel.append(vector)
        kernel.extend(gauges)
        kernel_dimension = None
    else:
        assert record["status"] == "uncached"
        kept = sorted(allowed)
        local = {full: i for i, full in enumerate(kept)}
        _, rows = s.rowsfor(weight)
        restricted_rows = [{local[i]: c for i, c in row.items() if i in allowed}
                           for row in rows.values()]
        _, local_kernel = base.row_reduce(restricted_rows, len(kept))
        kernel = [{kept[i]: c for i, c in vector.items()} for vector in local_kernel]
        kernel_dimension = len(kernel)

    source_rows = [
        {index[names[g], names[m]]: Fraction(c) for g, m, c in row["functional"]}
        for row in functionals
    ]

    def project(vector):
        return {j: value for j, row in enumerate(source_rows)
                if (value := sum(c * vector.get(i, 0) for i, c in row.items()))}

    image_pivots = {}

    def insert(vector):
        full = {i: Fraction(c) for i, c in vector.items() if c}
        projected = project(full)
        for i, (pivot, lift) in sorted(image_pivots.items()):
            coefficient = projected.get(i, 0)
            if coefficient:
                add_scaled(projected, pivot, -coefficient)
                add_scaled(full, lift, -coefficient)
        if not projected:
            return None
        i = min(projected)
        coefficient = projected[i]
        projected = {j: c / coefficient for j, c in projected.items()}
        full = {j: c / coefficient for j, c in full.items()}
        image_pivots[i] = projected, full
        return {
            "full": [[pretty(g), pretty(m), str(c)]
                     for j, c in full.items() for g, m in [unknowns[j]]],
            "source": [
                {"target": functionals[j]["target"],
                 "second_head": functionals[j]["second_head"],
                 "second_tail": functionals[j]["second_tail"],
                 "coefficient": str(c)}
                for j, c in projected.items()
            ],
        }

    for vector in gauges:
        insert(vector)
    gauge_rank = len(image_pivots)
    representatives = [new for vector in kernel if (new := insert(vector)) is not None]
    result = {
        "weight": weight, "status": record["status"],
        "full_coefficient_count": len(unknowns), "zero_head_J_coefficient_count": len(allowed),
        "zero_head_J_kernel_dimension": kernel_dimension,
        "source_functional_count": len(functionals), "gauge_source_rank": gauge_rank,
        "source_image_dimension": len(representatives), "representative": representatives,
    }
    if export_basis:
        assert not representatives

        def normalized_source(vector):
            full, projected = dict(vector), project(vector)
            for i, (pivot, lift) in sorted(image_pivots.items()):
                coefficient = projected.get(i, 0)
                if coefficient:
                    add_scaled(projected, pivot, -coefficient)
                    add_scaled(full, lift, -coefficient)
            assert not projected
            return full

        full_pivots = {}

        def full_insert(vector):
            full = {i: Fraction(c) for i, c in vector.items() if c}
            for i, row in sorted(full_pivots.items()):
                coefficient = full.get(i, 0)
                if coefficient:
                    add_scaled(full, row, -coefficient)
            if not full:
                return None
            i = min(full)
            coefficient = full[i]
            full = {j: c / coefficient for j, c in full.items()}
            full_pivots[i] = full
            return full

        for vector in gauges:
            full_insert(normalized_source(vector))
        quotient = [new for vector in kernel
                    if (new := full_insert(normalized_source(vector))) is not None]
        result["quotient_basis"] = [
            [[pretty(g), pretty(m), str(c)]
             for j, c in vector.items() for g, m in [unknowns[j]]]
            for vector in quotient
        ]
        print("BASIS", weight, len(quotient), flush=True)
    report.append(result)
    if representatives:
        print("SOURCE_IMAGE", json.dumps(result), flush=True)
    if number % 20 == 0:
        print("PROGRESS", number, len(records), flush=True)

summary = {
    "character_count": len(report),
    "new_character_system_count": sum(r["status"] == "uncached" for r in report),
    "cached_T1_zero_count": sum(r["status"] == "cached_T1_zero" for r in report),
    "cached_full_basis_count": sum(r["status"] == "cached_full_basis" for r in report),
    "nonzero_image_character_count": sum(bool(r["source_image_dimension"]) for r in report),
    "source_image_dimension": sum(r["source_image_dimension"] for r in report),
}
output = {"summary": summary, "character": report}
if export_basis:
    summary["exported_quotient_dimension"] = sum(len(r["quotient_basis"]) for r in report)
filename = "coupled-union-zero-head-basis.json" if export_basis else "coupled-union-zero-head-image.json"
(unit / "temp/section-ring" / filename).write_text(
    json.dumps(output, indent=2) + "\n")
print("SUMMARY", json.dumps(summary), flush=True)
