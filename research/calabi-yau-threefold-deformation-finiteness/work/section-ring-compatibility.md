# A compatible projective smoothing

The lexicographic connected sum \(C_6\#C_6\) has an explicit projective smoothing to a smooth complete intersection of four quadrics in \(\mathbb{P}^7\). The construction removes every cross-block monomial and the gluing quartic simultaneously. It provides an actual compatible deformation beyond the families in [section-ring-smoothing.md](section-ring-smoothing.md), but does not establish smoothability of \(C_7\#C_7\) or of the proposed high-degree family \(K_r\).

## Central matrix

Use coordinates \(x_0,\ldots,x_7\), with the first block on \(0,\ldots,5\), the second on \(0,1,2,3,6,7\), and gluing facet \(0123\). Put

\[
A=x_0x_2,\qquad B=x_1x_3.
\]

The Stanley–Reisner ideal is

\[
I_0=(x_4x_6,x_4x_7,x_5x_6,x_5x_7,
Ax_4,Ax_6,Bx_5,Bx_7,AB).
\]

Indeed each cyclic six-vertex block is the join of two triangular circles, with its two cubic nonfaces; the connected sum adds the cross-block quadrics and the removed facet. These nine generators are precisely the \(2\times2\) minors of

\[
M_0=
\begin{pmatrix}
0&x_4&x_5\\
x_6&B&0\\
x_7&0&A
\end{pmatrix}.
\]

Its \(h\)-vector and Hilbert series are

\[
h(C_6\#C_6)=(1,4,6,4,1),\qquad
\operatorname{Hilb}_{S/I_0}(z)
=\frac{(1+z)^4}{(1-z)^4}
=\frac{(1-z^2)^4}{(1-z)^8}.
\]

Thus the central ring has exactly the Hilbert series of a complete intersection of four quadrics, including every graded piece rather than only its Hilbert polynomial.

## Deformation equation

Give the base parameter \(t\) degree zero. For quadratic forms \(Q_{11},Q_{12},Q_{21},Q_{22}\), define

\[
M(t)=
\begin{pmatrix}
t&x_4&x_5\\
x_6&B+tQ_{11}&tQ_{12}\\
x_7&tQ_{21}&A+tQ_{22}
\end{pmatrix},\qquad
I(t)=I_2(M(t)).
\]

Every minor is homogeneous in the projective coordinates: the matrix entry degrees are \(r_i+c_j\), with \(r=c=(0,1,1)\). Its central ideal is exactly \(I_0\).

When \(t\) is invertible, eliminating the first row and column gives the four Schur-complement equations

\[
\begin{aligned}
F_{11}&=t(B+tQ_{11})-x_4x_6,\\
F_{12}&=t^2Q_{12}-x_5x_6,\\
F_{21}&=t^2Q_{21}-x_4x_7,\\
F_{22}&=t(A+tQ_{22})-x_5x_7.
\end{aligned}
\]

They generate the entire determinantal ideal after inverting \(t\). In particular the cubic and quartic generators become redundant. The quartic itself changes to

\[
(B+tQ_{11})(A+tQ_{22})-t^2Q_{12}Q_{21},
\]

so its central factorization imposes no surviving factorization on the general fibre.

## Explicit smooth member

For \(r=0,1,2,3\), let

\[
D_r=\sum_{i=0}^{7}(i+1)^r x_i^2.
\]

Choose

\[
\begin{aligned}
Q_{11}&=D_0+x_4x_6-B,&
Q_{12}&=D_1+x_5x_6,\\
Q_{21}&=D_2+x_4x_7,&
Q_{22}&=D_3+x_5x_7-A.
\end{aligned}
\]

Then at \(t=1\) the four Schur equations are exactly \(D_0,D_1,D_2,D_3\). Let \(V=((i+1)^r)_{0\le r\le3,\,0\le i\le7}\). Every four columns of this Vandermonde matrix are independent. Hence a projective common zero of the \(D_r\) has at least five nonzero coordinates: otherwise its coordinate squares would give a nonzero kernel vector supported on at most four independent columns. At every such point the Jacobian

\[
2V\operatorname{diag}(x_0,\ldots,x_7)
\]

has rank four. The common zero scheme is nonempty of dimension three, since coordinatewise squaring \(\mathbb{P}^7\to\mathbb{P}^7\) is finite and surjective and the equations are the inverse image of the linear \(\mathbb{P}^3\) cut out by \(Vy=0\). This proves that the \(t=1\) fibre is everywhere smooth. Consequently the generic fibre is a smooth complete intersection of four quadrics.

## Flatness

Localize the base at zero:

\[
R=\mathbb{C}[t]_{(t)},\qquad
E=R[x_0,\ldots,x_7]/I(t).
\]

Each graded piece \(E_d\) is a finite module over the discrete valuation ring \(R\). Its generic dimension is the degree-\(d\) coefficient of the Hilbert series of four quadrics. Its dimension modulo \(t\) is the same number, by the central Hilbert series above. A finite module over \(R\) is a direct sum of a free module and cyclic torsion modules \(R/(t^k)\); each torsion summand would strictly increase the special dimension over the generic dimension. Thus \(E_d\) is free for every \(d\), and \(E\) is flat over \(R\).

Taking relative \(\operatorname{Proj}\), finite presentation and openness of flatness give a flat projective family after shrinking the base around zero. Its generic fibre is smooth. Properness then allows removal of the finitely many nonzero nonsmooth fibres. This is a genuine one-parameter projective smoothing of \(\operatorname{Proj}\mathbb{C}[C_6\#C_6]\). No regularity or terminality assumption on the total space enters the proof.

## Smooth fibre

Adjunction and the Koszul resolution give

\[
K_X\cong\mathcal{O}_X,\qquad
H^1(X,\mathcal{O}_X)=H^2(X,\mathcal{O}_X)=0,
\qquad H^0(X,\mathcal{O}_X)=\mathbb{C}.
\]

The smooth fibre is therefore a connected projective Calabi–Yau threefold. The Lefschetz hyperplane theorem gives \(\operatorname{Pic}(X)=\mathbb{Z}[H]\). Its Chern class is

\[
c(T_X)=\frac{(1+H)^8}{(1+2H)^4}
=1+4H^2-8H^3,
\]

where the expression is truncated in dimension three. Hence

\[
H^3=16,\qquad c_2(X)\cdot H=64,\qquad
\chi_{\mathrm{top}}(X)=-128,\qquad
(h^{1,1},h^{2,1})=(1,65).
\]

This is the familiar complete-intersection deformation class, not an additional class with the numerical invariants of \(K_r\).

## Compatibility mechanism and limit

At first order the four cross-block quadrics change in precisely the two joining directions already found. The other two cross-block equations acquire their smoothing terms at second order, through \(t^2Q_{12}\) and \(t^2Q_{21}\). The same minors force compatible cubic and quartic corrections. The example therefore shows concretely why restricted first-order images and a factored central gluing quartic do not establish an all-order obstruction.

The unrestricted rank-one matrix construction does not iterate to arbitrary cyclic blocks. If \(a=n-4\) and \(b=m-4\) count the exclusive vertices, the direct analogue would be an \((a+1)\times(b+1)\) rank-one matrix with a scalar top-left entry. After this entry becomes invertible, an arbitrary lower block gives \(ab\) independent Schur equations. The required projective threefold has codimension \(a+b\). For \(a,b\ge2\), the equality \(ab=a+b\) holds only for \(a=b=2\). For \(C_7\#C_7\), the naive construction gives nine equations where codimension six is required. Its degree \(26\) also excludes any nondegenerate complete-intersection fibre in \(\mathbb{P}^9\), since six equations of degree at least two would have degree at least \(64\). Additional structured relations would be essential; the present matrix proof supplies none.

The next unequal case \(C_6\#C_7\) has \(h=(1,5,9,5,1)\), degree \(21\), matching the known Huneke–Ulrich Calabi–Yau format described in [section-ring.md](section-ring.md#construction-limit). A matching Hilbert series alone does not produce a flat degeneration. The subsequent [explicit Huneke–Ulrich construction](section-ring-hu.md) supplies that missing degeneration using a different sparse specialization and higher-order perturbation. The [unprojection continuation](section-ring-unprojection.md) gives an algebraic induction but retains reducible fibers in its direct form. No iteration to smoothings of \(K_r\) is established.

The available unprojection presentation also needs a grading distinction. [Böhm–Papadakis, Theorem 1.1](https://arxiv.org/pdf/0912.2151), realizes stellar subdivision as the quotient by a regular element \(z\) of positive degree \(d-1\). Setting \(z\) equal to a nonzero scalar recovers the original ring only as an ungraded algebra; this is not a homogeneous projective family with a degree-zero base coordinate. Their [cyclic-polytope theorem, Theorem 3.3](https://doi.org/10.18910/6731), increases the vertex count of a single cyclic polytope. Neither cited statement supplies a projective connected-sum smoothing operation.

## Next format

The failed specialization below records the original attempt. The later [successful construction](section-ring-hu.md) changes the sparse matrix and proves preservation of the exact central ideal by sixteen saturation identities.

For the degree-\(21\) case, set \(u=x_4\), \(v=x_5\), \(p=x_6\), \(q=x_7\), \(r=x_8\). The Huneke–Ulrich format consists of six quadrics \(YX\) and a cubic \(\operatorname{Pf}(Y)\), with \(Y\) skew of size six and \(X\) a column of six linear forms; its smooth Calabi–Yau construction is given in [Schenck–Stillman–Yuan, §3.1](https://arxiv.org/abs/2011.10871). A possible starting specialization is

\[
Z_0=\begin{pmatrix}p&q&r\\q&0&0\\r&0&0\end{pmatrix},
\qquad
Y_0=\begin{pmatrix}0&Z_0\\-Z_0^{\mathsf T}&0\end{pmatrix},
\qquad
X_0=(u,0,0,v,0,0)^{\mathsf T}.
\]

Then \(Y_0X_0=(pv,qv,rv,-pu,-qu,-ru)^{\mathsf T}\) gives all six cross-block quadrics, while \(\operatorname{Pf}(Y_0)=\pm\det Z_0=0\). The missing nine cubic generators and gluing quartic must arise in a saturated flat limit.

Even this specialization requires structured corrections. For example, hold \(Y_0\) fixed and replace \(X_0\) by \((u,tx_0,tx_1,v,tx_2,tx_3)^{\mathsf T}\). The first two equations become \(pv+t(qx_2+rx_3)\) and \(qv\). Their linear combination forces

\[
q\bigl(pv+t(qx_2+rx_3)\bigr)-p(qv)
=t(q^2x_2+qrx_3).
\]

Thus saturation by \(t\) introduces \(q^2x_2+qrx_3\), whose two monomials survive in the desired Stanley–Reisner ring. This elementary perturbation has the wrong flat limit. Simultaneous corrections to \(Y\) and \(X\) would have to remove this problem while producing exactly the missing generators. No such corrections were completed in this batch.

## Reproduction

[section-ring-compatibility.m2](section-ring-compatibility.m2) checks the central matrix ideal, both Hilbert series, the explicit \(t=1\) ideal, and all four-column Vandermonde determinants. It ran successfully before promotion; promotion changed only the descriptive filename references. The flatness and everywhere-smoothness arguments are the proofs above, rather than extrapolation from a finite sample of fibres. Reproduce with `M2 --script section-ring-compatibility.m2` from this directory.
