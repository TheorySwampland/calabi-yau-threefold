# Control of the actual determinant-base curve

Date: 2026-10-27. Status: a globally generated twist, a degree-and-contact reduction for the actual non-nef curve, a bound on the number of large horizontal base components, and exclusion of non-nef fixed exceptional divisors in determinant degree four. Smooth reduced and ordinary-power base models also admit an exact correction calculation. These deductions await independent review. The actual base is not known to satisfy those models, and primitive volume remains unbounded by the present argument.

## Setting

Work in the persistent all-elliptic, nonisotropic branch, with
\[
d=H^3>8208,\qquad 0\le c=c_2(X)H\le24,\qquad
s=\frac d6+\frac c{12}.
\]
The [actual corrected quotient bundle](general-finite-image-volume-selection.md) is
\[
0\longrightarrow \mathcal O_Z(L-B)
\longrightarrow G
\longrightarrow\mathcal I_\Delta(L)
\longrightarrow0,\qquad
N=\det G=2L-B.
\tag{1}
\]
Here \(Z\) is a smooth Calabi–Yau threefold, \(L,N\) are nef and big, and
\[
2B=\sum_iE_i,\qquad
\Delta=\Gamma_0\cup f_1\cup\cdots\cup f_4.
\]
Each \(E_i\) is the ruled exceptional surface over a fixed elliptic curve \(C_i\subset X\). Put
\[
h_i=HC_i,\qquad n_i=\deg(\Gamma\cap C_i),\qquad
\sum_i h_i=\frac{2d+c}{3},\qquad \sum_i n_i=4.
\tag{2}
\]

Let
\[
V=H^0(Z,G),\qquad
W=\operatorname{im}\left(\bigwedge^2V\to H^0(Z,N)\right),
\]
and let \(\mathcal B\) be the rank-at-most-one evaluation scheme of \(V\). Write
\[
r=\deg(Z\dashrightarrow\Sigma),\qquad
k=\deg(\mathbf P_Z(G)\dashrightarrow T).
\]
The [evaluation-volume theorem](general-quotient-evaluation-volume.md) gives
\[
\dim\Sigma=3,\qquad \dim T=4,\qquad
k=r\mu\le4,\qquad 3\deg T\ge4s-29.
\tag{3}
\]
If \(k=4\), or if \(k=3,c=24\), there is an actual integral curve \(C\subset\mathcal B_{\mathrm{red}}\) on which \(G\) is not nef. The nonisotropic hypothesis excludes the core and the four arms of \(\Delta\).

No assertion below transfers the selected-line projection budget to \(\mathcal B\).

## The branch and contact reduction

The [branch-control calculation](general-determinant-base-branch-control.md) proves a useful generation statement:
\[
\boxed{\mathcal I_\Delta(2L)\text{ is globally generated},
\qquad G(L)\text{ is globally generated}.}
\tag{4}
\]
Its proof uses the actual normalization algebra: subtract the restrictions of its additional quadratic generators to \(\Gamma_Y\simeq\mathbf P^1\), then pull the resulting generators of \(\mathcal I_{\Gamma_Y}(2A)\) to \(Z\). The intrinsic ideal pullback is exactly \(\mathcal I_\Delta\), including the four arms. Vanishing for \(N\) lifts those generators through (1) twisted by \(L\).

For an integral curve \(C\) not contained in the exceptional surface or \(\Delta\), let \(\overline C\) be its normalization and set
\[
l=LC,\qquad b=BC,\qquad g=g(\overline C).
\]
Let \(z\) be the zero degree of the pulled-back Serre section. Saturation of (1) gives
\[
0\longrightarrow \mathcal O_{\overline C}(L-B)(Z_C)
\longrightarrow G|_{\overline C}
\longrightarrow\mathcal O_{\overline C}(L)(-Z_C)
\longrightarrow0,
\qquad \deg Z_C=z.
\tag{5}
\]
The degrees of the outer lines are \(l-b+z\) and \(l-z\). Therefore
\[
0\le b\le2l,\qquad z\le2l,\qquad
G|_C\text{ non-nef}\Longrightarrow
\bigl(z>l\ \text{or}\ b>l+z\bigr).
\tag{6}
\]

The two alternatives have different geometric meanings.

