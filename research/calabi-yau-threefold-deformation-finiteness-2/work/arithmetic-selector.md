# Arithmetic width on the face of a minimum selector

Date: 2026-10-28. Status: arithmetic descent and geometric reduction, awaiting independent review. No universal minimum-volume bound is obtained.

## Result

The [minimum-ample width argument](nef-lattice-width.md) can be applied directly to a minimum **nef-big** divisor, including a divisor defining a contraction. Its correct lattice is the span of the divisor's minimal nef face. The ambient Picard number alone does not measure the number of available directions.

Let \(X\) belong to the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md), and choose an integral nef-big \(L\) with

\[
d=L^3=\eta(X).
\]

Let \(\mathcal F_L\) be the minimal face of \(\operatorname{Nef}(X)\) containing \(L\), put

\[
W=\operatorname{span}_{\mathbf R}\mathcal F_L,
\qquad s=\dim W,
\qquad \Lambda_W=W\cap N^1(X)_{\mathbf Z},
\tag{1}
\]

and define \(B_L(u,v)=Luv\) on \(W\). The space \(W\) is rational, and \(B_L|_W\) is nondegenerate of signature \((1,s-1)\), even if the ambient form \(B_L\) is degenerate.

For \(s\ge2\), define

\[
\begin{aligned}
K_L&=\{u\in\Lambda_W:L^2u=0\},\\
Q_L(u,v)&=-Luv\quad\text{on }K_L\otimes\mathbf R,\\
a_L&=\gcd\{L^2v:v\in\Lambda_W\}.
\end{aligned}
\tag{2}
\]

Let \(R_L\) be the \(Q_L\)-inradius of the symmetric convex body

\[
\mathcal B_L=\{u\in K_L\otimes\mathbf R:L+u,L-u\text{ are nef}\},
\qquad \theta_L=R_L/\sqrt d.
\tag{3}
\]

**Theorem.** With \(\kappa_n\) the volume of the Euclidean unit ball in dimension \(n\),

\[
\boxed{
\kappa_{s-1}R_L^{s-1}
\le2^{s-1}\sqrt{\frac{d\,|\det(B_L|_{\Lambda_W})|}{a_L^2}}.
}
\tag{4}
\]

Equivalently,

\[
\boxed{
\eta(X)^{s-2}
\le
\frac{4^{s-1}}{\kappa_{s-1}^2\theta_L^{2s-2}}
\frac{|\det(B_L|_{\Lambda_W})|}{a_L^2}.
}
\tag{5}
\]

Thus uniform lower width and upper adjusted-discriminant bounds at minimum selectors on faces of dimension at least three give an actual upper bound for \(\eta\). The hypotheses concern the original threefold and its actual nef cone. No change of birational model is hidden in (4).

The argument does not give a volume bound when \(s=1\) or \(s=2\), irrespective of the ambient Picard number. Nor does it supply either of the two quantitative bounds required by (5).

## Rational face and its Hodge form

