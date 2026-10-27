# The Hessian and the real square fiber

Date: 2026-10-27. Status: a geometric identification of the full Hessian radical, a smooth linear component of the rational square fiber, a codimension bound for a remaining irrational face, and a cubic-norm classification in the smallest possible codimension. The new deductions await independent mathematical review. The classification is a restriction on a hypothetical residual, not its construction or exclusion; general rational selection and unrestricted deformation finiteness remain unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold. Let \(0\ne\alpha\) be nef of numerical dimension two, and assume

\[
\alpha^2=\kappa c_2(X),\qquad
\kappa>0,\qquad c_2(X)\ne0,
\qquad c_2(X)E>0\quad\text{for every prime divisor }E.
\tag{SF1}
\]

In particular \(c_2(X)\alpha=0\). Fix a rational ample class \(H\), and put

\[
\begin{aligned}
V&=N^1(X)_{\mathbb R},&\quad \rho&=\dim V,\\
K&=c_2(X)^\perp,&
F&=\operatorname{Nef}(X)\cap K,\\
U&=\operatorname{span}_{\mathbb R}F,&
d&=\dim U,\\
q_H(u,v)&=Huv,&
q_\alpha(u,v)&=\alpha uv.
\end{aligned}
\tag{SF2}
\]

The previous [surface-duality theorem](general-smooth-euler-zero-selector.md) identifies \(F\) with one closed positive Lorentz cone in \(U\). The new geometric conclusion is

\[
\boxed{
U=\mathbb R\alpha\oplus\operatorname{rad}(q_\alpha:V\times V\to\mathbb R)
=\operatorname{rad}(q_\alpha|_{K\times K}).
}
\tag{SF3}
\]

Here the first sum is direct. Thus the Hessian has no additional tangent directions outside the actual face span. This uses positivity on every prime divisor, including singular primes, together with the unique supporting ray of the pseudoeffective cone at a nef class of numerical dimension two.

Define the rational quadratic scheme

\[
Z=\{u\in K:u^2\in\mathbb R c_2(X)\},
\tag{SF4}
\]

or, over any field extension, by the equations \(u^2D=0\) for a rational basis \(D\) of \(K\). Then

\[
Z(\mathbb R)=U.
\tag{SF5}
\]

Moreover, \(Z_{\mathbb C}\) is smooth of dimension \(d\) at every numerical-dimension-two point of \(F\). The linear space \(U_{\mathbb C}\) is therefore a generically reduced irreducible component of this rational scheme.

If \(F\) contains no nonzero rational class, then

\[
\boxed{\rho\ge d+3.}
\tag{SF6}
\]

In the equality case \(\rho=d+3\), the rational restricted cubic \(f=u^3|_K\) has a rational radical \(N\subset U\) of dimension \(d-1\), on which \(q_H\) is negative definite. The quotient \(K/N\) has dimension three, and its cubic is a nonzero rational scalar multiple of the norm form of a cubic field with exactly one real embedding. This field is also the minimal field of definition of \(U\). Furthermore,

\[
U\cap V_{\mathbb Q}=N\cap V_{\mathbb Q}.
\tag{SF7}
\]

Thus the smallest remaining codimension consists precisely of a rational negative vertex and one irrational cubic-norm direction. The vertex is a numerical subspace, not an exceptional divisor configuration or a claimed contraction.

The [transverse-rank-three continuation](general-rank-three-chern-face.md) treats \(\rho=d+4\). It again forces a cubic definition field and a rational part of dimension \(d-1\), and gives the two normal forms \(c\operatorname{Norm}(x)+z^2L(x)+az^3\) and \(c\operatorname{Norm}(x)+tz^2\) after quotienting only the intrinsic cubic radical. Thus an irrational quotient \(U/\operatorname{span}_{\mathbb R}(U\cap V_{\mathbb Q})\) of dimension at least two requires \(\rho\ge d+5\).

None of these statements uses \(c_3(X)=0\), full holonomy, or an ample-section hypothesis. They therefore apply to the corresponding smooth Euler-zero residual without obtaining a rational class in every case.

## The unique supporting ray

First consider any smooth projective threefold and a nef class \(a\) with \(a^3=0\) and \(a^2\ne0\). Its pseudoeffective cone has the following exact normal ray:

\[
\left\{
\xi\in N_1(X)_{\mathbb R}:
\xi\ge0\text{ on }\overline{\operatorname{Eff}}(X),\quad \xi a=0
\right\}
=\mathbb R_{\ge0}a^2.
\tag{SF8}
\]

