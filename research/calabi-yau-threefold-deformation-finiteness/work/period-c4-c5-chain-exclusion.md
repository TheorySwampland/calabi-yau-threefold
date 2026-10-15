# The four-plus-five constant-root chain is impossible

Date: 2026-10-16. Batch 35. The remaining chain with a constant five-conifold root carrying one original conifold and one four-conifold child is excluded by an exact integral insertion identity. A positive conifold inserted into a negative regular MUM product, while preserving its characteristic polynomial, preserves the negative MUM sign. The central original-MUM component requires the opposite sign restriction.

This argument uses the actual matrices on each side of a collar and a conjugacy-invariant sign. It does not compare their normalized Hodge frames. The finite \(C^4\) classification and its cubic-content bound are unnecessary for this exclusion.

## Input and orientation

Use the convention
\[
\omega(x,y)=x^{\mathsf T}Jy,\qquad
N_v=v v^{\mathsf T}J,\qquad
\tau_v=I+N_v.
\]
The central exact relation is
\[
T_nB_4B_5=I,\qquad
\chi_{B_4}(X)=\chi_{B_5}(X)=(X+1)^4.
\]
The four-conifold carrier sees \(B_4^{-1}\), whose square is positive MUM; hence \(B_4^2\) is negative MUM.

The [central quotient theorem](period-central-mum-quotient.md) starts from the canonical invariant line or Lagrangian supplied by the original-MUM cluster theorem. It gives a common complete canonical symplectic flag and implies:
\[
\boxed{\ B_5^2\text{ cannot be negative regular MUM.}\ }
\tag{1}
\]
Only this exact conclusion is needed below. A coordinate account, including its integrality input, is included after the insertion proof.