* If \(z>l\), every quotient projection section vanishes on \(C\). Thus \(C\) lies over an additional component of the selected-line inverse image, and
  \[
  1\le l\le6,\qquad l<z\le2l\le12.
  \tag{7}
  \]
  The normalized-contact estimate and the genus bound for \(\Gamma_Y\cup C_Y\) sharpen this to
  \[
  \boxed{
  \overline C\simeq\mathbf P^1,\qquad z=l+1,\qquad
  G|_{\overline C}\simeq\mathcal O(NC+1)\oplus\mathcal O(-1).
  }
  \tag{7a}
  \]
  Indeed, \(g+z-1\le p_a(\Gamma_Y\cup C_Y)\le l\), and (5) then splits because its positive subline has degree \(NC+1\). Its reduced source inverse curve has \(H\)-degree \(2l\le12\).
* If \(b>l+z\), the actual finite flat double cover
  \[
  D=\overline C\times_Z\widetilde X
  \]
  has
  \[
  p_a(D)=2g-1+b,\qquad
  \omega_D(-H)=\pi^*(\omega_{\overline C}\otimes(B-L)|_{\overline C}).
  \tag{8}
  \]
  Finite duality transfers a section of the latter sheaf to the reduced source image. Hence
  \[
  \boxed{d\le8l}
  \tag{9}
  \]
  unless
  \[
  \boxed{
  \overline C\simeq\mathbf P^1,\quad b=l+1,\quad z=0,\quad
  G|_{\overline C}\simeq\mathcal O(l)\oplus\mathcal O(-1).
  }
  \tag{10}
  \]
  This exact exception has \(NC=l-1\), is disjoint from \(\Delta\), and requires the Serre extension to split after restriction. Its double lift has arithmetic genus \(l\) and no section of \(\omega_D(-H)\).

Thus every non-nef horizontal curve with \(LC<d/8\), including every contact component, has rational normalization and negative quotient degree exactly minus one. These two rational alternatives have different Serre contacts, but the same sign in the smooth base-correction formula.

There is also an exact limit to the contact source-curve construction. The full source normalization module is generated by its unit and degree-two elements, using the invariant generators and the anti-invariant Ulrich module. Therefore every proper pure Cohen–Macaulay curve subscheme \(T\) of the scheme-theoretic inverse image of the selected line satisfies
\[
H^1(T,\mathcal O_T(H))=0.
\tag{10a}
\]
After finite pushforward to the line, this follows by twisting the degree-two generator presentation by one; its kernel has no second cohomology on \(\mathbf P^1\). In particular, the union of the selected \(\Gamma\) with such a reduced inverse curve cannot supply the required dualizing section by itself.

The exceptional-surface part of the same calculation proves
\[
h_i\ge n_i,
\tag{11}
\]
and, if \(G|_{E_i}\) is not nef, a positive normal line on \(C_i\) has degree strictly greater than \(h_i+n_i\). Its negative conormal quotient gives an lci ribbon and an actual source-curve obstruction:
\[
\boxed{G|_{E_i}\text{ non-nef}\Longrightarrow d\le48h_i.}
\tag{12}
\]
In particular, every \(E_i\) with \(h_i<d/48\) is \(G\)-nef. This already excludes every exceptional surface whose fixed center maps entirely to the selected line, since those centers have total \(H\)-degree at most six.

## A horizontal base-degree budget

There is a separate budget for the actual determinant base. It grows with \(d\), unlike the constant projection budget.

Let \(F_W\) be the divisorial fixed part of \(W\) on \(Z\). The corresponding source system has no fixed divisor. A horizontal fixed divisor on \(Z\) would pull back and push down to a fixed divisor of that source system. Consequently
\[
F_W=\sum_i a_iE_i,\qquad a_i\in\mathbf Z_{\ge0}.
\tag{13}
\]
Put
\[
M=N-F_W.
\]
The resulting system in \(|M|\) has no fixed divisor and gives the same three-dimensional image. Choose two general members. Their intersection is an effective curve cycle, containing every one-dimensional base component with positive multiplicity.

The relevant intersections are
\[
LN^2=\frac{10d-c}{6},\qquad
LNE_i=h_i,\qquad N^2E_i=4h_i,\qquad
LE_i^2=-2h_i,\qquad E_iE_j=0\quad(i\ne j).
\tag{14}
\]
For example, \(B|_{E_i}=-\mathcal O_{E_i}(1)\) and \(L|_{E_i}=\pi_i^*H_i\), giving the last two numerical identities.

