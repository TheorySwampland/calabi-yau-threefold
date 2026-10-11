# A Huneke–Ulrich smoothing of a cyclic connected sum

## Result

The Stanley–Reisner threefold of
\[
K=\partial C_4(6)\#\partial C_4(7)
\]
has an actual projective smoothing to the degree-\(21\) Huneke–Ulrich Calabi–Yau threefold in \(\mathbf P^8\). This extends the complete-intersection example in [section-ring-compatibility.md](section-ring-compatibility.md). The result is a new explicit degeneration to a known Calabi–Yau deformation class; it does not establish smoothability of arbitrary connected sums or settle deformation finiteness.

The construction below gives one homogeneous family directly. Its essential device is to preserve finitely many saturation certificates while adding a general perturbation at higher order. A separate exact initial-ideal identity explains how the sparse Huneke–Ulrich presentation was found.

## Central ring

Work over \(\mathbf C\), with
\[
S=\mathbf C[a,b,c,d,u,v,p,q,r],\qquad A=ac,\quad B=bd.
\]
All nine variables have ordinary degree one. Take the cyclic order \((a,b,c,d,u,v)\) on the first block and \((a,b,c,d,r,q,p)\) on the second, and glue along the facet \(abcd\). The Stanley–Reisner ideal is
\[
\begin{aligned}
I_K=(
&up,uq,ur,vp,vq,vr,\\
&Au,Bv,Bp,Ar,Aq,Bq,adq,bpr,cpr,AB).
\end{aligned}
\]
The six quadrics forbid edges between the two exclusive vertex sets. The next nine monomials are the missing triangles in the two cyclic blocks, and \(AB\) removes the identified facet. The coordinate convention differs from the lexicographic convention only by interchanging the first and last exclusive vertices of the seven-vertex block.

Connected-sum additivity of the interior \(h\)-entries gives
\[
h_K=(1,5,9,5,1),\qquad
\operatorname{Hilb}_{S/I_K}(z)
=\frac{1+5z+9z^2+5z^3+z^4}{(1-z)^4}.
\tag{1}
\]

## Target format

