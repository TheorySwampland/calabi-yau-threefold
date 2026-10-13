# Naturality of the canonical null current

## Result and domain

The unique Ricci-flat boundary maximizer is independent of the Kähler direction used to approach its null class. It therefore gives an intrinsic current associated with that class and the Calabi–Yau volume. The assignment is homogeneous and equivariant under actual automorphisms.

Use the residual setting
\[
W=\ker(c_2(X)\cdot-),\qquad \dim W=3,
\]
with the accepted positive second-Chern current face and absence of effective \(c_2\)-null divisors. Let \(\mathscr K_b\) consist of the classes \(D\) in the relative interior of the nef null face that admit a positive closed \((1,1)\)-current with bounded local potentials. For every \(D\in\mathscr K_b\),
\[
D^3=0,\qquad D^2=\kappa_Dc_2(X),\qquad \kappa_D>0.
\tag{1}
\]
The cone \(\mathscr K_b\) is stable under positive scaling, addition, and pullback by automorphisms. It contains the nonempty open cones furnished by positive sums of three independent Hölder Green currents. No assertion that it equals the entire relative interior is required.

Fix the smooth Calabi–Yau probability measure \(\mu\). For a Kähler form \(\omega\), of class \(H\), let \(\omega_{D,t,H}\) be the Ricci-flat metric in \(D+tH\), normalized by
\[
\omega_{D,t,H}^3=(D+tH)^3\mu.
\]
The accepted action and coercivity theorems give a positive bounded-potential current
\[
\mathsf P_{D,H}=\lim_{t\downarrow0}\omega_{D,t,H},
\tag{2}
\]
and strong \(W^{1,2}\) convergence of normalized potentials for any fixed smooth background metric. The limit is the unique normalized maximizer of the boundary functional, not the only positive current in \(D\).

**Theorem.** The current in (2) is independent of \(H\) and of its Kähler representative. Write it as \(\mathsf P_D\). For \(\lambda>0\) and \(g\in\operatorname{Aut}(X)\),
\[
\boxed{\mathsf P_{\lambda D}=\lambda\mathsf P_D,\qquad
g^*\mathsf P_D=\mathsf P_{g^*D}.}
\tag{3}
\]
These are equalities of currents.

## Weighted second-Chern classes

Fix a bounded positive reference current \(P\in D\). For another bounded positive current
\[
Q=P+dd^c\chi\in D,
\]
the three positive closed curve currents
\[
S_0=P^2,\qquad S_1=P\wedge Q,\qquad S_2=Q^2
\tag{4}
\]
all have class \(D^2\). Their products with \(P\) and \(Q\) vanish, since the corresponding positive measures have total mass \(D^3=0\).