To prove this, let \(v\) satisfy \(a^2v>0\), and choose an ample class \(A\) such that \(v+A\) is ample. For \(t>0\), write

\[
a+tv=P_t-Q_t,
\qquad P_t=a+t(v+A),\quad Q_t=tA.
\]

Both \(P_t\) and \(Q_t\) are nef. The [weak Morse inequality used in the full-face theorem](general-full-chern-face-selection.md#the-full-face-product-structure) gives

\[
\operatorname{vol}(a+tv)
\ge P_t^3-3P_t^2Q_t
=3t\,a^2v+O(t^2)>0
\tag{SF9}
\]

for all sufficiently small \(t>0\). Thus every direction in the open halfspace \(a^2v>0\) points into the big cone to first order.

If \(\xi\) is in the left side of (SF8), then \(0\le\xi(a+tv)=t\xi v\), so \(\xi v\ge0\) on that entire open halfspace. A linear functional nonnegative on an open halfspace through the origin is a nonnegative multiple of its defining functional. Explicitly, if \(w\in\ker(a^2)\) and \(a^2v>0\), then \(v+sw\) remains in the halfspace for every \(s\in\mathbb R\); nonnegativity forces \(\xi w=0\). The sign of the resulting multiple is fixed by evaluation at \(v\). Conversely, nefness makes \(a^2\) nonnegative on the pseudoeffective divisor cone and \(a^2a=0\). This proves (SF8).

This is a statement about supporting numerical curve functionals. It does not assert that the ray \(\mathbb R_{\ge0}a^2\) is represented by an actual covering curve family.

## The entire real square fiber

Before proving (SF3), extend the positive-square description from the preceding note to all real square coefficients. Let \(v\in K\) satisfy \(v^2=\lambda c_2(X)\), with arbitrary \(\lambda\in\mathbb R\). Then

\[
q_\alpha(\alpha,v)=0,
\qquad q_\alpha(v,v)=0.
\tag{SF10}
\]

The form \(q_\alpha\), modulo its radical, is Lorentzian; \(\alpha\) is isotropic but not radical. Consequently the form on \(K=\alpha^2{}^\perp\) is negative semidefinite with radical \(\mathbb R\alpha+\operatorname{rad}(q_\alpha)\). Equation (SF10) implies

\[
\alpha v\in\mathbb R\alpha^2.
\tag{SF11}
\]

All pairwise products in the real space \(\operatorname{span}(\alpha,v)\) therefore lie on the line \(\mathbb R c_2(X)\). For sufficiently small \(\epsilon>0\), both \(\alpha+\epsilon v\) and \(\alpha-\epsilon v\) have positive \(H\)-square and positive pairing with \(\alpha\) under \(q_H\). The arbitrary-modification [surface-duality lemma](general-smooth-euler-zero-selector.md#a-cone-from-one-dimensional-products) makes both classes pseudoeffective.

By (SF1), \(c_2(X)\) is nonnegative on the entire pseudoeffective cone and strictly positive on each prime. A pseudoeffective class of Chern degree zero consequently has zero divisorial negative part. It is movable, and the established movable Chern-zero theorem makes it nef. Applying this to the two classes above gives \(v\in U\).

Conversely, the full-face product theorem gives \(u^2\in\mathbb R c_2(X)\) for every \(u\in U\). This proves (SF5), including the negative-square and square-zero parts of the real scheme. No rational point has been extracted from the rational equations.

## Every Hessian radical direction is geometric

Let \(r\in\operatorname{rad}(q_\alpha)\). For any prime divisor \(E\), resolve its normalization,

\[
\mu:S\longrightarrow E\hookrightarrow X,
\qquad a_E=\mu^*(\alpha|_E),\quad r_E=\mu^*(r|_E).
\]

The real class \(a_E\) is nef, and strict prime positivity gives

\[
a_E^2=\alpha^2E=\kappa c_2(X)E>0.
\tag{SF12}
\]

Thus \(a_E\) is big. Also \(a_Er_E=\alpha rE=0\). Surface Hodge index now gives

\[
r^2E=r_E^2\le0.
\tag{SF13}
\]

This works for arbitrary primes: neither normality of \(E\) nor ampleness of \(\alpha|_E\) is assumed. Linearity and continuity extend (SF13) to the full pseudoeffective cone. The numerical curve class \(-r^2\) is therefore nonnegative on that cone and vanishes on \(\alpha\).

Apply (SF8). It follows that

\[
-r^2=t\alpha^2\qquad\text{for some }t\ge0.
\tag{SF14}
\]

If \(r\ne0\), then \(t>0\). Indeed, \(H\alpha r=0\), while \(H\alpha^2>0\); the ample Hodge form makes \(Hr^2<0\). Equation (SF14) puts \(r\) in the real square fiber, so (SF5) gives \(r\in U\).

The scalar-square conclusion (SF14) itself is more general: it requires only a smooth projective threefold, a nef class of numerical dimension two, and strict positivity of its square on every prime. The Calabi–Yau and Chern hypotheses enter when the resulting pseudoeffective positive cone is identified with the actual nef Chern-zero face.

The reverse inclusion \(U\subseteq\mathbb R\alpha+\operatorname{rad}(q_\alpha)\) is the existing Witt-index argument: the full-face products give \(q_\alpha|_{U\times U}=0\), and a Lorentzian quotient has no totally isotropic subspace of dimension greater than one. Since \(\alpha\notin\operatorname{rad}(q_\alpha)\), the sum is direct. The description of the radical on \(K\) in the preceding section completes (SF3).

In particular,

\[
\operatorname{rank}(q_\alpha|_K)=\rho-1-d,
\qquad
\operatorname{rank}(q_\alpha|_V)=\rho+1-d.
\tag{SF15}
\]

The same proof applies with any numerical-dimension-two member of \(F\) in place of \(\alpha\). The radical on \(K\) is therefore the same space \(U\) throughout the relative interior of the full face.

## A smooth linear component of the polar fiber

Let \(f(u)=u^3|_K\). The scheme \(Z\) is exactly its affine critical scheme, because

\[
df|_u(v)=3u^2v\qquad(v\in K).
\]

At \(\alpha\), the differential of its quadratic defining map is twice \(q_\alpha|_K\). By (SF3), its kernel is \(U\), and hence its complexified kernel is \(U_{\mathbb C}\).

The linear space \(U_{\mathbb C}\) is contained in \(Z_{\mathbb C}\), by polarization of the full-face products. Thus the local dimension of \(Z_{\mathbb C}\) at \(\alpha\) is at least \(d\), while its tangent space has exactly that dimension. The Jacobian criterion makes the scheme smooth there and identifies its unique local component with \(U_{\mathbb C}\). In particular \(U_{\mathbb C}\) is an irreducible component, generically reduced. The argument applies at every positive-square real point of \(F\).

This provides a geometric route to algebraicity of \(U\). Irreducible components of a scheme defined over \(\mathbb Q\) are defined over a finite algebraic extension, and a linear component has algebraic Plücker coordinates. Since this component is the complexification of a real space, its reduced-row-echelon coordinates are real algebraic numbers. The independent [number-field theorem](general-chern-face-number-field.md) proves the stronger statement that its minimal definition field has exactly one real embedding, and gives the totally-real selector and the exact rational-point test.

Smoothness here is only a statement about the finite-dimensional polar scheme. It is not a construction of a contraction, a foliation, a tangent-bundle connection, or a moving algebraic curve.

## A codimension obstruction from complex conjugation

Put

\[
r=\rho-1-d.
\tag{SF16}
\]

For every algebraic conjugate linear component \(B=\sigma(U_{\mathbb C})\), the rationality of the defining quadratic equations gives \(B^2\subseteq\mathbb Cc_2(X)\) and \(B\subset K_{\mathbb C}\). Therefore \(q_\alpha\) vanishes on \(B\times B\).

The form induced by \(-q_\alpha\) on the real quotient \(K/U\) is positive definite, of dimension \(r\). The image \(\overline B\) of \(B\) in \((K/U)_{\mathbb C}\) is a totally isotropic complex subspace. It has zero intersection with its complex conjugate: if \(z\) lies in both, then \(z,\overline z\in\overline B\), so \(q_\alpha(z,\overline z)=0\), contrary to definiteness unless \(z=0\). Hence

\[
\boxed{
2\bigl(d-\dim_{\mathbb C}(B\cap U_{\mathbb C})\bigr)
\le r.
}
\tag{SF17}
\]

If \(r\le1\), this forces every conjugate \(B\) to equal \(U_{\mathbb C}\). The space \(U\) is then rational. Its positive cone contains nonzero rational classes, which are nef by the full-face theorem. Consequently absence of a rational selector forces \(r\ge2\), proving (SF6).

In particular, a face with \(d\ge\rho-2\) always has a rational nef selector under (SF1). Formula (SF17) also constrains how the distinct complex components can meet the real component in higher codimension. It does not say that they are disjoint, or that every higher-rank square fiber has a rational point.

## The smallest remaining codimension

Assume now that \(F\) has no nonzero rational point and \(r=2\). Since \(U\) is not rational, choose a distinct algebraic conjugate \(B\ne U_{\mathbb C}\). Its image in \((K/U)_{\mathbb C}\) is nonzero. Equation (SF17) makes that image a line \(L\). Because the quotient form is definite over the reals, \(L\) and \(\overline L\) are distinct.

Choose a real complement \(K=U\oplus M\) with \(\dim M=2\). The cubic has no term with two factors in \(U\), so it has the form

\[
f(u+y)=y^{\mathsf T}A(u)y+g(y),
\qquad u\in U,\quad y\in M,
\tag{SF18}
\]

where \(A\) is linear in \(u\), and \(g\) is a binary cubic. For every \(u\in U\), the quadratic form \(q_u\) vanishes on \(B\times B\), so \(A(u)\) vanishes on \(L\). It also vanishes on \(\overline L\), because its coefficients are real. Binary quadratic forms with these two distinct isotropic lines form a one-dimensional space. Therefore

\[
A(u)=\ell(u)A_0,
\qquad
f(u+y)=\ell(u)Q(y)+g(y),
\tag{SF19}
\]

where \(\ell\ne0\) is real linear and \(Q\) is a definite real quadratic form. Definiteness follows by evaluating at \(\alpha\), whose transverse Hessian is nondegenerate and definite.

Let \(\operatorname{rad}(f)\) mean the vector space of directions whose contraction with the full cubic polarization is zero. Equation (SF19) gives

\[
N:=\ker\ell\subset U\subset K,
\qquad N\subseteq\operatorname{rad}(f).
\]

Conversely, every real radical direction belongs to the real critical locus of \(f\), which is \(U\) by (SF5). Within \(U\), the radical condition is exactly \(A(u)=0\). Thus

\[
\boxed{N=\operatorname{rad}(f),\qquad \dim N=d-1.}
\tag{SF20}
\]

The cubic is rational, so its radical, being the kernel of a rational linear contraction map, is rational.

The restriction \(q_H|_N\) is negative definite. Indeed, a positive direction in this rational space would give a rational positive-square member of \(U\), hence a rational nef class. If the restriction were negative semidefinite with nonzero kernel, its rational matrix would have a nonzero rational kernel vector. After choosing its sign, that vector would be a square-zero boundary point of the Lorentz cone \(F\), again a rational nef class. The ample Hodge form allows no other case without a positive direction.

## The ternary quotient is a cubic norm

The rational quotient \(\overline K=K/N\) has dimension three. The cubic descends to a rational ternary cubic \(\overline f\), and

\[
\operatorname{Crit}(\overline f)(\mathbb R)=U/N.
\tag{SF21}
\]

Its real projective critical locus is one point \(P\). This point is irrational: if it were rational, then its inverse image \(U\) would be a rational subspace, yielding a rational nef class.

The ternary cubic is reduced. A nonreduced cubic over an algebraic closure has a unique repeated linear factor. Its uniqueness makes that line rational when the cubic is rational. Its real projective line would lie in the singular locus, contradicting (SF21).

A reduced plane cubic has at most three singular points. For an irreducible cubic, two singular points would force their joining line to be a component, since the intersection multiplicities total at least four; hence there is at most one. A line and an irreducible conic have at most their two intersection points as singularities. Three distinct lines have at most their three pairwise intersections.

The algebraic orbit of \(P\) therefore has at most three elements. It cannot have one, since \(P\) is irrational. It cannot have two: a real quadratic point has a second real conjugate, contradicting uniqueness of the real point in (SF21). Hence it has exactly three elements, and \(\overline f\) is a triangle of three conjugate lines. The nodes are noncollinear; otherwise the reduced cubic would have fewer than three distinct singular points.

Let \(k\) be the field of \(P\). The node and its opposite line have the same Galois stabilizer, since passage between them is a Galois-equivariant bijection for a triangle. Thus an equation \(L\) of that opposite line can be chosen over \(k\), and

\[
\boxed{
\overline f=c\,N_{k/\mathbb Q}(L),
\qquad c\in\mathbb Q^*,\qquad [k:\mathbb Q]=3,
\qquad k\text{ has one real embedding}.
}
\tag{SF22}
\]

The three coefficients of \(L\) are linearly independent over \(\mathbb Q\). Otherwise a nonzero rational vector would lie on all three conjugate lines, making them concurrent, contrary to the triangle. Hence \(L\) identifies the rational vector space \(\overline K\) with the field \(k\), and (SF22) is an actual field norm form after a rational linear change of coordinates.

Since \(N\) is rational and \(U\) is the inverse image of the point \(P\), the field \(k\) is exactly the minimal field of definition of \(U\). Also, any rational vector in \(U\) maps to a rational vector on the irrational line \(U/N\), so it must lie in \(N\). This proves (SF7).

The [rational projection theorem](general-chern-face-number-field.md) now removes exactly \(N\) from the face span by \(q_H\)-orthogonal projection. The new real span is one irrational positive ray in a three-dimensional rational quotient. This projection preserves nefness within the full face and all actual original null curves. It is a numerical operation; no algebraic contraction of \(N\) is asserted.

## A general bound after the cubic radical

There is a related dimension bound in every transverse rank. Continue to exclude a rational nef selector, and let

\[
N_f=\operatorname{rad}(f:K\to\mathbb R),\qquad n=\dim N_f.
\tag{SF23}
\]

This radical is rational and lies in \(U\), since every radical direction is a real critical point of \(f\). Its ample Hodge form is negative definite by the same rational positive-or-null-vector argument used above.

Choose a real complement \(K=U\oplus M\), now with \(\dim M=r\). Again

\[
f(u+y)=y^{\mathsf T}A(u)y+g(y),
\qquad
\ker\bigl(A:U\to\operatorname{Sym}^2M^*\bigr)=N_f.
\tag{SF24}
\]

For a distinct algebraic conjugate \(B\) of \(U_{\mathbb C}\), let \(L\) be its image in \(M_{\mathbb C}\), and put \(e=\dim_{\mathbb C}L>0\). The preceding definite-form argument gives \(L\cap\overline L=0\) and \(2e\le r\). Every quadratic form \(A(u)\) vanishes on both \(L\) and \(\overline L\).

The symmetric squares of these two disjoint subspaces are linearly independent subspaces of \(\operatorname{Sym}^2M_{\mathbb C}\). Requiring a symmetric form to vanish on them imposes \(e(e+1)\) independent complex linear conditions. The condition space is invariant under complex conjugation, so its real codimension is also \(e(e+1)\). Consequently

\[
\boxed{
d-n\le\frac{r(r+1)}2-e(e+1)
\le\frac{r(r+1)}2-2.
}
\tag{SF25}
\]

For example, if the restricted cubic has no radical and \(r=3\), then \(d\le4\). If \(r=2\), the bound gives \(d-n\le1\), consistent with the exact norm classification above. These are bounds on a hypothetical irrational residual, not rational-point assertions.

Quotienting by \(N_f\) is legitimate for this cubic because it is its actual radical. By contrast, taking an arbitrary rational orthogonal slice through \(K\) can introduce new critical points of the restricted cubic; no invariance of its global critical locus under such a slice is being assumed.

## What the geometric argument leaves

The argument supplies more than rational equations alone: it uses actual prime surfaces and the local big cone to identify the full Hessian radical with the nef face. This makes the real component smooth and excludes codimension one in the rational Chern hyperplane as a possible irrational obstruction.

The minimal remaining codimension is still possible at the level of the resulting algebraic constraints. In that case it is forced into the cubic-field norm form (SF22), rather than being treated as an arbitrary singular rational cubic. The classification does not construct a smooth Calabi–Yau with this face and does not rule one out. The earlier ambient norm example remains only a formal intersection model.

No argument above makes a rational negative vertex effective, attains the rational square ray by a covering curve, or produces a global foliation. Those would be additional geometric inputs. In larger codimension, the conjugate-component inequality (SF17) remains available. The rank-three continuation supplies the stated coupled norm forms, while transverse rank at least four retains further complex-component configurations.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [divisorial-wall theorem](general-divisorial-wall-separation.md) extends the Hessian argument to every nonzero member of the full closed face, including its square-zero boundary: the full Hessian rank is at least four. Its proof uses Galois conjugates of the algebraic square fiber and the smallest rational envelope of an individual boundary vector. Compactness then gives a Chern gap on low-rank pseudoeffective classes and uniformly separates primitive divisorial walls. The [automorphism theorem](general-chern-face-automorphism.md) proves finiteness whenever the face has one direction modulo its rational part, including both classified small-transverse-rank norm branches. Neither conclusion supplies rational selection.
