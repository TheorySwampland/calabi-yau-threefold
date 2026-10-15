# An affine pencil on each Pesin curve

Date: 2026-10-16. Status: a new leafwise consequence of the accepted absolutely continuous pencil and Lyapunov spectrum. For every loxodromic element, almost every entire stable and unstable curve has a Euclidean parametrization in which the pullback of the whole pencil has constant coefficients. The proof uses bounded Jacobians in Pesin boxes, convolution of the actual currents, and recurrence; it does not require ergodicity or a full-volume carrier. An open set of ambient regularity is not obtained. A final conditional lemma shows that a smooth normalized shape would automatically regularize the common scalar amplitude.

## Input and statement

Use the accepted [full-pencil theorem](quotient-null-full-pencil.md) and [volume-entropy theorem](quotient-null-volume-entropy.md). In particular, the pencil
\[
L:\operatorname{Sym}_2(\mathbb R)\longrightarrow
L^1\bigl(\Lambda_{\mathbb R}^{1,1}T^*X\bigr)
\tag{1}
\]
consists of closed currents with continuous, in fact Hölder, local potentials. Its future-cone members are positive. Its coefficient density is
\[
\ell_x(H)=A_xHA_x^*,\qquad
\operatorname{rank}_{\mathbb C}A_x=2\quad(x\in E),
\tag{2}
\]
and is zero off the measurable carrier \(E\). The probability
\[
\nu=\frac{\mathbf1_E m}{m(E)}
\tag{3}
\]
is invariant under the actual countable group, where \(m\) is smooth Calabi–Yau volume.

Fix a loxodromic element \(g\), with Green eigenvalue \(\lambda>1\). Choose a constant real basis of the two-dimensional source so that
\[
T_+=L(E_{11}),\qquad T_-=L(E_{22}),\qquad
g^*T_+=\lambda T_+,\qquad g^*T_-=\lambda^{-1}T_-.
\tag{4}
\]
Positive rescalings of the two Green rays are included in this choice. The complex stable and unstable spaces have dimension one, with exponents \(-\tfrac12\log\lambda\) and \(\tfrac12\log\lambda\). Their complement contains the common zero-exponent line. At almost every point of \(E\),
\[
T_-|_{E^s_g}>0,\quad T_+|_{E^s_g}=0,
\qquad
T_+|_{E^u_g}>0,\quad T_-|_{E^u_g}=0.
\tag{5}
\]

**Theorem.** On a \(g\)-invariant set of full \(\nu\)-measure, there are injective entire parametrizations of the abstract Pesin manifolds,
\[
\gamma_x^s:\mathbb C\longrightarrow W_g^s(x),\qquad
\gamma_x^u:\mathbb C\longrightarrow W_g^u(x),\qquad
\gamma_x^s(0)=\gamma_x^u(0)=x,
\tag{6}
\]
such that, writing \(dA=(i/2)\,dz\wedge d\bar z\),
\[
\boxed{
(\gamma_x^s)^*L(H)=H_{22}\,dA,
\qquad
(\gamma_x^u)^*L(H)=H_{11}\,dA
\quad\text{for every }H\in\operatorname{Sym}_2(\mathbb R).
}
\tag{7}
\]
The maps in (6) are holomorphic immersions into \(X\); their images need not be embedded submanifolds with the subspace topology. The parameters can be chosen measurably in \(x\), and
\[
g\circ\gamma_x^s(z)=\gamma_{gx}^s(c_x^s z),
\qquad |c_x^s|=\lambda^{-1/2},
\tag{8}
\]
with the unstable analogue \(|c_x^u|=\lambda^{1/2}\). Centered normalized parameters are unique up to rotation. Parameters based at different points of one selected leaf differ by a Euclidean affine isometry.

The source basis in (4) depends on \(g\). Since the group is countable, the full-measure conclusions can be imposed simultaneously for all its loxodromic elements.

