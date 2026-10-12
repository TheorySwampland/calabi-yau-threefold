# Gaussian rank stratum and differential torsion

Date: 2026-10-12. Status: new restrictions on low-rank Gaussian-kernel forms, an exact differential-module identification, and a quantitative limitation of the rank-stratum approach. No bound on the primitive degree is proved.

## Setting

Let \(X\) be a smooth strict projective Calabi–Yau threefold with a very ample line bundle \(H\), and suppose

\[
\operatorname{Pic}(X)/\mathrm{torsion}=\mathbf Z[H],
\qquad c_2(X)H=12,
\qquad d=H^3>36.
\]

Write

\[
V=H^0(X,H),\qquad m=\dim V=d/6+1,
\qquad q=h^{2,1}(X),
\]

and consider

\[
\psi:\Lambda^2V\longrightarrow H^0(X,\Omega_X^1(2H)),
\qquad s\wedge t\longmapsto s\,dt-t\,ds,
\qquad K=\ker\psi.
\tag{1}
\]

The alternating rank of a tensor in \(\Lambda^2V\) is its rank as an alternating form on \(V^*\). The jet-isotropy construction and the corrected symplectic-normal calculation are recorded in [gaussian-contact-boundary.md](gaussian-contact-boundary.md). In particular, the higher-rank Chern expression is \(c_2(F)H=4d-24\), not its negative. Nothing below uses the retracted instability argument.

## Integral hyperplane divisor

Every effective divisor in \(|H|\) is integral. Indeed, write such a divisor as \(\sum a_iD_i\), and write the free numerical class of each prime component as \(k_iH\). Ampleness gives \(k_i>0\), while integrality gives \(k_i\in\mathbf Z\). The equality \(\sum a_ik_i=1\) leaves precisely one component, with multiplicity one. An effective Cartier divisor on the smooth variety has no embedded components, so it is reduced as well.

Consequently, a linear subsystem of \(|H|\) of vector-space dimension at least three cannot have a curve as its rational image. Such an image would be a nondegenerate curve of degree at least two. A general target hyperplane meets it in at least two distinct points over which the rational map has divisorial fibers. Their closures give distinct components of the corresponding member of \(|H|\).

Also, every subsystem of dimension at least two has base locus of codimension at least two. A fixed prime divisor would already use the entire primitive class, leaving at most one independent section.

These observations use the primitive Picard generator, rather than a numerical Chern inequality.

## Exclusion of rank four

For \(0\ne\omega\in K\), let its rank be \(2r\), and let \(R_\omega\subset V^*\) be its radical. The associated rational projection is defined by the \(2r\)-dimensional support of \(\omega\) in \(V\):

\[
f_\omega:X\dashrightarrow\mathbf P(V^*/R_\omega)
=\mathbf P^{2r-1}.
\tag{2}
\]

Its image is nondegenerate, since those \(2r\) sections are linearly independent. On the locus where (2) is defined, the affine tangent span of its image is isotropic for the induced symplectic form. This follows directly from \(\omega(f,df)=0\) and its exterior derivative \(\omega(df,df)=0\), as in the jet construction. An isotropic vector space has dimension at most \(r\), so

\[
\dim\overline{f_\omega(X)}\le r-1.
\tag{3}
\]

Rank two would make the image a point, contradicting nondegeneracy in \(\mathbf P^1\). Rank four would make it a nondegenerate curve in \(\mathbf P^3\), contradicting the integral-divisor observation. Therefore

\[
\boxed{0\ne\omega\in K\Longrightarrow\operatorname{rank}\omega\ge6.}
\tag{4}
\]

In particular, this excludes all rank-four forms, without any radical-avoidance hypothesis. It is distinct from the rank-eight restriction in the previous note.

## The rank-six base ideal

Suppose \(\omega\in K\) has rank six. Its rational image \(Y\subset\mathbf P^5\) has dimension exactly two: (3) bounds the dimension above, and the preceding argument excludes a curve. The smooth locus of \(Y\) is Legendrian for the induced contact structure. Let \(B\) be the base scheme of the six defining sections, so its ideal is the image of their evaluation after tensoring by \(-H\).

Two further conclusions hold:

\[
\boxed{Y\text{ is a rational surface, and }B\text{ is not a local complete intersection in }X.}
\tag{5}
\]

Here rationality concerns the function field, and does not assert smoothness or normality of the projected surface.

To prove rationality, resolve the rational map by blowups in smooth centers. With \(\pi:\widetilde X\to X\) and \(f:\widetilde X\to Y\), one has

\[
\pi^*H=f^*\mathcal O_Y(1)+D,
\tag{6}
\]

where \(D\) is an effective exceptional divisor, since there is no fixed divisor on \(X\). Some component of \(D\) must dominate \(Y\). Otherwise a general fiber of \(f\) avoids \(D\); its component meeting the original domain of the rational map is a complete curve whose image in \(X\) is a curve. Formula (6) gives \(\pi^*H\)-degree zero on it, contradicting ampleness.