The nef cone is locally rational polyhedral inside the big cone for a klt \(K\)-trivial variety. We use [Prendergast-Smith, *Finiteness results for 3-folds with semiample anticanonical bundle*, Theorem 3.1](https://arxiv.org/pdf/1008.4467), which states this local theorem for arbitrary klt Calabi–Yau pairs and associates the faces with birational contractions. Its proof extends Kawamata's Theorem 1.9. In particular, the face through the integral big class \(L\) has rational span, and \(L\) lies in its relative interior.

Consequently, for every \(u\in W\), both \(L+\epsilon u\) and \(L-\epsilon u\) are nef and big for sufficiently small positive \(\epsilon\). The Hodge-index inequality, obtained by ample approximation, gives

\[
(L^2u)^2\ge L^3(Lu^2).
\tag{6}
\]

It follows that \(Lu^2\le0\) on \(L^2u=0\). We need the strict statement on the face span.

Suppose \(L^2u=Lu^2=0\). Set \(D_\pm=L\pm\epsilon u\), with both classes nef and big. Then

\[
L^2D_\pm=LD_\pm^2=d,
\qquad D_\pm^3=d\pm\epsilon^3u^3.
\]

Khovanskii–Teissier log concavity gives \((LD_\pm^2)^2\ge(L^2D_\pm)D_\pm^3\). Applying this to both signs forces \(u^3=0\). Hence \(D_\pm^3=d\), and

\[
L^2D_+=d=(L^3)^{2/3}(D_+^3)^{1/3}.
\]

[Boucksom–Favre–Jonsson, *Differentiability of volumes of divisors and a problem of Teissier*, Theorem D](https://arxiv.org/pdf/math/0608260v2), implies that \(D_+\) and \(L\) are numerically proportional. Since \(L^2u=0\), this gives \(u=0\).

Therefore \(-B_L\) is positive definite on \(\ker(L^2|_W)\), and the positive direction \(\mathbf RL\) completes the signature \((1,s-1)\). This step is essential: the ambient Hessian may have a radical along exceptional divisor directions, and inserting its zero determinant into (5) would be invalid.

No descent of the actual line bundle \(L\) to a Cartier line bundle on the contraction target is needed. We retain the saturated lattice \(\Lambda_W\) on the smooth source, so a possible index between pullback Cartier lattices does not disappear from the calculation.

## Lattice-free slice

If \(u\in\mathcal B_L\), then

\[
(L+u)^3+(L-u)^3=2d-6Q_L(u,u).
\tag{7}
\]

Nefness makes the left side nonnegative. Thus \(\mathcal B_L\) is bounded by \(Q_L(u,u)\le d/3\). It is closed, symmetric, convex, and has nonempty relative interior by the preceding face argument.

Both \(L+u\) and \(L-u\) are big when \(u\) is an interior point of \(\mathcal B_L\). Indeed, if \(u\ne0\), a slightly larger multiple \((1+\delta)u\) still lies in the body. Each \(L\pm u\) is then a positive combination of the big class \(L\) and the nef class \(L\pm(1+\delta)u\), hence is big.

For a nonzero integral \(u\in K_L\), equation (7) says that at least one of these two cubes is strictly less than \(d\). Minimum nef-big volume therefore gives

\[
\operatorname{int}(\mathcal B_L)\cap K_L=\{0\}.
\tag{8}
\]

If \(X\) has no nontrivial fibration, even the boundary has no nonzero lattice point. Such a point would either lower a positive cube or supply a nonzero integral nef cube-zero class; the latter is semiample under the accepted rational input and defines a fibration. The estimate below needs only (8).

The lattice discriminant is exactly

\[
\det(Q_L|_{K_L})=
\frac{d\,|\det(B_L|_{\Lambda_W})|}{a_L^2}.
\tag{9}
\]

As in the companion note, choose \(w\in\Lambda_W\) with \(L^2w=a_L\). A basis of \(K_L\) followed by \(w\) is an integral basis of \(\Lambda_W\), whereas the orthogonal sublattice \(\mathbf ZL\oplus K_L\) has index \(d/a_L\). Comparing determinants gives (9).

Minkowski's symmetric convex-body argument applied to (8) bounds the body's \(Q_L\)-volume by \(2^{s-1}\sqrt{\det(Q_L|_{K_L})}\). Its inscribed ball gives (4), and substituting \(R_L=\theta_L\sqrt d\) gives (5).

## Exact curve meaning of the width

The parameter \(\theta_L\) can be expressed through actual curves. For an integral curve \(C\subset X\), let \(\ell_C\) be its intersection functional restricted to \(W\). Every \(L\)-null curve annihilates \(W\): the functional is nonnegative on the nef cone and vanishes on the relative-interior point \(L\) of its face.

Curves with \(\ell_C|_{K_L}\ne0\) therefore have \(LC>0\). From the definition of nefness,

\[
\mathcal B_L
=\bigcap_C\{u\in K_L\otimes\mathbf R:
|\ell_C(u)|\le LC\}.
\]

Consequently the inradius has the exact expression

\[
\boxed{
R_L=\inf_{\ell_C|_{K_L}\ne0}
\frac{LC}{\|\ell_C|_{K_L}\|_{Q_L^*}}.
}
\tag{10}
\]

The infimum need not be attained by one curve. There is no assertion of a finite wall list at the nonbig boundary of this body.

Using the inverse of \(B_L|_W\), write

\[
\|\ell_C|_{K_L}\|_{Q_L^*}^2
=\frac{(LC)^2}{d}-B_L^{-1}(\ell_C,\ell_C).
\tag{11}
\]

This follows by splitting the dual space into the \(B_L(L,-)\) direction and its orthogonal complement. It yields

\[
\theta_L^2=
\inf_{\ell_C|_{K_L}\ne0}
\frac{(LC)^2}
{(LC)^2-dB_L^{-1}(\ell_C,\ell_C)}.
\tag{12}
\]

Thus a lower thickness estimate is an angular estimate on the actual curve cone in the inverse Hodge form. Integrality gives \(LC\ge1\) for the relevant curves, but does not bound their dual Hodge norms. A bound on contraction-curve degree alone is not the needed estimate.

If \(s\ge3\), the adjusted determinant remains bounded, and \(d\) grows, equation (5) forces \(\theta_L\to0\). Equation (10) then supplies actual curves with increasingly large dual Hodge norm relative to their \(L\)-degree. This is a concrete necessary escape mechanism at a minimum selector. It does not by itself bound those curve classes or show that they generate distinct deformation types.

## Effective dimension and actual example

For \(s=1\), the tangent lattice is zero dimensional and the argument imposes no condition on \(d\). For \(s=2\), equation (5) has exponent zero on \(d\), so it only compares width with discriminant. The relevant dimension is the face dimension, even if \(\rho(X)\) is arbitrarily larger.

The actual smooth \((2,4)\) hypersurface in \(\mathbf P^1\times\mathbf P^3\), analyzed in [the companion note](nef-lattice-width.md#actual-thin-primitive-polarizations), illustrates both distinctions. Its minimum ample cube is \(14\), but its minimum nef-big cube is \(2\), attained on a one-dimensional contraction face. Its other primitive ample classes have normalized width tending to zero. This supplies no counterexample to a minimum-specific thickness estimate, but prevents transferring an ample-rank argument to the nef-big minimum without tracking its face.

## Remaining geometric estimate

For a fixed range \(3\le s\le s_0\), uniform estimates

\[
\theta_L\ge\theta_0>0,
\qquad
\frac{|\det(B_L|_{\Lambda_W})|}{a_L^2}\le D_0
\tag{13}
\]

at at least one minimum selector on each member give a uniform bound for \(\eta\) through (5). They are explicit sufficient conditions, not consequences of the accepted semiampleness theorem. The face-dimension-one and face-dimension-two sectors also require a separate mechanism.

The arithmetic argument therefore isolates a specific task for birational geometry: control the angular curve expression (12) and the integral Hodge discriminant at a minimum selector, including selectors on contraction faces. Producing a rational first wall alone gives neither control. It likewise does not establish the existence of a rational null ray on an arbitrary irrational boundary.

The earlier positive-Chern square-zero rationality and quadratic-entropy selection arguments in the old unit are not repeated here. This note's contribution is the minimum nef-face lattice and its exact curve-width formula; it neither repairs disputed old type-III estimates nor uses them.
