"""Exact matrix and finite graph certificate for the natural root subgroup."""

from collections import deque

import sympy as sp


def reduced(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


j2 = sp.Matrix([[0, 1], [-1, 0]])
j4 = sp.diag(j2, j2)


def tau(vector):
    vector = sp.Matrix(vector)
    return sp.eye(4) + vector * vector.T * j4


q = sp.diag(sp.Matrix([[1, 0], [-1, 1]]), sp.Matrix([[1, -1], [1, 0]]))
a = tau([3, 0, 1, 0])
b = tau([3, -1, 1, 0])
p = (q * a * b).inv()
w = sp.Matrix([0, 0, 1, 0])
assert q**6 == tau([0, 1, 0, 0])**6
assert p**4 == tau([3, -2, 0, 0])**2
for matrix in [a, b, q**6, p**-4]:
    assert matrix * w == w
    assert matrix.T * j4 * matrix == j4

r0 = sp.Matrix([[1, 0], [-1, 1]])
a0 = sp.Matrix([[1, 9], [0, 1]])
b0 = sp.Matrix([[4, 9], [-1, -2]])
c0 = sp.Matrix([[7, 9], [-4, -5]])
assert r0 * a0 * b0 == c0.inv()
assert a[:2, :2] == a0 and b[:2, :2] == b0
assert (q**6)[:2, :2] == r0**6
assert (p**-4)[:2, :2] == (r0 * a0 * b0)**2
d = sp.diag(3, 1)
s_integer = sp.Matrix([[0, -1], [1, 0]])
t_integer = sp.Matrix([[1, 1], [0, 1]])
v_integer = s_integer * t_integer
aa = t_integer**3
assert d.inv() * a0 * d == aa
assert d.inv() * r0 * d == s_integer * aa * s_integer.inv()
assert d.inv() * b0 * d == v_integer.inv() * aa * v_integer


def canonical(matrix):
    positive = tuple(entry % 3 for entry in matrix)
    negative = tuple(-entry % 3 for entry in matrix)
    return min(positive, negative)


def multiply(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return canonical((a * e + b * g, a * f + b * h,
                      c * e + d * g, c * f + d * h))


identity = canonical((1, 0, 0, 1))
s = canonical(s_integer)
t = canonical(t_integer)
v = multiply(s, t)
vv = multiply(v, v)
assert multiply(s, s) == identity
assert multiply(vv, v) == identity
assert s != identity and v != identity and vv != identity
elements = {identity}
queue = deque([identity])
while queue:
    element = queue.popleft()
    for generator in [s, v]:
        new = multiply(element, generator)
        if new not in elements:
            elements.add(new)
            queue.append(new)
elements = sorted(elements)
assert len(elements) == 12


def s_coset(element):
    return ("s", min(element, multiply(element, s)))


def v_coset(element):
    return ("v", min(element, multiply(element, v), multiply(element, vv)))


def midpoint(element):
    return ("m", element)


edges = []
for element in elements:
    edges.extend([(s_coset(element), midpoint(element)),
                  (midpoint(element), v_coset(element))])
graph = {}
for index, (source, target) in enumerate(edges):
    graph.setdefault(source, []).append((target, index, 1))
    graph.setdefault(target, []).append((source, index, -1))
root = midpoint(identity)
seen = {root}
queue = deque([root])
tree = set()
while queue:
    source = queue.popleft()
    for target, edge, _ in graph[source]:
        if target not in seen:
            seen.add(target)
            queue.append(target)
            tree.add(edge)
non_tree = [edge for edge in range(len(edges)) if edge not in tree]
labels = {edge: index + 1 for index, edge in enumerate(non_tree)}
assert (len(seen), len(edges), len(non_tree)) == (22, 24, 3)


def modular_path(word):
    element = identity
    result = []
    for letter in word:
        generator = {"s": s, "v": v, "V": vv}[letter]
        new = multiply(element, generator)
        vertex = s_coset(element) if letter == "s" else v_coset(element)
        for source, target in [(midpoint(element), vertex),
                               (vertex, midpoint(new))]:
            for destination, edge, sign in graph[source]:
                if destination == target:
                    if edge in labels:
                        result.append(sign * labels[edge])
                    break
            else:
                raise AssertionError("Missing graph edge")
        element = new
    assert element == identity
    return reduced(result)


word_a = list("svsvsv")
word_r = ["s"] + word_a + ["s"]
word_b = ["V"] + word_a + ["v"]
assert modular_path(word_a) == [2]
assert modular_path(word_r) == [-1]
assert modular_path(word_b) == [-3]

# Stallings core: vertices 0,...,5 and u=6. Labels a,b,r are 1,2,3.
core_edges = [(i, 3, (i + 1) % 6) for i in range(6)]
core_edges += [(0, 1, 0), (0, 2, 0), (1, 1, 6), (6, 2, 5)]
transition = {}
for source, label, target in core_edges:
    for start, signed, end in [(source, label, target),
                               (target, -label, source)]:
        assert (start, signed) not in transition
        transition[start, signed] = end
assert len(core_edges) - 7 + 1 == 4
assert (2, 1) not in transition


def core_path(word):
    vertex = 0
    for letter in word:
        vertex = transition[vertex, letter]
    return vertex


z_word = [3] * 6
h_word = [3, 1, 2] + [-3] * 5
t_word = [3, 1, 2] * 2
for word in [[1], [2], z_word, h_word, t_word]:
    assert core_path(word) == 0
assert reduced(h_word + z_word + [1, 2]) == t_word
assert reduced(t_word + [-2, -1] + [-3] * 6) == h_word
print("PASS: exact peripheral powers and parabolic projection")
print("PASS: modular graph has rank 3, and a,r,b are its free basis")
print("PASS: folded core has rank 4 and the displayed generators are free")
print("CONCLUSION: K is free of rank 4 and its parabolic projection is injective")
