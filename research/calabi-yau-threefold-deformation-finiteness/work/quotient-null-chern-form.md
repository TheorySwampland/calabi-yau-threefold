# A Ricci-flat second Chern form with a negative plane value

Date: 2026-10-14. Status: derived local obstruction with an explicit curvature tensor and a real-analytic Ricci-flat Kähler realization. It rules out pointwise positivity of the Chern–Weil second Chern form as a consequence of the local Ricci-flat equations. It does not construct a compact Calabi–Yau threefold with the prescribed jet or rule out another positive representative of its second Chern class. Independent review remains pending.

The scalar Chern–Weil trace \(c_2(\omega)\wedge\omega\) is nonnegative for a Ricci-flat Kähler metric. The form \(c_2(\omega)\) itself need not be a positive \((2,2)\)-form. The distinction matters for the null-current argument: its level-set and extremality statements require a positive closed curve current, so a scalar curvature density alone cannot replace the woven representative of \(c_2\).

## Curvature convention

At a unitary frame in complex dimension three, put
\[
e_i=i\,dz_i\wedge d\bar z_i,\qquad
\omega=e_1+e_2+e_3,\qquad
dV=e_1\wedge e_2\wedge e_3.
\tag{1}
\]
Write the Kähler curvature tensor as \(R_{i\bar j k\bar l}\), using the convention
\[
R_{i\bar j k\bar l}
=-\partial_i\partial_{\bar j}g_{k\bar l}
\]
at a normal holomorphic coordinate frame. For its curvature matrix \(\Theta\), the Chern–Weil convention is
\[
c_2(\omega)
=\frac{1}{8\pi^2}\left(
\operatorname{Tr}(\Theta\wedge\Theta)
-\operatorname{Tr}\Theta\wedge\operatorname{Tr}\Theta
\right).
\tag{2}
\]
Ricci-flatness gives \(\operatorname{Tr}\Theta=0\), so only the first term remains. An overall change in the sign convention for \(R\) does not change this quadratic expression.

Consider the tensor invariant under independent unitary rotation of the three coordinate axes. Its potentially nonzero entries are
\[
R_{i\bar i i\bar i}=a_i,
\qquad
R_{i\bar i j\bar j}
=R_{i\bar j j\bar i}=b_{ij}=b_{ji}
\quad(i\ne j),
\tag{3}
\]
together with the entries forced by the Kähler symmetries. The Ricci contraction vanishes exactly when
\[
a_i=-\sum_{j\ne i}b_{ij}.
\tag{4}
\]

## Plane coefficient

**Proposition.** For distinct \(i,j,k\), the coefficient of \(e_i\wedge e_j\) in the form (2) is
\[
\boxed{\quad
\frac{1}{4\pi^2}
\left(3b_{ij}^2+b_{ij}(b_{ik}+b_{jk})-b_{ik}b_{jk}\right).
\quad}
\tag{5}
\]

**Proof.** It suffices to take \((i,j,k)=(1,2,3)\). Write
\[
b=b_{12},\qquad c=b_{13},\qquad d=b_{23}.
\]
In the curvature matrix, a diagonal entry has the form
\[
\Theta_i^{\ i}=\sum_k r_{ik}\,dz_k\wedge d\bar z_k,
\quad r_{ii}=a_i,\quad r_{ik}=b_{ik}\ (k\ne i),
\]
and an off-diagonal entry is
\[
\Theta_i^{\ j}=b_{ij}\,dz_j\wedge d\bar z_i
\quad(i\ne j).
\]
Thus the diagonal terms in \(\operatorname{Tr}(\Theta\wedge\Theta)\) contribute
\[
-2\sum_i r_{i1}r_{i2}
=-2\bigl(b(a_1+a_2)+cd\bigr)
\]
to the \(e_1\wedge e_2\) coefficient. The two off-diagonal products with indices \(1,2\) contribute \(2b^2\). From (4), \(a_1+a_2=-2b-c-d\), so their sum is
\[
2\bigl(3b^2+b(c+d)-cd\bigr).
\]
Multiplication by \(1/(8\pi^2)\) proves (5). \(\square\)

Choose
\[
b_{12}=0,\qquad b_{13}=b_{23}=1,
\qquad (a_1,a_2,a_3)=(-1,-1,-2).
\tag{6}
\]
Then
\[
c_2(\omega)
=\frac{1}{4\pi^2}
\left(-e_1\wedge e_2
+4e_1\wedge e_3+4e_2\wedge e_3\right).
\tag{7}
\]
Its restriction to the complex two-plane \(\{z_3=0\}\) is negative. Therefore this is not even weakly positive, and in particular does not define a positive curve current.

At the same point,
\[
c_2(\omega)\wedge\omega
=\frac7{4\pi^2}dV>0.
\tag{8}
\]
For the complex component norm, the tensor in (6) has
\[
\sum_{i,j,k,l}|R_{i\bar j k\bar l}|^2
=\sum_i a_i^2+4\sum_{i<j}b_{ij}^2=14,
\]
consistent with the positive scalar Chern–Weil trace. This gives an explicit separation between positive scalar trace and positive \((2,2)\)-form.

## Realization by a local Ricci-flat metric

The tensor in (6) is realized by an actual real-analytic Ricci-flat Kähler metric. The argument below supplies the required finite-jet compatibility, so no general curvature-realization assertion is being assumed.

