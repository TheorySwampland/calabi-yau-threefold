# Involution, normal projection, and exceptional volume correction

Date: 2026-10-27. Status: semistability of the complete elliptic normal bundle gives a stronger inequality for the actual quadratic tangent extension. Its alternative requires ramification and consumes normalization-fiber length. Two large centers with a visible quadratic direction contribute at most seventeen to the actual moving-volume correction; a visible double-image center contributes at most twelve. The remaining exceptional image has degree at most three over its normalization image. These deductions await independent review. No moving family or universal primitive-volume bound is proved.

## Actual source and notation

Use the source and quotient of [the complete-polarization constraint](general-determinant-large-source-constraint.md):
\[
X\xrightarrow{q}Y\xrightarrow{j}V_H\subset\mathbf P^{s-1},
\qquad H=q^*A_Y,\qquad
d=H^3>8208,\qquad c=c_2(X)H\in[0,24].
\]
The established numerical identities are
\[
d=6s-\frac c2,\qquad
\sum_i h_i=4s,\qquad
\sum_i n_i=4,\qquad h_i\ge n_i,
\tag{1}
\]
where \(C_i\) are the disjoint fixed elliptic centers, \(h_i=HC_i\), and \(n_i=\deg(C_i\cap\Gamma)\). In particular \(s>1368\). The inequality \(h_i\ge n_i\) is the source-curve consequence proved in [branch control](general-determinant-base-branch-control.md).

For an exceptional non-nef center \(C\), write
\[
N_{C/X}=A\oplus A^{-1},\qquad
a=\deg A>h+n,\qquad h=HC,\qquad u=a-h.
\]
The negative quotient on its unique eligible section has degree \(-p\), and
\[
1\le p\le u-n,\qquad
a\le2h-2,\qquad
d\le4h\left(1+\frac1u\right)\le8h.
\tag{2}
\]
The actual quadratic tangent extension is
\[
0\longrightarrow T_C\simeq\mathcal O_C
\longrightarrow\mathcal T_A
\longrightarrow A^2
\longrightarrow0,
\qquad
0\ne\alpha_C\in H^1(A^{-2}).
\tag{3}
\]
Its nonzero class follows from the actual generation
\[
\Omega_{Y/V_H}(2A_Y)\text{ is globally generated}.
\tag{4}
\]

Let
\[
U=\operatorname{im}\!\left[H^0(X,H)\longrightarrow H^0(C,H_C)\right],
\qquad w=\dim U,
\qquad f:C\longrightarrow\mathbf P(U^*).
\]
The differential of the complete map on \(\mathcal T_A\) takes values in \(f^*T_{\mathbf P(U^*)}\). Indeed, its composition with the normal bundle of the linear span kills \(T_C\), and hence factors through \(A^2\to H_C^{\oplus(s-w)}\), which is zero. Denote this differential by
\[
\psi:\mathcal T_A\longrightarrow f^*T_{\mathbf P(U^*)}.
\tag{5}
\]
Its generic rank is one or two, because its restriction to \(T_C\) is generically nonzero.

The conclusions involving \(s\) will concern a selected large center:
\[
d<4h+36.
\tag{6}
\]
The preceding pencil theorem then gives
\[
\boxed{w\ge s-1.}
\tag{7}
\]
No immersion of \(f\) is assumed.

## Projection of a complete normal bundle

Here is the normal-bundle calculation used below, including ramification.

Let \(B\) be a smooth curve of genus \(\epsilon\in\{0,1\}\), with a free line bundle \(L_B\) of degree \(\delta\). A \(w\)-dimensional generating subspace defines
\[
i:B\longrightarrow\mathbf P^{w-1}.
\]
Write \(\rho\) for the degree of the zero divisor of \(di\), and let
\[
\mathcal N_i=
i^*T_{\mathbf P^{w-1}}/
\operatorname{sat}(di(T_B)).
\]
This is a vector bundle. Let \(N_{\mathrm{comp}}\) be the normal bundle of the complete embedding by \(L_B\), and put
\[
b=h^0(B,L_B)-w.
\]
The differential of linear projection gives an exact sequence
\[
0\longrightarrow\mathcal K
\longrightarrow N_{\mathrm{comp}}
\longrightarrow\mathcal N_i
\longrightarrow0,
\qquad
\operatorname{rk}\mathcal K=b,\qquad
\deg\mathcal K=b\delta+\rho.
\tag{8}
\]
To see the last term, first quotient the tangent-bundle projection by \(T_B\). Its kernel is \(L_B^{\oplus b}\), but its target has ramification torsion of length \(\rho\). Removing that torsion enlarges the kernel by exactly that length. This proves (8), including when \(i\) is not immersive.

