# Normal-target product vertex bound from a divisor envelope

## Status

This note proves an explicit degree bound for finite positive-Jacobian vertices of a rank-six quadric projection with normal image, allowing the non-complete-intersection product ideals \((x,JK)\). It is new exploration, pending independent mathematical review.

The new argument bounds the plane contribution by a negative-definite intersection matrix and the already bounded nonplanar contribution. It does not require a Galois projection, equality of conjugate base divisors, a single plane above each vertex, or a bound on the linear span of a nonplanar exceptional image. In particular, exceptional images spanning a hyperplane are included.

The earlier positive-Jacobian normal form, spinor moving-volume estimate, surface-cycle formula, and rationality of the normalized suspension blow-up are inputs. Their proofs are not re-audited here. The new work begins with the plane intersection matrix and the divisor envelope below.

The companion [normalized-surface argument](nonnormal-projection-vertex-bound.md) removes the normal-image hypothesis with a qualitative absolute constant. The explicit bound here remains useful in the normal subcase.

## Setting

Work over \(\mathbb C\). Let \(X\) be a smooth strict Calabi–Yau threefold with

\[
\operatorname{Pic}(X)=\mathbb Z[H],\qquad H\text{ primitive and very ample},
\qquad d=H^3,\qquad c=c_2(X)H.
\tag{1}
\]

Assume its embedding lies on a rank-six quadric. Let \(W\subset H^0(X,H)\) be the six-dimensional space of nonvertex coordinates, and let \(I\) be its base ideal. Assume the base scheme is finite and the Jacobian of these six coordinates has positive rank at every base point.

The established local normal form is

\[
I_p=(x,J_pK_p)\subset\mathbb C[[x,y,z]],
\tag{2}
\]

where \(x\) is a regular parameter and each of \(J_p,K_p\subset\mathbb C[[y,z]]\) is either the unit ideal or a two-generated primary parameter ideal. At least one is proper. Both may be proper, which is the non-complete-intersection case of interest.

Set

\[
\pi:Y=\operatorname{Nor}(\operatorname{Bl}_I X)\longrightarrow X,
\qquad I\mathcal O_Y=\mathcal O_Y(-D),
\qquad L=\pi^*H-D.
\tag{3}
\]

The resolved projection is

\[
f:Y\longrightarrow T\subset Q^4\subset\mathbb P^5,
\qquad L=f^*\mathcal O_T(1).
\tag{4}
\]

Assume \(T\) is normal. The established projection argument makes \(f\) generically finite. Write

\[
T\in|\mathcal O_{Q^4}(a)|,
\qquad e=[\mathbb C(X):\mathbb C(T)],
\qquad a\ge2.
\tag{5}
\]

There is no Galois assumption.

## Theorem

Suppose \(c\ge2d\). Define the absolute integers

\[
R=27648,
\qquad Q=\operatorname{lcm}(1,2,\ldots,103824).
\tag{6}
\]

Then

\[
\boxed{\quad
 d\le1060+12156\,R\,R!\,23^{R-1}Q^R.
\quad}
\tag{7}
\]

The number in (7) is deliberately crude. The point is that the whole finite positive-Jacobian, normal-image product-ideal subclass is bounded. The theorem does not assume that its vertex ideals are complete intersections.

A more useful parameter-dependent estimate appears in (35). If there are no plane exceptional images, the much smaller bound \(d\le1060\) follows directly from the existing nonplanar estimate.

## Existing local charge formula

For clarity, the three relevant charges are distinguished throughout the argument. Put

\[
N=\sum_p\bigl(\operatorname{length}(\mathbb C[[y,z]]/J_p)
+\operatorname{length}(\mathbb C[[y,z]]/K_p)\bigr),
\]

with unit ideals contributing zero. Let \(M\) be the sum of the mixed multiplicities of the two factors, and let \(\mu\) be the total Samuel multiplicity of the three-dimensional base ideals. Then

\[
\mu=N+2M=D L^2,
\qquad L^3=d-\mu=2ae.
\tag{8}
\]

In general, \(\mu\) is not the length of the vertex scheme.

The [positive-Jacobian spinor estimate](nonzero-jacobian-vertex-spinor-bound.md) gives

\[
0<L^3\le48,\qquad ae\le24,\qquad M\le22.
\tag{9}
\]

Thus \(2\le a\le24\) and \(e\le12\).

