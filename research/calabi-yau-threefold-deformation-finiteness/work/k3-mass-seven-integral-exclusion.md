# Integral root mass seven equality exclusion

Date: 2026-10-16. Status: proved by a complete partition and edge argument. The integral equality case with coefficient sum seven is empty. This complements the [integral root coefficient sum below seven lemma](k3-integral-root-mass.md); the proof below is self-contained.

## Statement

Let \(S\) be a projective K3 surface, and let \(R_1,\ldots,R_r\) be distinct smooth rational curves with negative-definite intersection matrix. Suppose that

\[
N=\sum_{i=1}^r a_iR_i,
\qquad a_i\in\mathbf Z_{>0},
\qquad \sum_i a_i=7.
\tag{1}
\]

There is no integral ample divisor \(J\) satisfying

\[
J^2=2,
\qquad JR_i=1\quad\text{for every }i,
\tag{2}
\]

for which \(J+N\) is represented by a reduced effective divisor \(A\) with \(A^2=0\).

Indeed, the resulting numerical equality configuration is already impossible: no simple graph with positive integer weights \(a_i\) of total seven can satisfy

\[
C=2I-\operatorname{Adj},
\qquad q=Ca,
\qquad q_i\le3\quad\text{for every }i,
\qquad a^{\mathsf T}Ca=16.
\tag{3}
\]

This combinatorial assertion does not require positive definiteness or the ADE classification.

## Geometric reduction

Set \(C_{ii}=2\) and \(C_{ij}=-R_iR_j\) for \(i\ne j\). The positive definiteness of \(C\), applied to each two-by-two principal minor, gives \(R_iR_j\in\{0,1\}\). Thus \(C\) is the matrix of a simple graph as in (3).

Reducedness gives \(AR_i\ge-2\): if \(R_i\) is a component of \(A\), its coefficient is one and all other components contribute nonnegatively; otherwise \(AR_i\ge0\). Consequently,

\[
AR_i=JR_i+NR_i=1-q_i\ge-2,
\qquad q_i\le3.
\tag{4}
\]

Moreover, \(JN=7\), so the proposed equality \(A^2=0\) forces

\[
0=J^2+2JN+N^2=16+N^2,
\qquad a^{\mathsf T}Ca=-N^2=16.
\tag{5}
\]

It therefore suffices to exclude (3).

## Partition proof

Write

\[
s_i=\sum_{j\sim i}a_j,
\qquad E=\sum_{\{i,j\}\text{ an edge}}a_i a_j.
\tag{6}
\]

Since \(s_i\le7-a_i\), the bound on \(q_i\) implies

\[
3\ge q_i=2a_i-s_i\ge3a_i-7,
\qquad a_i\le3.
\tag{7}
\]

The required quadratic equality is equivalent to

\[
E=\sum_i a_i^2-8.
\tag{8}
\]

First suppose that every weight is at most two, and let \(k\) be the number of weight-two vertices. Each such vertex has a neighbor, because an isolated weight-two vertex would have \(q_i=4\). Let \(m_{21}\) and \(m_{22}\) count edges joining weights two and one, and edges joining two weight-two vertices, respectively. Counting incidences at weight-two vertices gives

\[
m_{21}+2m_{22}\ge k,
\qquad E\ge2m_{21}+4m_{22}\ge2k.
\tag{9}
\]

As \(\sum_i a_i^2=7+2k\), it follows that

\[
a^{\mathsf T}Ca=2\left(\sum_i a_i^2-E\right)\le14,
\tag{10}
\]

contrary to (3).

If a weight-three vertex occurs, the positive integer partitions of seven leave exactly four possibilities. At any weight-three vertex, (7) requires \(s_i\ge3\), so its incident edges contribute \(3s_i\ge9\) to \(E\). The complete remaining classification is therefore:

| Weight partition | Required \(E\) from (8) | Contradiction |
| --- | ---: | --- |
| \((3,3,1)\) | \(11\) | Every possible edge product is divisible by three, so \(E\) is divisible by three. |
| \((3,2,2)\) | \(9\) | Every possible edge product is even, so \(E\) is even. |
| \((3,2,1,1)\) | \(7\) | The edges incident to the weight-three vertex already contribute at least nine. |
| \((3,1,1,1,1)\) | \(5\) | The edges incident to the weight-three vertex already contribute at least nine. |

Every case is impossible. This proves the assertion.

## Scope

The argument excludes the integer coefficient equality case under (1) and (2). It uses only the necessary reducedness bound \(AR_i\ge-2\); no further restriction on adjacency among components of \(A\) is needed. It does not classify rational nonintegral coefficients or a nonzero nef part in a Zariski decomposition.
