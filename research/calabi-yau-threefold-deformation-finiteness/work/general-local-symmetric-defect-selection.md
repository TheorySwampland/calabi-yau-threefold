# Local symmetric defect and singular-curve correction

Date: 2026-10-25. Status: a complete proposed local growth argument and an exact curve-index calculation, with an actual zero-index example. The new deductions await independent review. Together with the [reflexive-duality selection mechanism](general-reflexive-duality-selection.md), the growth criterion gives a rational selector when a suitable isolated cone germ occurs. It does not establish unrestricted deformation finiteness.

## Result

For a three-dimensional isolated Gorenstein singularity \((R,\mathfrak m)\), set
\[
E_m=(\operatorname{Sym}^m\Omega_R^1)^{**},
\qquad r_m=\binom{m+2}{2},
\qquad d_m=\operatorname{length}_R\operatorname{Ext}^1_R(E_m,R).
\tag{LD1}
\]
The following criterion produces a positive normalized defect of cubic order, independently of the sign of a global virtual Euler number.

**Cone criterion.** Let \(S\) be a smooth projective surface, let \(H\) be ample, and assume its section cone is normal and Gorenstein, smooth away from its vertex, with punctured cone
\[
U=\operatorname{Tot}(\mathcal O_S(-H))^\times.
\]
For instance, this geometric description holds for a projectively normal embedding by \(H\). Write
\[
a=H^2,\qquad b=c_1(S)H,\qquad s=c_1(S)^2,\qquad e=c_2(S),
\qquad D=\frac{b^2}{9}-\frac{a(s-e)}6.
\tag{LD2}
\]
If \(D>0\), then
\[
\boxed{
\liminf_{m\to\infty}\frac{d_m}{r_m m^3}
\ge\frac{2D^{3/2}}{3a^2}>0.
}
\tag{LD3}
\]
This is a numerical criterion on the polarized surface, rather than a classification by the defining equations of the cone.

