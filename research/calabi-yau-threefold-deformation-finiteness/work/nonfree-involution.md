# Nonfree generic involution and absolute orbit

## Result

The fixed-surface method extends beyond degree-two K3 polarizations. The key additional case is a ruled fixed surface: it supplies a rigid effective boundary, which closes the movable fan by a different argument.

Let \(X\) be a smooth projective strict Calabi–Yau threefold with \(\rho(X)=2\), and let

\[
f:X\longrightarrow\mathbb P^1
\]

be a fibration with connected fibers and smooth generic fiber a K3 surface. Put \(K=\mathbb C(\mathbb P^1)\).

**Theorem.** Suppose that the generic K3 surface \(X_K\) has an involution \(\theta\), defined over \(K\), which is non-symplectic and has nonempty geometric fixed locus. Then \(X\) is a Mori dream space. Its entire absolute movable fan has finitely many marked chambers, and its smooth projective birational orbit has finitely many isomorphism classes.

There is no condition on the singular fibers, and multiple fibers are allowed. No specified polarization degree, global double-cover presentation, or Cox-ring presentation is assumed.

**Genus-three consequence.** The theorem applies whenever the generic K3 has an ample degree-four line bundle over \(K\) whose complete linear system is a double cover of a quadric. This includes the full rank-two hyperelliptic genus-three K3-fibered class, beyond any fixed quadric-bundle or scroll presentation.

**Class-level consequence.** The full closure of the class in this theorem under arbitrary finite alternations of smooth deformation and smooth projective birational modification has finitely many smooth deformation classes and is bounded.

These are deductions here, not assertions quoted from a source. The geometric alternatives in the proof are:

* A ruled fixed surface is rigid and lies outside the closed movable cone. The other movable endpoint is then big, so local chamber finiteness applies.
* A nonruled fixed surface admits a finite sequence of ordinary directed flops. If its minimal model has Kodaira dimension zero or one, this reaches the opposite non-big nef endpoint. If it has Kodaira dimension two, the finite quotient becomes weak Fano.

## Fiber and numerical action

Write \(F=f^*(p)\), and choose any ample divisor \(A\) on \(X\). The classes \(F,A\) form a rational basis of \(N^1(X)\).

Every vertical prime divisor is numerically proportional to \(F\). Indeed, if \(D\equiv aF+bA\), then intersection with \(AF\), using a general fiber disjoint from \(D\), gives \(bA^2F=0\). Distinct components of one fiber cannot meet: their intersection with an ample divisor would be positive, whereas two classes proportional to \(F\) have zero intersection product. Connectedness therefore makes the support of every fiber irreducible.

Thus each scheme fiber is \(mS\), where \(S\) is a prime Cartier divisor and \(mS\sim F\). Riemann–Roch gives

\[
\chi(\mathcal O_S)=\frac{c_2S}{12}=\frac2m,
\]

so \(m\) is one or two. The proof below does not need to exclude the second possibility.

The generic involution gives a birational involution \(\iota\) of \(X\) over the base. Since \(X\) is a smooth minimal model, this map is small. It acts on \(N^1(X)\), and

\[
\iota^*F=F,\qquad \iota^*A\equiv aA+bF.
\]

On the generic fiber, \(\theta^*A_K\) is ample and has the same square as \(A_K\). Thus \(a>0\) and \(a^2=1\), giving \(a=1\). The relation \(\iota^2=1\) then gives \(b=0\).

Consequently \(\iota\) acts trivially on \(N^1(X)\). It takes an ample divisor to an ample divisor, and smallness identifies the corresponding section rings. Taking Proj shows that it is a regular automorphism.

This argument does not require a chosen generic polarization to be invariant. The rank-two total-space lattice forces the needed invariance.

## Fixed surface

The involution acts by \(-1\) on the holomorphic three-form: it fixes the base and is non-symplectic on the generic K3. Its fixed locus is smooth, by local linearization of a finite-order automorphism. It consists only of surfaces and isolated points. A fixed curve would have tangent eigenvalues \((1,-1,-1)\), incompatible with the action on the three-form.