For an elliptic \(B\), the complete normal bundle is semistable:
\[
\operatorname{rk}N_{\mathrm{comp}}=\delta-2,\qquad
\deg N_{\mathrm{comp}}=\delta^2,\qquad
\mu(N_{\mathrm{comp}})=\frac{\delta^2}{\delta-2}.
\tag{9}
\]
This is [Ein–Lazarsfeld, Theorem 4.1, p. 155](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Laz.Stab.Pic.Bunds.pdf#page=7), applied to the first principal-parts kernel and then dualized and twisted. Only the complete embedding is assigned this semistability; the projected normal bundle is not assumed semistable.

For \(B\simeq\mathbf P^1\), the complete normal bundle is
\[
N_{\mathrm{comp}}
\simeq\mathcal O_{\mathbf P^1}(\delta+2)^{\oplus(\delta-1)}.
\tag{10}
\]
One reference is [Coskun–Riedl, Corollary 2.6](https://homepages.math.uic.edu/~coskun/rc.pdf#page=5).

Now let \(g:C\to B\) be finite of degree \(\kappa\), with \(H_C=g^*L_B\), so \(h=\kappa\delta\). Suppose there is a nonzero map
\[
A^2\longrightarrow g^*\mathcal N_i.
\]
Saturate its image and take its inverse image under the pullback of (8). This produces a rank-\((b+1)\) subsheaf of \(g^*N_{\mathrm{comp}}\), of degree at least
\[
bh+\kappa\rho+2a.
\]
When \(B\) is elliptic, \(g\) is étale and preserves the semistability in (9). When \(B\) is rational, the pullback of (10) is a sum of equal-degree lines. The slope inequalities therefore give
\[
\boxed{
\begin{aligned}
2a+\kappa\rho
&\le \frac{h(3\delta-2w)}{\delta-2}
&&(\epsilon=1),\\
2a+\kappa\rho
&\le 3h-2\kappa w+4\kappa
&&(\epsilon=0).
\end{aligned}
}
\tag{11}
\]
This is a statement about the actual differential and a complete auxiliary embedding, with the ramification torsion retained.

## A quadratic direction seen by the complete map

Suppose \(\psi\) in (5) has generic rank two. Its quotient by the saturated tangent image gives a nonzero map from \(A^2\) to the saturated normal bundle of \(f\).

First apply (11) with \(B=C\), \(g=1\), and \(i=f\). If \(r_f\) is the ramification degree of \(f\), then
\[
\boxed{
2a+r_f\le\frac{h(3h-2w)}{h-2}.
}
\tag{12}
\]
In particular,
\[
u\le\frac{h(h-2w+4)}{2(h-2)}
=\frac h2-w+3+\frac{6-2w}{h-2}.
\]
For a large center, (7) and \(w>3\) give
\[
\boxed{
u<\frac h2-s+4,\qquad
h>2s-6.
}
\tag{13}
\]
Thus the threshold for a visible quadratic normal direction is approximately \(d/3\), rather than the previous \(d/4\) degree selection.

There is a stronger restriction if the curve map has degree greater than one onto its image. Let \(D=f(C)\), let \(B=D^\nu\), and factor
\[
C\xrightarrow{g}B\xrightarrow{i}D\subset\mathbf P^{w-1}.
\]
Put \(\kappa=\deg g\) and \(\delta=\deg D=h/\kappa\). Riemann–Hurwitz gives \(g(B)\le1\). The rank-two hypothesis makes the induced map
\[
A^2\longrightarrow g^*\mathcal N_i
\]
nonzero, so (11) applies to this factorization as well. Since \(a>h\), either line of (11) implies
\[
\delta>2w-4.
\tag{14}
\]
Together with \(h\le4s\) and \(w\ge s-1\), this proves
\[
\boxed{
\kappa\le2.
}
\tag{15}
\]

If \(\kappa=2\), then
\[
h>4s-12.
\]
The rational line of (11) gives \(2u\le h-4w+8\le12\). In the elliptic case, dropping ramification gives
\[
u\le\frac{\delta(\delta-2w+4)}{\delta-2}.
\]
Here \(\delta\le2s\), \(w\ge s-1\), and \(\delta\ge w\), so its right side is less than seven in the standing range. Integrality yields
\[
\boxed{
\kappa=2,\quad \operatorname{rank}_{\eta_C}\psi=2
\quad\Longrightarrow\quad
h>4s-12,\qquad u\le6,\qquad p\le6.
}
\tag{16}
\]

## A collapsed quadratic direction costs ramification

Suppose instead that \(\psi\) has generic rank one. Its image \(\mathcal B\) and kernel \(\mathcal L\) are line bundles on \(C\):
\[
0\longrightarrow\mathcal L
\longrightarrow\mathcal T_A
\longrightarrow\mathcal B
\longrightarrow0.
\]
The line \(\mathcal L\) is a subbundle of \((\Omega_Y|_C)^*\) annihilated by the complete-map differential. Thus
\[
\Omega_{Y/V_H}|_C\twoheadrightarrow\mathcal L^*.
\]
Equation (4) gives \(\deg\mathcal L\le2h\), and therefore
\[
\deg\mathcal B=2a-\deg\mathcal L\ge2u.
\]
The image \(\mathcal B\) lies in the saturated tangent line of \(f\), whose degree is \(r_f\). Hence
\[
\boxed{
\operatorname{rank}_{\eta_C}\psi=1
\quad\Longrightarrow\quad
r_f\ge2u.
}
\tag{17}
\]
In particular this alternative cannot occur when \(f\) is immersive. Every ramification point of \(f\) is a point at which the full source \(H\)-map has zero differential: the normal derivatives on \(X\) vanish along the fixed curve by the involution, and the remaining tangent derivative vanishes there as well.

There is also a normalization-fiber restriction. Let \(m\le6\) be the number of actual quadratic module generators beyond the unit. Every scheme fiber of \(j\) has length at most \(m+1\). Over a general geometric point of \(D\), the curve \(C\) has \(\kappa\) distinct inverse-image points. At each, the generic kernel \(\mathcal L\) is transverse to \(T_C\) and supplies a nonzero tangent vector in the finite normalization fiber. Each corresponding local Artin factor therefore has length at least two. Consequently
\[
\boxed{
2\kappa\le m+1\le7,\qquad \kappa\le3.
}
\tag{18}
\]
Using \(m=10-c/4-j_2\) and \(j_2\ge4\), the same argument gives
\[
\boxed{c\le28-8\kappa.}
\tag{19}
\]
Here \(j_2\) is the quadratic deficit, distinct from the normalization map.

Combining (15) and (18), every selected large exceptional center has image degree \(\kappa\le3\). A degree-three image can occur only in the collapsed-direction alternative and requires \(c\le4\).

## The singular image in the low-degree range

The ramification in (17) has a further intrinsic bound when
\[
\delta=\deg D\le2w-3.
\tag{20}
\]
The classical low-degree Castelnuovo estimate, used in [small-degree image selection](general-small-degree-image.md#normalization-and-sectional-genus), gives
\[
p_a(D)\le\delta-w+1.
\]
Let \(\epsilon=g(B)\) and \(\Delta=p_a(D)-\epsilon\). The ramification degree \(\rho\) of the normalization map \(i:B\to D\) satisfies \(\rho\le\Delta\). Indeed, at a branch of multiplicity \(m_b\), the derivative vanishes to order \(m_b-1\). The missing coefficients of orders \(1,\ldots,m_b-1\) in that branch's normalization give at least this many independent classes in the normalization quotient. Summing over all branches proves the inequality, including multibranch singularities.

Riemann–Hurwitz for \(g:C\to B\), followed by the chain rule, now gives
\[
r_f=2\kappa(1-\epsilon)+\kappa\rho
\le h-\kappa w+3\kappa(1-\epsilon).
\]
Therefore the collapsed alternative satisfies
\[
\boxed{
2u\le r_f
\le h-\kappa w+3\kappa(1-\epsilon)
\qquad(\delta\le2w-3).
}
\tag{21}
\]
For a birational image, \(\kappa=1\), \(\epsilon=1\), and
\[
\boxed{
2u\le r_f\le\Delta\le h-w.
}
\tag{22}
\]
Thus a selected center below the visible-direction threshold must have a singular, ramified complete-\(H\) image with a quantitatively large normalization defect. Nodes alone cannot provide the ramification required in (22).

For \(\kappa=3\), condition (20) holds automatically in the standing range, since \(\delta\le4s/3\) and \(w\ge s-1\). Equations (7) and (21) give
\[
\boxed{
h\ge3s-6,\qquad
p\le u\le\frac{h-3s+12}{2}.
}
\tag{23}
\]

## Actual multiplicity and volume contribution

The remaining statements use determinant degree at least two, so that every fixed determinant divisor is \(G\)-nef. For an exceptional negative curve, write \(e_i\) for the actual Samuel multiplicity of its determinant ideal. The full evaluation-ideal calculation in [actual curve multiplicity](general-determinant-curve-multiplicity-selection.md) gives
\[
\text{positive correction over }C_i\le e_i p_i,
\qquad
\sum_i e_i h_i\le\frac{10d-c}{6}=10s-c.
\tag{24}
\]
These bounds retain arbitrary transverse ideals, special-point contributions, and interactions with other base strata.

**Theorem.** If two selected large exceptional centers have generic rank two in (5), the total exceptional positive correction is at most seventeen.

**Proof.** Each has \(h_i>2s-6\). Equation (1) leaves total degree less than twelve for every other fixed center. Such a center cannot be non-nef by \(d\le8h_i\), so these two are the only exceptional negative supports.

Put \(n_{12}=n_1+n_2\). Equation (13), the total degree, and \(h_j\ge n_j\) on the other centers give
\[
u_1+u_2
<\frac{h_1+h_2}{2}-2s+8
\le6+\frac{n_{12}}2.
\]
Since \(p_i\le u_i-n_i\), integrality gives
\[
p_1+p_2\le5.
\]
Also (24) and \(h_i>2s-6\) imply
\[
e_1+e_2\le5.
\]
For two pairs of positive integers with these bounds,
\[
e_1p_1+e_2p_2\le4\cdot4+1\cdot1=17.
\]
Equation (24) proves the claim. \(\square\)

The same argument shows there cannot be three selected large centers with a visible quadratic direction.

**Corollary.** If a selected large center has \(\kappa=2\) and generic rank two in (5), the total exceptional positive correction is at most twelve.

Indeed, (16) leaves total degree less than twelve for all other fixed centers, so they are nef. Its own multiplicity satisfies \(e\le2\) by (24), because \(3h>12s-36>10s-c\). Since \(p\le6\),
\[
\boxed{\text{total exceptional positive correction}\le12.}
\tag{25}
\]

There is also a linear bound in the only possible degree-three case:
\[
\boxed{
\kappa=3
\quad\Longrightarrow\quad
\text{total exceptional positive correction}\le s+33.
}
\tag{26}
\]
To prove it, use (23). The selected center has \(h\ge3s-6\), so \(e\le3\). If \(e=1\), its contribution is at most \(s/2+6\). If \(e=2\), it is at most \(s+12\). If \(e=3\), the budget \(3h\le10s-c\) gives at most \(s/2+18\). Thus its contribution is at most \(s+12\).

All other fixed centers have degree at most \(s+6\). For any non-nef one, (2) and \(p_i\le u_i\) imply
\[
\frac{p_i}{h_i}\le\frac4{d-4h_i}
\le\frac4{2s-36}.
\]
Their combined contribution is at most
\[
\frac{4(10s-c)}{2s-36}\le21
\]
in the standing range. This proves (26).

For comparison, if the tautological map has degree four, its established degree lower bound and raw fourth power give the necessary total positive correction
\[
4\deg T-\xi^4
\ge\frac{4s+3c-92}{3}.
\tag{27}
\]
Thus a degree-three exceptional center leaves a required positive horizontal contribution of at least
\[
\boxed{\frac{s+3c-191}{3}.}
\tag{28}
\]
In particular, it cannot explain the degree-four volume gap once all horizontal contributions are known to be nonpositive. The bounds seventeen and twelve likewise leave a positive horizontal requirement of order \(s\).

## Remaining geometric step

The actual second-normal extension now yields both a stronger slope inequality and an explicit ramification alternative. A visible direction forces \(h>2s-6\); two such large centers have uniformly bounded total exceptional contribution. A visible double image has uniformly bounded contribution as well. A collapsed direction requires at least \(2u\) ramification and uses at least \(2\kappa\) points of scheme-theoretic normalization-fiber length, so \(\kappa\le3\).

The remaining potentially unbounded exceptional contribution can still come from a single dominant center with birational image, or from a collapsed direction over a double image. The degree-three collapsed case is bounded by (26) and must be supplemented by a substantial horizontal contribution in degree four. Neither the nonzero tangent extension nor the complete normal-bundle comparison forces the required moving family, bounds \(h\) from above, or settles the remaining horizontal term. The final unresolved step concerns these actual global configurations, not a failure to track the base ideal.