The surface-cycle description in [the earlier vertex note](galois-projection-complete-intersection-vertex-bound.md) is useful here. On a common point-blow-up principalization of \(J_p,K_p\), write their cycles as \(Z_J,Z_K\). For an exceptional curve \(E_v\), set

\[
t_v=\operatorname{ord}_{E_v}(J_p),\qquad
s_v=\operatorname{ord}_{E_v}(K_p),\qquad
a_v=-Z_JE_v,\qquad b_v=-Z_KE_v.
\tag{10}
\]

The quantities \(a_v,b_v\) are nonnegative integers. The Rees components of \(J_pK_p\) have \(a_v+b_v>0\). The corresponding exceptional surface \(F_v\subset Y\) has

\[
q_v:=\operatorname{ord}_{F_v}(I)=t_v+s_v,
\qquad L^2F_v=a_v+b_v.
\tag{11}
\]

Summing over all vertices and relevant curves,

\[
N=\sum_v(t_va_v+s_vb_v),
\qquad M=\sum_vt_vb_v=\sum_vs_va_v,
\qquad \mu=\sum_v(t_v+s_v)(a_v+b_v).
\tag{12}
\]

The exceptional image \(S_v=f(F_v)\) is a cone over the image of \(E_v\) in \(\mathbb P^1\times\mathbb P^1\). It is a plane exactly when \(a_vb_v=0\). If

\[
\gamma_v=[\mathbb C(F_v):\mathbb C(S_v)],
\qquad \delta_v=\deg S_v,
\]

then

\[
\gamma_v\delta_v=L^2F_v=a_v+b_v.
\tag{13}
\]

Every exceptional surface maps finitely onto its image. Indeed, the ordinary blow-up is the graph in \(X\times\mathbb P(W^*)\), so each of its fibers over \(X\) embeds in \(\mathbb P(W^*)\); normalization is finite.

## Bounded nonplanar charge

Let \(\mu_{\mathrm{np}}\) denote the part of \(DL^2\) contributed by exceptional components with nonplane image. On each such component \(a_v,b_v>0\), so both factors are proper and \(t_v,s_v\ge1\). From (12),

\[
t_v,s_v\le M,
\qquad \sum_{\mathrm{np}}a_v\le M,
\qquad \sum_{\mathrm{np}}b_v\le M.
\tag{14}
\]

Consequently,

\[
\begin{aligned}
N_{\mathrm{np}}&=\sum_{\mathrm{np}}(t_va_v+s_vb_v)\le2M^2,\\
\mu_{\mathrm{np}}
&=N_{\mathrm{np}}+\sum_{\mathrm{np}}(t_vb_v+s_va_v)
\le2M^2+2M\le1012.
\end{aligned}
\tag{15}
\]

The same calculation gives at most \(M\) nonplane exceptional components, and the sum of the degrees of their distinct images is at most \(2M\le44\). These additional facts are useful geometric descriptions, but the envelope estimate below needs only (15).

When an exceptional image has linear span at most \(\mathbb P^3\), it is either a plane or a quadric cone: a non-ruling irreducible curve on the Segre quadric whose span is a plane must be a \((1,1)\) conic. Images spanning \(\mathbb P^4\) are also permitted in the proof below.

## Primitive exclusion and plane neighborhood

For every nonzero effective divisor \(B\subset X\), primitivity gives \(B\sim mH\) with \(m\ge1\), hence

\[
h^0(X,H-B)\le1.
\tag{16}
\]

Thus no divisor of \(X\) can project into a plane in \(\mathbb P^5\), because three independent sections of \(W\) would vanish along it.

Every plane \(\Pi\subset T\) has a divisor of \(Y\) dominating it. By (16), each such divisor is exceptional for \(\pi\). Therefore there are only finitely many planes in \(T\), and every one is an exceptional image. List them as

\[
\Pi_1,\ldots,\Pi_r.
\]

The two families of planes in \(Q^4\cong\operatorname{Gr}(2,4)\) are copies of \(\mathbb P^3\). The condition that a plane lie in \(T\) is given on either family by equations of degree \(a\): substitute \(p\wedge v\) into a degree-\(a\) Plücker equation for \(T\), and take coefficients in \(v\), then use the dual description for the second family. Since the zero loci are finite, Bézout gives

\[
r\le2a^3\le R.
\tag{17}
\]

The morphism \(f\) is finite over a neighborhood of all but finitely many points of each \(\Pi_i\). Otherwise positive-dimensional fibers over a curve in \(\Pi_i\) would sweep a divisor on \(Y\). An exceptional divisor cannot do this because it maps finitely onto a surface; a nonexceptional divisor would contradict (16).

