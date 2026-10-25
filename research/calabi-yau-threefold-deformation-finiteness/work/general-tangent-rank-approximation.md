# Tangent rank and bounded-cubic approximation

Date: 2026-10-25. Status: an actual canonical Calabi–Yau example with a rank-four semidefinite tangent Hessian, and a separate formal numerical obstruction to bounded-cubic lattice approximation. These deductions await independent review. Neither is a counterexample to deformation finiteness or to selection using a positive local defect.

## Result

There is a normal projective Gorenstein canonical Calabi–Yau threefold \(Y\), with a smooth strict projective crepant resolution \(f:X\to Y\), and a real nef class \(\beta\) such that

\[
\nu(\beta)=2,\qquad c_Y(\beta)=0,\qquad
\beta^2W=0,
\tag{TR1}
\]

where \(W\) is its six-dimensional minimal rational linear envelope. Moreover:

* Every curve on \(Y\) has positive \(\beta\)-degree. In particular, there is no fully null prime, and \(\beta\) restricts amply to a general ample Cartier surface.
* The rational cubic \(F(w)=w^3\) on \(W\) is nonzero, is singular at \(\beta\), and its Hessian there is negative semidefinite of rank four.
* The whole cone \(W\cap\operatorname{Nef}(Y)\), although two-dimensional, has no nonzero rational point.

Thus neither disappearance of fully null primes nor the actual Hodge-index condition forces \(W^3=0\) or bounds the tangent Hessian rank by two. This example enlarges the real-symmetric pencil in [the preceding tangent-envelope construction](general-tangent-envelope-geometry.md) by imaginary Hermitian directions.

A separate rational cubic on \(\mathbb R^6\) has the same semidefinite tangent and ambient Hodge-signature data, but satisfies

\[
F(L_j)\longrightarrow-\infty
\quad\text{whenever}\quad
L_j\in\mathbb Z^6,\quad L_j/t_j\to\beta,\quad t_j\to\infty.
\tag{TR2}
\]

The latter cubic is not asserted to occur on a Calabi–Yau threefold. No assertion like (TR2) is made for the actual example.

## The actual Hermitian pencil

Retain \(E=\mathbb C/(\mathbb Z+\mathbb Z\zeta)\), with \(\zeta^3=1\), \(\zeta\ne1\), and put

\[
A=E^3,\qquad Y=A/\langle\zeta I\rangle.
\]

The established resolution \(f:X\to Y\) has twenty-seven exceptional planes and

\[
c_2(X)=2\sum_{i=1}^{27}[\ell_i],
\tag{TR3}
\]