Every exceptional surface in a sequence of blowups of a smooth threefold is birational to a projective plane or a projective-line bundle over a curve. A component dominating \(Y\) therefore makes \(Y\) uniruled. A smooth resolution \(\widetilde Y\) has irregularity zero: holomorphic one-forms pull back injectively along a dominant rational map, while a resolution of \(X\) has the same \(h^{1,0}=0\) as \(X\). A smooth uniruled surface over \(\mathbf C\) is birationally ruled, and its irregularity is the genus of the ruling base. Hence \(\widetilde Y\), and therefore \(Y\), is rational.

For the local-complete-intersection assertion, suppose instead that \(B\hookrightarrow X\) is a regular embedding locally on every component. Blow up its ideal directly. This resolves the six-section rational map, and the exceptional divisor is the projectivized normal bundle of \(B\) in \(X\). The identity (6) still holds, with \(D\) the exceptional Cartier divisor. On each geometric exceptional fiber, the resolved linear system restricts to the full space of linear forms:

\[
f^*\mathcal O_Y(1)|_{\mathbf P^{c-1}}
=\mathcal O_{\mathbf P^{c-1}}(1),
\tag{7}
\]

where \(c\) is the local codimension of \(B\). The six sections generate the base ideal, so their induced forms span the conormal fiber; consequently the map of that exceptional fiber is a linear embedding. This remains true for a nonreduced local complete intersection, after passing to its geometric fiber.

As before, some exceptional component dominates \(Y\). A component over an isolated codimension-three base point has reduced support \(\mathbf P^2\), mapped linearly. Dominance would make \(Y\) a plane, contrary to its nondegeneracy in \(\mathbf P^5\). A component over a codimension-two base curve instead covers \(Y\) by projective lines, the images of its \(\mathbf P^1\)-fibers.

Choose such a line \(\ell\) meeting the dense open subset of \(Y\) over which the original map has one-dimensional fibers. Choose a point of that open subset outside \(\ell\), and a hyperplane containing both \(\ell\) and the point but not all of \(Y\). Its section of \(Y\) has \(\ell\) as a component and another curve component meeting that open subset. Pulling back produces two distinct divisorial components in a member of \(|H|\), again impossible. This proves (5).

Thus low-rank forms cannot be dismissed by assuming a general base scheme: a surviving rank-six form necessarily carries a non-lci base ideal. No argument here excludes those ideals or classifies the resulting singular rational Legendrian surfaces.

There is an additional local-generator restriction when the base scheme is zero-dimensional. At least one base point \(b\) must satisfy

\[
\dim_{\mathbf C} I_{B,b}/\mathfrak m_bI_{B,b}=6.
\tag{5a}
\]

Indeed, an exceptional component of the blowup must dominate \(Y\). Over a point \(b\), the entire exceptional fiber maps into the linear subspace \(\mathbf P((I_{B,b}/\mathfrak m_bI_{B,b})^*)\subset\mathbf P^5\). Since its image contains the nondegenerate surface \(Y\), that subspace must be all of \(\mathbf P^5\). There are only six generators globally, so six are necessary locally. The same argument applies to any dominating exceptional component centered at a point, even when the base also has curve components.

## Differential torsion of the actual section ring

Let

\[
R=\bigoplus_{k\ge0}H^0(X,kH)
\]

be the full section ring. This paragraph does not assume generation in degree one or projective normality. Give \(df\) the same degree as \(f\). There are canonical identifications

\[
\boxed{
(\operatorname{Tors}\Omega_R^1)_2
\cong K
\cong(\operatorname{Tors}\Omega_R^2)_2,
}
\tag{8}
\]

under which exterior differentiation is multiplication by two.

Here is a direct proof. Choose minimal homogeneous generators for \(R\), including \(V=R_1\), a complement to the image of \(\operatorname{Sym}^2V\) in \(R_2\), and any higher-degree generators. The degree-two relations all lie in \(\operatorname{Sym}^2V\). Euler contraction therefore gives

\[
(\Omega_R^1)_2=dR_2\oplus j(\Lambda^2V),
\qquad j(s\wedge t)=s\,dt-t\,ds,
\tag{9}
\]

where contraction is multiplication by two on \(dR_2\), identified with \(R_2\), and is zero on the second summand. There are no relations of degree two among wedges of degree-one differentials, because a differential relation of degree at least two would have to be wedged with a form of positive degree. Thus

\[
(\Omega_R^2)_2=k(\Lambda^2V),
\qquad k(s\wedge t)=ds\wedge dt,
\qquad d\circ j=2k,
\qquad\iota_{\mathrm{Euler}}\circ k=j.
\tag{10}
\]