The nonempty generic fixed locus is a curve, since a non-symplectic involution on a smooth K3 has no isolated fixed points. Its closure supplies at least one horizontal fixed surface.

There can be only one horizontal fixed surface. If \(R_1,R_2\) were distinct such surfaces, they would be disjoint components of the smooth fixed locus. On a general K3 fiber their divisor classes are positive multiples of \(A_F\), since \(N^1(X)\) is spanned by \(F,A\). Hence

\[
R_1R_2F>0,
\]

contradicting disjointness.

Let \(R\) be this unique smooth irreducible horizontal fixed surface. There is no vertical fixed surface either. Such a component would be a reduced fiber support \(S\), with \(mS\sim F\), but

\[
R S A=\frac1m RFA>0.
\]

It would meet \(R\), again contradicting disjointness of fixed components. This argument works even for a multiple fiber.

Thus the fixed locus is \(R\) together with finitely many isolated points. Moreover \(R_F\) is numerically a positive multiple of \(A_F\), so it is ample on the generic K3. It is geometrically connected, because an ample effective divisor on a K3 is connected, and is therefore a single smooth curve.

There is a useful interpretation of this restriction. The generic quotient

\[
X_K/\langle\theta\rangle
\]

is smooth after geometric base change: the local quotient near a fixed curve is a smooth reflection quotient. The ramification formula and ampleness of \(R_K\) make its anticanonical divisor ample. Thus the generic quotient is a del Pezzo surface, although its global threefold model need not initially be weak Fano.

The proof from this point uses the Kodaira dimension of the smooth surface \(R\). No singular-fiber classification or fixed-point count is required.

## Ruled case

Suppose \(\kappa(R)=-\infty\). Adjunction gives

\[
\mathcal O_R(R)\cong K_R.
\]

For every positive integer \(m\), the exact sequence

\[
0\longrightarrow\mathcal O_X((m-1)R)
\longrightarrow\mathcal O_X(mR)
\longrightarrow\mathcal O_R(mK_R)
\longrightarrow0
\]

and \(H^0(R,mK_R)=0\) imply

\[
h^0(X,mR)=1.
\tag{1}
\]

In particular \(R\) is non-big. The fiber \(F\) is also effective and non-big, and \(R,F\) are independent. In rank two these are the two boundary rays of the pseudo-effective cone:

\[
\overline{\operatorname{Eff}}(X)=\langle F,R\rangle.
\tag{2}
\]

