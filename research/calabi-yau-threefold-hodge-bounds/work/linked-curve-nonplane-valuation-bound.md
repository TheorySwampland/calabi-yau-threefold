# Linked curve nonplane valuation bound

## Status

This note proves the deep nonplane valuation bound at every finite rank-six vertex in the accepted spinor-linkage setting, with no restriction on the number of generators of either reflexive hull. The proof uses the finite intersection of the linked curves and the fact that both ruling families cut a nonplane surface in the Grassmannian. General pulled-back spinor sections have horizontal zero curves at those intersection points, so the argument applies to strict transforms of the actual Serre curves.

For every nonplane Rees valuation, the conclusion is

\[
\boxed{\frac{v(I)}{v(\mathfrak n)}\le2m,}
\tag{1}
\]

where \(m\) is the compatible local curve-intersection length. The resulting total nonplane charge is at most \(91\,125\) under the accepted global budget \(\sum m_p\le22\). Thus the finite rank-six vertex case has the qualitative degree bound \(C(48,91\,125)\). Positive-dimensional vertex schemes and obtaining a suitable rank-six quadric remain separate questions.

These are new deductions pending independent mathematical review. The inputs are the [arbitrary finite-vertex spinor linkage theorem](arbitrary-finite-vertex-spinor-linkage-bound.md), [strict truncation theorem](artinian-linkage-nonplane-truncation.md#strict-truncation-theorem), [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md), and [finite-center numerical envelope](finite-center-numerical-envelope-bound.md). No classification of reflexive modules or associated graded ring is used.

## Local setting

Let \((R,\mathfrak n)\) be the local ring of a smooth complex threefold at a closed point \(p\). Let six elements \(p_{ij}\) generate an \(\mathfrak n\)-primary ideal \(I\) and satisfy the Plücker relation. They give a morphism

\[
\phi:\operatorname{Spec}R\setminus\{p\}\longrightarrow
Q^4=\operatorname{Gr}(2,V),\qquad V=\mathbb C^4.
\tag{2}
\]

Assume the general compatible spinor sections are in the accepted linkage setting. Their Cohen–Macaulay curve closures \(C,D\) satisfy

\[
J=I_C\cap I_D=(a,b)\subset I,
\qquad K=I_C+I_D,
\qquad \ell_R R/K=m.
\tag{3}
\]

The integer \(m=(e(I)-N)/2\) is independent of the compatible pair on its nonempty open set of general choices. In particular,

\[
\mathfrak n^m\subset K.
\tag{4}
\]

If \(m=0\), the accepted complete-intersection criterion says that every Rees image is a plane. Hence only \(m>0\) needs to be considered.

Let \(v=v_F\) be a Rees valuation of \(I\), normalized to have value group \(\mathbb Z\). Put

\[
q=v(I),\qquad b=v(\mathfrak n)>0.
\tag{5}
\]

Take a smooth resolution \(\pi:Y\to\operatorname{Spec}R\) of the normalized blow-up of \(I\), isomorphic away from \(p\). It carries the resolved morphism \(f:Y\to Q^4\). Write \(F\) also for the strict transform of the prime divisor defining \(v\), and put \(S=f(F)\) with its reduced structure. A Rees divisor has two-dimensional image in the projective generator space: normalization is finite over the ordinary blow-up, whose exceptional fiber embeds in that space. Thus \(S\) is an integral surface and \(F\to S\) is generically finite.

## Intersection with both ruling families

**Lemma.** An integral surface \(S\subset\operatorname{Gr}(2,4)\) that is not a plane meets a general plane of each ruling family in a nonempty finite set. The intersections may be chosen transverse in the smooth locus of \(S\), and they avoid any prescribed proper closed subset of dimension at most one.

**Proof.** Regard a point of \(\operatorname{Gr}(2,V)\) as a line in \(\mathbb P(V)\). For \(x\in\mathbb P(V)\), the plane

\[
\Sigma_x=\{U:x\in\mathbb P(U)\}
\tag{6}
\]

is one ruling family. Consider the incidence variety

\[
\mathcal T=\{(U,x):U\in S,\ x\in\mathbb P(U)\}.
\tag{7}
\]

It is a projective-line bundle over \(S\), so it is integral of dimension three. If the projection \(\mathcal T\to\mathbb P(V)\) is dominant, its general fiber is nonempty and finite, giving the first assertion for this ruling.

If it is not dominant, the lines represented by \(S\) sweep an integral surface \(Z\subset\mathbb P^3\). Their union cannot have dimension at most one, since an irreducible curve cannot contain a two-dimensional family of distinct projective lines. Through a general smooth point \(x\in Z\) there is at least a one-dimensional family of these lines. Every such line lies in the projective tangent plane \(T_xZ\). Infinitely many distinct lines through one point of a plane are dense in that plane, so the closed surface \(Z\) contains \(T_xZ\) and therefore equals that plane. It follows that \(S\) is the full plane parametrizing lines in \(Z\), contrary to the hypothesis.

The dominant incidence map is generically separable over \(\mathbb C\). After removing proper closed subsets, it is finite étale. The resulting general fiber lies in the smooth locus and expresses transverse intersection with \(\Sigma_x\). A fixed curve in \(S\) has incidence variety of dimension at most two, so a general \(x\in\mathbb P^3\) avoids all its represented lines. This also proves the asserted avoidance.

Apply the same argument in the dual projective space. The other ruling consists of planes

\[
\Sigma_H=\{U:\mathbb P(U)\subset H\},
\qquad H\subset\mathbb P(V)\text{ a hyperplane},
\tag{8}
\]

and has the same properties. \(\square\)

The two planes are compatible when \(x\in H\). These pairs form the integral flag variety \(\operatorname{Fl}(1,3;V)\), whose projections onto both parameter spaces are dominant. Therefore all the lemma's open conditions for both planes can be imposed simultaneously, together with the accepted open conditions for linkage in (3). Their common line may also be chosen to avoid \(S\).

## Horizontal zero curve

**Lemma.** Suppose \(S=f(F)\) is not a plane. Given any dense open subset \(U\subset F\) on which \(Y,F\) are smooth, \(F\to S\) is étale over the smooth locus, and no other exceptional divisor occurs, a general compatible pair of Serre curves has strict transforms \(\widetilde C,\widetilde D\) meeting \(F\) in nonempty finite sets contained in \(U\). At each such point its strict transform is smooth and transverse to \(F\).

**Proof.** The omitted locus \(F\setminus U\) has dimension at most one, so its image in \(S\) does too. Choose the compatible ruling planes by the preceding lemma to meet \(S\) transversely and avoid this image. The inverse images on \(F\) are then nonempty reduced finite sets in \(U\).

The two globally generated rank-two spinor bundles on \(Q^4\) have canonical sections whose zero schemes are the two ruling planes. Pull them back to \(Y\). Outside the exceptional locus their section-zero schemes are exactly the inverse images used to define \(C,D\). It remains to verify that the zeros just found on \(F\) belong to those strict transforms.

Let \(z\in U\) be one such zero, let \(t=0\) define \(F\) locally, and write the pulled-back section as \((g_1,g_2)\) in a local bundle frame. Transversality of the restricted section on the smooth surface \(F\) means that \(g_1,g_2\) restrict to a regular system of parameters on \(F\) at \(z\). Consequently

\[
(t,g_1,g_2)
\tag{9}
\]

is a regular system of parameters on \(Y\) at \(z\). The zero scheme \(V(g_1,g_2)\) is therefore a smooth curve transverse to \(F\). In particular it is not contained in the exceptional locus. Away from \(F\), a neighborhood of this point maps isomorphically to the punctured local threefold, where the curve is the original section-zero curve. Its closure is the strict transform of \(C\) or \(D\), as required. \(\square\)

This local parameter argument is essential. A zero of a pulled-back section on an exceptional divisor, without transversality, would not by itself establish the presence of a strict Serre branch.

## Valuative contact

**Lemma.** Let \(C,D\) be curve germs satisfying \(\mathfrak n^\lambda\subset I_C+I_D\) for a positive integer \(\lambda\). Choose \(\tau\in\mathfrak n\) with \(v(\tau)=b\). Suppose the strict transform of \(C\) meets \(F\) at a smooth point where a local equation \(t\) for \(F\) satisfies

\[
\tau=t^b u,\qquad u\text{ a unit}.
\tag{10}
\]

Then \(v(I_D)\le\lambda b\). If the strict transform of \(D\) also meets this open set, then

\[
\boxed{\max\{v(I_C),v(I_D)\}\le\lambda b.}
\tag{11}
\]

**Proof.** Write

\[
\tau^\lambda=c+d,\qquad c\in I_C,\quad d\in I_D.
\tag{12}
\]

Suppose \(v(I_D)>\lambda b\). Near the specified point, the regular pullback of \(d\) is divisible by \(t^{\lambda b+1}\). Equation (12) makes \(c/t^{\lambda b}\) regular there, with nonzero residue \(u^\lambda\) on \(F\).

On the other hand, \(c\) vanishes on the strict transform of \(C\). On its dense part away from \(F\), division by \(t^{\lambda b}\) preserves this vanishing. The regular quotient therefore also vanishes at the intersection point on \(F\), contradicting its nonzero residue. This proves the first assertion; interchange \(C,D\) for the second. \(\square\)

Divisibility by the indicated power of \(t\) follows from the valuation order because \(Y\) is regular and \(t\) defines the prime divisor \(F\) locally. No identification of the Serre ideal with entries of a module presentation is involved.

## Universal valuation theorem

**Theorem.** In the local setting (2)–(5), every Rees valuation whose exceptional image is not a plane satisfies (1). More precisely, for a compatible general pair whose two strict transforms meet the good open set of \(F\), let \(\lambda\) be the Loewy length of \(R/(I_C+I_D)\). Then

\[
v(I)\le v(I_C)+v(I_D)\le2\lambda b\le2mb.
\tag{13}
\]

**Proof.** Fix \(\tau\in\mathfrak n\) of valuation \(b\). On a dense open subset of \(F\), the regular leading coefficient \(\tau/t^b\) is nonzero. Shrink that open set to avoid the other exceptional divisors and the singular and ramification loci relevant to \(F\to S\). The horizontal-zero-curve lemma supplies a compatible pair, still in the general open set (3), whose two strict transforms meet this set.

The Loewy-length inclusion \(\mathfrak n^\lambda\subset I_C+I_D\) and the valuative-contact lemma give the second inequality of (13). The first follows simply from

\[
I_CI_D\subset I_C\cap I_D=J\subset I:
\tag{14}
\]

the minimum valuation of a product is \(v(I_C)+v(I_D)\). Finally \(\lambda\le\ell R/(I_C+I_D)=m\). This proves (13) and (1). \(\square\)

The compatible pair may depend on the selected valuation. Its intersection length remains the same \(m\) by the accepted linkage identity. There are no assumptions on initial forms, either hull's generator count, or the normality of \(S\). Only dense smooth opens are used.

There is also a sharper consequence for the [free-hull presentation](free-spinor-nonplane-valuation-bound.md#local-presentation). There the residual curve has

\[
I_D=I_2(g,h,k)\subset I.
\tag{15}
\]

The same contact lemma gives

\[
\boxed{\frac{v(I)}{v(\mathfrak n)}\le\lambda\le m
\quad\text{if one spinor hull is free and the image is nonplane}.}
\tag{16}
\]

Indeed, \(v(I)\le v(I_D)\le\lambda b\). The weighted free-hull family already recorded in that note has \(v(I)/v(\mathfrak n)=m=n+1\), so the coefficient one in the bound by \(m\) is attained. This improvement is not needed for the universal conclusion.

## Sharpness

The coefficient two in the unrestricted bound is attained. Over \(R=\mathbb C[x,y,z]_{(x,y,z)}\), take the Plücker tuple

\[
(a,b,c,d,e,f)=(x,yz,y^2,z^2,yz,0),
\qquad af-be+cd=0.
\]

Its ideal is \(I=(x,(y,z)^2)\). The compatible reduced union \((a,b)=(x,yz)\) has curve ideals \(I_C=(x,y)\), \(I_D=(x,z)\), and intersection length one. The two alternating-kernel modules are each isomorphic to \(\operatorname{Syz}_R(x,y,z)\): the equations for the first kernel reduce to \(-xt+zC+yD=0\) after writing its first two coordinates as \((zt,-yt)\), and the complementary kernel reduces to \(zA-yB+xt=0\) after writing its last two coordinates as \((zt,yt)\). Their extension defects both have length one. The parameter ideal \((x,y^2,z^2)\) is a reduction of \(I\) and has colength four, so the linkage identity also gives the general-pair value \(m=(4-2)/2=1\).

On the blow-up chart for the generator \(y^2\), set

\[
u=x/y^2,\qquad w=z/y.
\]

This chart is regular with coordinates \((y,u,w)\), and its exceptional divisor is \(y=0\). It therefore gives a Rees valuation with weights \((2,1,1)\), so \(v(I)=2\) and \(v(\mathfrak n)=1\). Its image has coordinates

\[
[u:w:1:w^2:w:0].
\]

The closure is the quadric cone defined in its spanning \(\mathbb P^3\) by \(b=e\), \(f=0\), and \(cd=b^2\); it is not a plane. Thus \(v(I)/v(\mathfrak n)=2=2m\). Both hulls are nonfree, as their displayed Koszul syzygy modules show. This is a local sharpness example, with no assertion of a global Calabi–Yau realization.

## Charge and global consequence

For a Rees prime \(F\) with image \(S_F\), its Samuel charge is

\[
\operatorname{ch}_I(F)
=v_F(I)[\mathbb C(F):\mathbb C(S_F)]\deg S_F.
\tag{17}
\]

Set \(s=2m+1\). The strict inequality \(v(I)<s\,v(\mathfrak n)\) follows from (1) for every nonplane Rees divisor. By strict truncation all such divisors, their images, and their charges persist for \(I+\mathfrak n^s\). Hence

\[
\boxed{\mu_{\mathrm{np}}(I)
\le e(I+\mathfrak n^{2m+1},R)
\le(2m+1)^3.}
\tag{18}
\]

Return to a smooth strict Calabi–Yau threefold with primitive very ample \(H\), \(\operatorname{Pic}(X)=\mathbb Z[H]\), and \(c_2(X)H\ge2H^3\), whose embedding lies on a rank-six quadric with finite vertex scheme. The accepted linkage and projection results give

\[
4\le L^3\le48,\qquad \sum_p m_p\le22.
\tag{19}
\]

Complete-intersection vertices have no nonplane charge. For positive integers \(a,b\),

\[
(2(a+b)+1)^3-(2a+1)^3-(2b+1)^3
=24ab(a+b)+24ab-1>0.
\tag{20}
\]

Summing (18) and using (19) therefore gives

\[
\boxed{\sum_p\mu_{\mathrm{np}}(I_p)\le45^3=91\,125.}
\tag{21}
\]

The numerical envelope now applies to every finite vertex ideal in this setting:

\[
\boxed{H^3\le C(48,91\,125),\qquad
h^{1,1}(X)+h^{2,1}(X)\le38C(48,91\,125).}
\tag{22}
\]

The constant \(91\,125\) bounds the exceptional nonplane charge; it is not itself the degree bound. If every non-complete-intersection vertex has a free hull, (16) instead permits the bound \((m_p+1)^3\) at each point, and its superadditivity yields total charge at most \(23^3=12\,167\).

The conclusion does not bound planar Samuel charge, which can be unbounded at fixed linked intersection length. It closes the local nonplane-charge gap for finite rank-six vertices. It does not supply a rank-six quadric for an arbitrary polarized Calabi–Yau threefold, or handle a positive-dimensional vertex base.

## Provenance

The new argument is geometric and local: the incidence lemma establishes that both ruling families cut a nonplane surface; the local parameter calculation establishes horizontal strict Serre branches; the contact lemma applies the finite intersection's nilpotence relation to those branches. The valuation and charge bounds then follow from ideal-product containment and the accepted strict truncation theorem. No computer-algebra calculation is required.

A parallel intrinsic derivation is recorded in [Two-kernel nonplane valuation bound](two-kernel-nonplane-valuation-bound.md). It uses embedded reflexive kernels and finite homogeneous factors; the geometric argument here does not depend on its module identities.
