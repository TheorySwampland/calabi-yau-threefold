# Centre defect budget for four transverse nodes

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. The four-$A_1$ residual Chern budget controls the arithmetic genera of the actual singular centres and the lengths of the first-system base schemes restricted to them. No normality or Gorenstein hypothesis on these integral curves is needed. This strengthens the normalization-genus conclusion of [minimum-selector-exceptional-curve-rank.md](minimum-selector-exceptional-curve-rank.md).

## Result

Use the actual minimum-selector setting and notation of the [exceptional-curve rank note](minimum-selector-exceptional-curve-rank.md):

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad
V=H^3\ge730,\qquad c=c_2(X)H\le2V+24,
\qquad r=h^0(Y,A)=\frac{2V+c}{12}.
\tag{1}
$$

Here $X$ is a smooth strict projective Calabi–Yau threefold, $H$ attains the minimum positive integral movable volume, $A$ is an actual ample Cartier line bundle, and $f$ is its full-ring ample-model morphism. Assume the one-dimensional singular locus of $Y$ has four reduced irreducible components $\Gamma_i$. Their generic transverse types are all $A_1$. Set

$$
a_i=A\cdot\Gamma_i,\qquad t_i=a_i-r+2\ge0,
\qquad p_i=p_a(\Gamma_i).
\tag{2}
$$

Restrict the evaluation map of the complete system $|A|$ to each centre and write its image as

$$
\mathcal F_i=
\operatorname{im}\bigl(H^0(Y,A)\otimes\mathcal O_{\Gamma_i}
\longrightarrow L_i\bigr)
=\mathcal I_{B_i}\otimes L_i,
\qquad L_i=A|_{\Gamma_i}.
\tag{3}
$$

The zero-dimensional scheme $B_i$ is precisely the scheme-theoretic restriction of the first-system base ideal to $\Gamma_i$; write $b_i=\operatorname{length} B_i$. Then

$$
\boxed{
H^1(\Gamma_i,L_i)=H^1(\Gamma_i,\mathcal F_i)=0,
\qquad p_i+b_i\le t_i,
\qquad \sum_{i=1}^4(p_i+b_i)\le16.
}
\tag{4}
$$

If $\nu_i:\Gamma_i^\nu\to\Gamma_i$ is the normalization, put $g_i=g(\Gamma_i^\nu)$ and

$$
\delta_i=\operatorname{length}
\bigl((\nu_i)_*\mathcal O_{\Gamma_i^\nu}/\mathcal O_{\Gamma_i}\bigr).
\tag{5}
$$

Thus $p_i=g_i+\delta_i$, and the joint budget is

$$
\boxed{\sum_i(g_i+\delta_i+b_i)\le16.}
\tag{6}
$$

In particular, the four centres have at most sixteen singular points in total, counted with repetition if a point is singular on more than one component. Their total intrinsic delta invariant and total restricted base length are at most sixteen. Intersections between distinct smooth components are not counted by $\delta_i$.

## Clifford inequality on an integral curve

The needed form of Clifford's inequality follows directly from Serre duality and the Hopf dimension inequality. This proof is included to avoid imposing an unnecessary Gorenstein assumption.

Let $C$ be a reduced integral projective curve over $\mathbf C$, with arithmetic genus $p$, and let $\mathcal F$ be a torsion-free rank-one sheaf. Every such curve is Cohen–Macaulay, and its dualizing sheaf $\omega_C$ is torsion-free of rank one. Suppose $h^0(\mathcal F)>0$ and $h^1(\mathcal F)>0$. Duality identifies

$$
H^1(C,\mathcal F)^*
=\operatorname{Hom}_C(\mathcal F,\omega_C).
\tag{7}
$$

Evaluation gives a bilinear map

$$
H^0(C,\mathcal F)\times
\operatorname{Hom}_C(\mathcal F,\omega_C)
\longrightarrow H^0(C,\omega_C).
\tag{8}
$$

It has no zero products: both a nonzero section and a nonzero homomorphism are nonzero at the generic point, since their sheaves are torsion-free of rank one. The Hopf inequality therefore gives

$$
h^0(\mathcal F)+h^1(\mathcal F)-1\le h^0(\omega_C)=p.
\tag{9}
$$

For completeness, the Hopf inequality here is elementary linear algebra over an algebraically closed field. If a linear map $U\otimes W\to Z$ has no decomposable nonzero tensor in its kernel, the projectivized kernel is disjoint from the Segre variety $\mathbf P U\times\mathbf P W$. The projective dimension theorem implies that its image has dimension at least $\dim U+\dim W-1$.