The compact truncation lemma of [quotient-null-interior-rigidity.md](quotient-null-interior-rigidity.md#a-compact-dirichlet-principle) applies to each \(S_j\). It gives
\[
d\bigl(F(\chi)S_j\bigr)=0
\tag{5}
\]
for every bounded Borel \(F\). In particular \(\chi S_j\) is closed.

Moreover,
\[
[\chi S_j]\in\mathbb R\,c_2(X).
\tag{6}
\]
Indeed, first add a constant to arrange \(0\le\chi\le M\). Then \(\chi S_j\) is a positive closed subcurrent of \(MS_j\). The positive second-Chern ray is a face of the positive curve-current cone, as proved in [quotient-null-extremal.md](quotient-null-extremal.md#a-compact-face-of-the-current-cone), so its class lies on that ray. Subtracting the added constant proves (6) without a sign restriction.

Define the scalar \(b_j(\chi)\) by
\[
[\chi S_j]=b_j(\chi)D^2.
\tag{7}
\]
For every Kähler form \(\omega\),
\[
\frac{\int_X\chi S_j\wedge\omega}{D^2H}=b_j(\chi).
\tag{8}
\]
Thus this normalized pairing depends on the potential and the currents, but not on \(H\) or its representative. Closedness in (5), rather than merely the numerical class of \(S_j\), is essential here.

## Independence of the approach

The boundary functional for the reference \(P\), Kähler form \(\omega\), and volume \(\mu\) is
\[
J_{D,H}(\chi)=
\frac13\int_X\chi(Q^2+Q\wedge P+P^2)\wedge\omega
-D^2H\int_X\chi\,d\mu,
\tag{9}
\]
on bounded \(\chi\) for which \(Q=P+dd^c\chi\ge0\). Equations (7)–(8) give the exact identity
\[
\boxed{\displaystyle
\frac{J_{D,H}(\chi)}{D^2H}
=\frac{b_0(\chi)+b_1(\chi)+b_2(\chi)}3
-\int_X\chi\,d\mu.}
\tag{10}
\]
The right side has the same admissible domain for every Kähler approach.

The action theorem identifies every Ricci-flat boundary cluster with a maximizer of (9), and the [fixed-metric coercivity theorem](quotient-null-hessian-coercivity.md#the-actual-ricci-flat-boundary-limit) makes that maximizer unique after fixing the smooth-volume mean. Multiplication by the positive constant \(D^2H\) does not change a maximizer. Equation (10) therefore proves that every Kähler approach selects the same current \(\mathsf P_D\).

This proof does not require full support of a second-Chern current, extremality of its particular representative, or an unconstrained Hessian equation.

## Homogeneity and equivariance

Uniqueness of the Ricci-flat metric in a Kähler class gives
\[
\omega_{\lambda D,t,H}
=\lambda\,\omega_{D,t/\lambda,H}.
\tag{11}
\]
Both sides have class \(\lambda D+tH\), and their volume forms agree. Passing to the unique current limits proves the first equality in (3).

Every automorphism preserves the normalized Calabi–Yau volume \(\mu\). Indeed its action on a nowhere vanishing holomorphic volume form is multiplication by a constant of unit modulus, as follows by integrating its volume form over \(X\). Hence
\[
g^*\omega_{D,t,H}
=\omega_{g^*D,t,g^*H}.
\tag{12}
\]
Pullback by a fixed automorphism commutes with weak convergence of currents. Equation (12), followed by independence of the Kähler approach, proves the second equality in (3). \(\square\)

## Boundary behavior at a rigid Green ray

There is also a useful boundary statement requiring no new uniform potential estimate. Suppose \(\alpha\) is a nonzero Green eigenclass with unique positive representative \(T_\alpha\), as established in [quotient-null-rigidity.md](quotient-null-rigidity.md), and
\[
D_j\in\mathscr K_b,\qquad D_j\longrightarrow\alpha.
\]
Then
\[
\boxed{\mathsf P_{D_j}\longrightarrow T_\alpha
\quad\text{weakly as currents}.}
\tag{13}
\]
The positive currents \(\mathsf P_{D_j}\) have uniformly bounded mass against a fixed Kähler square because their classes converge. Every subsequence therefore has a weakly convergent subsubsequence. Its limit is positive, closed, and has class \(\alpha\), so it equals \(T_\alpha\) by Green-ray rigidity. This proves (13) for the whole sequence.

In particular, whenever a normalized cohomological orbit approaches such a ray,
\[
\lambda^{-n}g^{n*}D\longrightarrow a\alpha_+,\qquad a>0,
\]
equivariance and homogeneity identify its canonical currents and give
\[
\lambda^{-n}g^{n*}\mathsf P_D
=\mathsf P_{\lambda^{-n}g^{n*}D}
\longrightarrow aT_+.
\tag{14}
\]
This is an intrinsic compatibility with the already established Green currents.

## Relation to the measured null direction

For the accepted moderate orbit square \(R\), every \(\mathsf P_D\) satisfies
\[
\mathsf P_D\wedge R=0.
\tag{15}
\]
Its global potential difference from a bounded positive reference in the same class is constant on almost every prescribed null plaque, and every bounded Borel function of that difference reweights \(R\) to a closed current. These are applications of the accepted compact truncation theorem; the new selection does not change their scope.

Equations (3), (10), and (13) provide canonical currents compatible with the actual group action. They do not make the local holomorphic-motion extensions canonical: different ambient extensions can still agree on the selected measured carrier. Nor do they prove that the normalized squares \(\mathsf P_D^2/\kappa_D\) are independent of \(D\), that these squares have full support, or that \(\mathsf P_D\) is smooth. Such additional conclusions require further equations or admissible variations.
