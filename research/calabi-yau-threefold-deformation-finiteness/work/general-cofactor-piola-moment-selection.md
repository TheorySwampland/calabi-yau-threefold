# Piola moment selection and a woven root pairing

Date: 2026-10-27. Status: a closed rank-one cofactor with positive \(L^r\) density, \(r>2\), forces fiber holomorphicity for a continuous direction with finitely many fixed holomorphic vertical modes. This removes the preliminary fiber-holomorphic assumption in the finite-mode root-compensation theorem. Separately, an actual finite-level woven tangent current has zero positive pairing with every continuous-potential root in the null class. Neither statement supplies the finite-mode structure or a global holomorphic direction for the general degeneration. Independent mathematical review remains pending.

The [involutive root-compensation theorem](general-cofactor-involutive-root-compensation.md) proves full holomorphicity on its root-active locus once full root annihilation is known. Its separate annihilation argument initially assumes holomorphic fiber flows. The first result below obtains that initial fiber holomorphicity directly from the closed cofactor, without differentiating its continuous direction in advance.

## The finite-mode Piola statement

Use a polydisk with coordinates \((z,w,u)\), and fix linearly independent holomorphic functions \(f_0,\ldots,f_m\) on its connected \(u\)-disk. Suppose

\[
V=\partial_z+a(z,w,u)\partial_u,
\qquad
a(z,w,u)=\sum_{k=0}^m a_k(z,w)f_k(u),
\qquad a_k\in C^0.
\tag{PM1}
\]

Let \(T\) be a positive closed current of bidimension \((1,1)\), whose coefficient matrix relative to the standard holomorphic volume form is

\[
S_T=\rho V\otimes\overline V,
\qquad
\rho\in L^r_{\rm loc},\quad r>2,
\qquad \rho>0\text{ almost everywhere}.
\tag{PM2}
\]

Then

\[
\boxed{a_k(\,\cdot\,,w)\text{ is holomorphic in }z
\text{ for every }w\text{ and }0\le k\le m.}
\tag{PM3}
\]

Joint continuity and the fixed holomorphic modes therefore make \(a\) holomorphic in \((z,u)\) for every fixed \(w\). The conclusion is local and requires no root, curvature estimate, reciprocal density, or prior commutativity of fiber flows. The special form (PM1), including its holomorphic first integral \(w\), remains a substantive hypothesis.

Closedness gives the following two Piola equations and their conjugates:

\[
\begin{aligned}
\partial_{\overline z}\rho+
\partial_{\overline u}(\rho\overline a)&=0,\\
\partial_{\overline z}(\rho a)+
\partial_{\overline u}(\rho|a|^2)&=0.
\end{aligned}
\tag{PM4}
\]

All their coefficients are locally in \(L^r\), since \(a\) is continuous. These equations contain no derivative in \(w\). Fubini, applied to a countable dense family of fiber tests, makes them distributional equations in \((z,u)\) for almost every fixed \(w\). Until the final continuity argument, fix such a \(w\).

## A continuous slice measure

For a compactly supported smooth vertical test \(\psi(u)\), put

\[
m_\psi(z)=\int\psi(u)\rho(z,w,u)\,dA(u).
\tag{PM5}
\]

The first equation in (PM4), and its conjugate, imply

\[
\begin{aligned}
\partial_{\overline z}m_\psi
&=\int\partial_{\overline u}\psi\,\rho\overline a\,dA(u),\\
\partial_zm_\psi
&=\int\partial_u\psi\,\rho a\,dA(u).
\end{aligned}
\tag{PM6}
\]

Hölder's inequality on the fixed vertical support shows that both right-hand sides belong to \(L^r_{\rm loc}(z)\). Thus

\[
m_\psi\in W^{1,r}_{\rm loc}(\Delta_z)
\subset C^0(\Delta_z).
\tag{PM7}
\]

The strict inequality \(r>2\) is used here on the two-real-dimensional \(z\)-disk, not on the ambient threefold.

Take a countable dense vector space of tests, together with nonnegative cutoff tests controlling each compact vertical subdisk. Their continuous representatives preserve linearity and positivity: these properties hold on one common full-measure set of \(z\), hence extend by continuity. The cutoff moments bound local masses uniformly on compact \(z\)-sets. Consequently the Riesz representation theorem gives a unique positive Radon-measure family

\[
z\longmapsto\mu_z,
\qquad
\int\psi\,d\mu_z=m_\psi(z),
\tag{PM8}
\]

which is weakly continuous against compactly supported continuous vertical tests. It agrees with \(\rho(z,w,u)dA(u)\) for almost every \(z\). This construction does not yet exclude a singular or zero slice at an exceptional \(z\); the next step does.

## Transport removes the zero Gram slice

Write \(z=x+iy\), \(u=p+iq\), and \(a=A+iB\). The first Piola pair becomes

\[
\begin{aligned}
\partial_x\mu+
\operatorname{div}_{(p,q)}\bigl((A,B)\mu\bigr)&=0,\\
\partial_y\mu+
\operatorname{div}_{(p,q)}\bigl((-B,A)\mu\bigr)&=0.
\end{aligned}
\tag{PM9}
\]

