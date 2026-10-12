"""Bounded weight test using the durable Delta_30 tangent input.

Run with uv run <path-to-this-file>. Output goes to the unit temp directory.
"""

import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "flag-positive-delay-input.json"
OUTPUT = HERE.parent / "temp" / "section-ring" / "flag-local-positive-order.json"
weights = json.loads(SOURCE.read_text())["weights"]
kept = tuple(i for i in range(34) if i not in (3, 4))
full = []
for negative, positive in weights:
    vector = [0] * 34
    for i in negative:
        vector[i] -= 1
    for i in positive:
        vector[i] += 1
    full.append(tuple(vector))
projected = [tuple(vector[i] for i in kept) for vector in full]
pairs = defaultdict(list)
full_pairs = defaultdict(list)
for i, vector in enumerate(full):
    for j in range(i, len(full)):
        total = tuple(a + b for a, b in zip(vector, full[j]))
        full_pairs[total].append((i, j))
        pairs[tuple(total[k] for k in kept)].append((i, j))


def a_direction(index, b_vertex):
    negative, positive = weights[index]
    if b_vertex not in positive:
        return None
    rest = list(positive)
    rest.remove(b_vertex)
    center = rest[0]
    if center >= 8:
        return None
    if set(negative) == {(center - 1) % 8, (center + 1) % 8}:
        return center
    return None


def remote_vertex(first, second, b_vertex):
    i = a_direction(first, b_vertex)
    j = a_direction(second, b_vertex)
    if i is None or j is None:
        return None
    if (j - i) % 8 != 1:
        if (i - j) % 8 != 1:
            return None
        i, j = j, i
    p, q = (i - 1) % 8, (i + 2) % 8
    # Old A--B edges removed by preparation and the first recurrence.
    for c in range(8):
        if c in (p, i, j, q) or (c - p) % 8 in (1, 7):
            continue
        if (c, b_vertex) in ((1, 9), (7, 30), (0, 8)):
            continue
        return {"negative_endpoint": [p, q], "remote": c}
    return None


result = {"stage": 30, "edge": [3, 4], "source": SOURCE.name,
          "single": [], "pair": [], "triple": []}
for b in range(23):
    for power in range(3, 7):
        target = [0] * 34
        target[8 + b] = power
        target[8 + (b - 1) % 23] -= 1
        target[8 + (b + 1) % 23] -= 1
        target = tuple(target[i] for i in kept)
        for index, vector in enumerate(projected):
            if vector == target:
                result["single"].append({"b": b, "power": power,
                                          "weight_index": index})
        for pair in pairs.get(target, []):
            result["pair"].append({"b": b, "power": power,
                                    "weight_index": pair})
        for last, vector in enumerate(projected):
            remainder = tuple(a - c for a, c in zip(target, vector))
            for first, second in pairs.get(remainder, []):
                if second > last:
                    continue
                indices = (first, second, last)
                obstructed_pair = None
                for left, right in combinations(indices, 2):
                    witness = remote_vertex(left, right, 8 + b)
                    if witness is None:
                        continue
                    total = tuple(a + c for a, c in zip(full[left], full[right]))
                    decompositions = full_pairs[total]
                    obstructed_pair = {
                        "weight_index": [left, right],
                        "source_pair_count": len(decompositions),
                        **witness,
                    }
                    break
                result["triple"].append({"b": b, "power": power,
                    "weight_index": indices,
                    "weight": [weights[index] for index in indices],
                    "quadratic_obstruction": obstructed_pair})

assert not result["single"]
assert not result["pair"]
assert len(result["triple"]) == 77
assert all(item["power"] == 3 for item in result["triple"])
assert all(item["quadratic_obstruction"] is not None for item in result["triple"])
assert all(item["quadratic_obstruction"]["source_pair_count"] == 1
           for item in result["triple"])
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"stage": 30, "edge": [3, 4],
    "candidate_single_count": len(result["single"]),
    "candidate_pair_count": len(result["pair"]),
    "candidate_triple_count": len(result["triple"]),
    "all_triple_targets_cubic": True,
    "all_triples_contain_unique_obstructed_pair": True,
    "output": OUTPUT.name}, indent=2))
