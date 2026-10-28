# Conductor and residual correction in the tangent argument

Date: 2026-10-28. Status: new deduction at the retained actual ideal-kernel scope, awaiting independent review. The support surface is integral, but need not be normal or smooth. This note does not use bounds for arbitrary type-III contractions.

## Result

Retain the actual bounded parameter pair \((Y,H)\), the class \(\gamma\) of the ordinary transposed curves, and

\[
d=H\gamma\le K,\qquad 1\le b\le49.
\tag{C1}
\]

At a noncommon nonflat source point, suppose the full divisorial fiber \(S\) is integral. Write its actual point sheaf as

\[
0\longrightarrow T\longrightarrow M_x\longrightarrow Q\longrightarrow0,
\qquad
Q=I_C(-S),\qquad
T=i_*\mathcal O_S(-A)
=i_*(\omega_S\otimes\lambda^{-1}),
\tag{C2}
\]

where \(i:S\hookrightarrow Y\), \(\lambda\) is the nef line from the nodal family, and \(A\) is the effective Cartier curve cut by a nonzero first-order tangent section. Its existence is an explicit hypothesis here. Set

\[
B=\mathcal O_S(A),\qquad
b_A=-\chi(\mathcal O_A),\qquad
\mathcal R=I_C\otimes\mathcal O_S.
\tag{C3}
\]

The [actual excess-fiber calculation](source-excess-fiber.md) gives

\[
0\le b_A\le b,\qquad
HA+HC=d,\qquad
[\gamma]=[A]+[C],\qquad
\lambda A=2b_A.
\tag{C4}
\]

Three conclusions retain the singular and residual terms.

* For arbitrary residual \(C\), including components contained in \(S\), actual simplicity and the extension-space bound give
  \[
  h^2(S,\mathcal R\otimes B)=0,\qquad
  r:=h^1(S,\mathcal R\otimes B)\in\{1,2\}.
  \tag{C5}
  \]
  If \(s_{\mathcal R}=h^0(S,\mathcal R\otimes B)\), then
  \[
  \boxed{\chi(\mathcal O_S)
  =b_A+S C+s_{\mathcal R}-r-A^2.}
  \tag{C6}
  \]
* If \(C\) has no component in \(S\), its intersection length \(\ell=SC\) is uniformly bounded in the remaining pencil case: \(\ell\le K+2\), improved to \(\ell\le K+1\) when the actual tangent space has dimension at least two.
* Suppose \(C\ne\varnothing\), its intersection with \(S\) is proper, and \(b_A>0\). Then every support with \(A^2\le0\) is movable. The square-zero branch satisfies
  \[
  \boxed{H^2S\le18K^2(2b+K+1).}
  \tag{C7}
  \]
  The positive-square branch satisfies \(H^2S\le K^2\). An unbounded sequence in this stated sector must therefore have movable \(S\) and \(A^2\to-\infty\); residual intersection length and nonnormality do not create an additional unbounded term in its degree formula.

The exact normalization correction is recorded below. In particular, replacing \(S\) by a ruled resolution does not justify asserting \(p_g(S)=0\).

## The full residual Ext group

An integral Cartier divisor in smooth \(Y\) is a Gorenstein surface, with \(\omega_S=\mathcal O_S(S)\). Smoothness is unnecessary for its Serre duality. The relevant general statements are [Stacks, Lemma 48.27.5][serre] and [the Cartier-divisor duality formula, Lemma 48.14.2][cartier].

Because \(I_C\) is torsion-free and the local equation of \(S\) is nonzero in the integral \(Y\), multiplication by that equation is injective on \(I_C\). Consequently

\[
Li^*I_C=I_C\otimes\mathcal O_S=\mathcal R
\tag{C8}
\]

in degree zero, even when \(C\) has a component contained in \(S\). Cartier duality gives

\[
i^!Q=(Li^*Q)\otimes\mathcal O_S(S)[-1]
=\mathcal R[-1].
\tag{C9}
\]

Therefore

\[
R\operatorname{Hom}_Y(T,Q)
=R\Gamma(S,\mathcal R\otimes B)[-1].
\tag{C10}
\]

Serre duality on the smooth Calabi–Yau threefold \(Y\) now gives, for all \(j\),

\[
\boxed{\operatorname{Ext}^j_Y(Q,T)
\simeq H^{2-j}(S,\mathcal R\otimes B)^*.}
\tag{C11}
\]

This computes the complete Ext group; no local contribution at \(C\cap S\) has been omitted.