The surface analogue is [Cantat–Dupont, *Automorphisms of surfaces: Kummer rigidity and measure of maximal entropy*, Theorem 5.1](https://perso.univ-rennes1.fr/christophe.dupont/Articles/kummer-rigidity.pdf#page=27). The argument below isolates the one-dimensional recurrence mechanism and proves the slicing statement needed here directly from ambient absolute continuity. No surface rigidity or identification of \(\nu\) with a product of two currents is used.

## Slicing inside a Pesin box

The local geometric input is the absolute-continuity theorem with a bound on holonomy Jacobians, not just a statement that null sets are preserved. The original source is [Pesin, *Families of invariant manifolds corresponding to nonzero characteristic exponents*, Theorem 3.2.1, p. 1292, and Proposition 3.3.1](https://yakovpesin.com/papers/Families.pdf#page=33). It applies to the stable directions when other Lyapunov exponents vanish. Here it is applied to the invariant smooth ambient volume \(m\), on the regular blocks contained in \(E\); no assumption that \(E\) has full volume is required.

After shrinking a block box and using complex graph coordinates, its stable plaques have a parametrization
\[
\Phi:D\times K\longrightarrow B\subset\mathbb C^3,
\qquad \Phi(z,t)=(z,h_z(t)).
\tag{9}
\]
The parameter set \(K\) is a measurable subset of a smooth real four-dimensional transversal. Each \(\Phi_t=\Phi(\cdot,t)\) is holomorphic, and \(|\partial_z\Phi_t|\) is uniformly bounded on a smaller disk. If \(dt\) is induced transversal volume and \(S=\Phi(D\times K)\), bounded holonomy Jacobians in both directions give
\[
C^{-1}m|_S
\ \le\ \Phi_*(dA\,dt)
\ \le\ C m|_S.
\tag{10}
\]
Indeed, for fixed \(z\), the map \(t\mapsto h_z(t)\) is the stable holonomy between two smooth transversals. Apply its Jacobian bounds and then ordinary Fubini in the ambient graph coordinates. Coordinate and volume-density factors are bounded after shrinking. Neither \(K\) nor \(S\) is asserted to contain an open set.

**Slicing lemma.** Let \(T\) be a positive closed \((1,1)\)-current with continuous local potentials and \(L^1\) coefficient densities on \(B\). For almost every plaque in (9), its current pullback equals the restriction of its coefficient density:
\[
\Phi_t^*T
=\bigl(T_{\Phi(z,t)}(\partial_z\Phi_t,
\overline{\partial_z\Phi_t})\bigr)\,dA(z),
\tag{11}
\]
with the coefficient convention adjusted to \(dA\). In particular it is absolutely continuous on the plaque. At almost every point of \(S\), the density in (11) has that point as a leafwise Lebesgue point.

**Proof.** Work on a slightly smaller box and write \(T=dd^cu\), with \(u\) continuous and plurisubharmonic. Convolve to obtain \(u_\varepsilon\), so
\[
u_\varepsilon\longrightarrow u\quad\text{locally uniformly},
\qquad
T_\varepsilon=dd^cu_\varepsilon\longrightarrow T
\quad\text{in coefficient }L^1.
\tag{12}
\]
Let \(k_\varepsilon(z,t)\) and \(k(z,t)\) be the scalar coefficients obtained by evaluating \(T_\varepsilon\) and \(T\) on the plaque tangent. The tangent bound and (10) give
\[
\int_{D\times K}|k_\varepsilon-k|\,dA\,dt
\le C'\|T_\varepsilon-T\|_{L^1(B)}
\longrightarrow0.
\tag{13}
\]
Choose a subsequence converging in \(L^1(D)\) for almost every \(t\), using Fubini and a summable subsequence of the errors. On every fixed plaque, local uniform convergence of the potentials gives
\[
dd^c(u_\varepsilon\circ\Phi_t)
\longrightarrow dd^c(u\circ\Phi_t)
\quad\text{in distributions}.
\tag{14}
\]
The two limits identify the pullback with \(k(\cdot,t)dA\), proving (11). The one-dimensional Lebesgue differentiation theorem gives leafwise density points for almost every \((z,t)\). The other inequality in (10) transfers that statement back to almost every point of \(S\). \(\square\)

Countably many such boxes cover the relevant Pesin regular set. Applying the lemma to \(T_-\), using \(\nu\ll m\) and (5), gives: for \(\nu\)-almost every base point \(x\), the stable pullback is absolutely continuous near \(x\), its density has \(x\) as a Lebesgue point, and that density is strictly positive and finite there. The same holds for \(T_+\) on the unstable leaf. These statements are invariant under holomorphic reparametrization with nonzero derivative.

This proves the required generic Pesin slicing statement. It does not claim that an arbitrary prescribed holomorphic curve has absolutely continuous pullback, and it does not infer such a claim from ambient absolute continuity alone.

## The stable leaf is a plane

For completeness, one can obtain an entire parameter without assuming that \(\nu\) is ergodic. A global stable leaf, with its intrinsic complex structure, is an increasing union of holomorphic disks. It is noncompact and simply connected, so its uniformization is either \(\mathbb C\) or the unit disk.

Suppose the disk alternative occurs on a set of positive \(\nu\)-measure. This is an invariant measurable set: \(g\) maps each entire stable leaf biholomorphically onto the next one. The intrinsic Poincaré norm then defines a finite positive measurable Hermitian norm on the stable tangent line. Measurability can be read from the increasing measurable disk exhaustion, since their Poincaré norms decrease to the leaf norm. This norm is preserved exactly by \(Dg\).

The [measurable-metric recurrence lemma](quotient-null-volume-entropy.md#a-recurrence-lemma-for-a-measurable-metric), applied to the normalized restriction of \(\nu\) to this invariant set, makes the stable Lyapunov exponent zero. This contradicts \(-\tfrac12\log\lambda<0\). Thus the disk alternative has measure zero.

Choose a measurable unit vector in the stable tangent line. The entire uniformization normalized by this derivative and by its value at zero is unique. It can be obtained measurably from the normalized Riemann maps of the measurable disk exhaustion; on a parabolic leaf their normalized target radii tend to infinity and the maps converge on compact subsets. We therefore have measurable entire parameters \(\psi_x\), with \(\psi_x(0)=x\). Since automorphisms of \(\mathbb C\) fixing zero are linear,
\[
g\circ\psi_x=\psi_{gx}\circ a_x,
\qquad a_x(z)=a(x)z,\quad a(x)\ne0.
\tag{15}
\]
The same reasoning for \(g^{-1}\) treats unstable leaves. This argument uses a nonzero exponent on the leaf, not the absence of a center exponent in the ambient tangent bundle.

## A recurrence lemma for the leaf density

Here is the measure-theoretic step in a form independent of the ambient dimension.

**Lemma.** Let \(f\) preserve a probability measure \(\eta\). Suppose a measurable family of locally finite positive measures \(\mu_x\) on \(\mathbb C\) and linear maps \(c_x(z)=c(x)z\) satisfy
\[
c_x^*\mu_{fx}=\lambda^{-1}\mu_x,
\qquad |c(x)|=\lambda^{-1/2},
\quad\lambda>1.
\tag{16}
\]
Assume that almost every \(\mu_x\) is absolutely continuous near zero and has zero as a Lebesgue point of density one. Then
\[
\mu_x=dA
\quad\text{on all of }\mathbb C
\quad\text{for }\eta\text{-almost every }x.
\tag{17}
\]

**Proof.** Define the total-variation differentiation error
\[
\Delta_x(r)=
\frac{\|\mu_x-dA\|_{\mathrm{TV}(D_r)}}{\pi r^2}.
\tag{18}
\]
The hypothesis gives \(\Delta_x(r)\to0\) as \(r\downarrow0\). For positive integers \(j,N\), put
\[
K_{j,N}
=\{x:\Delta_x(r)\le j^{-1}\text{ for every }0<r<N^{-1}\}.
\tag{19}
\]
These are measurable; testing rational radii suffices, and the measure of increasing disks recovers other radii. For each fixed \(j\), their union over \(N\) has full measure. Poincaré recurrence says that almost every point in each \(K_{j,N}\) returns to that same set infinitely often. Taking the countable intersection, almost every \(x\) has, for each \(j\), some \(N\) and arbitrarily large \(n\) with \(x,f^n x\in K_{j,N}\).

Write \(c_x^{(n)}(z)=b_n(x)z\). Equation (16) gives
\[
\mu_x=\lambda^n(c_x^{(n)})^*\mu_{f^n x},
\qquad |b_n(x)|=\lambda^{-n/2},
\qquad \lambda^n(c_x^{(n)})^*dA=dA.
\tag{20}
\]
Fix \(R>0\) and use a sufficiently large return to \(K_{j,N}\), so \(R\lambda^{-n/2}<N^{-1}\). Scaling total variation in (20) yields
\[
\begin{aligned}
\|\mu_x-dA\|_{\mathrm{TV}(D_R)}
&=\lambda^n
\|\mu_{f^n x}-dA\|_{\mathrm{TV}(D_{R\lambda^{-n/2}})}\\
&\le j^{-1}\pi R^2.
\end{aligned}
\tag{21}
\]
Let \(j\to\infty\), and then exhaust \(\mathbb C\) by integer-radius disks. This proves (17). \(\square\)

Only recurrence to a measurable set is used. There is no appeal to an ergodic component, to density of an orbit, or to a neighborhood contained in a Lusin set. Local absolute continuity near the origin is sufficient; (21) establishes the conclusion on the entire plane.

## Application to the entire pencil

For the stable parameters in (15), put
\[
\widehat\mu_x=\psi_x^*T_-.
\tag{22}
\]
These are locally finite positive measures because \(T_-\) has continuous local potentials. By the slicing lemma, almost every \(x\) is a density point at zero, with a finite positive density \(r(x)\). Remove the countable union of forward and backward translates of the exceptional set, so all the following statements hold along the entire orbit.

Normalize by
\[
\gamma_x^s(z)=\psi_x\bigl(z/\sqrt{r(x)}\bigr),
\qquad \mu_x=(\gamma_x^s)^*T_-.
\tag{23}
\]
The density of \(\mu_x\) at zero is one. The conjugated dynamics remains linear. Pulling back the second eigenrelation in (4) gives
\[
c_x^*\mu_{gx}=\lambda^{-1}\mu_x.
\tag{24}
\]
Taking the densities at zero gives \(|c_x|^2=\lambda^{-1}\) exactly. Thus the recurrence lemma applies and proves
\[
(\gamma_x^s)^*T_-=dA
\quad\text{on }\mathbb C.
\tag{25}
\]

The other Green member vanishes on this entire curve by a separate recurrence argument which needs no slicing of that member. Set
\[
\sigma_x=(\gamma_x^s)^*T_+.
\]
It is a locally finite positive measure. Its eigenrelation is
\[
\sigma_x=\lambda^{-n}(c_x^{(n)})^*\sigma_{g^n x}.
\tag{26}
\]
The sets \(B_j=\{x:\sigma_x(D_1)\le j\}\) exhaust the base modulo a null set. Almost every \(x\) returns infinitely often to some \(B_j\) containing it. For a fixed \(R\), large such returns satisfy \(R\lambda^{-n/2}<1\), and hence
\[
\sigma_x(D_R)
=\lambda^{-n}\sigma_{g^n x}(D_{R\lambda^{-n/2}})
\le\lambda^{-n}j\longrightarrow0.
\tag{27}
\]
Therefore \((\gamma_x^s)^*T_+=0\).

Let \(C=L(E_{12}+E_{21})\). The future-cone positivity in (1) implies
\[
s^2T_++stC+t^2T_-\ge0
\qquad(s,t\in\mathbb R).
\tag{28}
\]
Pull back to \(\gamma_x^s\), and pair with a nonnegative test function. By (25) and (27), the resulting polynomial is linear in \(s\) when \(t=1\). Its nonnegativity for every real \(s\) forces the cross coefficient to vanish. Thus
\[
(\gamma_x^s)^*C=0.
\tag{29}
\]
This uses positivity and linearity; no assumption on whether the cross eigenvalue of \(g^*\) is \(+1\) or \(-1\) is needed. Equations (25), (27), and (29) give the stable identity in (7). Apply the same argument to \(g^{-1}\) to obtain the unstable identity.

The uniqueness statements follow because any two entire bijective parameters of the same abstract leaf differ by \(z\mapsto az+b\), and preservation of \(dA\) forces \(|a|=1\).

## A smooth normalized shape controls its amplitude

The remaining transverse problem concerns the coefficient shape of the pencil, not just the scalar pulled back to a curve. There is nevertheless a useful conditional reduction for the scalar amplitude.

**Lemma.** Let \(O\) be a connected open subset of a real manifold. Let \(\omega\) be a smooth real two-form of rank at least four everywhere. If \(\tau\in L^1_{\mathrm{loc}}(O)\), \(\tau\ge0\), and
\[
d(\tau\omega)=0
\quad\text{in distributions},
\tag{30}
\]
then \(\tau\) has a smooth representative. It is either identically zero or strictly positive everywhere on \(O\).

**Proof.** The map
\[
S_x:T_x^*O\longrightarrow\Lambda^3T_x^*O,
\qquad S_x(\xi)=\xi\wedge\omega_x
\tag{31}
\]
is injective. Indeed, \(\xi\wedge\omega_x=0\) with \(\xi\ne0\) makes \(\omega_x=\xi\wedge\eta\) in a basis beginning with \(\xi\), which has rank at most two. Choose a smooth left inverse \(B_x\) of \(S_x\), using any smooth metric. Applying it to (30) yields
\[
d\tau=-\tau B(d\omega)=\tau a,
\tag{32}
\]
with \(a\) smooth. Hence every weak first derivative of \(\tau\) is in \(L^1\). Differentiating (32) inductively gives \(\tau\in W^{k,1}_{\mathrm{loc}}\) for every \(k\), and Sobolev embedding makes \(\tau\) smooth. Along each smooth path, (32) is a scalar linear ordinary differential equation. A zero propagates along the path, and a positive value remains positive. Connectedness proves the alternative. \(\square\)

**Conditional consequence.** Suppose that on a connected open set \(O\), the normalized pencil
\[
F(x)=\frac{\ell_x}{\tau(x)},
\qquad \tau(x)=\operatorname{tr}\ell_x(I),
\quad x\in E,
\tag{33}
\]
extends to a smooth nondegenerate Veronese pencil \(\widetilde F\), normalized by \(\operatorname{tr}\widetilde F(I)=1\). Extend \(\tau\) by zero off \(E\). If \(m(E\cap O)>0\), then the entire actual pencil \(L(H)\) is smooth and nondegenerate everywhere on \(O\), and \(E\cap O\) has full volume in \(O\).

Indeed, \(L(I)=\tau\widetilde F(I)\) almost everywhere on \(O\), including its complement of \(E\). The form \(\widetilde F(I)\) has real rank four. Apply the lemma, and then multiply the smooth positive \(\tau\) by \(\widetilde F(H)\). Thus a smooth extension of the normalized shape would remove the amplitude issue automatically. This statement requires a smooth shape; the weighted fractional estimate alone does not supply it.

## Escape in the common null direction

The full collection of constant pullbacks in (7) still gives no ambient derivative bound. This is already visible for the constant pencil on \(\mathbb C^3\):
\[
L(H)=\frac i2\sum_{j,k=1}^2H_{jk}\,dz_j\wedge d\bar z_k.
\tag{34}
\]
The entire curves
\[
\gamma_n(z)=(z,0,nz)
\tag{35}
\]
satisfy \(\gamma_n^*L(H)=H_{11}dA\) for every \(H\), while \(|\gamma_n'(0)|\to\infty\) in the ambient Euclidean metric. The pencil ignores the last coordinate because it is the common null direction.

The same phenomenon occurs for actual stable curves of holomorphic automorphisms of one compact torus. Let \(Y=F^2\times F\), with \(F\) an elliptic curve, and write its universal-cover coordinates as \((a,c)\in\mathbb C^2\times\mathbb C\). Take a hyperbolic matrix \(G\in\operatorname{SL}_2(\mathbb Z)\), with eigenvalues \(\rho,\rho^{-1}\), \(\rho>1\), and an integer row \(b\) such that \(b(v)\ne0\) for a stable eigenvector \(v\). Define torus automorphisms
\[
S_n(a,c)=(a,c+n b(a)),\qquad
g_n=S_n\circ(G\times\operatorname{id})\circ S_n^{-1}.
\tag{36}
\]
The pencil of constant forms using only \(da_1,da_2\) is fixed by every shear \(S_n\), and each \(g_n\) acts on it by the same congruence action of \(G\). In a real eigenbasis for \(G\), its two positive rank-one eigenforms are the smooth Green currents, with eigenvalues \(\lambda=\rho^2\) and \(\lambda^{-1}\). All the maps preserve Haar volume and the constant holomorphic three-form. Their complex Lyapunov spectra are
\[
(\log\rho,0,-\log\rho).
\tag{37}
\]
After the one fixed scaling of \(v\) which calibrates the stable Green form, the stable parametrizations through zero are
\[
\gamma_n^s(z)=(vz,n b(v)z)\pmod{\Lambda^3}.
\tag{38}
\]
Their pullbacks of the whole fixed pencil are identical, whereas their derivatives in any fixed flat ambient metric are unbounded. Thus constant pencil energies do not themselves give a Montel bound, even for a family of actual calibrated Pesin curves on a compact manifold with smooth invariant volume. This torus example is a local-mechanism obstruction, not an example in the strict residual threefold class.

## The remaining open-set problem

Equation (7) is a genuine regularity statement on every selected entire curve. It concerns a pullback, which measures one Hermitian contraction of each current. It does not assert that all entries of \(\ell\), in a fixed ambient coordinate frame, vary continuously along that curve.

Three further issues remain before a transverse regularity argument can be applied.

* Pesin plaques in (9) are indexed by a measurable transversal. The bounded volume comparison (10) does not turn their union into an open foliation box.
* Different loxodromic elements give different directions after quotienting by the common center line, but their stable and unstable directions need not span the center. Even a linear group acting on \(\mathbb C^2\times\mathbb C\), trivially on the last factor, has arbitrarily many distinct loxodromic directions while all of its stable and unstable curves remain in the first factor. Thus the number of chosen loxodromic elements alone proves no accessibility statement in complex dimension three.
* A leafwise regularity theorem of Journé type needs regularity of the full function or tensor under consideration, in suitable transverse foliations on a neighborhood. Constant pullbacks in (7) are weaker than leafwise control of the normalized coefficient map \(F\).

A sufficient next input is therefore precise: produce an open neighborhood carrying regular, suitably transverse extensions of the relevant curve families, together with uniform leafwise regularity of the full normalized shape, strong enough to obtain a smooth extension \(\widetilde F\). The amplitude lemma then gives a smooth nondegenerate actual pencil on that neighborhood. The present argument establishes neither that geometric input nor the required full-shape leafwise estimate. In particular, it does not yield an open regularity patch, a holomorphic extension of the common kernel, or full volume of \(E\) in \(X\).

## Thirty-second-batch continuation

The [compactness continuation](quotient-null-pesin-compactness.md) reduces unbounded ambient derivatives to null entire curves. In the actual strict-divisor residual, surface closure is excluded, while isolated rational curves and Zariski-dense images remain. The [compact branched comparison](quotient-null-compact-branch.md) realizes biregular mixing on a strict CY but fails the actual divisor identity. The [unitary branch obstruction](quotient-null-unitary-branch.md) excludes global holomorphic factorization off an analytic set, including irrational phases; such factorization has not yet been obtained from the measurable pencil.

## Thirty-third-batch continuation

The [smooth-patch recurrence theorem](quotient-null-smooth-flatness.md) now uses the actual invariant finite-volume measure, full group action and transverse Bianchi identity to force flatness on every smooth nondegenerate patch. This gives holomorphic conic factors there; it does not manufacture the patch from Pesin slices. The [flat-period extension](quotient-null-flat-period-extension.md) and [parabolic-meridian theorem](quotient-null-parabolic-meridian.md) rule out a globally smooth nondegenerate Zariski-open locus in the strict-divisor residual. The remaining extension issue concerns a potentially nonanalytic bad set.