Let \(C_\alpha\) be the distinct horizontal curve components of \(\mathcal B_{\mathrm{red}}\), meaning components not contained in \(\bigcup_iE_i\). They remain base curves after the fixed part is removed. Intersecting the effective cycle above with nef \(L\) gives
\[
\boxed{
\sum_\alpha LC_\alpha
\le LM^2
=\frac{10d-c}{6}
-2\sum_i a_i(a_i+1)h_i.
}
\tag{15}
\]
The same argument includes generic intersection multiplicities if desired.

In particular, there are at most thirteen horizontal base components satisfying \(LC_\alpha\ge d/8\):
\[
\#\{\alpha:LC_\alpha\ge d/8\}
\le \frac8d\,LM^2
\le\frac{40}{3}-\frac{4c}{3d}<14.
\tag{16}
\]
This bounds their number, not their degrees or genera.

Likewise (2) and (12) give
\[
\#\{i:G|_{E_i}\text{ is non-nef}\}
\le\frac{48}{d}\sum_i h_i
=32+\frac{16c}{d}<33.
\tag{17}
\]
Thus at most thirty-two exceptional surfaces can support the remaining negativity. These counts do not enumerate formats or assert that the full determinant base is finite.

## Fixed exceptional divisors in degree four

For determinant degree \(r=4\), one can exclude non-nefness on every divisorial fixed component.

**Proposition.** If \(r=4\) and \(d>8208\), then
\[
a_i>0\quad\Longrightarrow\quad h_i<d/48.
\tag{18}
\]
Consequently \(G|_{E_i}\) is nef for every fixed component of \(W\).

**Proof.** The movable system in \(|M|\) has the same generic degree \(r\) onto \(\Sigma\), so
\[
r\deg\Sigma\le\operatorname{vol}(M).
\]
The nef-intersection volume inequality used in [the projective-hull calculation](general-quotient-projective-hull.md) gives
\[
\operatorname{vol}(M)
\le \frac{(MN^2)^3}{(N^3)^2},
\qquad
MN^2=2d-c-4\sum_i a_i h_i.
\tag{19}
\]
This use of volume does not assume that \(M\) is nef.

If some \(a_i>0\) and \(h_i\ge d/48\), then
\[
MN^2\le2d-c-\frac d{12}.
\]
For \(T>d/12\), the function \((T-d/12)^3/T^2\) is increasing. Since \(T=N^3=2d-c\le2d\), (19) implies
\[
\operatorname{vol}(M)
\le 2d\left(\frac{23}{24}\right)^3
=\frac{12167}{6912}d.
\tag{20}
\]
On the other hand, the [finite determinant-image theorem](general-determinant-finite-selection.md) gives
\[
3\deg\Sigma\ge4\dim W-17\ge8s-45.
\]
With \(r=4\),
\[
4\deg\Sigma\ge\frac{16}{9}d+\frac89c-60
\ge\frac{16}{9}d-60.
\tag{21}
\]
Combining (20)–(21) would force
\[
\frac{121}{6912}d\le60,\qquad
d\le\frac{414720}{121}<3428,
\]
contrary to the standing range. This proves (18); (12) gives nefness. \(\square\)

There is also a support consequence. Suppose \(r=4\) and a non-nef curve lies on \(E_i\). It cannot lie on a fixed component by the proposition, and (12) requires \(h_i\ge d/48\). The quotient projection map \(\alpha_i\) on the fixed center is generically nonzero: otherwise \(h_i\le6\), already excluded.

