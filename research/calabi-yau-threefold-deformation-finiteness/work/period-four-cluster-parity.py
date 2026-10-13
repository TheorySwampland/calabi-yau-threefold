"""Finite congruence certificates for period-four-cluster-parity.md."""

from itertools import permutations, product
from math import lcm


def omega(left, right, modulus):
    return (left[0]*right[2] + left[1]*right[3]
            - left[2]*right[0] - left[3]*right[1]) % modulus


def transvect(vector, argument, modulus):
    coefficient = omega(vector, argument, modulus)
    return tuple((x + coefficient*v) % modulus
                 for x, v in zip(argument, vector))


def qvalue(form, vector):
    return (vector[0]*vector[2] + vector[1]*vector[3]
            + sum(a*b for a, b in zip(form, vector))) % 2


forms = [form for form in product(range(2), repeat=4)
         if (form[0]*form[2] + form[1]*form[3]) % 2 == 1]
assert forms == [(0, 1, 0, 1), (0, 1, 1, 1), (1, 0, 1, 0),
                 (1, 0, 1, 1), (1, 1, 0, 1), (1, 1, 1, 0)]
qstar = (1, 0, 1, 1)
assert forms.index(qstar) == 3

# Differences of odd forms span all sixteen linear forms.
span = {(0, 0, 0, 0)}
for form in forms[1:]:
    difference = tuple(x ^ y for x, y in zip(forms[0], form))
    span |= {tuple(x ^ y for x, y in zip(vector, difference))
             for vector in tuple(span)}
assert len(span) == 16


def form_permutation(vector):
    vector = tuple(x % 2 for x in vector)
    delta = vector[2:] + vector[:2]
    answer = []
    for form in forms:
        moved = tuple(a ^ b for a, b in zip(form, delta))
        answer.append(forms.index(form if qvalue(form, vector) else moved))
    return tuple(answer)


for vector in product(range(2), repeat=4):
    if any(vector):
        permutation = form_permutation(vector)
        assert sum(i != j for i, j in enumerate(permutation)) == 2
        for index, form in enumerate(forms):
            for argument in product(range(2), repeat=4):
                assert qvalue(form, transvect(vector, argument, 2)) == \
                    qvalue(forms[permutation[index]], argument)


def permutation_order(permutation):
    visited = set()
    answer = 1
    for start in range(len(permutation)):
        if start in visited:
            continue
        current = start
        length = 0
        while current not in visited:
            visited.add(current)
            length += 1
            current = permutation[current]
        answer = lcm(answer, length)
    return answer


def permutation_parity(permutation):
    return sum(permutation[i] > permutation[j]
               for i in range(len(permutation))
               for j in range(i + 1, len(permutation))) % 2


order_six = [permutation for permutation in permutations(range(6))
             if permutation_order(permutation) == 6]
assert order_six and all(permutation_parity(permutation)
                         for permutation in order_six)


def family_vector(n):
    return [(1, n, 0, 0), (0, 1, 3, 0), (1, 1-n, 3, 0),
            (2, 1-2*n, 3, 0), (0, 0, 0, 1), (0, 0, 1, 0),
            (-3, 1, 0, 0), (-3, 1, 1, 0), (-3, 1, 2, 0)]


expected_edge = [
    [(0, 1), (1, 5), (0, 5), (1, 5), (2, 5),
     (0, 4), (4, 5), (0, 5), (4, 5)],
    [(4, 5), (1, 5), (1, 4), (1, 5), (2, 5),
     (0, 4), (4, 5), (0, 5), (4, 5)],
]
for n in [0, 1]:
    vectors = family_vector(n)
    assert all(qvalue(qstar, vector) == 1 for vector in vectors)
    permutation = [form_permutation(vector) for vector in vectors]
    edges = [tuple(i for i, j in enumerate(perm) if i != j)
             for perm in permutation]
    assert edges == expected_edge[n]
    reached = {0}
    while True:
        expanded = reached | {v for edge in edges
                              if set(edge) & reached for v in edge}
        if expanded == reached:
            break
        reached = expanded
    assert reached == {0, 1, 2, 4, 5}
    block = tuple(range(6))
    for perm in permutation[2:6]:
        block = tuple(block[perm[i]] for i in range(6))
    assert permutation_order(block) == 5
    assert block[3] == 3

for n in [0, 1, 2]:
    vectors = family_vector(n)
    reached = {(1, 0, 0, 0)}
    frontier = list(reached)
    while frontier:
        argument = frontier.pop()
        for vector in vectors:
            moved = transvect(vector, argument, 3)
            if moved not in reached:
                reached.add(moved)
                frontier.append(moved)
    assert reached == set(product(range(3), repeat=4)) - {(0, 0, 0, 0)}

print("PASS: odd-form action, order-six parity, exact S5 image, mod-three transitivity")
