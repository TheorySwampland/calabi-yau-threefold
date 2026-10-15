# Character divisibility for a two-conifold product

Date: 2026-10-16. Batch 36. Status: exact arithmetic obstruction for arbitrary integral vectors. This is an independent strengthening; the actual geometric argument already forces the unipotent character and does not require this result.

## Convention

Work in the ordered basis \((e_1,e_2,f_1,f_2)\), with

\[
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},
\qquad S=-J,
\qquad \omega(v,w)=v^tJw,
\qquad \tau_v=I+vv^tJ.
\]

Thus \(S(\tau_v-I)=(Jv)(Jv)^t\) is positive semidefinite. Fix a positive integer \(n\) and put

\[
T_n=
\begin{pmatrix}
1&0&0&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1&-2n&1
\end{pmatrix},
\qquad B=T_n\tau_v\tau_w.
\tag{1}
\]

The vectors \(v,w\) are integral. They may depend on \(n\), with no bound on their size. The result therefore applies to positive primitive integral conifold vectors; primitivity is not needed for the proof.

## Determinant formula

Write

\[
v=(a,b,c,d)^t,\qquad w=(e,f,g,h)^t,
\qquad q=\omega(v,w),
\]

and define the integral minors

\[
A=ag-ce,\qquad P=bg-cf,\qquad C=ch-dg.
\]

Then

\[
\boxed{
\det(B-I)
=4n\left\{n\bigl(c^2+g^2+qcg-C^2-PC\bigr)-AP\right\}
\in4n\mathbf Z.
}
\tag{2}
\]

This identity is also useful without quasiunipotence. In particular, it makes no assumption that the two conifold vectors lie in the original MUM orthogonal hyperplane.

There is a structural explanation of the factor \(4n\). Let \(E_{ij}\) denote the matrix unit and set

\[
T_0=I+E_{42}=\tau_{f_2}^{-1},\qquad
H=-E_{14}-E_{23},\qquad Q=\tau_v\tau_w.
\]

Then \(T_n=T_0(I+2nH)\), and \(H\) has rank two. Consequently

\[
D(s)=\det\bigl(T_0(I+sH)Q-I\bigr)\in\mathbf Z[s]
\]

has degree at most two. Its constant term vanishes because \(T_0Q\) is a product of three rank-one transvections, so \(\operatorname{rank}(T_0Q-I)\le3\).

Put

\[
u=(af-eb,0,-P,A)^t.
\]

The three-factor adjugate identity is

\[
\operatorname{adj}(T_0Q-I)=uu^tJ.
\tag{3}
\]

For completeness, write \(F=[f_2\ v\ w]\). Multiplication of the three factors gives \(T_0Q-I=FRF^tJ\), where \(R\) is upper triangular with diagonal \((-1,1,1)\). If \(r\) is the vector of signed maximal minors of \(F\), Cauchy–Binet gives

\[
\operatorname{adj}(FRF^t)=-rr^t,
\qquad r=(P,-A,af-eb,0)^t,
\qquad Jr=u.
\]

Since \(\operatorname{adj}J=-J\), this proves (3), including all rank-degenerate cases.

The vector \(u\) is symplectically orthogonal to \(f_2,v,w\), hence \(T_0u=Qu=u\). The determinant derivative therefore gives

\[
D'(0)
=\operatorname{tr}\bigl(uu^tJT_0HQ\bigr)
=u^tJHu
=-2AP.
\tag{4}
\]

Thus \(D(s)=-2APs+Ks^2\) for an integer \(K\), and substitution of \(s=2n\) proves the divisibility. Formula (2) identifies

\[
K=c^2+g^2+qcg-C^2-PC.
\]

## Character constraint

For any symplectic matrix in dimension four, write

\[
\chi_B(\lambda)=\lambda^4-t\lambda^3+z\lambda^2-t\lambda+1,
\qquad t=\operatorname{tr}B.
\]

Evaluation at \(\pm1\) yields the exact identity

\[
\boxed{\det(B+I)=\det(B-I)+4\operatorname{tr}B.}
\tag{5}
\]

If \(B\) is quasiunipotent, its eigenvalues lie on the unit circle, so

\[
|\det(B-I)|=\prod_{j=1}^4|\lambda_j-1|\le16.
\tag{6}
\]

For \(n\ge5\), (2) and (6) force \(\det(B-I)=0\). Reciprocity gives \(\chi_B'(1)=2\chi_B(1)=0\), so \((\lambda-1)^2\) divides the character. The remaining monic integral reciprocal quadratic also has unit-circle roots. Hence

\[
\boxed{
\chi_B(\lambda)=(\lambda-1)^2(\lambda^2-k\lambda+1),
\qquad k\in\{-2,-1,0,1,2\}.
}
\tag{7}
\]

In particular,

\[
\operatorname{tr}B\in\{0,1,2,3,4\},
\qquad \det(B+I)=4\operatorname{tr}B.
\]

These are necessary characters, not a claim that every listed character or Jordan type is realizable.

## Scalar minus-one exclusion

If the semisimple part of \(B\) is \(-I\), then \(\chi_B(\lambda)=(\lambda+1)^4\) and \(\det(B-I)=16\). Formula (2) implies

\[
4n\mid16,
\qquad\text{hence}\qquad
\boxed{n\in\{1,2,4\}.}
\tag{8}
\]

Thus every scalar \(-I\) type is excluded as \(n\to\infty\). This includes the case where \(-B\) is regular unipotent with positive cubic form \(S(-B-I)^3\); no cubic-sign calculation is needed for the exclusion. The proof does not decide realizability, Jordan type, or polarization sign at the exceptional values \(n=1,2,4\).

## Certificate

The new [symbolic certificate](period-tc2-character-divisibility.py) verifies (2)–(5), the adjugate identity, and the five reciprocal characters. It passed once after completion. No earlier certificate was rerun.

Run from this research unit:

```sh
UV_CACHE_DIR=/tmp/calabi-yau-squarezero-uv-cache uv run --no-project --script work/period-tc2-character-divisibility.py
```