Define $\deg\mathcal F=\chi(\mathcal F)-\chi(\mathcal O_C)$. Riemann–Roch and (9) yield

$$
\boxed{2h^0(\mathcal F)\le\deg\mathcal F+2}
\quad\text{whenever }h^0(\mathcal F),h^1(\mathcal F)>0.
\tag{10}
$$

Consequently, if $h^0(\mathcal F)\ge R$ and $\deg\mathcal F<2R-2$, then $H^1(C,\mathcal F)=0$ and

$$
p\le\deg\mathcal F+1-R.
\tag{11}
$$

This applies to the possibly noninvertible image sheaf in (3).

## Application to the actual centre

For every exceptional prime $E$ dominating $\Gamma_i$, actual minimality gives $h^0(X,H-E)\le1$. A section of $A$ restricts to zero on $E$ exactly when it vanishes on the reduced integral centre $\Gamma_i$. Thus the image

$$
W_i=\operatorname{im}\bigl(H^0(Y,A)\longrightarrow H^0(\Gamma_i,L_i)\bigr)
\tag{12}
$$

has dimension at least $r-1$. These sections belong to $H^0(\Gamma_i,\mathcal F_i)$ and remain independent there. In particular, the evaluation map is nonzero generically, so its cokernel has finite length and (3) is well-defined.

The previously proved residual identity is

$$
\widehat c_2(Y)A+\frac32\sum_i t_i
=\frac{c-2V+24}{2}\le24.
\tag{13}
$$

Its terms are nonnegative, hence $\sum t_i\le16$ and $a_i\le r+14$. Also $c\ge0$ implies $r\ge122$. Therefore

$$
\deg\mathcal F_i=a_i-b_i\le a_i\le r+14<2(r-1)-2.
\tag{14}
$$

Apply (11) with $R=r-1$ first to $L_i$ and then to $\mathcal F_i$. Both first cohomology groups vanish. For the image sheaf, (11) gives

$$
p_i\le a_i-b_i-r+2=t_i-b_i.
\tag{15}
$$

Summing proves (4), and the normalization sequence gives (6).

The proof also gives an exact allocation of each degree excess. Write

$$
k_i=\dim\ker\bigl(H^0(Y,A)\to H^0(\Gamma_i,L_i)\bigr)\in\{0,1\},
\qquad
\epsilon_i=h^0(\Gamma_i,\mathcal F_i)-\dim W_i\ge0.
\tag{16}
$$

Riemann–Roch for $\mathcal F_i$ gives

$$
\boxed{t_i=p_i+b_i+\epsilon_i+1-k_i.}
\tag{17}
$$

Thus missing sections of the generated sheaf and injective restriction each consume part of the same absolute budget. This formula does not presume that $|A|$ is free.

## Hodge transfer and remaining point geometry

The [semismall Hodge-transfer note](minimum-selector-semismall-hodge-transfer.md) proves, in this four-$A_1$ case,

$$
h^{1,1}(X)=ih^{1,1}(Y)+4,
\qquad
h^{2,1}(X)=ih^{2,1}(Y)+\sum_i g_i.
\tag{18}
$$

Consequently the sharpened correction satisfies

$$
\boxed{
\bigl(h^{1,1}+h^{2,1}\bigr)(X)
-\bigl(ih^{1,1}+ih^{2,1}\bigr)(Y)
\le20-\sum_i(\delta_i+b_i).
}
\tag{19}
$$

This controls an actual intrinsic part of the special-centre geometry and the base scheme along each centre, while preserving the original contraction and minimum polarization exactly. It does not bound special points where the transverse singularity changes along a smooth centre, intersections of distinct smooth centres, isolated singularities of $Y$, or their contribution to the intersection cohomology of $Y$. It also does not identify the scheme-theoretic base on a union of intersecting centres with the sum of its restrictions to the separate components.

After the additional [generic period choice](generic-period-orthogonality-and-semismall-genus.md), all four normalization genera vanish. The centre budget then reads $\sum_i(\delta_i+b_i)\le16$, and the semismall Hodge-sum correction is exactly four. The stronger period choice is not needed for (4)–(19).

The earlier statement that normalization genus alone does not control singular-centre complexity remains correct as a statement about normalization genus alone. The new input here is the restriction space on the actual integral centre, together with Clifford's inequality for its torsion-free generated sheaf.
