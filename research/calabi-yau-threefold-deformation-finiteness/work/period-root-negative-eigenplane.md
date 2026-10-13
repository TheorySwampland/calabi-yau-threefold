# The negative eigenplane cannot occur on an actual root

Date: 2026-10-14. This excludes the entire mixed-node case with outer weight \(1/2\) in [the signed three-transvection classification](period-three-positive-node-sign.md#remaining-root-profile), for every actual four-puncture root cut from the fixed six-puncture representation. The obstruction is integral linear algebra: its required two-dimensional \(-1\)-eigenspace would force an Eisenstein norm to be \(6\) modulo \(9\). No Hodge realization, bounded braid search, or spectral-gap estimate is used in this exclusion.

## Exact root

Use the integral symplectic split basis and convention of [the two-transvection root calculation](period-root-two-transvection.md#split-coordinate):

\[
J=J_2\oplus J_2,
\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
\tau_v=I+vv^tJ,
\]

\[
Q=
\begin{pmatrix}1&0\\-1&1\end{pmatrix}
\oplus
\begin{pmatrix}1&-1\\1&0\end{pmatrix}.
\tag{1}
\]

An actual remaining root has product-one tuple

\[
(Q,\tau_a,\tau_b,P),
\qquad
P=(Q\tau_a\tau_b)^{-1}.
\tag{2}
\]

Write \(a=(x,z,y,h)^t\). The [invariant lattice of the fixed image group](period-crossing-congruence.md#group-invariant) gives

\[
a,b\in\mathbf Z^4,
\qquad 3\mid x.
\tag{3}
\]

The split change of basis preserves the original first coordinate, so the divisibility assertion is unchanged. It survives arbitrary transport words and changes of marking in the original representation. The quadratic invariant modulo two is not needed here.

**Proposition.** For every pair in (2) satisfying (3),

\[
\boxed{\dim\ker(P+I)\le1.}
\tag{4}
\]

In particular, an actual root cannot have the locally admissible mixed node consisting of a positive conifold block at eigenvalue one and a semisimple two-dimensional block at eigenvalue minus one.

## Kernel reduction

Put

\[
M=Q\tau_a\tau_b=P^{-1},
\qquad
m=a^tJb,
\qquad
V=(a\ b),
\qquad
C=\begin{pmatrix}1&m\\0&1\end{pmatrix}.
\]

Multiplying the two transvections gives

\[
M+I=(Q+I)+QVCV^tJ.
\tag{5}
\]

The matrix \(Q+I\) is invertible. Set

\[
K=(Q+I)^{-1}Q,
\qquad
H=V^tJKV.
\]

Equation (5) gives the exact equality of nullities

\[
\dim\ker(M+I)
=\dim\ker(I_4+KVCV^tJ)
=\dim\ker(I_2+HC).
\tag{6}
\]

For completeness, the last equality uses the general maps between the kernels of \(I+YZ\) and \(I+ZY\): multiplication by \(Z\) in one direction and by \(-Y\) in the other are inverse. Here \(Y=KVC\) and \(Z=V^tJ\). No independence assumption on \(a,b\) is needed.

If the nullity in (6) were at least two, the two-by-two matrix would vanish. Since \(C\) is invertible, this would give

\[
H=-C^{-1}
=\begin{pmatrix}-1&m\\0&-1\end{pmatrix}.
\tag{7}
\]

In particular, \(a^tJKa=-1\).

## Integral obstruction

Directly from (1),

\[
K=
\begin{pmatrix}1/2&0\\-1/4&1/2\end{pmatrix}
\oplus
\frac13\begin{pmatrix}2&-1\\1&1\end{pmatrix}.
\tag{8}
\]

Consequently the diagonal entry required by (7) is

\[
a^tJKa=-\frac{x^2}{4}+\frac{E(y,h)}3,
\qquad E(y,h)=y^2-yh+h^2.
\tag{9}
\]

Thus a two-dimensional \(-1\)-eigenspace would force

\[
\boxed{3x^2-4E(y,h)=12.}
\tag{10}
\]

Because \(3\mid x\), reduction modulo nine gives

\[
E(y,h)\equiv6\pmod9.
\tag{11}
\]

This cannot hold for an integral Eisenstein norm. Indeed, \(3\mid E(y,h)\) implies \(y+h\equiv0\pmod3\), because \(E(y,h)\equiv(y+h)^2\pmod3\). Write \(y=-h+3t\). Then

\[
E(y,h)=3h^2-9ht+9t^2
\equiv3h^2\pmod9
\in\{0,3\}\pmod9,
\tag{12}
\]

contradicting (11). This proves \(\dim\ker(M+I)\le1\). Finally, \(P+I=P(M+I)\) has the same kernel dimension, proving (4).

Equivalently, the symmetric Cayley form is

\[
J(Q-I)(Q+I)^{-1}
=
\begin{pmatrix}-1/2&0\\0&0\end{pmatrix}
\oplus
\frac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
\tag{13}
\]

Equation (7) would require its restriction to the two retained vectors to have diagonal entries \(-2\), and (10) is the first such requirement.

## Consequence for the root profile

The three locally admissible positive-outer-energy profiles had node parameter \(D=0,2,4\). The \(D=4\) profile specifically requires a semisimple \(-1\)-plane, so (4) excludes every actual root of that type. Only

| Node parameter | Node type | Outer degree | Middle degree |
| ---: | --- | ---: | ---: |
| \(0\) | Positive MUM | \(5/6\) | \(1\) |
| \(2\) | Positive mixed conifold, outer weight \(1/4\) | \(1/12\) | \(1\) |

remain as possible positive-energy profiles. This improves the local list without asserting that either remaining row is realized by a VHS.

For an independently normalized pure component limit with positive outer energy, [the full-character comparison](period-constant-root-pair.md#root-reduction) identifies its irreducible representation with an exact root restriction and preserves all peripheral Jordan forms. The exclusion therefore applies to such limits as well. It is not being inferred from semicontinuity of the \(-1\)-eigenspace dimension, which alone would allow that dimension to increase.

The result leaves the MUM and order-four mixed cases open in general, and does not exclude the separate zero-outer-energy pattern or bound the parameter of the full ten-puncture family.

## Certificate

The [new symbolic certificate](period-root-negative-eigenplane.py) checks (5), (8), (9), (13), and the possible Eisenstein-norm residues modulo nine. It checks only these new identities and does not rerun an earlier root example.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-root-negative-eigenplane.py
```