Set
\[
q(z)=\frac14\left(|z_1|^4+|z_2|^4+2|z_3|^4\right)
-\left(|z_1|^2+|z_2|^2\right)|z_3|^2,
\qquad u_0(z)=|z|^2+q(z).
\tag{9}
\]
The quartic is harmonic:
\[
\sum_iq_{i\bar i}=0.
\tag{10}
\]
Since its complex Hessian is homogeneous of degree two,
\[
\det\bigl((u_0)_{i\bar j}\bigr)=1+O(|z|^4).
\tag{11}
\]

**Lemma.** There is a real-analytic strictly plurisubharmonic function near the origin satisfying
\[
\det(u_{i\bar j})=1,
\qquad u=u_0+O(|z|^6).
\tag{12}
\]

**Proof.** Put \(t=\operatorname{Re}z_3\), and let \(y\) denote the other five real coordinates. In the determinant equation, the derivative \(u_{tt}\) occurs only in
\[
u_{3\bar3}=\tfrac14(u_{tt}+u_{\operatorname{Im}z_3\operatorname{Im}z_3}),
\]
and its coefficient is
\[
\tfrac14\det(u_{a\bar b})_{1\le a,b\le2}.
\tag{13}
\]
At the flat two-jet this coefficient is \(1/4\). The equation is consequently solvable analytically for \(u_{tt}\), in terms of derivatives of total order at most two and normal order at most one. The analytic Cauchy problem with data
\[
u|_{t=0}=u_0|_{t=0},\qquad
u_t|_{t=0}=(u_0)_t|_{t=0}=0
\tag{14}
\]
has a local real-analytic solution by the Cauchy–Kowalevski theorem; see [Chaperon, *On the Cauchy–Kowalevski theorem*, §2, p.4](https://webusers.imj-prg.fr/~marc.chaperon/Chaperon_Cauchy_Kowalevski.pdf#page=4). One can reduce the second-order equation to the stated first-order system by adjoining the first derivatives. The same non-characteristic determinant reduction is used in [Kallel-Jallouli, *Existence of C∞ local solutions of the complex Monge–Ampère equation*, §2, Step 1, p.1104, author-posted text](https://www.researchgate.net/publication/346005194_Existence_of_local_solutions_of_the_complex_Monge-Ampere_equation).

It remains to prove that the solution preserves the prescribed curvature jet. Let \(w=u-u_0\). The Cauchy data make \(w\) divisible by \(t^2\); the equation at the origin gives \(w=O(|z|^3)\). Suppose that its first nonzero homogeneous Taylor term is \(w_m\), with \(3\le m\le5\). In degree \(m-2\), the difference between the determinant equation for \(u\) and (11) is
\[
\sum_i(w_m)_{i\bar i}=\tfrac14\Delta w_m=0.
\tag{15}
\]
All nonlinear terms have higher degree, and the residual in (11) starts in degree four.

A harmonic polynomial divisible by \(t^2\) is zero. Indeed, write it as \(\sum_k t^k a_k(y)\). The zero Cauchy data give \(a_0=a_1=0\), while harmonicity gives
\[
(k+2)(k+1)a_{k+2}=-\Delta_y a_k.
\]
These relations force every coefficient to vanish. This contradicts the choice of \(w_m\), proving \(w=O(|z|^6)\).

Finally the complex Hessian at the origin is the identity, so it remains positive after shrinking the neighborhood. This proves (12). \(\square\)

The metric \(g_{i\bar j}=u_{i\bar j}\) is Ricci-flat because its determinant is identically one. There are no cubic terms in its potential, and therefore
\[
R_{i\bar j k\bar l}(0)=-q_{i\bar j k\bar l}.
\]
Differentiating (9) gives exactly (6). The negativity in (7) therefore occurs for a genuine Ricci-flat Kähler metric and persists in a sufficiently small neighborhood when evaluated on the corresponding coordinate two-planes. The metric need not retain the tensor's unitary coordinate-rotation symmetry away from the origin.

The same proof works for any real homogeneous harmonic quartic. In particular, given an algebraic Kähler curvature tensor with zero Ricci contraction, use
\[
q=-\frac14\sum_{i,j,k,l}
R_{i\bar j k\bar l}z_i\bar z_jz_k\bar z_l.
\]
Its Ricci contraction makes it harmonic, and the construction realizes the tensor by a local real-analytic Ricci-flat metric.

## Scope of the obstruction

The nonnegative top-degree form \(c_2(\omega)\wedge\omega\) is a measure, whereas the level-set argument in [quotient-null-interior-rigidity.md](quotient-null-interior-rigidity.md) needs a positive closed current of bidegree \((2,2)\). Equations (7)–(8) show why one cannot identify these two types of positivity.

Nor does replacing the trace density by a scalar multiple of \(\omega^2\) automatically repair the problem. For a smooth function \(f\ge0\), the form \(f\omega^2\) is positive, but
\[
d(f\omega^2)=df\wedge\omega^2.
\]
On a six-dimensional symplectic vector space, wedge with \(\omega^2\) is an isomorphism from one-forms to five-forms. Thus this replacement is closed exactly when \(f\) is constant. Even a constant replacement need not represent \(c_2(X)\); in the residual setting a positive multiple of \([\omega]^2\) pairs positively with the nonzero nef null class, whereas \(c_2(X)\) pairs to zero.

This is a local obstruction, not a global nonexistence theorem for positive second-Chern representatives. The residual dynamics already supplies such a positive representative through a mixed Green product. The calculation says that its missing extremality or ambient determination cannot be obtained merely by substituting the Chern–Weil form of an arbitrary Ricci-flat metric. It also leaves open stronger positivity statements involving a specially related rank-two form, such as a closed semipositive summand of that metric with two unit eigenvalues.