The suspension rationality lemma established in the earlier vertex note applies to \(\operatorname{Nor}(\operatorname{Bl}_{(x,Q_0)}\mathbb A^3)\) for every primary surface ideal \(Q_0\), and therefore applies to \(Q_0=J_pK_p\). Hence \(Y\) has rational singularities. On the finite neighborhoods just described, rational singularities descend to the normal target. Since \(T\) is a hypersurface in the smooth quadric, it is Gorenstein and consequently canonical there.

Set

\[
B_a=(2a-1)^3+1,
\qquad Q_a=\operatorname{lcm}(1,2,\ldots,B_a).
\tag{18}
\]

The previously established Cartier-index argument now applies along every plane, without the complete-intersection assumption. Outside a finite subset of each \(\Pi_i\), the local singularities are a Du Val surface singularity times a curve. On an affine Plücker chart, a transverse surface equation has degree at most \(2a\), so its Milnor number is at most \((2a-1)^3\). The exponent of a Du Val local class group is at most its Milnor number plus one.

It follows that **every Weil divisor on \(T\), multiplied by \(Q_a\), is Cartier on a neighborhood of a general line in each \(\Pi_i\)**. This applies simultaneously to the planes and to all nonplanar exceptional images. The neighborhood can also be chosen so that \(f\) is finite there. Only these neighborhoods, not global \(\mathbb Q\)-factoriality of \(T\), are needed below.

## Plane intersection matrix

Choose a general hyperplane section

\[
V=T\cap\mathbb P^4,\qquad C_i=\Pi_i\cap V\cong\mathbb P^1,
\]

avoiding the finitely many excluded points on the planes. The normal surface \(V\) has Du Val singularities near the union of the \(C_i\), and \(Q_aC_i\) is Cartier on \(V\). Define

\[
A_{ij}=C_i\cdot C_j=\mathcal O_T(1)\cdot\Pi_i\cdot\Pi_j.
\tag{19}
\]

The first expression defines the intersection on the normal surface. In particular,

\[
A=A^{\mathsf T},\qquad A_{ij}\in Q_a^{-1}\mathbb Z.
\tag{20}
\]

The matrix \(A\) is negative definite. To see this, take the corresponding general member \(S_X\in\mathbb P(W)\) on \(X\). Bertini makes it smooth away from the finite base scheme. At every base point, the positive Jacobian means that a general member has a nonzero differential. Thus \(S_X\) is smooth everywhere.

The strict transform of \(S_X\) on \(Y\) is the general divisor \(f^{-1}(V)\): a general section has exactly the fixed valuation \(q_v\) at every exceptional component, so no exceptional surface is an additional component. After resolution, it gives a diagram

\[
\widetilde S\xrightarrow{\ g\ }V,
\qquad \widetilde S\xrightarrow{\ p\ }S_X,
\]

where \(p\) is birational and \(g\) is generically finite of degree \(e\).

For each \(i\), the support of \(g^*C_i\) is \(p\)-exceptional. Indeed, \(f\) is finite near \(C_i\), and the divisorial inverse image of \(\Pi_i\) consists entirely of the exceptional surfaces forced by (16). Because \(Q_a\Pi_i\) is Cartier there, its entire inverse image has this support. Curves introduced in resolving the source also lie over the same base points of \(X\).

For every nonzero real vector \(u\), the divisor \(\sum_i u_i g^*C_i\) is a nonzero linear combination of \(p\)-exceptional curves. It is nonzero because the \(C_i\) are distinct and pullback has a nonzero coefficient over the generic point of each one. Negative definiteness of the exceptional-curve matrix gives

\[
0>\left(\sum_i u_i g^*C_i\right)^2
=e\,u^{\mathsf T}Au.
\tag{21}
\]