For a general alternating \(6\times6\) matrix \(Y_*\) and a column \(X_*\) of six linear forms in nine variables, the ideal
\[
(Y_*X_*,\operatorname{Pf}Y_*)
\]
defines a smooth Huneke–Ulrich Calabi–Yau threefold. Its ring has Hilbert series (1), and its Hodge numbers are \((h^{1,1},h^{2,1})=(1,52)\). The universal ring in the fifteen matrix entries and six vector entries is Gorenstein and Cohen–Macaulay of dimension \(16\); these threefolds are general sections by twelve linear forms. These format facts are the external geometric input from [Schenck–Stillman–Yuan, §3.1](https://arxiv.org/html/2011.10871v3#S3.SS1).

## Sparse section and initial ideal

Define an alternating matrix \(Y_0\) by its nonzero upper entries
\[
(Y_0)_{12}=q,\quad
(Y_0)_{13}=(Y_0)_{25}=p,\quad
(Y_0)_{14}=(Y_0)_{26}=r,\quad
(Y_0)_{34}=d,\quad (Y_0)_{56}=a,
\]
and put \(X_0=(u,v,b,0,0,c)^{\mathsf T}\). Its Huneke–Ulrich ideal is
\[
J=(qv+pb,-qu+rc,-pu,-ru-B,-pv+A,-rv,adq).
\tag{2}
\]
In particular \(\operatorname{Pf}Y_0=adq\), because the two other potentially nonzero contributions cancel.

In addition to its seven displayed generators, \(J\) contains
\[
Au,Bv,Bp,Ar,bpr,cpr,AB,Aq+bp^2,Bq+cr^2.
\tag{3}
\]
These memberships follow from the polynomial identities in the next section at \(t=1\). Give \(u,v,q\) weight one and every other variable weight zero, taking greatest-weight initial forms. The initial monomials of (2)–(3) generate exactly \(I_K\), so
\[
I_K\subseteq\operatorname{in}_w(J).
\]
The exact calculation in [section-ring-hu.m2](section-ring-hu.m2) verifies that \(S/J\) has dimension four, degree \(21\), and the full Hilbert series (1). Hilbert-series equality therefore proves
\[
\operatorname{in}_w(J)=I_K.
\tag{4}
\]
This uses equality in every graded degree, rather than only agreement of Hilbert polynomials. It supplies a projective flat degeneration of the singular section (2) to the required central scheme. The next construction additionally supplies smooth general fibers.

## Direct one-parameter construction

Give the parameter \(t\) ordinary degree zero. Define an alternating matrix \(Y(t)\) by
\[
Y_{12}=tq,\quad Y_{13}=Y_{25}=tp,\quad
Y_{14}=Y_{26}=tr,\quad Y_{34}=d,\quad Y_{56}=a,
\]
and set
\[
X(t)=(u,v,t^2b,0,0,t^2c)^{\mathsf T}.
\]
Write \(H_i\) for the six entries of \(Y(t)X(t)\), and \(P=\operatorname{Pf}Y(t)\). Explicitly,
\[
\begin{aligned}
H_1&=tqv+t^3bp,& H_2&=-tqu+t^3cr,\\
H_3&=-tpu,& H_4&=-tru-t^2B,\\
H_5&=-tpv+t^2A,& H_6&=-trv,\qquad P=tadq.
\end{aligned}
\tag{5}
\]
The quadrics obtained by dividing the \(H_i\) by \(t\) are weighted homogenizations for (4). In particular the correction terms for \(qu\) and \(qv\) appear at second order.

The following identities give all the additional generators of \(I_K\) after saturation:
\[
\begin{aligned}
uH_5-vH_3&=t^2Au,\\
uH_6-vH_4&=t^2Bv,\\
rH_3-pH_4&=t^2Bp,\\
rH_5-pH_6&=t^2Ar,\\
pH_1+qH_5&=t^2(Aq+tbp^2),\\
rH_2-qH_4&=t^2(Bq+tcr^2),\\
rH_1+qH_6&=t^3bpr,\\
pH_2-qH_3&=t^3cpr,\\
-tAH_4-r(uH_5-vH_3)&=t^3AB.
\end{aligned}
\tag{6}
\]
Together with (5), these identities say that every monomial generator of \(I_K\) is the \(t=0\) value of a homogeneous polynomial \(g(t)\) for which
\[
t^eg(t)\in(H_1,\ldots,H_6,P),\qquad 1\le e\le3,
\tag{7}
\]
with an explicit polynomial linear combination witnessing the membership.

Choose an alternating matrix \(U\) and a column \(V\), both with linear-form entries, and define
\[
Y'(t)=Y(t)+t^4U,\qquad X'(t)=X(t)+t^4V.
\tag{8}
\]
Let \(H'_i\) be the entries of \(Y'X'\), let \(P'=\operatorname{Pf}Y'\), and put
\[
\mathcal J=(H'_1,\ldots,H'_6,P'):t^\infty
\subset\mathbf C[t,a,b,c,d,u,v,p,q,r].
\tag{9}
\]
The differences \(H'_i-H_i\) and \(P'-P\) are divisible by \(t^4\). Applying any fixed certificate (7) to the perturbed generators gives
\[
t^eg(t)+t^4E(t)
=t^e\bigl(g(t)+t^{4-e}E(t)\bigr).
\]
The bracket belongs to \(\mathcal J\), and its value at zero is still \(g(0)\), since \(e\le3\). Hence the special ideal satisfies
\[
I_K\subseteq\mathcal J_0.
\tag{10}
\]
This is an all-order argument: it uses actual polynomial matrix data and their saturation, not only first-order deformation classes.

At \(t=1\), the coefficient map
\[
(U,V)\longmapsto(Y(1)+U,X(1)+V)
\]
is an affine translation of the full parameter space of Huneke–Ulrich linear data. Choose \((U,V)\) in the nonempty open set for which these data give a smooth expected-dimension threefold. The resulting one-parameter family meets that open set at \(1\), so its generic fiber is a smooth Huneke–Ulrich threefold and has Hilbert series (1).

## Flatness and exact central fiber

Let \(D=\mathbf C[t]_{(t)}\), and localize the quotient by (9) over \(D\). Saturation makes multiplication by \(t\) injective. Every ordinary homogeneous piece is a finite torsion-free module over the discrete valuation ring \(D\), hence a free module. Its special dimension equals its generic rank. Thus the quotient is flat over \(D\), and the full Hilbert series of \(S/\mathcal J_0\) is (1).

By (10) there is a graded surjection
\[
S/I_K\longrightarrow S/\mathcal J_0.
\]
Its source and target have the same dimension in every graded degree. Therefore \(\mathcal J_0=I_K\). Taking relative \(\operatorname{Proj}\) gives the claimed flat projective smoothing over \(D\). Since (9) is a finitely generated homogeneous ideal, flatness extends to an open neighborhood of zero in the affine parameter line. Properness makes the image of the relative nonsmooth locus closed; deleting its finitely many nonzero points gives an ordinary algebraic one-parameter smoothing.

In particular this construction does not require a general transitivity theorem for smoothing nonisolated affine singularities. The special fiber, flatness, and generic smoothness belong to the same family (8)–(9).

## Numerical consequence and verification

For the smooth fiber \(X\), with its hyperplane class \(H\),
\[
H^3=21,\qquad h^0(X,H)=9,\qquad
c_2(X)\cdot H=12h^0(X,H)-2H^3=66.
\]
The target Hodge numbers above give \(e(X)=-102\). These values belong to the known Huneke–Ulrich family; this construction produces no new deformation class.

The reproduction command is

```sh
M2 --script research/calabi-yau-threefold-deformation-finiteness/work/section-ring-hu.m2
```

The script completed successfully over \(\mathbf Q\) in approximately \(0.29\) seconds. It checks ideal membership, full Hilbert-series equality, dimension and degree, the raw matrix product and Pfaffian, and all finite saturation identities (6). The argument that a general perturbation is smooth uses the cited geometric format theorem; it is not inferred from a numerical smoothness sample.

## Extension boundary

[section-ring-unprojection.md](section-ring-unprojection.md) gives an explicit Kustin–Miller presentation growing \(C_n\#C_m\) to \(C_n\#C_{m+1}\). Its straightforward homogeneous hyperplane family remains reducible. Turning that presentation into another smoothing requires a compatible deformation of the base ring, its center, and the unprojection map. The actual smoothing above does not by itself supply those additional data.

[section-ring-continuation.md](section-ring-continuation.md) constructs those additional data for \(C_7\#C_7\), producing a smooth degree-\(26\) Calabi–Yau threefold. The general connected-sum continuation remains unresolved.