For the anticanonical cone over a smooth del Pezzo surface of degree \(3\le d\le8\), the hypotheses hold and \(D=2d(1-d/9)>0\). In degree four the cone is an isolated complete intersection of two quadrics in \(\mathbf A^5\), and the explicit estimate
\[
\boxed{
d_m\ge r_m\frac{m^2}{3}
\left(\left\lfloor\frac m2\right\rfloor+1\right)
\ge\frac{m^5}{12}
\qquad(m\ge1)
}
\tag{LD4}
\]
holds. This includes an actual embedding-dimension-five canonical germ left open by the sign restriction of the earlier [dual-ideal argument](general-dual-ideal-singular-selection.md#embedding-dimension-five), and also applies to non-complete-intersection anticanonical cones in degrees five through eight.

The curve calculation has a different outcome. A smooth hypersurface singular curve has an explicit dual-ideal correction, but this correction need not be positive even for a projective canonical target with a smooth strict crepant Calabi–Yau source, a nef Chern-zero class of numerical dimension two, and no fully null prime. The construction below gives an elliptic curve for which every correction is zero.

## Punctured-cone identity

Let \(\tau:U\to S\) be the punctured line-bundle projection. There is a rank-three vector bundle \(\mathcal W\) on \(S\), the Atiyah extension of the line bundle, such that
\[
0\longrightarrow\Omega_S^1\longrightarrow\mathcal W
\longrightarrow\mathcal O_S\longrightarrow0,
\qquad
\Omega_U^1\simeq\tau^*\mathcal W.
\tag{LD5}
\]
Indeed, in local fiber coordinates the relative form \(dt/t\) changes on overlaps by \(d\log g_{ij}\). These transition terms give exactly the extension in (LD5). In particular,
\[
c_1(\mathcal W)=-c_1(S),\qquad c_2(\mathcal W)=c_2(S).
\tag{LD6}
\]

Let \(\mathcal E_m\) denote the corresponding reflexive sheaf on the affine cone. It restricts to \(\operatorname{Sym}^m\Omega_U^1\). Local duality at its Gorenstein vertex identifies the Matlis dual of \(H^2_{\mathfrak m}(E_m)\) with \(\operatorname{Ext}^1_R(E_m,R)\). The affine puncture sequence and the fact that the cone is affine therefore give
\[
d_m=\dim_{\mathbf C}H^1(U,\operatorname{Sym}^m\Omega_U^1).
\tag{LD7}
\]
The local Ext module has finite length because \(E_m\) is locally free away from the isolated vertex. A possible grading shift of the Gorenstein canonical module does not alter its length.

The morphism \(\tau\) is affine, with
\[
\tau_*\mathcal O_U=\bigoplus_{k\in\mathbf Z}\mathcal O_S(kH).
\]
Thus (LD5) and (LD7) yield the exact identity
\[
\boxed{
d_m=\sum_{k\in\mathbf Z}
h^1\bigl(S,\operatorname{Sym}^m\mathcal W(kH)\bigr).
}
\tag{LD8}
\]
For fixed \(m\), positive twists vanish in degree one by Serre vanishing; sufficiently negative twists vanish by surface Serre duality followed by Serre vanishing. Hence this is a finite sum. There is no cancellation between the summands.

## Surface Riemann–Roch

For any rank-three vector bundle \(\mathcal W\), the splitting principle gives
\[
\frac{c_1(\operatorname{Sym}^m\mathcal W)}{r_m}
=\frac m3c_1(\mathcal W),
\]
\[
\frac{\operatorname{ch}_2(\operatorname{Sym}^m\mathcal W)}{r_m}
=\frac{m(m+1)}{12}c_1(\mathcal W)^2
-\frac{m(m+3)}{12}c_2(\mathcal W).
\tag{LD9}
\]
One can obtain the coefficients directly by averaging the weights \(a_1x_1+a_2x_2+a_3x_3\) over all triples \(a_1+a_2+a_3=m\): the averages of \(a_i\), \(a_i^2\), and \(a_i a_j\), for \(i\ne j\), are respectively \(m/3\), \(m(m+1)/6\), and \(m(m-1)/12\).

Insert (LD6) and (LD9) in surface Riemann–Roch. For every integer \(k\),
\[
\boxed{
\frac{\chi(S,\operatorname{Sym}^m\mathcal W(kH))}{r_m}
=\chi(\mathcal O_S)+\frac a2k^2
+\left(\frac12-\frac m3\right)bk
+\frac{m^2(s-e)-m(s+3e)}{12}.
}
\tag{LD10}
\]
For \(k/m\) in a fixed compact interval, the right side is
\[
m^2P(k/m)+O(m),
\qquad
P(t)=\frac a2t^2-\frac b3t+\frac{s-e}{12},
\tag{LD11}
\]
with a uniform error. The discriminant of \(P\) is \(D\) from (LD2). If \(D>0\), its two roots are
\[
t_\pm=\frac{b/3\pm\sqrt D}{a},
\]
and \(P<0\) on \((t_-,t_+)\). Since
\[
h^1(S,\mathcal F)\ge-\chi(S,\mathcal F)
\]
for every vector bundle \(\mathcal F\), (LD8) gives a lower bound by summing the negative Euler characteristics on any compact subinterval of this negative interval. Divide by \(r_m m^3\), take the Riemann-sum limit, and enlarge the subinterval to the two roots. The result is
\[
\liminf_{m\to\infty}\frac{d_m}{r_m m^3}
\ge\int_{t_-}^{t_+}-P(t)\,dt
=\frac{2D^{3/2}}{3a^2},
\]
which proves (LD3). The argument only uses negativity of the actual surface Euler characteristic; it requires no stability theorem for \(\mathcal W\).

## Anticanonical specialization

For a smooth del Pezzo surface with \(H=-K_S\), write \(d=H^2\). Then
\[
\chi(\mathcal O_S)=1,\qquad a=b=s=d,\qquad e=12-d,
\]
so the exact formula is
\[
\frac{\chi(S,\operatorname{Sym}^m\mathcal W(kH))}{r_m}
=1+\frac d2k(k+1)-\frac{dm}{3}k
+\frac{(d-6)m^2+(d-18)m}{6}.
\tag{LD12}
\]
Its leading polynomial has discriminant
\[
D=2d\left(1-\frac d9\right).
\tag{LD13}
\]
The section cone has a crepant resolution by the zero-section contraction
\[
\operatorname{Tot}(K_S)\longrightarrow C(S,-K_S),
\]
because the total space has trivial canonical bundle. For \(3\le d\le8\), the anticanonical embedding is projectively normal and the isolated cone is Gorenstein. Thus the criterion applies throughout this range. The degree-nine equality \(D=0\) is consistent with the scalar quotient cone over \((\mathbf P^2,\mathcal O(3))\); this argument asserts no positive bound in that case.

In degree four, (LD12) reads
\[
1+2k(k+1)-\frac{4m}{3}k-\frac{m^2}{3}-\frac{7m}{3}.
\tag{LD14}
\]
This convex quadratic in \(k\) is at most \(-m^2/3\) for \(0\le k\le m/2\) and \(m\ge1\), as follows by evaluating the two endpoints. Summing over the integer values in that interval proves (LD4). Using the full negative interval gives the sharper asymptotic statement
\[
\liminf_{m\to\infty}\frac{d_m}{r_m m^3}
\ge\frac{10\sqrt{10}}{81},
\qquad
\liminf_{m\to\infty}\frac{d_m}{m^5}
\ge\frac{5\sqrt{10}}{81}.
\tag{LD15}
\]

## Global use

Apply the [reflexive-duality theorem](general-reflexive-duality-selection.md) to a normal projective Gorenstein Calabi–Yau target \(Y\) with a smooth strict projective crepant source. Let \(\beta\) be nef of numerical dimension two, intrinsically Chern-zero, with ample restriction to a general sufficiently ample surface. Let \(W\) be its minimal rational envelope. Put
\[
\mathcal E_m=(\operatorname{Sym}^m\Omega_Y^{[1]})^{**},
\qquad
d_m(Y)=\operatorname{length}\mathcal Ext_Y^1(\mathcal E_m,\mathcal O_Y).
\]
The global argument establishes the higher-cohomology vanishing and tensor-section obstruction needed for selection, together with the paired identity, for \(L\in W\),
\[
\chi(Y,\mathcal E_m\otimes L)
+\chi(Y,\mathcal E_m^*\otimes L)
=\frac{r_mL^3}{3}+d_m(Y).
\tag{LD16}
\]
The intrinsic Chern-zero equations and the annihilation of singular-curve cycles are part of that theorem's setup. In particular, (LD16) does not replace a virtual cotangent class by a reflexive one without accounting for its singular support.

If one isolated germ of \(Y\) satisfies (LD2) with \(D>0\), then its local contribution is a nonnegative summand of \(d_m(Y)\), and (LD3) gives
\[
\frac{d_m(Y)}{r_m}\ge c m^3
\qquad(m\gg0)
\tag{LD17}
\]
for some \(c>0\). Bounded-error lattice approximants \(L_j=t_j\beta+O(1)\) have \(L_j^3=O(t_j^2)\). Choosing \(m_j=\lfloor t_j^{3/4}\rfloor\) preserves \(m_j=o(t_j)\), while the positive term in (LD17) dominates that cubic error. The paired Euler characteristic is therefore positive. If these lattice approximants lay outside the rational pseudoeffective span, both summands would be nonpositive by the vanishing and section obstruction, a contradiction. The existing small-fixed-part argument then gives a rational nef span of \(W\), with all retained rational null equations.

Thus a single suitable isolated cone germ supplies the general growth hypothesis, regardless of the other singularities allowed by the reflexive-duality theorem and regardless of a virtual Euler sign. This conclusion does not say that every isolated complete-intersection germ is such a cone. Neither deformation to an ordinary double point nor upper semicontinuity of these reflexive symmetric defects has been used or established here.

## Hypersurface singular curve

Let \(C\subset\operatorname{Sing}Y\) be a smooth projective curve, and suppose every point along \(C\) is a hypersurface point. Then
\[
\mathcal A=\Omega_Y^1\otimes\mathcal O_C,
\qquad J=\det\mathcal A
\]
is a rank-four vector bundle: locally the hypersurface differential is zero on the reduced singular curve. In the cotangent auxiliary space \(V=\mathbf P_Y(\Omega_Y^1)\), its inverse image
\[
B=\mathbf P_C(\mathcal A)
\]
is a smooth fourfold and a Cohen–Macaulay divisor. Use the quotient convention, with tautological class \(\theta\), and write \(p:B\to C\). Then
\[
\omega_B=p^*(K_C\otimes J)\otimes\mathcal O_B(-4\theta).
\tag{LD18}
\]
In the [dual-ideal exact sequence](general-dual-ideal-singular-selection.md#a-positive-codimension-one-fiber), the actual quotient is \(\omega_B(3\theta)\). For \(m\ge1\),
\[
p_*\omega_B((m+3)\theta)
=\operatorname{Sym}^{m-1}\mathcal A\otimes K_C\otimes J,
\qquad R^{i>0}p_*=0.
\tag{LD19}
\]
If a twist \(L\) satisfies \(LC=0\), it does not change this Euler characteristic. Curve Riemann–Roch gives, with \(g=g(C)\),
\[
\boxed{
\Delta_m(C)
=\binom{m+2}{3}
\left[g-1+\frac{m+3}{4}\deg J\right],
\qquad
\frac{\Delta_m(C)}{r_m}
=\frac{m(g-1)}3+\frac{m(m+3)}{12}\deg J.
}
\tag{LD20}
\]
The quotient in (LD19) has no cohomology in degrees at least two because it is a vector bundle on a curve. Thus this is an actual correction compatible with the earlier higher-cohomology transfer, rather than a formal index alone. Its sign is controlled by \(\deg J\), and, when that degree is zero, by \(g-1\).

For generic transverse \(A_1\) type, set
\[
N^*=\ker(\mathcal A\to\Omega_C^1).
\]
The quadratic term of the hypersurface equation is intrinsically a section of \(\operatorname{Sym}^2N^*\otimes J^{-1}\); here adjunction and \(K_Y\simeq\mathcal O_Y\) identify the equation line with \(J^{-1}\). Since \(\det N^*=J\otimes K_C^{-1}\), its Hessian determinant is a section of
\[
J^{-1}\otimes K_C^{-2}.
\]
Let \(Z\) be its effective zero divisor. It follows that
\[
\deg J=-2\deg K_C-\deg Z,
\]
and hence
\[
\boxed{
\frac{\Delta_m(C)}{r_m}
=\frac{m(m+2)(1-g)}3
-\frac{m(m+3)}{12}\deg Z.
}
\tag{LD21}
\]
Transverse jumps lower this correction. In a constant \(A_1\) family it is positive for a rational curve, zero for an elliptic curve, and negative for a curve of genus greater than one.

A further formula is available under an explicit graded-gluing assumption. Suppose, after a finite étale cover of \(C\), the transverse ADE family is a weighted-homogeneous hypersurface in
\[
\operatorname{Tot}\!\left(\bigoplus_{i=1}^3M^{w_i}\right),
\]
with equation valued in \(M^q\). Put \(\delta=\sum_iw_i-q\). Adjunction gives \(K_C=M^\delta\) and \(J=M^{-q}\). For ADE equations, \(q/\delta=h\), their Coxeter number; equivalently the normalized residue form has weight \(1/h\), as in [Givental–Milanov, §1](https://math.berkeley.edu/~giventh/papers/ade.pdf). Therefore
\[
\deg J=-h\deg K_C,
\qquad
\frac{\Delta_m(C)}{r_m}
=\frac{m(1-g)[h(m+3)-2]}6.
\tag{LD22}
\]
The degree identity descends through the finite étale cover. No reduction of arbitrary nonlinear equisingular gluing to this graded form is asserted.

## Actual elliptic zero example

Choose a projective nodal Enriques surface \(T\), containing a smooth \((-2)\)-curve \(R\). Its étale K3 cover \(S\to T\) has two disjoint lifts \(R_1,R_2\), exchanged by the free Enriques involution \(\sigma\). This construction and the splitting of a nodal curve are described in [Hulek–Schütt, §3.5–3.6](https://arxiv.org/pdf/0912.0608#page=12).

For an elliptic curve \(E\), form
\[
X=(S\times E)/\langle(\sigma,-1_E)\rangle.
\tag{LD23}
\]
This is the Enriques Calabi–Yau threefold of [Hashimoto–Kanazawa, Example 3.5](https://arxiv.org/pdf/1409.7601#page=8). The action is free, preserves the holomorphic three-form, and has no invariants in \(H^1(\mathcal O)\) or \(H^2(\mathcal O)\). Thus \(X\) is smooth, projective, and strict Calabi–Yau.

Contract \(R_1\) and \(R_2\) equivariantly to obtain \(S_0\), and put
\[
Y=(S_0\times E)/\langle(\sigma,-1_E)\rangle.
\tag{LD24}
\]
The involution on \(S_0\) remains free: its only newly created points are exchanged. Consequently the map \(f:X\to Y\) is projective and crepant, and
\[
\operatorname{Sing}Y=C\simeq E
\]
is a constant transverse \(A_1\) curve. Its local product structure is globally trivial along \(C\): one of the two exchanged nodes upstairs identifies its copy of \(E\) with \(C\). It follows that
\[
\Omega_Y^1\otimes\mathcal O_C\simeq\mathcal O_E^{\oplus4},
\qquad J\simeq K_C\simeq\mathcal O_E.
\tag{LD25}
\]

Let \(T_0=T/R\). The morphism \(Y\to T_0\) is an equidimensional elliptic fibration. For an ample real class \(A\) on \(T_0\), let \(\beta\) be its pullback. Then \(\beta\) is nef with \(\nu(\beta)=2\), and
\[
c_Y\beta=c_2(X)f^*\beta=0.
\tag{LD26}
\]
To see this, pull back to the finite étale cover \(S\times E\): the second Chern class comes from \(S\), and multiplying it by a divisor pulled back from \(S\) gives zero by dimension. No prime divisor of \(Y\) is fully \(\beta\)-null. Such a prime cannot map to a point of \(T_0\), because all fibers are one-dimensional; on a divisor mapping onto a curve or onto \(T_0\), the pullback of an ample class is not numerically trivial. The established [null-incidence theorem](general-null-incidence-selection.md) therefore supplies the ample-section hypothesis in this example.

The target is locally complete intersection, and \(\eta_{\mathrm{vir}}(Y)=0\): on its finite étale cover \(S_0\times E\), the virtual tangent class is the sum of the virtual tangent class pulled back from \(S_0\) and the trivial tangent line of \(E\). Its third Chern class vanishes by the dimension of \(S_0\). Equations (LD20) and (LD25) now give
\[
\boxed{\Delta_m(C)=0\quad\text{for every }m\ge1.}
\tag{LD27}
\]
This is an actual geometric obstruction to universal strict positivity of the curve correction under the stated hypotheses. The example already has a fibration and rational nef Chern-zero classes; it is not a counterexample to selection or finiteness.

## Remaining boundary

The cone criterion gives a growth mechanism for local symmetric reflexive defects, and (LD4) supplies an explicit embedding-dimension-five instance with no global Euler-sign restriction. A theorem forcing comparable growth for every nonrigid isolated canonical germ remains open here. In particular, no uniform deformation or specialization argument for \(\operatorname{Ext}^1\) of reflexive symmetric powers has been supplied.

For a target whose singular set consists only of hypersurface curves, the index (LD20) is exact but has no universal positive sign. A new geometric input would have to use the zero or negative case—for example to force a fibration or another rational Chern-zero class—rather than assume that the curve dual-ideal correction is always positive. The elliptic example shows why the growth criterion and the curve-index calculation should be kept distinct.