For the proposed five-conifold root, write \(C=\tau_v\) for its original positive conifold and \(Q_4'\) for the boundary seen by its positive four-conifold child. Put
\[
A=(Q_4')^{-1}.
\]
Thus \(A^2\) is negative regular MUM and \(\chi_A=(X+1)^4\). The root sees \(B_5^{-1}\), \(C\), and \(A\). Choosing compatible based peripheral loops gives
\[
B_5^{-1}CA=I,\qquad B_5=CA,
\tag{2}
\]
or the alternate cyclic ordering gives \(B_5=AC\). Both forms have the same consequence. The conifold in (2) is positive; it is not replaced by its inverse.

## An integral flag coordinate

In the primitive symplectic flag basis \((e_1,f_2,e_2,f_1)\), the alternating matrix is
\[
J_*=
\begin{pmatrix}
0&0&0&1\\
0&0&-1&0\\
0&1&0&0\\
-1&0&0&0
\end{pmatrix}.
\]
Every unipotent symplectic matrix preserving this complete flag has the form
\[
U(a,d,b,c)=
\begin{pmatrix}
1&a&b&c\\
0&1&d&ad-b\\
0&0&1&a\\
0&0&0&1
\end{pmatrix}.
\tag{3}
\]
Its two simple coefficients \(a,d\) add under multiplication. If \(R=U-I\), then
\[
R^3=a^2d\,E_{14},\qquad
(U^2-I)^3=8a^2d\,E_{14}.
\tag{4}
\]
Here \(E_{14}=N_{e_1}\). Regularity is equivalent to \(ad\ne0\), and the square has negative MUM sign exactly when \(d<0\).

For an integral regular unipotent matrix, its canonical rational isotropic flag has a primitive integral symplectic adapted basis. Thus all four entries \(a,d,b,c\) in (3) can be taken integral. No Hodge-frame bound is involved.

## Isospectral insertion

**Lemma.** Let \(A\in\operatorname{Sp}_4(\mathbb Z)\) have one Jordan block with eigenvalue \(-1\). Let \(C=\tau_v\) be positive. If
\[
\chi_{CA}(X)=(X+1)^4,
\]
then
\[
v\in\ker(A+I)^2.
\tag{5}
\]
Moreover, for \(B=CA\) or \(AC\) with this characteristic polynomial,
\[
\boxed{\quad
(B^2-I)^3=(A^2-I)^3-8N_{(A+I)v}.
\quad}
\tag{6}
\]

To prove this, put \(U=-A\), \(R=U-I\), and choose its integral flag form (3). For \(j=1,2,3\), set
\[
q_j=\omega(v,R^jv).
\]
The rank-one determinant identity gives
\[
\det(tI-CU)
=(t-1)^4
-t\bigl(q_1(t-1)^2+q_2(t-1)+q_3\bigr).
\tag{7}
\]
Thus the characteristic-polynomial hypothesis is equivalent to \(q_1=q_2=q_3=0\).

Write \(v=(v_1,v_2,v_3,v_4)^{\mathsf T}\). Equation (4) gives
\[
q_3=-a^2d\,v_4^2.
\]
Since \(a,d\ne0\), it follows that \(v_4=0\). With this condition imposed,
\[
q_1=d\,v_3^2,
\]
hence \(v_3=0\). This proves (5): \(v\) lies in the canonical Lagrangian plane spanned by the first two basis vectors.

Write \(v=(x,y,0,0)^{\mathsf T}\). Its transvection has flag parameters
\[
C=U(0,-y^2,-xy,x^2).
\]
The product \(CU\), and also \(UC\), therefore has simple coefficients
\[
a_{\mathrm{new}}=a,\qquad d_{\mathrm{new}}=d-y^2.
\tag{8}
\]
Also
\[
(A+I)v=-Rv=-ay\,e_1.
\]
Combining these identities with (4) proves (6). The same determinant polynomial applies to either product order.

In particular, if
\[
(A^2-I)^3=-\mu_A N_k,\qquad \mu_A>0,
\]
where \(k\) is the primitive integral generator of its canonical line, then (5) gives
\[
(A+I)v=tk,\qquad t\in\mathbb Z.
\]
Equation (6) becomes
\[
\boxed{\quad
(B^2-I)^3=-(\mu_A+8t^2)N_k.
\quad}
\tag{9}
\]
Thus \(B\) is automatically regular and retains the negative MUM sign. Its canonical line and Lagrangian are the same as those of \(A\). No regularity assumption on \(B\) was needed in the hypothesis.

## Constant-root chain

Apply the lemma to the actual root relation (2). Both \(A\) and \(B_5\) have characteristic polynomial \((X+1)^4\), and \(A^2\) is negative regular MUM. Consequently
\[
B_5^2\text{ is negative regular MUM}.
\]
This contradicts (1), and excludes the proposed chain.

The two uses of \(B_5\) need only be related by the actual flat transport along the branch. Negative regular MUM sign is invariant under real symplectic conjugation. The relative normalized frames may diverge along either collar; no bounded comparison of them enters the proof.

This applies to the precise three-point root carrying the external node, one original conifold, and the four-conifold child. Reduction of other possible five-conifold trees to this form is a separate Hodge and stability argument.

## Central coefficient

For clarity, the exact central obstruction can be read directly once the common complete flag is known. In the basis used in (3), the original matrix is
\[
T_n=U(-2n,1,0,0).
\]
Put \(U_4=-B_4\), \(U_5=-B_5\). Since the negative regular square of \(B_4\) forces its middle coefficient to be a negative integer, write
\[
U_4=U(a_4,-h,b_4,c_4),\qquad h\in\mathbb Z_{\ge1}.
\]
The central relation becomes \(T_nU_4U_5=I\). Additivity of the simple coefficients yields
\[
a_5=2n-a_4,\qquad d_5=h-1\ge0.
\tag{10}
\]
If \(B_5^2\) were negative regular MUM, its single Jordan block would make this preserved complete flag its canonical flag, and (4) would require \(d_5<0\). This proves the contradiction.

The integral unit in the middle coefficient of the original \(T_n\) is decisive. A general real negative coefficient for \(B_4\) would not by itself imply \(h\ge1\).

## What the finite class bound adds

Conditional on the classification input used in the [four-conifold bound](period-four-conifold-mum-bound.md),
\[
\mu(B_4^2)=8a_4^2h\le1152
\]
in absolute value. Thus \(|a_4|\le12\). For \(n\ge7\), equation (10) has \(a_5\ne0\) and gives the explicit alternatives:
\[
\begin{array}{ll}
h\ge2:&B_5^2\text{ is positive regular MUM, with }
\mu(B_5^2)=8(2n-a_4)^2(h-1)
\ge8(2n-12)^2;\\[2mm]
h=1:&B_5^2-I\text{ is square-zero of rank two with indefinite primitive form.}
\end{array}
\tag{11}
\]
For the second claim, \(U_5-I\) has square zero; the primitive-form minor on the classes of the second and fourth basis vectors has determinant \(-a_5^2<0\).

The finite child classification does not itself bound the cubic content after crossing the conifold root. Formula (9) permits the increase \(8t^2\). In a fixed adapted lattice, primitive vectors \(v=(1,y,0,0)\) let \(|t|=|ay|\) grow arbitrarily. This observation concerns abstract integral insertions, with no assertion about the actual \(\Gamma_n\)-orbit. What propagates through the root and gives the contradiction is the sign.

## Certificate and scope

The new [exact certificate](period-c4-c5-chain-exclusion.py) verifies the flag normal form, the original \(T_n\) change of basis, the central coefficient formulas, the rank-two alternative, the determinant insertion formula for both orders, and the cubic insertion identity. The argument excluding the constant-root chain depends on the central invariant-flag theorem and the specified three-point topology. It does not depend on the external five-orbit classification, an outer-energy decay rate, or a common bounded normalization across an infinite-order collar.
