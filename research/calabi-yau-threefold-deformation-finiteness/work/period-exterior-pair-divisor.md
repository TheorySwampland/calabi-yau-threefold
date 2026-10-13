# The finite-pair exterior root has determinant divisor one

Date: 2026-10-14. Status: exact calculations in the actual fixed Hurwitz markings of the exterior. Neither finite-pair root retains the growing determinant divisor of the [three- and four-conifold cuts](period-exterior-cut-divisor.md). Each has a length-two word whose displacement determinant equals minus one. A separate [integral trace-pairing argument](period-exterior-pair-spectrum.md) excludes a positive-outer five-punctured carrier by preventing loss of the original mixed node's forbidden nilpotent part.

## Actual marked root

Use the exterior tuple and matrices of the [cut-divisor note](period-exterior-cut-divisor.md#exterior-tuple):

\[
(T',A_c,C,E,R,K)
=(T',\tau_a,\tau_c,\tau_e,\tau_r,K),\qquad
T' A_c C E R K=I.
\tag{1}
\]

Here \(A_c=\tau_a\) is distinguished from the constant order-six matrix \(\tau_w\tau_d\). Set

\[
\bar C=R^{-1}CR,\qquad \bar E=R^{-1}ER,\qquad
U=A_cR,\qquad V=CR.
\tag{2}
\]

Number the adjacent Hurwitz moves from one and use \(H_i:(X,Y)\mapsto(Y,Y^{-1}XY)\), tracking the original marking labels through each move. The chronological sequence \((H_4,H_3)\) transforms (1) to

\[
(T',A_c,R,\bar C,\bar E,K).
\]

Cutting the now adjacent \((a,r)\)-pair therefore leaves the actual product-one root tuple

\[
\boxed{(T',U,\bar C,\bar E,K).}
\tag{3}
\]

The single move \(H_4\) gives \((T',A_c,C,R,\bar E,K)\). Cutting the \((c,r)\)-pair leaves

\[
\boxed{(T',A_c,V,\bar E,K).}
\tag{4}
\]

These are restrictions to definite fixed curves pulled back through the displayed braids. Simply deleting the paired entries from (1), without conjugating the intervening entries, would give a different and generally incorrect subgroup.

## Unit determinant witness

For an arbitrary vector \(v=(x,y,z,t)^t\), direct calculation gives

\[
\boxed{\det(\tau_vK-I)=-x^2,}
\tag{5}
\]

and

\[
\operatorname{tr}(\tau_vK)
=3+x^2-(t-3x)^2+(t-3x)y-y^2.
\tag{6}
\]

Since \(R\) commutes with \(K\), conjugating \(C\) by \(R^{-1}\) does not change the characteristic polynomial of its product with \(K\). Both \(a\) and \(R^{-1}c=c+r\) have first coordinate one. Thus, for the groups of (3) and (4), respectively,

\[
\det(\bar C K-I)=-1,\qquad
\det(A_c K-I)=-1.
\tag{7}
\]

Consequently, for every positive integer \(n\),

\[
\boxed{q(G_{a,n})=q(G_{c,n})=1.}
\tag{8}
\]

This is an exact gcd calculation, not merely a polynomial gcd or a numerical sample. It shows that treating a finite pair as a node loses the growing-divisor mechanism completely.

## Short-word spectrum

Let \(g_a=\bar C K\) and \(g_c=A_c K\). Their traces are

\[
t_a=-n^2-n-3,\qquad t_c=-n^2-3n-5.
\tag{9}
\]

Symplectic reciprocity and (7) give their full characteristic polynomials:

\[
\chi_g(X)=X^4-tX^3+(2t-3)X^2-tX+1,
\qquad t=t_a\text{ or }t_c.
\tag{10}
\]

Both words have four distinct real eigenvalues off the unit circle. Indeed, dividing by \(X^2\) and writing \(Y=X+X^{-1}\) gives

\[
Y^2-tY+2t-5=0,
\qquad
Y_\pm=\frac{t\pm\sqrt{(t-4)^2+4}}2.
\tag{11}
\]

For \(t\le-5\), one has \(Y_+>2\) and \(Y_-<t-2<-2\). Therefore one reciprocal eigenvalue pair is positive and the other negative, with neither pair on the unit circle.

Each word can be represented by a fixed simple curve surrounding its indicated conifold marking and the \(K\)-marking, after a fixed stable-selection braid. These particular curves cannot pinch in a sequence of actual polarized component limits: the required unit-modulus node spectrum is absent. This is a restriction on degeneration curves, not a contradiction from the local puncture classes of the five-punctured root. A polarized representation may have hyperbolic nonperipheral words.

## Stronger continuation

The remaining formal Hodge profile \((a,b)=(1/6,5/6)\) from the previous note does not yield an actual positive-energy pair-root limit. The [companion argument](period-exterior-pair-spectrum.md) uses integrality of word traces and absolute irreducibility to show that the nonzero matrix \(K^6-I\) cannot converge to zero. Polarized sign forces precisely that disappearance. Unlike the determinant divisor, this obstruction survives in both groups with \(q=1\).

The new [symbolic certificate](period-exterior-pair-divisor.py) verifies the two exact Hurwitz sequences and product relations, (5)–(7), both characteristic polynomials (10), and the companion note's identities \(\operatorname{tr}((K^6-I)U)=\operatorname{tr}((K^6-I)V)=6\). It does not rerun the previous cut-divisor certificate.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-exterior-pair-divisor.py
```
