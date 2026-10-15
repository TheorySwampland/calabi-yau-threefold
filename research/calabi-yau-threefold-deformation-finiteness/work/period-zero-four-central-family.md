# A central four-conifold family with fixed opposite MUM content

Date: 2026-10-16. Batch 36. The remaining configuration with one positive five-conifold branch and one zero-outer four-conifold branch is not excluded by its central product relation, primitive positive four-factor condition, full quadratic refinement, or bounded cubic content on the positive carrier. The explicit integral family below satisfies all these algebraic conditions for every \(n\ge2\). Its opposite positive MUM boundary is integrally conjugate to one fixed matrix of cubic content \(36\).

This is an abstract family of four-factor decompositions. It is not asserted to be an actual Hurwitz-transported subtuple of the prescribed ten-puncture representation. No five-factor decomposition of the opposite boundary or polarized global realization is constructed.

## The remaining configuration and orientation

In the \(K=1\), positive \(C^5\) plus zero-outer \(C^4\) row of the [single-carrier reduction](period-single-carrier-global-reduction.md#count-the-remaining-positions), the new [single-five theorem](period-single-five-conifold-branch.md) gives total middle degree two on the positive branch and a positive regular unipotent external boundary. Thus the zero-outer four-conifold branch has total middle degree one.

Orient the central three-point relation as

\[
T_nB_5B_4=I.
\tag{1}
\]

Here \(B_5^{-1}\) is the positive five-conifold carrier's boundary, while \(B_4\) is the product of the four positive conifold factors on the other branch. That branch itself sees external boundary \(B_4^{-1}\).

The original MUM cluster preserves its canonical line or canonical Lagrangian plane. The [central quotient normal form](period-central-mum-quotient.md#integral-normal-form), with scalar signs removed, therefore leaves positive regular MUM as one possible type for \(B_4\). The following family realizes that algebraic possibility with the same original matrix \(T_n\).

## Coordinate and quadratic refinement

Use the ordered integral basis

\[
(e_1,e_2,f_2,f_1),\qquad
J=
\begin{pmatrix}
0&0&0&1\\
0&0&1&0\\
0&-1&0&0\\
-1&0&0&0
\end{pmatrix},
\qquad
\omega(v,w)=v^tJw,
\qquad S=-J.
\tag{2}
\]

Write \(k=2n\), and let

\[
U(a,p,q,z)=
\begin{pmatrix}
1&-ap-q&p&z\\
0&1&0&p\\
0&-a&1&q\\
0&0&0&1
\end{pmatrix}.
\tag{3}
\]

Every matrix in (3) with integral parameters is integral symplectic. Its characteristic polynomial is \((X-1)^4\), and

\[
\bigl(U(a,p,q,z)-I\bigr)^3
=-ap^2\,e_1e_1^tJ.
\tag{4}
\]

It is regular precisely when \(ap\ne0\). The sign of the coefficient in (4) is its cubic primitive sign in the stated convention.

The prescribed original MUM is

\[
T_n^{-1}=U(1,k,0,0),
\qquad
(T_n-I)^3=k^2e_1e_1^tJ.
\tag{5}
\]

In this reordered basis, the full family's quadratic refinement is

\[
q_{\mathrm{full}}(x_1,x_2,x_3,x_4)
=x_1x_4+x_2x_3+x_1+x_4+x_3
\pmod2.
\tag{6}
\]

The canonical line has primitive generator \(e_1\), with \(q_{\mathrm{full}}(e_1)=1\).

## Four primitive positive factors

For every \(n\ge2\), take

\[
\begin{aligned}
v_1&=(0,0,1,0)^t,\\
v_2&=(-3,1,18,0)^t,\\
v_3&=(-1,1,15,0)^t,\\
v_4&=(k-1,1,12,0)^t.
\end{aligned}
\tag{7}
\]

Every vector has a coordinate equal to one and is therefore primitive. Direct substitution gives \(q_{\mathrm{full}}(v_i)=1\). Consequently each positive transvection

\[
\tau_{v_i}=I+v_iv_i^tJ
\tag{8}
\]

preserves the same quadratic refinement as the prescribed family.

The four vectors span

\[
W=e_1^\perp=\langle e_1,e_2,f_2\rangle.
\tag{9}
\]

Their integral span has index two in \(W\cap\mathbf Z^4\): all three-by-three minors are even, and the minor of the first three columns in coordinates \((e_1,e_2,f_2)\) is \(-2\). In particular, the primitive radical generator \(e_1\) need not belong to the four-vector lattice itself.

Their product is exactly

\[
\boxed{
B_4:=\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4}
=U(-8,k-2,20k-34,k^2-8k+8).
}
\tag{10}
\]

Hence

\[
(B_4-I)^4=0,\qquad
(B_4-I)^3=8(k-2)^2e_1e_1^tJ.
\tag{11}
\]

For \(n\ge2\), this is positive regular MUM. Its cubic content is \(8(k-2)^2\), which grows with \(n\). The zero-outer branch is allowed to lose part of this exact Jordan structure in its pure limit; it is not an absolutely irreducible carrier where the rank-four lattice lemma would retain the cubic block.

On the canonical quotient \(W/\mathbf Re_1\), in basis \((e_2,f_2)\), the four projected vectors are

\[
f_2,\quad e_2+18f_2,\quad e_2+15f_2,\quad e_2+12f_2.
\tag{12}
\]

They are independent of \(n\), and their product is

\[
\overline B_4=
\begin{pmatrix}1&0\\8&1\end{pmatrix}
=\tau_{f_2}^{-8}.
\tag{13}
\]

Thus the zero-outer branch's external quotient, \(\overline B_4^{-1}\), has positive width eight. This has the required sign for a middle elliptic cusp. Equation (13) is a quotient calculation, not a transfer of its Jordan form across the central collar.

## The opposite MUM has fixed integral conjugacy class

Set

\[
q_5=-11k+16,\qquad
z_5=-12k^2+24k-8,
\]

and define

\[
\boxed{
B_5=U(9,2,q_5,z_5).
}
\tag{14}
\]

The multiplication law for (3) gives

\[
B_5B_4=U(1,k,0,0)=T_n^{-1},
\tag{15}
\]

so (1) holds exactly. Moreover,

\[
(B_5-I)^3=-36e_1e_1^tJ,\qquad
(B_5^{-1}-I)^3=36e_1e_1^tJ.
\tag{16}
\]

Therefore the central-side operator \(B_5\) is negative regular MUM, and the opposite carrier boundary \(B_5^{-1}\) is positive regular MUM of cubic content \(36\), independently of \(n\).

This bounded content is strengthened to a fixed integral conjugacy class. For any parameters,

\[
U(a,0,c,0)\,U(m,p,q,z)\,U(a,0,c,0)^{-1}
=U(m,p,q-ap,z-2cp).
\tag{17}
\]

Since \(k=2n\), both \(q_5/2\) and \(z_5/4\) are integers. Put

\[
G_n=
U\left(\frac{q_5}{2},0,\frac{z_5}{4},0\right)
=
U(-11n+8,0,-12n^2+12n-2,0).
\tag{18}
\]

Then

\[
\boxed{
G_nB_5G_n^{-1}=U(9,2,0,0),
\qquad
G_nB_5^{-1}G_n^{-1}=U(9,2,0,0)^{-1}.
}
\tag{19}
\]

Thus the opposite boundary can be kept fixed in an integral symplectic normalization while \(n\) grows. All three central matrices preserve the common canonical flag. Both \(B_4\) and \(B_5\) preserve (6): the former is a product of its preserving transvections, and the latter follows from (15) and the refinement-preserving original \(T_n\).

The conjugator \(G_n\) is used only to establish integral conjugacy of the boundary. No boundedness of \(G_n\) in the original MUM frame, or comparison of period flags across the infinite attachment, is asserted.

## What the family leaves open

The example satisfies the exact central relation, the canonical flag alternative, four positive primitive integral conifold factors, the full-family quadratic refinement, the required quotient sign, and a fixed integral conjugacy class on the opposite positive MUM boundary. Therefore those constraints alone cannot exclude the \(K=1\), positive-\(C^5\) plus zero-outer-\(C^4\) position.

Three additional conditions have not been established:

* The four factors in (7) need not be the factors selected by an embedded four-point cut after a Hurwitz transport of the prescribed ten-point tuple.
* The fixed matrix in (19) has not been factored into the required five positive primitive conifolds with an absolutely irreducible positive component.
* No compatible polarized horizontal degeneration across the two infinite-order central attachments has been constructed.

In particular this is not a counterexample to the desired global finiteness statement. It isolates why the central relation and cubic-content argument cannot settle this remaining position without more input from the actual marking orbit, the five-factor side, or period compatibility.

## Certificate

The fresh [symbolic certificate](period-zero-four-central-family.py) verifies (7)–(19), primitivity, preservation of the full quadratic refinement, the quotient width eight, and the vanishing-lattice index two. It runs as

    uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-zero-four-central-family.py

Only this new certificate is used. No previous certificate is rerun.