On compact vertical disks the two velocity fields are continuous in all parameters and uniformly \(C^1\), hence Lipschitz, in \(u\). This follows from the finite holomorphic expansion and Cauchy estimates. Their characteristic flows are therefore \(C^1\) diffeomorphisms in the vertical variable, with continuous dependence on the remaining parameter.

Choose nested vertical disks \(U_0\Subset U_1\Subset U\), and a small \(z\)-rectangle, so that every horizontal-then-vertical flow and its inverse starting in \(U_0\) stays in \(U_1\). Uniform boundedness of \(a\) permits this choice. On almost every horizontal parameter line, the first equation of (PM9) gives the local pushforward identity for the \(x\)-flow. One proves it by testing with backward-transported compactly supported functions; these tests are \(C^1\) in the variables occurring in that equation and can be approximated in \(C^1\) by smooth tests. Local uniqueness follows from the same calculation. The corresponding identity holds on almost every vertical parameter line for the \(y\)-flow.

Both sides of each pushforward identity are continuous in the remaining parameter. Indeed, \(\mu_z\) is weakly continuous with locally bounded mass, and the compactly supported transported test varies uniformly continuously with that parameter. The identities thus extend to every horizontal and vertical line in the smaller rectangle.

Choose one point \(z_*\) where \(\mu_{z_*}=\rho(z_*,w,u)dA(u)\) and this density is positive almost everywhere on \(U_1\). Such a point exists by (PM2). Transport first horizontally and then vertically from \(z_*\) to an arbitrary point \(z\) of the rectangle. The two extended pushforward identities imply

\[
\boxed{
\mu_z|_{U_0}\text{ is absolutely continuous and has positive density almost everywhere, for every }z.
}
\tag{PM10}
\]

A \(C^1\) diffeomorphism with nonzero Jacobian preserves these properties. No commutation of the two transports is used: their composition along this one rectangular path already identifies the final slice.

This argument concerns representative slice measures. It does not assert pointwise continuity or a lower bound for the original function \(\rho\).

## Exact moment cancellation

Fix a nonzero nonnegative \(\chi\in C_c^\infty(U_0)\), and set

\[
\begin{aligned}
\psi_j&=\overline{f_j}\chi,\\
M_{jk}(z)&=\int f_k\psi_j\,d\mu_z,\\
b_j(z)&=\int\psi_j\rho a\,dA(u),
\qquad
\mathbf a=(a_0,\ldots,a_m)^{\mathsf t}.
\end{aligned}
\tag{PM11}
\]

Initially \(b\) is an almost-everywhere defined \(L^r\) function. Equations (PM1) and (PM8) give \(b=M\mathbf a\) almost everywhere. The matrix \(M\) is continuous and belongs to \(W^{1,r}_{\rm loc}(z)\) by (PM6).

It is positive definite at every \(z\). For a nonzero vector \(c\),

\[
c^*M(z)c
=\int\left|\sum_k c_kf_k(u)\right|^2\chi(u)\,d\mu_z(u)>0.
\tag{PM12}
\]

The holomorphic sum is not identically zero and has only isolated zeros; (PM10) supplies positive density on the open set where \(\chi>0\). Continuity gives a positive lower eigenvalue on each compact \(z\)-subset. This is the step for which almost-everywhere positivity of a Gram matrix alone would have been insufficient.

Integrating (PM4) vertically and using \(\partial_{\overline u}f_k=0\) gives

\[
\begin{aligned}
\partial_{\overline z}M_{jk}
&=\int f_k\partial_{\overline u}\psi_j\,\rho\overline a\,dA(u),\\
\partial_{\overline z}b_j
&=\int\partial_{\overline u}\psi_j\,\rho|a|^2\,dA(u)
=\bigl((\partial_{\overline z}M)\mathbf a\bigr)_j.
\end{aligned}
\tag{PM13}
\]

The displayed derivatives lie in \(L^r_{\rm loc}(z)\). Interior ellipticity of the one-variable operator \(\partial_{\overline z}\) now gives \(b\in W^{1,r}_{\rm loc}(z)\). This supplies its missing ordinary derivatives before taking any quotient.

On compact subdomains, \(M^{-1}\) is bounded and belongs to \(W^{1,r}\), so the Sobolev chain and product rules give

\[
\mathbf a=M^{-1}b\in W^{1,r}_{\rm loc},
\qquad
M\partial_{\overline z}\mathbf a
=\partial_{\overline z}b-
(\partial_{\overline z}M)\mathbf a=0.
\tag{PM14}
\]

The Weyl lemma proves holomorphicity in \(z\) for almost every fixed \(w\). Each exceptional \(w\) can be approached by good \(w\)'s; continuity of the coefficients makes the corresponding holomorphic functions converge uniformly on compact \(z\)-sets. Their limit is holomorphic. This proves (PM3) for every \(w\).

## Combination with the finite root

Suppose additionally that