Since \(H\) is basepoint free, \(\sqrt{R_1R}=R_+\). Localizing at a degree-one section expresses the graded ring as its degree-zero localization with an invertible degree-one coordinate. Consequently the punctured cone is the \(\mathbf G_m\)-torsor of \(H^{-1}\), and is smooth. Torsion in its Kähler modules is therefore precisely the kernel of restriction to this punctured cone, and has finite length.

Torsion in (9) has zero Euler contraction because \(R\) is a domain, so it lies in \(j(\Lambda^2V)\). Locally on the torsor, write \(s=fz\) and \(t=gz\). Then

\[
s\,dt-t\,ds=z^2(f\,dg-g\,df),
\]

which is the pullback of (1). This proves the first identification in (8). The two identities in (10) show that the corresponding degree-two two-form is torsion if and only if its one-form is torsion, proving the second identification and the assertion about differentiation.

In particular, differentiating the vanishing Gaussian one-form to obtain simultaneous isotropy of the affine tangent spaces does not impose an additional independent equation on this kernel. It is already encoded by the paired degree-two torsion modules in (8). This does not say that every abstract torsion module can be realized by a smooth Calabi–Yau cone.

The actual Picard-rank-four comparison in [rank-one-nonextendability.md](rank-one-nonextendability.md) makes the limitation concrete. On one fixed rigid strict Calabi–Yau threefold \(Z\), the previously constructed very ample bundles \(H_a\), for sufficiently large even \(a\), are primitive, satisfy \(c_2(Z)H_a=12\), and have \(d_a=H_a^3\to\infty\). That note proves

\[
H^1(Z,\Omega_Z^1(kH_a))=H^2(Z,\Omega_Z^1(kH_a))=0
\quad(k>0).
\]

Here \(h^{1,1}(Z)=4\), \(h^{2,1}(Z)=0\), and \(e(Z)=8\), so Riemann–Roch gives

\[
h^0(H_a)=d_a/6+1,
\qquad h^0(\Omega_Z^1(2H_a))=4d_a-22.
\]

Consequently their actual section rings satisfy

\[
\boxed{
\dim(\operatorname{Tors}\Omega_{R_a}^1)_2
\ge \frac{d_a^2}{72}-\frac{47d_a}{12}+22
\longrightarrow\infty.
}
\tag{11}
\]

These are normal Cohen–Macaulay Gorenstein section rings with smooth punctured cone: normality holds for the full section ring, the intermediate line-bundle cohomology vanishes by Kodaira vanishing and Serre duality, and the canonical module is the section ring because \(K_Z\) is trivial. Thus these ring properties, actual differential integrability, primitivity, and fixed second Chern degree do not by themselves remove the torsion. The example has Picard rank four and is rigid; it supplies neither a rank-one candidate nor infinitely many deformation classes.

## Dimension threshold

For \(2r\le m\), the projective Pfaffian locus of alternating forms on an \(m\)-dimensional space of rank at most \(2r\) has dimension

\[
r(2m-2r-1)-1.
\tag{12}
\]

Indeed, the rank-exactly-\(2r\) stratum is obtained by choosing its \(2r\)-dimensional support and then a nondegenerate alternating tensor on that support. Adding \(2r(m-2r)\) and \(\binom{2r}{2}-1\) gives (12).

If \(\mathbf P(K)\) avoids this Pfaffian locus, the projective dimension theorem gives

\[
\operatorname{rank}\psi\ge r(2m-2r-1).
\tag{13}
\]

Applying (4), with \(r=2\), proves the unconditional new bound

\[
\boxed{\operatorname{rank}\psi\ge4m-10=2d/3-6.}
\tag{14}
\]

To compare its size with the actual target, put \(v_2=h^1(X,\Omega_X^1(2H))\). Negative tangent vanishing from [rank-one-positive-module.md](rank-one-positive-module.md) gives \(h^2(\Omega_X^1(2H))=0\), and stability gives vanishing of its third cohomology. Riemann–Roch yields

\[
h^0(X,\Omega_X^1(2H))
=4d+q-19+v_2
=24m+q-43+v_2.
\tag{15}
\]

This identifies a precise limitation of the low-rank strategy. In the remaining range \(d\ge210\), hence \(m\ge36\), even a hypothetical exclusion of every form of rank at most 24 would only give \(24m-300\) in (13), which is compatible with (15) for all degrees. Rank 26 is the first fixed Pfaffian threshold whose coefficient of \(m\) exceeds 24. Its exclusion would imply

\[
26m-351\le24m+q-43+v_2,
\qquad d\le918+3q+3v_2.
\tag{16}
\]

Neither that rank-26 exclusion nor a degree-independent bound on \(v_2\) is known here. Even unconditional removal of ranks six and eight would therefore be far below the needed threshold for this dimension-only comparison.

The new geometric restriction is (5), together with the unconditional rank exclusion (4). The new algebraic identification is (8). A degree bound still requires substantially more control of the simultaneous kernel and its base geometry than the low-rank strata or the differential-torsion identity presently provide.
