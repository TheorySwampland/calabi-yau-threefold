"""Exhaust the elementary CI numerical conditions using a proved finite reduction.

Write x_i = d_i - 1, s = sum(x_i), t = max(x_i), and u = s - t.
Since sum(x_i**2) <= t*s, e2(x) >= s*u/2.  Therefore
q = 4*s - 6 - e2(x) >= 0 implies u < 8.

For a partition p of u, set A = product(x+1 for x in p) and e = e2(p).
Then q = (4-u)*t + 4*u - 6 - e and m = t+u-3.
For u < 4, m divides A*(4-u), which bounds m by that positive integer.
For u = 4, v = A is independent of t; these are the five infinite tails.
For u > 4, q >= 0 gives the exact upper bound used below.
No arbitrary degree cutoff enters this enumeration.
"""

from math import prod


def partition(total, minimum=1):
    if total == 0:
        yield ()
    for first in range(minimum, total + 1):
        for rest in partition(total - first, first):
            yield (first,) + rest


def pair_sum(values):
    return sum(x * y for index, x in enumerate(values) for y in values[:index])


sporadic = []
tails = []
excluded_by_rr = []
for u in range(8):
    for prefix in partition(u):
        A = prod(x + 1 for x in prefix)
        e = pair_sum(prefix)
        lower = max(prefix[-1] if prefix else 1, 4 - u)
        if u == 4:
            q = 10 - e
            assert q >= 0 and A * (q + 2) % 12 == 0
            tails.append((tuple(x + 1 for x in prefix), lower + 1, A, A * q))
            continue
        if u < 4:
            upper = A * (4 - u) + 3 - u
        else:
            upper = (4 * u - 6 - e) // (u - 4)
        for t in range(lower, upper + 1):
            m = t + u - 3
            P = A * (t + 1)
            q = (4 - u) * t + 4 * u - 6 - e
            if q < 0 or P % m:
                continue
            v = P // m
            degree = tuple(x + 1 for x in prefix + (t,))
            row = (degree, m, v, q, v * q)
            if v * (q + 2) % 12:
                excluded_by_rr.append(row)
            else:
                sporadic.append(row)

sporadic.sort(key=lambda row: (len(row[0]), row[0]))
assert len(sporadic) == 27
assert len(tails) == 5
assert max(row[2] for row in sporadic) == 32
assert [row[0] for row in sporadic if row[2] == 32] == [(2,) * 7]

print("| Degree tuple | m | v | q | b |")
print("|---|---:|---:|---:|---:|")
for degree, m, v, q, b in sporadic:
    print(f"| {degree} | {m} | {v} | {q} | {b} |")
print("\nInfinite tails: fixed prefix, minimum final degree, v, b")
for row in tails:
    print(row)
print("\nTuples excluded only by Riemann-Roch congruence:")
for row in excluded_by_rr:
    print(row)