\[
\beta=i\partial\overline\partial\phi\ge0,
\quad \phi\in C^0,
\qquad T=\frac{\beta^2}{2},
\qquad \beta^3=0,
\tag{PM15}
\]

where the products are Bedford–Taylor products. The preceding theorem supplies exactly the initial fiber-holomorphic hypothesis used in [the nonlinear flow argument](general-cofactor-involutive-root-compensation.md#annihilation-along-a-nonlinear-holomorphic-fiber-flow). That argument yields full measure-valued annihilation \(\iota_V\beta=0\), including the singular root coefficient.

For a nonzero nonnegative compactly supported vertical test \(\chi\), define

\[
c(z,w)=\int\chi(u)\,i\partial_u\overline\partial_u\phi(z,w,u),
\qquad
\mathcal O_\chi=\{c>0\}.
\tag{PM16}
\]

The function \(c\) is continuous. The root moment theorem then proves

\[
\boxed{a_0,\ldots,a_m\text{ are jointly holomorphic in }(z,w)
\text{ on }\mathcal O_\chi.}
\tag{PM17}
\]

Thus the combination requires no initial \(z\)-holomorphicity assumption. When the absolutely continuous root has rank two almost everywhere, its \(u\overline u\) coefficient is positive almost everywhere under full annihilation, and the active parameter locus is open and of full measure. Removing its complement is still an additional problem. The Piola transport above propagates cofactor slice density in \(z\); it does not propagate the root moment \(c\) across an arbitrary exceptional \(w\)-set.

The actual general cofactor limit is only measurable. Neither a continuous coordinate expression (PM1), a holomorphic first integral, finite-mode dependence, nor positive density on an entire box has been established for that limit. The weighted energy theorem does not automatically provide these hypotheses. For infinitely many vertical modes, the finite Gram inverses need not remain uniformly controlled, so the proof does not justify an infinite-dimensional passage.

## Pairing with the actual woven tangent current

There is a separate consequence for [the compatible tangent currents from actual small walls](general-small-wall-tangent-current.md#compatible-lift-through-every-jet-level). Let \(X\) be compact Kähler, let \(\alpha\) be the nef null class, and suppose

\[
\beta\in\alpha
\text{ is a positive closed }(1,1)\text{-current with continuous local potentials}.
\tag{PM18}
\]

For any positive closed current \(Q\) of bidimension \((1,1)\) with \(\alpha[Q]=0\), the product \(\beta\wedge Q\) is well defined by continuous-potential multiplication. It is a positive measure, locally defined by \(dd^c(\phi Q)\). On the compact manifold its total mass is its cohomological pairing. Hence

\[
\boxed{\beta\wedge Q=0.}
\tag{PM19}
\]

No absolute continuity or domination by the cofactor current is needed for this statement.

Let \(T_k\) be the actual woven current on the \(k\)-th finite Semple level, with projection \(\pi_{k,0}:X_k\to X\). The construction gives \(\pi_{k,0}^*\alpha[T_k]=0\). Pullback preserves continuous local potentials, so (PM19) gives

\[
\boxed{\pi_{k,0}^*\beta\wedge T_k=0\qquad(k\ge0).}
\tag{PM20}
\]

In any local positive woven disk representation, or closed woven subcurrent in its exhaustion, positivity and (PM20) imply that the pulled-back potential is harmonic on almost every disk. Explicitly, if \(h:\Delta\to X_k\) is such a disk and \(\phi\) is a local continuous psh potential of \(\beta\), then

\[
dd^c\bigl(\phi\circ\pi_{k,0}\circ h\bigr)=0
\quad\text{for almost every disk in the representation}.
\tag{PM21}
\]

This follows by writing the positive diskwise Laplacians under the representing integral. Continuous-potential multiplication commutes with that integral, and the total positive measure is zero. Constant projections give a trivial instance; nonconstant projected disks are holomorphic curves on which the root potential is harmonic.

These are actual holomorphic null disks obtained from small walls, conditional only on the continuous-potential root for the pairing. They need not cover a set of positive smooth volume. Their current can concentrate in a region invisible to the absolutely continuous cofactor, and equality of numerical classes does not identify it with that cofactor. In particular, the normalized curvature bound in \(L^2\) of a smooth volume does not control its pairing with these possibly singular tangent currents. The vertical defect at higher jet levels also remains uncontrolled.

## Present boundary

The first result closes one finite-dimensional differential gap: Piola equations themselves create the fiber-holomorphic input needed by root compensation. The second result couples the new actual woven currents to a continuous root by a well-defined positive product, at every finite jet level.

Neither result proves the desired cofactor \(L^{2+\epsilon}\) estimate, nonzero finite cofactor mass in the general path, or distributional holomorphicity of its arbitrary measurable direction. The [compact curvature-barrier obstruction](general-cofactor-integral-curvature-barrier.md) also shows that the available integral estimates cannot be converted automatically into a sufficiently mild full-curvature majorant. A scalar cofactor-specific compensation remains distinct from that obstructed majorant method.