Over the open subset where \(\alpha_i\) is nonzero, [exceptional evaluation](general-quotient-evaluation-base.md#exceptional-evaluation) identifies the determinant base with
\[
\mathbf P(\operatorname{coker}\beta_i),
\qquad
\beta_i:K_i\longrightarrow H_i(P_i)\otimes N_{C_i/X}^*.
\tag{22}
\]
A curve contained in a ruling fiber is nef for \(G\). Thus the non-nef curve must dominate \(C_i\). Generic rank two for \(\beta_i\) would leave no such base curve, while generic rank zero would make all of \(E_i\) a fixed divisor. Its generic rank is therefore one. The base has precisely one point in the general ruling fiber.

The closure is the section associated to the saturated rank-one image of \(\beta_i\), and is a smooth elliptic curve isomorphic to \(C_i\). Hence in determinant degree four every exceptional non-nef curve is this unique section on one of the at most thirty-two eligible exceptional surfaces. Other special ruling fibers can lie in the base, but do not contribute a negative quotient.

## What the elementary transform controls

The [tautological-contraction calculation](general-determinant-tautological-contraction.md) supplies an actual correction formula. Let
\[
P=\mathbf P_Z(G),\qquad \xi=\mathcal O_P(1).
\]
If the full tautological base is a disjoint reduced union of smooth curves \(\gamma_j\) and reduced points, blowing it up gives
\[
k\deg T=\xi^4+\sum_j\delta_j-\#\{\text{base points}\},
\]
\[
\delta_j=2g(\gamma_j)-2-(\pi^*N)\gamma_j-2\xi\gamma_j,
\qquad
\xi^4=\frac{2(d-c-12)}3.
\tag{23}
\]
Generation of the first normal terms gives
\[
\delta_j\le-\xi\gamma_j.
\tag{24}
\]
Thus a nonnegative tautological quotient cannot increase the moving fourth power in this model. For either rational alternative (7a) or (10), the exact value is
\[
\delta_j=-NC\le0.
\tag{25}
\]
In the disjoint branch alternative (10), this is \(1-l\).

This remains true for a specific nonreduced model. If the full evaluation image is the kernel of an invertible quotient on \(\mathcal O_Z/\mathcal I_C^m\), for a smooth curve \(C\), its generated transform on \(\operatorname{Bl}_C Z\) changes the fourth power by
\[
\boxed{
\delta_{m,C}
=m^3(2g(C)-2)-m^2(NC+2\deg Q).
}
\tag{26}
\]
For a rational quotient of degree minus one,
\[
\delta_{m,C}=-m^2NC-2m^2(m-1)\le0
\tag{27}
\]
for every \(m\ge1\). The same sign for nonnegative quotient degree follows from generation of the evaluation image on the reduced curve. Thus ordinary powers of these smooth ideals do not provide a positive correction.

If all negative components in either stated full-base model are the rational alternatives (7a) or (10), one gets
\[
k\deg T\le\xi^4.
\]
Then (3) excludes \(k=4\), and gives \(c\le20\) when \(k=3\). No nefness of the original \(G\) is needed for this conditional conclusion.

In the reduced smooth full-base model, (4) strengthens (24) to \(\delta_j\le(\pi^*L)\gamma_j\). A degree-four tautological map consequently requires
\[
\boxed{
\sum_{\delta_j>0}(\pi^*L)\gamma_j
\ge\frac{2d+10c-276}{9}.
}
\tag{28}
\]
The positive-correction support must therefore carry a degree growing linearly with \(d\). This lower bound is compatible with the upper budget (15); it does not close the volume estimate.

## Remaining requirement

The remaining obstruction is more specific than the original unbounded determinant base.

* Every horizontal non-nef component of degree less than \(d/8\) has rational normalization and negative quotient degree minus one. Contact components have degree at most six and the exact split form (7a); the remaining low-degree branch components have (10).
* There are at most thirteen horizontal base components of degree at least \(d/8\). Their degrees and genera are not uniformly bounded.
* An exceptional non-nef component lies over one of at most thirty-two centers of degree at least \(d/48\). In determinant degree four it is a smooth elliptic base section, and no divisorial fixed component can support the negativity.
* Both rational alternatives contribute no positive correction for a smooth reduced base or an ordinary-power elementary transform. The actual evaluation ideal can still have singular or intersecting components, general transverse ideals, and rank-zero strata.

These are restrictions on actual curves and the actual evaluation scheme. They do not bound their unresolved transverse structure, do not force a covering family, and do not supply a bounded-volume source divisor. In particular, they do not yet prove finiteness of deformation classes or construct an unbounded family satisfying the original strict Calabi–Yau conditions.

Continuation on 2026-10-27, thirty-seventh batch: The [full evaluation-ideal formula](general-determinant-evaluation-segre.md) localizes all positive moving-volume correction to negative quotient curves without assumptions on the original ideal strata. The [invariant-ribbon bound](general-determinant-high-curve-selection.md) improves d≤48h to d≤8h, leaves at most five eligible exceptional centers, and extends fixed-divisor nefness to determinant degree at least two in the unbounded range.