where \(\ell_i\) is a line in an exceptional plane. The quotient, strictness of the resolution, and this Chern identity are the inputs recorded in the preceding note, from [Filippini–Garbagnati, Sections 1 and 1.4](https://arxiv.org/pdf/1102.1854). Consequently \(c_Y\) vanishes on all Cartier classes on \(Y\), since their pullbacks have degree zero on every \(\ell_i\).

The product polarization identifies \(N^1(A)_{\mathbb Q}\) with Hermitian matrices over \(\mathbb Q(\zeta)\). Concretely, the coordinate maps, pairwise differences, and maps \((q_i,q_j)\mapsto q_i-\zeta q_j\) supply nine rational divisor classes spanning these matrices. The Rosati description is also recalled in [Ritzenthaler, Section 3.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BAD4ED6221A2BA633A8B6A1A8BB5F94B/S1461157009000576a.pdf/explicit_computations_of_serres_obstruction_for_genus3_curves_and_application_to_optimal_curves.pdf#page=6). A matrix \(M\) represents a nef real class exactly when it is positive semidefinite. Its class \(D_M\) satisfies \(D_M^3=6\det M\).

All these classes are invariant under the scalar action and descend rationally to \(Y\). Write \(d_M\) for the descended real class. Finite pullback gives

\[
d_M^3=2\det M,\qquad
d_M\text{ nef}\Longleftrightarrow M\succeq0.
\tag{TR4}
\]

Put \(\theta=\sqrt[3]{2}\), and use the rational symmetric pencil

\[
B(a,b,c)=
\begin{pmatrix}
a&b&c\\
b&-2c&-a\\
c&-a&-4b
\end{pmatrix},
\qquad
v=(\theta^2,\theta,1)^{\mathsf T}.
\tag{TR5}
\]

The preceding construction supplies

\[
B_0=B(\theta,-\theta^2/2,-1)\succeq0,
\quad\operatorname{rank}B_0=2,
\quad B_0v=0,
\quad v^{\mathsf T}Bv=0\quad(B\in\mathcal W_0).
\tag{TR6}
\]

For \(w\in\mathbb R^3\), let \(C(w)u=w\times u\), so

\[
C(w)=
\begin{pmatrix}
0&-w_3&w_2\\
w_3&0&-w_1\\
-w_2&w_1&0
\end{pmatrix}.
\]

Set \(\omega=\zeta-\bar\zeta=i\sqrt3\), and take the rational six-dimensional Hermitian pencil

\[
\mathcal W=\{B(a,b,c)+\omega C(w):a,b,c,w_1,w_2,w_3\in\mathbb R\}.
\tag{TR7}
\]

Using \(\omega\), rather than \(i\), makes the indicated coordinates rational for \(N^1(A)\). The cubic is explicitly

\[
F(a,b,c,w)=2\det(B+\omega C(w))
=2\bigl(-a^3+6abc+4b^3+2c^3-3w^{\mathsf T}Bw\bigr).
\tag{TR8}
\]

The determinant identity follows by diagonalizing a real symmetric \(B\); it then extends polynomially to every \(B\). Setting \(w=0\) shows that \(F\) is nonzero.

Choose a sufficiently small \(\tau>0\) transcendental over \(\mathbb Q(\theta)\), and put

\[
M_0=B_0+\omega\tau C(v),\qquad \beta=d_{M_0}.
\tag{TR9}
\]

Both summands kill \(v\). On \(v^\perp\), \(B_0\) is positive definite, so a sufficiently small Hermitian perturbation preserves positivity there. Thus \(M_0\) has rank two and kernel \(\mathbb Cv\). Its six coordinates are

\[
(\theta,-\theta^2/2,-1,\tau\theta^2,\tau\theta,\tau).
\tag{TR10}
\]

A rational relation among them would be \(r+\tau s=0\) with \(r,s\in\mathbb Q(\theta)\). Transcendence forces \(r=s=0\), and independence of \(1,\theta,\theta^2\) kills all coefficients. Hence the image \(W=d_{\mathcal W}\) is precisely the minimal rational envelope of \(\beta\).

## Tangency and rank four

The adjugate of \(M_0\) is a positive multiple of \(vv^*\). Equations (TR6) and skew-symmetry give

\[
v^*Mv=0\qquad(M\in\mathcal W).
\]

The first derivative of the determinant therefore vanishes on \(\mathcal W\), proving \(\beta^2W=0\).

Choose unitary coordinates with kernel the last coordinate line. Then

\[
M_0=\begin{pmatrix}K&0\\0&0\end{pmatrix},\qquad
\dot M=\begin{pmatrix}U&u\\u^*&0\end{pmatrix},\qquad K>0.
\]

The bottom-right entry of \(\dot M\) is zero by tangency. The Schur complement gives

\[
\det(M_0+t\dot M)
=-t^2\det(K)u^*K^{-1}u+O(t^3).
\tag{TR11}
\]

Thus the Hessian is negative semidefinite, and its real rank equals the rank of \(\dot M\mapsto\dot Mv\). The map \(B\mapsto Bv\) from \(\mathcal W_0\) has kernel \(\mathbb RB_0\), hence image the two-dimensional real space \(v^\perp\). Independently, \(w\mapsto C(w)v\) has kernel \(\mathbb Rv\) and the same image. Their real and imaginary images are independent. The Hessian rank is therefore four, and its radical on \(W\) is

\[
\mathbb R d_{B_0}\oplus\mathbb R d_{\omega C(v)}.
\tag{TR12}
\]

This is actual intersection theory. For an ample class \(H\) on \(Y\), finite pullback to \(A\) gives the usual Lorentz Hodge form, and its restriction to \(W\) has signature \((1,5)\), since \(\beta^2H>0\). No formal cone is substituted for the actual nef cone.

If \(M\in\mathcal W\) is positive semidefinite, then \(v^*Mv=0\) forces \(Mv=0\). Separating real and imaginary parts yields \(B=sB_0\) and \(w=tv\). Positivity on \(v^\perp\) gives a two-dimensional closed cone in this plane. Its rational points are only zero: a rational \((a,b,c)\) proportional to the coordinates of \(B_0\) must vanish, and a rational \(w\) proportional to \(v\) must also vanish. Thus enlarging the old envelope in this way increases its real nef dimension without supplying a rational nef direction.

## No null curve on the canonical target

The translation-invariant semipositive form for \(M_0\) has kernel the complex line \(\mathbb Cv\). A curve of degree zero would be tangent everywhere to this line; its normalization would map into a leaf, making that leaf a compact elliptic curve. But

\[
\mathbb Cv\cap(\mathbb Z+\mathbb Z\zeta)^3=\{0\}.
\tag{TR13}
\]

Indeed, a nonzero lattice vector \(sv\) would have \(s,s\theta\in\mathbb Z+\mathbb Z\zeta\), implying \(\theta\in\mathbb Q(\zeta)\cap\mathbb R=\mathbb Q\), a contradiction. Thus every curve on \(A\) has positive degree. Lifting a curve through the finite quotient proves the same on \(Y\).

In particular there is no fully null prime. A general ample surface avoids the isolated quotient points; its restriction has positive square and positive degree on every curve, so real Nakai–Moishezon gives ampleness. The real nef dimension is three, despite numerical dimension two.

This example is already fibered by rational classes outside \(W\). Moreover its local reflexive symmetric modules are maximal Cohen–Macaulay: locally they are covariant modules \((S\otimes V_m)^G\), direct summands of the regular cover module \(S\otimes V_m\) by averaging. Hence all local defects \(d_m\) in [reflexive duality](general-reflexive-duality-selection.md) vanish. The example excludes a purely cubic or prime-free shortcut; it does not exclude a theorem using a positive local defect.

## A separate formal approximation obstruction

Let \(K=\mathbb Q(\theta)\), \(a=(\theta^2,\theta,1)\), and define

\[
N(x,y,z)=x^3+2y^3+4z^3-6xyz
=N_{K/\mathbb Q}(x+\theta y+\theta^2z).
\]

On \(\mathbb R^6\), take

\[
F_*(x,y)=-N(x)-N(y),\qquad
\beta_*=(a,\sqrt2\,a).
\tag{TR14}
\]

The six coordinates are rationally independent, since \([K:\mathbb Q]=3\) and \(\sqrt2\notin K\). The Hessian is negative semidefinite of rank four, with radical the two block rays.

**Proposition.** Every integral sequence with \(L_j/t_j\to\beta_*\), \(t_j\to\infty\), satisfies \(F_*(L_j)\to-\infty\). In particular, this holds for absolute-error approximation \(L_j=t_j\beta_*+o(1)\).

Write the two integral blocks as field elements \(u_j,v_j\in\mathbb Z[\theta]\). Their real embeddings satisfy

\[
\sigma_1(u_j)=3\theta^2t_j+o(t_j),\qquad
\sigma_1(v_j)=3\sqrt2\theta^2t_j+o(t_j).
\tag{TR15}
\]

Both are eventually positive. Since \(K\) has signature \((1,1)\), each field norm is the real embedding times the squared modulus of a complex embedding. Therefore \(N(u_j),N(v_j)\) are positive integers for large \(j\).

Suppose \(-F_*(L_j)\le M\) along a subsequence. Both norms then lie between one and the fixed integer \(M\). Put \(r_j=v_j/u_j\). Multiplication by \(u_j\) on the order \(\mathbb Z[\theta]\) is an integer matrix of determinant \(N(u_j)\). Its adjugate shows that

\[
r_j\in\frac1{M!}\mathbb Z[\theta].
\tag{TR16}
\]

By (TR15), \(\sigma_1(r_j)\to\sqrt2\), so these real embeddings remain in a compact positive interval. Also \(N(r_j)\in[1/M,M]\). Hence

\[
|\sigma_2(r_j)|^2=\frac{N(r_j)}{\sigma_1(r_j)}
\]

is bounded. The Minkowski embedding of the fixed lattice in (TR16) is discrete in \(\mathbb R\times\mathbb C\), so only finitely many \(r_j\) occur. Their real embeddings belong to \(K\) and cannot converge to \(\sqrt2\notin K\). This contradiction proves the proposition. No maximal-order or unit-group theorem is needed.

For completeness, this formal example also has an ambient Hodge-compatible extension. Let

\[
Q(z)=\left(\sum_{i=1}^6z_i\right)^2-\sum_{i=1}^6z_i^2,
\qquad G(s,z)=3sQ(z)+F_*(z).
\tag{TR17}
\]

The rational form \(Q\) has signature \((1,5)\) and \(Q(\beta_*)>0\). Put \(B=\operatorname{Hess}F_*(\beta_*)/6\). At \(\widetilde\beta_*=(0,\beta_*)\), the polarized form is

\[
q_{\widetilde\beta_*}=
\begin{pmatrix}0&(Q\beta_*)^{\mathsf T}\\Q\beta_*&B\end{pmatrix}.
\]

The plane spanned by the new coordinate and \(\widetilde\beta_*\) has signature \((1,1)\). The remaining form is negative semidefinite, with radical \(\ker B\cap\beta_*^{\perp_Q}\). At \(H_\epsilon=(\epsilon,\beta_*)\), the perturbation on that radical is \(\epsilon Q\), which is negative definite. Thus \(q_{H_\epsilon}\) has signature \((1,6)\) for sufficiently small \(\epsilon>0\), and

\[
G(H_\epsilon)=3\epsilon Q(\beta_*)>0,\qquad
\widetilde\beta_*^2H_\epsilon=\epsilon Q(\beta_*)>0.
\]

A nearby rational \(H\) preserves these strict conditions. This supplies pointwise ambient Hodge data, but no Calabi–Yau realization, nef cone or effective cone is asserted for (TR14)–(TR17).

## Consequence for fixed defect

The actual example rules out deriving \(W^3=0\) or tangent Hessian rank at most two from the stated canonical geometry, even after removing every fully null prime. The formal example separately shows that the numerical tangent and Hodge data do not guarantee bounded signed cubic values along integral approximants with absolute error tending to zero.

Neither example rules out using one positive local defect together with additional geometric information. In particular, the actual example has no such defect, while the formal approximation obstruction has no geometric realization. A successful fixed-defect theorem must use input beyond these cubic and incidence conditions; asymptotic local-defect growth remains an independent sufficient mechanism.