Actual simplicity forces \(\operatorname{Hom}(Q,T)=0\), since any such map gives a square-zero endomorphism of \(M_x\). The extension is nonsplit. Moreover \(T\) and \(Q\) are simple: \(S\) is integral projective, while endomorphisms of the rank-one torsion-free \(Q\) extend to endomorphisms of its line-bundle double dual. The [actual extension-family argument](source-pencil-completion.md#the-extension-space-lies-inside-the-actual-nonflat-locus) consequently applies with \(C\) fixed. A neighborhood of the given class in \(\mathbf P\operatorname{Ext}^1(Q,T)\) maps quasi-finitely into the at-most-one-dimensional nonflat locus. Hence

\[
1\le\dim\operatorname{Ext}^1_Y(Q,T)\le2.
\tag{C12}
\]

Equations (C11)–(C12) prove (C5). The number \(s_{\mathcal R}\) is a cohomology dimension of the full restricted ideal. It is not identified here with the dimension of the actual tangent image.

## The Euler correction includes contained residual components

Let \(D=C\cap S\), allowed to be one-dimensional, and let

\[
\mathcal K=\operatorname{Tor}^Y_1(\mathcal O_C,\mathcal O_S)
=\ker\bigl(\mathcal O_C(-S)\longrightarrow\mathcal O_C\bigr).
\tag{C13}
\]

Restricting \(0\to I_C\to\mathcal O_Y\to\mathcal O_C\to0\) gives

\[
0\longrightarrow\mathcal K\longrightarrow\mathcal R
\longrightarrow I_{D/S}\longrightarrow0.
\tag{C14}
\]

The multiplication sequence on \(C\) gives

\[
0\to\mathcal K\to\mathcal O_C(-S)
\to\mathcal O_C\to\mathcal O_D\to0.
\tag{C15}
\]

Its one-dimensional cycle identity is \([\mathcal K]_1=[\mathcal O_D]_1\), and curve Riemann–Roch gives

\[
\chi(\mathcal K)-\chi(\mathcal O_D)=-SC.
\tag{C16}
\]

For a coherent sheaf of dimension at most one, twisting by a line bundle changes its Euler characteristic by the intersection of that line with the one-dimensional cycle. The equal cycles in (C16) therefore imply

\[
\chi(\mathcal K\otimes B)-\chi(\mathcal O_D\otimes B)=-SC.
\]

Using (C14),

\[
\boxed{\chi(S,\mathcal R\otimes B)=\chi(S,B)-SC.}
\tag{C17}
\]

This is the cohomological version of the colon-sheaf correction in the actual flat-limit calculation. It remains valid when \(SC<0\).

The effective Cartier sequence

\[
0\longrightarrow\mathcal O_S\longrightarrow B
\longrightarrow\mathcal O_A(A)\longrightarrow0
\]

and curve Riemann–Roch give

\[
\chi(S,B)=\chi(\mathcal O_S)+A^2-b_A.
\tag{C18}
\]

Combining (C5), (C17), and (C18) proves (C6). In the residual-free case this reduces to

\[
\chi(\mathcal O_S)
=b+h^0(S,B)-r-A^2,
\qquad
h^2(S,B)=0,\quad h^1(S,B)=r\le2.
\tag{C19}
\]

Thus all these residual-free cohomology formulas remain valid for singular integral \(S\).

The pairing with the ordinary curve class is

\[
\boxed{S\gamma=K_SA+SC=2b_A-A^2+SC.}
\tag{C20}
\]

Since the actual Euler identity is \(b=b_A+SC-\chi(\mathcal O_C)\), an equivalent expression is

\[
S\gamma=2b-A^2-SC+2\chi(\mathcal O_C).
\tag{C21}
\]

The simpler formula \(S\gamma=2b-A^2\) is specific to \(C=\varnothing\); retaining it for a nonempty residual curve would lose the correction being studied.

## A proper residual intersection has bounded length

Assume now that no component of \(C\) lies in \(S\). Then \(D=Z\) is zero-dimensional of length \(\ell=SC\ge0\), \(\mathcal K=0\), and

\[
\mathcal R=I_{Z/S},\qquad
r=h^1(S,I_Z\otimes B)\le2.
\tag{C22}
\]

Put

\[
s=h^0(S,B),\qquad
s_Z=h^0(S,I_Z\otimes B).
\]

Every actual directional section lies in \(H^0(S,I_Z\otimes B)\): locally it is \(a\beta-b\alpha\), where \((a,b)\) is the residual ideal. In particular \(s_Z\ge1\).

If the rational map of the complete \(|B|\) has two-dimensional image, resolve its base ideal and apply Hodge index to its free moving part. Exactly as in the [nonpencil argument](source-point-object.md#a-surface-degree-bound-outside-the-pencil-case),

\[
H^2S\le(HA)^2\le K^2.
\tag{C23}
\]

Thus consider complete image dimension at most one. If \(s=1\), the bound \(s\le K+1\) is immediate. Otherwise resolve \(S\) and this linear system, and factor its curve image through a smooth curve \(f:\widetilde S\to B_0\) with connected fibers. Its free moving divisor is \(f^*L_0\), where \(m=\deg L_0>0\). The original section space embeds in \(H^0(B_0,L_0)\), even if normalization introduces additional sections not descending to \(S\). With \(H'\) the pullback of \(H|_S\) and \(F_0\) a general fiber,

\[
m\le mH'F_0=H'f^*L_0\le HA\le K.
\]

Here \(H'F_0\) is a positive integer: a general fiber cannot be exceptional over \(S\). The elementary curve bound gives

\[
s\le h^0(B_0,L_0)\le m+1\le K+1.
\tag{C24}
\]

The evaluation sequence on \(Z\) now gives

\[
\ell-(s-s_Z)
\le h^1(S,I_Z\otimes B)=r.
\]

Consequently

\[
\boxed{\ell\le r+s-s_Z\le K+2.}
\tag{C25}
\]

If \(s_Z\ge2\), the last bound improves to \(K+1\). It uses the actual two-dimensional extension budget, not a Bézout estimate involving the as-yet-unbounded degree of \(S\).

In this proper-intersection case, (C6) is

\[
\chi(\mathcal O_S)=b_A+\ell+s_Z-r-A^2.
\tag{C26}
\]

It also gives \(h^2(S,B)=0\), since a finite subscheme does not affect second cohomology.

## Positive curve charge forces a nonconstant actual tangent system

Continue to assume proper residual intersection, and suppose \(b_A>0\). If the actual directional space had dimension one, its full Cartier divisor \(A\) would be fixed. Away from the finite \(Z\), the conormal map has a line-bundle quotient; vanishing of every directional restriction on \(A\setminus Z\) forces all rank-two source-gradient minors to vanish there.

The minors vanish on the full scheme \(A\), not just on its reduction. Indeed \(A\) is Cohen–Macaulay of pure dimension one, so a section of an invertible sheaf that is zero off a finite subset is zero everywhere. The original curves are nodal, so their source-gradient rank is exactly one on this locus. The retained nondegenerate node Hessian therefore gives

\[
\lambda^{\otimes2}|_A\simeq\mathcal O_A.
\tag{C27}
\]

The Hessian is invertible after reduction and hence also on the full nilpotent structure of \(A\). But (C27) contradicts \(\lambda A=2b_A>0\). Thus

\[
\dim V\ge2,\qquad s_Z\ge2,\qquad \ell\le K+1
\tag{C28}
\]

outside the already-bounded complete-surface-image case.

If also \(C\ne\varnothing\), then \(\ell\ge1\). The actual proper-intersection limit is the scheme union \(C\cup A\). It is connected: the proper flat arc family has a geometrically integral generic fiber, and its Stein factor over the normal arc has degree one. Since \(A\) and \(C\) are both nonempty, a disjoint union would contradict connectedness. Therefore

\[
b_A+\ell\ge2.
\tag{C29}
\]

## Movability and the bounded square-zero branch

On any integral projective Gorenstein surface,

\[
\chi(\mathcal O_S)=1-h^1(\mathcal O_S)+p_g(S),
\qquad p_g(S)=h^0(\omega_S).
\tag{C30}
\]

Thus \(p_g(S)=0\) implies \(\chi(\mathcal O_S)\le1\). Under (C28)–(C29), (C26) would then force

\[
A^2\ge b_A+\ell+s_Z-r-1\ge1.
\tag{C31}
\]

If \(A^2>0\), Hodge index on a resolution gives \(H^2S\le K^2\). Therefore every support with \(A^2\le0\) in this sector has \(p_g(S)>0\).

Adjunction and \(H^1(Y,\mathcal O_Y)=0\) give

\[
h^0(Y,\mathcal O_Y(S))=1+p_g(S)>1.
\tag{C32}
\]

Since \(S\) itself is a prime member of \(|S|\), that complete system has no fixed divisor. Thus \(S\) is movable on the original \(Y\). This argument uses the dualizing geometric genus of \(S\), not that of a resolution.

The [movable comparison](source-pencil-movability.md#resolving-a-movable-system-gives-the-lower-bound), with its ordinary-chain input extended to all \(b\ge1\) by [the genus-two exclusion](kernel-genus-two-exclusion.md), gives

\[
H^2S\le18d^2(S\gamma)
=18d^2(2b_A+\ell-A^2).
\tag{C33}
\]

When \(A^2=0\), equations (C28), (C33), and \(b_A\le b\) prove (C7). More generally a lower bound \(A^2\ge-N\) would give

\[
H^2S\le18K^2(2b+K+1+N).
\tag{C34}
\]

The [support-degree argument](source-excess-fiber.md#boundedness-of-the-full-point-object) then bounds the complete sheaves \(M_x\), including their residual curves and extension classes.

This proves that in the stated proper-residual positive-charge sector, a hypothetical unbounded sequence reduces to the negative-square problem on movable integral surfaces. There is no assertion here that such a sequence of actual point objects exists.

## The normalization and conductor correction

Let \(\nu:\overline S\to S\) be the finite normalization and define

\[
\mathcal D=\nu_*\mathcal O_{\overline S}/\mathcal O_S,
\qquad
\mathfrak c=\operatorname{Hom}_S
(\nu_*\mathcal O_{\overline S},\mathcal O_S).
\tag{C35}
\]

The second sheaf is the conductor ideal. Since a normal surface is Cohen–Macaulay, [finite duality][finite] gives

\[
\nu_*\omega_{\overline S}
\simeq\operatorname{Hom}_S
(\nu_*\mathcal O_{\overline S},\omega_S)
=\mathfrak c\otimes\omega_S.
\tag{C36}
\]

The identification of the Hom module with the conductor is elementary in the common function field: such a map is multiplication by \(u\), and \(u\nu_*\mathcal O_{\overline S}\subset\mathcal O_S\).

For every line bundle \(B\) on \(S\), the normalization sequence gives

\[
\chi(S,B)=\chi(\overline S,\nu^*B)
-\chi(S,\mathcal D\otimes B).
\tag{C37}
\]

Choose a smooth resolution \(\mu:\widetilde S\to\overline S\), put \(\pi=\nu\mu\), and set

\[
\tau=\operatorname{length}(R^1\mu_*\mathcal O_{\widetilde S}).
\]

Normality gives \(\mu_*\mathcal O_{\widetilde S}=\mathcal O_{\overline S}\), and the higher direct image is supported at finitely many points. Projection formula and Leray give the exact formulas

\[
\boxed{\begin{aligned}
\chi(\mathcal O_S)
&=\chi(\mathcal O_{\widetilde S})+\tau-\chi(\mathcal D),\\
\chi(S,B)
&=\chi(\widetilde S,\pi^*B)+\tau
-\chi(\mathcal D\otimes B).
\end{aligned}}
\tag{C38}
\]

Let \([\mathcal D]_1\) be the one-dimensional cycle of the normalization quotient. Subtracting the two formulas, or using line-bundle Riemann–Roch on the Gorenstein \(S\) and the smooth \(\widetilde S\), gives

\[
K_{\widetilde S}\cdot\pi^*A
=K_SA-2A\cdot[\mathcal D]_1.
\tag{C39}
\]

Here \((\pi^*A)^2=A^2\), and
\(\chi(\mathcal D\otimes B)-\chi(\mathcal D)=A\cdot[\mathcal D]_1\).
This records the conductor contribution without assuming demi-normal, log-canonical, or rational singularities.

For normal \(S\), \(\mathcal D=0\), but the local geometric-genus term \(\tau\) can still be present. For nonnormal \(S\), both terms in (C38) must be retained. Thus ruledness of \(\widetilde S\) does not imply \(p_g(S)=0\), and the smooth argument using ruledness to force support movement cannot simply be transferred to a singular surface.

The point-object identities constrain the combined value

\[
\chi(\mathcal O_{\widetilde S})+\tau-\chi(\mathcal D)
=b_A+SC+s_{\mathcal R}-r-A^2.
\tag{C40}
\]

They do not separately bound \(\tau\), \(\chi(\mathcal D)\), or the conductor intersection in (C39). The nodal Hessian controls \(\lambda\) on the actual node locus; it does not by itself identify the normalization conductor with that locus.

## Remaining boundary

The positive result allows singularities and a nonempty residual curve, but requires proper residual intersection and \(b_A>0\). When \(b_A=0\), a constant actual tangent system is compatible with the node-Hessian degree identity; (C25) still bounds the proper intersection length, but the small values of \(b_A+\ell+s_Z-r\) need additional input to force movement.

When residual components lie in \(S\), (C5)–(C6) remain valid, but \(\mathcal R\) contains the one-dimensional excess sheaf \(\mathcal K\). Its cohomology cannot be replaced by that of \(I_{D/S}\), and \(SC\) is not a finite intersection length. The length estimate (C25) is therefore not asserted in that case.

For the positive-charge proper-residual sector, the unresolved quantity is exactly a lower bound for \(A^2\), equivalently an upper bound for \(S\gamma\) in (C20). For arbitrary residual intersection, the additional unresolved quantities are the excess-sheaf contribution and \(SC\). Passing to a normalization or resolution introduces precisely (C38)–(C39), not a permission to discard these terms. No arbitrary impure-sheaf example, surface-format classification, or unrestricted Calabi–Yau finiteness claim is used.

[serre]: https://stacks.math.columbia.edu/tag/0FVZ
[cartier]: https://stacks.math.columbia.edu/tag/0B4A
[finite]: https://stacks.math.columbia.edu/tag/0AWZ
