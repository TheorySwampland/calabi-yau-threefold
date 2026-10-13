# Cyclic descent from a multiple strong fiber

## Result

The ordinary distinguished-fiber restriction in [Parabolic holonomy and transverse elliptic deformation](kupka-parabolic-period.md) can be removed when the distinguished fiber is a multiple of a smooth elliptic curve. Normalizing the cyclic base change makes that fiber ordinary. The resulting cover of the strong surface is étale, extends to an étale cover of a small ambient neighborhood, and therefore preserves the nowhere vanishing Calabi–Yau volume form. The ordinary-fiber theorem applies upstairs, and its covering elliptic curves descend to the original threefold.

Consequently, under the compact everywhere-Kupka hypotheses of [the rational pencil construction](kupka-genus-one-pencil.md), a rational strong-separatrix pencil in the maximal-nef-dimension residual case must be **isotrivial**, regardless of its distinguished-fiber multiplicity. This is a new deduction within the exploration, pending independent review. The isotrivial and non-Kupka cases remain outside the conclusion.

## Local hypothesis

Let \(X\) be a complex threefold with a nowhere vanishing holomorphic three-form \(\Omega\), and let \(\mathcal F\) be a codimension-one holomorphic foliation. Suppose an embedded smooth invariant surface neighborhood \(A_0\subset X\) admits a proper holomorphic map with connected fibers

\[
q:A_0\longrightarrow\Delta_t,
\qquad q^{-1}(0)=rC
\tag{1}
\]

as divisors, where \(r\ge1\), \(C\) is a smooth connected elliptic curve, and \(q\) is smooth over \(\Delta_t^*\). Assume:

* Every point of \(C\) is Kupka of transverse saddle-node type, and \(A_0\) is its strong separatrix.
* The foliation is regular on \(A_0\setminus C\).
* The full codimension-one foliation holonomy along each smooth elliptic fiber \(F_t=q^{-1}(t)\), \(t\ne0\), is trivial.

**Proposition.** Under these hypotheses, an analytic open subset of \(X\) near a smooth fiber \(F_t\) is covered by compact embedded elliptic curves of degree zero against \(N_{\mathcal F}\). If \(X\) is projective and \(N_{\mathcal F}\) is nef, then \(n(N_{\mathcal F})<3\).

The proposition uses the ordinary-fiber deformation theorem already proved in the parabolic-period note. It does not repeat its Moser or implicit-function argument. Its new content is the cyclic cover, extension of that cover into the ambient threefold, and descent.

## Normalized cyclic cover

Make the base change

\[
\Delta_u\longrightarrow\Delta_t,
\qquad t=u^r,
\tag{2}
\]

and let

\[
\widetilde A_0
=\operatorname{Norm}\bigl(A_0\times_{\Delta_t}\Delta_u\bigr),
\qquad
\pi_A:\widetilde A_0\longrightarrow A_0,
\qquad
\widetilde q:\widetilde A_0\longrightarrow\Delta_u.
\tag{3}
\]

The map \(\pi_A\) is finite étale of degree \(r\), including over \(C\). This assertion follows directly from the local equation and does not require a global choice of a defining function for \(C\).

Indeed, near a point of \(C\), choose coordinates \((w,z)\) on \(A_0\), with \(C=(z=0)\). Equation (1) says

\[
q(w,z)=z^r a(w,z),
\qquad a(w,z)\ne0.
\tag{4}
\]

On a sufficiently small chart choose a holomorphic root \(b^r=a\). The fiber product in (3) has equation

\[
u^r=z^r a(w,z),
\]

and its normalization is the disjoint union of the \(r\) smooth branches

\[
u=\zeta z b(w,z),
\qquad \zeta\in\mu_r.
\tag{5}
\]

Each branch maps isomorphically to the original \((w,z)\)-chart. Thus \(\pi_A\) is étale. Moreover, \(d\widetilde q\ne0\) along the inverse image of \(C\), because the derivative of the right side of (5) in \(z\) is \(\zeta b(w,0)\ne0\).

Away from the central fiber, normalization does nothing: the base change there is already smooth. For every \(u\ne0\), projection identifies

\[
\widetilde F_u:=\widetilde q^{-1}(u)
\xrightarrow{\ \sim\ }
F_{u^r}.
\tag{6}
\]

The map \(\widetilde q\) is proper and smooth after shrinking the disks. Its noncentral fibers are connected by (6). The differentiable local triviality of a proper submersion therefore shows that its central fiber \(\widetilde C\) is also connected. It is a smooth elliptic curve, and

\[
\widetilde q^{-1}(0)=\widetilde C
\tag{7}
\]

is an ordinary fiber. The restriction \(\widetilde C\to C\) is a connected étale cover of degree \(r\).

Multiplication \(u\mapsto\zeta u\) defines the cyclic deck group. It acts freely on \(\widetilde A_0\), including on \(\widetilde C\), since \(\pi_A\) is étale. No quotient singularity is introduced along the central curve.