The surface negativity fact used here is [Fujino, Lemma 2.3.24](https://www.math.kyoto-u.ac.jp/~fujino/foundation1.pdf#page=44), applied separately over the finitely many base points.

There are useful uniform bounds on every entry of \(A\). For \(i\ne j\), choose a hyperplane containing \(\Pi_j\) but not \(\Pi_i\). Its restriction to a general line in \(\Pi_i\) bounds the effective intersection with \(\Pi_j\). Thus

\[
0\le A_{ij}\le1\quad(i\ne j).
\tag{22}
\]

For the diagonal, resolve the Du Val points of \(V\) near \(C_i\). The strict transform \(\widetilde C_i\) is a smooth rational curve. Since

\[
K_V=\mathcal O_V(a-3)
\]

and the resolution is crepant near this curve, adjunction gives \(\widetilde C_i^2=1-a\). The numerical pullback is \(\widetilde C_i+Z_i\), with \(Z_i\) effective and exceptional. Its orthogonality to the exceptional curves gives

\[
C_i^2=\widetilde C_i^2+\widetilde C_iZ_i\ge1-a.
\]

Together with (21),

\[
1-a\le A_{ii}<0,
\qquad |A_{ij}|\le a-1\le23.
\tag{23}
\]

## Divisor envelope

For a prime exceptional surface \(F\subset Y\), let \(q_F\) be its coefficient in \(D\), and let \(\rho_F\) be its ramification index over its prime surface image in the normal target. Define

\[
\lambda_i=\max_{F\mapsto\Pi_i}\frac{q_F}{\rho_F}>0.
\tag{24}
\]

List the distinct nonplane exceptional images as \(S_1,\ldots,S_m\), and put

\[
\zeta_j=\max_{F\mapsto S_j}\frac{q_F}{\rho_F}>0,
\qquad \delta_j=\deg S_j.
\tag{25}
\]

The maximum in (25) is taken over exceptional branches only; nonexceptional divisors over \(S_j\) may exist. For each \(j\), choose a branch attaining the maximum. If its residue degree is \(\gamma_F\), then

\[
\zeta_j\delta_j
=\frac{q_F}{\rho_F}\delta_j
\le q_F\gamma_F\delta_j.
\]

Distinct images select distinct components. Hence

\[
\sum_j\zeta_j\delta_j\le\mu_{\mathrm{np}}.
\tag{26}
\]

Consider the effective rational Weil divisor

\[
\Delta=\sum_i\lambda_i\Pi_i+\sum_j\zeta_jS_j
\tag{27}
\]

on \(T\). It is \(\mathbb Q\)-Cartier near the chosen plane lines. On their inverse images,

\[
E=f^*\Delta-D
\tag{28}
\]

is effective. For an exceptional component dominating one of the marked surfaces, this follows from the defining maximum in (24) or (25): its coefficient is \(\rho_F\lambda_i-q_F\) or \(\rho_F\zeta_j-q_F\). All other prime divisors have coefficient zero in \(D\), and the pullback of the effective \(\mathbb Q\)-Cartier divisor \(\Delta\) is effective.

Fix \(i\), and choose an exceptional surface \(F_i\to\Pi_i\) attaining the maximum in (24). Its coefficient in \(E\) is zero. Let \(\Gamma_i\) be the intersection cycle of \(F_i\) with a general member of \(|L|\), chosen using the same sufficiently general hyperplane as above. Then \(\Gamma_i\) is not contained in \(\operatorname{Supp}(E)\), and

\[
E\cdot\Gamma_i\ge0.
\]

If \(\gamma_i=\deg(F_i\to\Pi_i)\), the projection formula and \(\pi^*H|_{F_i}\cong\mathcal O_{F_i}\) give

\[
f_*\Gamma_i=\gamma_iC_i,
\qquad D\cdot\Gamma_i=-L\cdot\Gamma_i=-\gamma_i.
\]

Define the mixed intersection numbers, using the Cartier neighborhoods of \(C_i\), by

\[
B_{ij}=\mathcal O_T(1)\cdot\Pi_i\cdot S_j.
\]

Intersecting (28) therefore gives the componentwise inequality

\[
\boxed{\qquad A\lambda+B\zeta\ge-\boldsymbol 1.\qquad}
\tag{29}
\]

This inequality is the replacement for equality of ramification ratios. It remains valid when the ratios vary and when the nonplanar images span hyperplanes.

## Mixed intersection bound

For every \(i,j\),

\[
0\le B_{ij}\le\delta_j.
\tag{30}
\]

Here is an elementary separating-equation argument for the upper bound. For a point of \(\Pi_i\setminus S_j\), choose a general projection \(\mathbb P^5\dashrightarrow\mathbb P^3\) whose fiber through that point misses \(S_j\). The image of \(S_j\) is a hypersurface of degree at most \(\delta_j\). Pulling back its equation gives a homogeneous polynomial of degree at most \(\delta_j\) vanishing on \(S_j\) and not identically on \(\Pi_i\).

The divisor of this polynomial on \(T\), minus \(S_j\), is effective. After multiplication by \(Q_a\), both divisors are Cartier near \(C_i\); their restrictions to a general \(C_i\) are effective. This bounds the intersection with \(S_j\) by the polynomial degree. Nonnegativity follows in the same way from the effective divisor \(Q_aS_j\), since \(C_i\) is not contained in \(S_j\).

By (26) and (30), every component of \(B\zeta\) lies between zero and \(\mu_{\mathrm{np}}\). Thus (29) yields

\[
(-A)\lambda\le(1+\mu_{\mathrm{np}})\boldsymbol 1.
\tag{31}
\]

## Matrix bound and degree conclusion

Put \(P=-A\). By (21)–(23), \(P\) is positive definite, has nonpositive off-diagonal entries, and has entries in \(Q_a^{-1}\mathbb Z\) of absolute value at most \(a-1\). Its inverse is entrywise nonnegative. Indeed, if \(Px=b\ge0\) and the negative part \(x_-\) were nonzero, then

\[
x_-^{\mathsf T}b
=x_-^{\mathsf T}Px_+-x_-^{\mathsf T}Px_-<0,
\]

contradicting \(x_-^{\mathsf T}b\ge0\). Therefore (31) can be multiplied by \(P^{-1}\) without changing its direction.

Assume \(r\ge1\). The matrix \(Q_aP\) is an integer positive-definite matrix, so its determinant is a positive integer. Each cofactor has absolute value at most

\[
(r-1)!\bigl((a-1)Q_a\bigr)^{r-1}.
\]

Cramer's rule gives

\[
\lambda_i\le
(1+\mu_{\mathrm{np}})\,r!\,(a-1)^{r-1}Q_a^r.
\tag{32}
\]

Every branch above a plane is exceptional by (16). The degree formula for the normal target valuation is therefore

\[
\sum_{F\mapsto\Pi_i}\rho_F\gamma_F=e.
\]

Consequently, the total plane charge satisfies

\[
\begin{aligned}
\mu_{\mathrm{pl}}
&=\sum_i\sum_{F\mapsto\Pi_i}q_F\gamma_F\\
&\le e\sum_i\lambda_i\\
&\le e\,r\,(1+\mu_{\mathrm{np}})\,r!\,(a-1)^{r-1}Q_a^r.
\end{aligned}
\tag{33}
\]

The valuation degree formula is [Stacks Project, Remark 09E8](https://stacks.math.columbia.edu/tag/09E8); it does not require a Galois extension.

Since \(d=L^3+\mu_{\mathrm{np}}+\mu_{\mathrm{pl}}\), (9), (15), and (33) prove

\[
d\le48+\mu_{\mathrm{np}}
+e\,r\,(1+\mu_{\mathrm{np}})\,r!\,(a-1)^{r-1}Q_a^r.
\tag{34}
\]

In terms of the mixed defect alone, this is

\[
\boxed{\quad
d\le48+2M^2+2M
+e\,r\,(1+2M^2+2M)\,r!\,(a-1)^{r-1}Q_a^r,
\quad r\ge1.
\quad}
\tag{35}
\]

If \(r=0\), the plane charge is zero and \(d\le48+2M^2+2M\le1060\).

Finally, \(a\le24\) gives \(B_a\le47^3+1=103824\), hence \(Q_a\mid Q\). Using \(e\le12\), \(r\le R\), \(M\le22\), and \(a-1\le23\) in (35) gives (7), since \(48+1012=1060\) and \(12(1+1012)=12156\).

## Scope of the progress

The degree estimate now includes arbitrary finite vertex schemes with positive Jacobian in the established product normal form, provided the rank-six projection image is normal. Both the multiple-plane fibers and the hyperplane-spanning nonplanar images are handled by (29)–(31).

The key geometric facts are that plane preimages are exceptional for the source surface, while the total charge carried by nonplane images is bounded. Exact correspondence rigidity is unnecessary for this estimate.

The local examples with \(J=(y,z^n)\), \(K=(y^n,z)\), mixed multiplicity one, and unbounded plane charge remain valid local examples. The theorem supplies a global obstruction to realizing them with unbounded charge under the stated primitive polarized, normal-target hypotheses.

Normality of the target, positivity of the Jacobian at every vertex point, existence of the rank-six quadric, and the numerical region \(c\ge2d\) remain assumptions. This note makes no claim about a zero-Jacobian vertex, a nonnormal projection image, or the unrestricted Calabi–Yau Hodge-number question.