The ray of \(R\) does not belong to the closed movable cone. If it did, its effective class would lie in \(M^e(X)\). [Kawamata, Theorem 2.3](https://arxiv.org/html/alg-geom/9701006#S2) would provide finitely many \(R\)-flops making its transform \(R'\) nef on a terminal \(\mathbb Q\)-factorial minimal model. Smallness preserves all spaces of sections, so \(\kappa(R')=0\). Applying threefold log abundance to the klt pair \((X',\epsilon R')\) makes \(R'\) semiample. A semiample divisor of Kodaira dimension zero has a linearly trivial positive multiple, contradicting that \(R'\) is a nonzero effective divisor.

The fiber ray \(F\) is a boundary of the nef and movable cones. By (2), the other movable boundary lies strictly inside the big cone, since the \(R\)-ray is outside the closed movable cone.

Now use [Kawamata, Theorem 2.6](https://arxiv.org/html/alg-geom/9701006#S2): marked nef chambers are locally finite inside the big cone. To make the compactness step explicit, choose an ample ray \(A_0\) in the original nef chamber. The closed angular interval from \(A_0\) to the other movable boundary lies entirely inside the big cone and therefore meets only finitely many marked nef chambers. The remaining interval from \(F\) to \(A_0\) lies in the original nef chamber. This accounts for the whole movable cone.

Its non-fiber boundary and all internal walls are rational: nef cones are locally rational polyhedral in the big cone by [Kawamata, Theorem 1.9](https://arxiv.org/html/alg-geom/9701006#S1). Their nef big generators are semiample by basepoint freeness. The remaining boundary \(F\) is already semiample. Thus the finite chamber decomposition satisfies the Mori dream criterion.

This case supplies the additional argument absent from the previous ramification computation: ruledness of the fixed surface is compatible with absolute finiteness.

## Nonruled reduction

Suppose now \(\kappa(R)\geq0\). If \(R\) is not nef, take a negative extremal contraction for \((X,\epsilon R)\), with \(0<\epsilon\ll1\).

All its contracted curves lie in \(R\), since an effective Cartier divisor has nonnegative intersection with every curve outside it. The contraction is not fiber type, because these curves do not cover \(X\). It is not divisorial: its exceptional divisor would be \(R\), covered by \(K_R\)-negative rational curves, contradicting \(\kappa(R)\geq0\). Thus it is small.

Every contracted curve \(C\subset R\) is a \((-1)\)-curve. Indeed \(K_R\) is pseudo-effective; if \(C^2\geq0\), the irreducible curve \(C\) is nef and would have \(K_RC\geq0\). Therefore \(C^2<0\), and adjunction together with \(K_RC<0\) gives \(C^2=K_RC=-1\) and \(C\cong\mathbb P^1\). The contracted curves are disjoint, by the negative-definite intersection matrix of a surface birational contraction.

Their normal sequences are

\[
0\longrightarrow\mathcal O_{\mathbb P^1}(-1)
\longrightarrow N_{C/X}
\longrightarrow\mathcal O_{\mathbb P^1}(-1)
\longrightarrow0,
\]

which split. The projective ordinary flop is smooth and transforms \(R\) into its smooth surface blowdown.

Repeating gives a finite sequence

\[
X\dashrightarrow X'
\]

on which \(R'\) is nef: each step decreases \(b_2(R)\). The surface \(R'\) is its minimal surface model, because \(K_{R'}=R'|_{R'}\) is nef.

The involution stays regular on each model. Its action on the identified numerical divisor space remains the identity, so the induced small birational involution again preserves an ample class. The only divisorial fixed locus is the strict transform of \(R\).

This reduction controls ordinary smooth flops directly. It does not assume that the original fibration remains a morphism along the sequence.

## Non-big endpoint

If \(\kappa(R)=0\) or \(1\), then

\[
(R')^3=K_{R'}^2=0.
\]

Thus \(R'\) is nef and non-big, and it is semiample by threefold log abundance. The corresponding class \(R\) on the original model is also non-big, because a small modification preserves its section ring.

Once more the two independent effective non-big classes \(F,R\) span the pseudo-effective cone. The initial nef chamber has boundary \(F\), and the terminal nef chamber has the opposite boundary \(R\). The finite sequence just constructed crosses adjacent rank-two chambers. Their angular intervals therefore cover the entire interval between these two outer boundaries; no additional chamber can lie outside them.

Every internal wall is nef and big, hence rational and semiample. The two outer generators are \(F\) and the semiample transform \(R'\). This gives a finite movable chamber decomposition and the Mori dream property.

There may be several chambers in this case. The argument does not assert, as in the more restrictive degree-two numerical case, that the fixed surface was already nef on the starting model.

## Big quotient

If \(\kappa(R)=2\), the nef transform satisfies

\[
(R')^3=K_{R'}^2>0,
\]

so \(R'\) is big. Form the finite quotient

\[
\pi:X'\longrightarrow Y'=X'/\langle\iota\rangle.
\]

It is projective and \(\mathbb Q\)-factorial. Its only possible singularities are \(\frac12(1,1,1)\) at isolated fixed points; along the fixed surface it is smooth. Hence it is klt.

Since the involution acts trivially on \(N^1(X')\), the identity

\[
\pi^*\pi_*D=D+\iota_*D\equiv2D
\]

makes pullback an isomorphism of numerical divisor spaces. In particular \(\rho(Y')=2\).

The ramification formula gives

\[
-\pi^*K_{Y'}=R'.
\]

Thus \(Y'\) is weak Fano, hence of Fano type and a Mori dream space by [BCHM, Corollary 1.3.1 in v2](https://arxiv.org/html/math/0610203v2#S1.SS3). The equal-Picard-number finite-cover criterion of [finite-cover.md](finite-cover.md#finite-cover-criterion), derived from [Okawa, Theorem 3.1](https://arxiv.org/html/1104.1326), then makes \(X'\) a Mori dream space.

Small modifications preserve the Cox ring, so \(X\) is a Mori dream space. This completes all possible Kodaira dimensions of \(R\), and proves the theorem.

## Genus-three application

Let \(H_K\) be an ample degree-four polarization on the generic K3 and suppose its complete linear system is hyperelliptic, meaning that it defines a degree-two morphism onto its image. The degree-four description is a double cover of a normal quadric \(Q\subset\mathbb P^3\); see [Ascher–DeVleming–Liu, §3.1](https://arxiv.org/html/2006.06816v2#S3.SS1). Its deck involution is defined over \(K\).

In the present smooth ample setting, the geometric quadric is smooth. The morphism is finite because \(H_K\) is ample, so \(Q\) is the quotient by its deck involution. That involution is non-symplectic, since the quotient is rational; its fixed locus on the smooth K3 consists of smooth curves. Its local quotient is therefore smooth. This excludes a quadric cone. Cone models allowed in the cited description occur with a singular polarized K3 model, or a merely nef polarization on its resolution.

After geometric base change,

\[
Q\cong\mathbb P^1\times\mathbb P^1,\qquad
B\in|\mathcal O_Q(4,4)|,\qquad
H_K=\pi^*\mathcal O_Q(1,1).
\]

The branch is smooth and connected, and the ramification curve has class \(2H_K\) and genus nine. Thus the involution has nonempty fixed locus, and the theorem applies.

No splitting of the two quadric rulings over \(K\) is required. More significantly, the quadric need not spread to a smooth quadric bundle and the double cover need not extend to a prescribed weighted complete intersection. The theorem uses the regular involution on the original smooth total space.

The same criterion applies to generic K3 double covers of other del Pezzo surfaces whenever their deck involution is defined over the generic field. It is not restricted to hyperelliptic polarizations.

## Full class closure

Let \(\mathcal I_2\) be the class in the theorem. It consists of actual fibered rank-two strict Calabi–Yau threefolds, so it is bounded by [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8), as applied in [rank-two-fibration.md](rank-two-fibration.md#finite-seed-reduction). Choose finitely many actual representatives

\[
X_1,\ldots,X_s\in\mathcal I_2
\]

of the smooth deformation classes meeting this source class.

Each \(X_i\) has a finite absolute smooth birational orbit by the theorem. Using the commutation of birational and deformation saturation from [rank-two-closure.md](rank-two-closure.md),

\[
\mathcal C(\mathcal I_2)
=\bigcup_{i=1}^s D(B(X_i)).
\]

The right side contains only finitely many deformation classes. The unit-level boundedness theorem for each strict Calabi–Yau deformation class, [quotient-cone-action.md, Theorem A](quotient-cone-action.md#result), then bounds the whole closure. This final boundedness upgrade is a deduction already established in that note, not a theorem attributed to the finite-cover source.

Members of the closure need not retain the fibration or the involution. Neither simple connectedness nor a uniform chamber-count estimate is needed for this class-level conclusion.

## Scope

The generic involution must be defined over \(K=\mathbb C(\mathbb P^1)\). An involution appearing only after a field extension is not enough for the regularity argument on the original \(X\).

Nonempty generic fixed locus is also essential to this proof. A fixed-point-free Enriques involution has no horizontal fixed surface; any vertical ramification class is proportional to \(F\) and does not supply the second boundary used here. A symplectic generic involution fixes points instead of curves and likewise does not give this surface argument.

The theorem allows double fibers and does not infer simple connectedness. In the degree-four case, the elementary multiple-fiber Riemann–Roch values are \(2/m\) and \(4/m\), which do not exclude \(m=2\). The coprimality argument of [degree-two-orbit.md](degree-two-orbit.md#integral-fiber) is special to degree two.

For general polarized K3 fibrations whose generic fiber has no such involution, the possible irrational non-big movable endpoint remains outside this argument. The new result closes the full nonfree non-symplectic involution class, including the generic double-quadric class, with arbitrary singular and multiple fibers.