The smooth multiple-fiber setting here is the one supplied by the rational pencil: the fiber is exactly \(rC_s\), and \(r\) is the torsion order of \(N_{C_s/T}\). The relation between this order and the Halphen multiplicity is also recorded in [Cantat–Dolgachev, Proposition 2.2 and Remark 2.3](https://arxiv.org/pdf/1106.0930). The étaleness assertion used here is established by (4)–(5), independently of that classification.

## Ambient extension and volume

The cyclic cover must be extended into the ambient threefold before invoking the volume argument. Taking a root of an arbitrarily extended function on \(X\) would generally produce a branched ambient cover; that construction does not provide the needed nonvanishing volume form.

Instead, shrink \(A_0\) and choose a smooth tubular neighborhood \(U\subset X\) of it, near its compact central curve. The tubular retraction makes the inclusion

\[
A_0\hookrightarrow U
\]

a homotopy equivalence. Consequently the finite topological cover underlying \(\pi_A\) extends to a finite topological covering

\[
p:\widetilde U\longrightarrow U.
\tag{8}
\]

For example, pull the cover back by the tubular retraction. Give \(\widetilde U\) the complex structure obtained by pulling back the complex charts of \(U\). The transition maps are holomorphic because every covering chart projects homeomorphically to an open set of \(U\). Then (8) is a finite étale holomorphic map, and its restriction over \(A_0\) is the given holomorphic cover (3). The cyclic deck transformations extend as well.

This construction is local near \(C\). It does not assert that the cover extends over the whole projective threefold.

Set

\[
\widetilde\Omega=p^*\Omega,
\qquad
\widetilde{\mathcal F}=p^*\mathcal F.
\tag{9}
\]

Since \(p\) is étale, \(\widetilde\Omega\) is nowhere vanishing. It is invariant under the deck group:

\[
\tau^*\widetilde\Omega
=\tau^*p^*\Omega
=p^*\Omega
\qquad(\tau\in\mu_r).
\tag{10}
\]

There is no factor \(u^{r-1}\) and no volume zero along \(\widetilde C\). Although the map of one-dimensional bases (2) is ramified, both the surface cover and the ambient cover are étale. Formula (5) displays the cancellation of the original fiber multiplicity.

Étale pullback preserves the Kupka transverse germ. Thus \(\widetilde C\) consists of saddle-node Kupka points and \(\widetilde A_0\) is their strong surface. By (6), the fiber holonomy of \(\widetilde{\mathcal F}\) along \(\widetilde F_u\) is the original holonomy along \(F_{u^r}\). It is therefore trivial.

All hypotheses of the ordinary-fiber parabolic-period theorem now hold for

\[
\bigl(\widetilde U,\widetilde\Omega,
\widetilde{\mathcal F},
\widetilde q:\widetilde A_0\to\Delta_u\bigr).
\tag{11}
\]

In particular, the upstairs strong meridian is a genuine ordinary-fiber meridian. Its transverse germ is nontrivial parabolic. The invariant period one-form vanishes, and the existing deformation theorem produces compact elliptic curves covering a neighborhood of a chosen \(\widetilde F_{u_*}\), \(u_*\ne0\).

## Descent of the curve family

For a fixed \(u_*\ne0\), the deck translates of \(\widetilde F_{u_*}\) are the pairwise disjoint compact fibers

\[
\widetilde F_{\zeta u_*},
\qquad \zeta\in\mu_r.
\]

Choose a neighborhood \(V\) of \(\widetilde F_{u_*}\) disjoint from all its nonidentity deck translates. Shrink the elliptic deformation family so that its members lie in \(V\). Then

\[
p|_V:V\longrightarrow p(V)
\]

is biholomorphic. The compact embedded elliptic curves constructed upstairs therefore descend to compact embedded elliptic curves in \(X\), and their images cover an analytic open subset of \(p(V)\).

The foliation normal line pulls back under an étale map:

\[
N_{\widetilde{\mathcal F}}=p^*N_{\mathcal F}.
\]

Every upstairs curve lies in a neighborhood with a holomorphic first integral, so the conormal is trivial on the whole curve. Its degree against \(p^*N_{\mathcal F}\) is zero, and hence the descended elliptic curve \(F'\) satisfies

\[
N_{\mathcal F}\cdot F'=0.
\tag{12}
\]

When \(X\) is projective, these compact analytic curves are algebraic. Their open covering contradicts the defining very-general-point positivity of a nef line bundle with nef dimension three. Equivalently, a Hilbert component containing such an open covering gives a covering algebraic family of null curves. This proves the proposition.

## Global rational-pencil consequence

Retain the hypotheses and notation of [the rational strong-separatrix pencil](kupka-genus-one-pencil.md), including its everywhere-Kupka elliptic component and the nef normal bundle of maximal nef dimension. Suppose that its genus-one pencil

\[
f:T\longrightarrow\mathbf P^1
\]

is nonisotrivial.

After deleting the finitely many fibers supporting the conductor, exceptional locus, cofactor divisor, or singular fibers, [the nonisotrivial holonomy theorem](nonisotrivial-fiber-holonomy.md) gives trivial full foliation holonomy along every remaining fiber. Its required holomorphic triviality of the restricted normal line is supplied by the pencil adjunction calculation.

Choose a small disk around the distinguished value, containing no other excluded value. The distinguished fiber is exactly \(rC_s\). For \(r=1\), the ordinary-fiber theorem already applies to the embedded strong germ. For \(r>1\), the returning-branch argument in the pencil note proves that the global surface is smooth along \(C\); hence a neighborhood of \(C_s\) embeds in \(X\) and supplies (1). The cyclic-cover proposition applies.

Both cases produce covering elliptic null curves, contradicting \(n(N_{\mathcal F})=3\). Therefore

\[
\boxed{\text{A surviving rational strong-separatrix pencil is isotrivial.}}
\tag{13}
\]

The conclusion removes all smooth distinguished-fiber multiplicities from the nonisotrivial branch. It does not prove normal-bundle effectivity on \(X\), an Euler sign, or uniform Hodge boundedness. The remaining rational branch has finite elliptic monodromy, for which the argument forcing trivial full fiber holonomy is unavailable. Irrational ruled strong sections and exceptional non-Kupka points also remain separate cases.
