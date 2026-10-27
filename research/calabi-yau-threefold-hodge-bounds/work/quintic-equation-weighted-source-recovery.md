# Quintic equation recovery on the weighted source

Date: 2026-10-27. Status: new consequence of the accepted actual multiplication and moving-curve trace results, pending separate mathematical review. Quintic equations recover a nonempty ambient open of the actual minimum-selector source, including when Francia cycles require primitive quartic generators. Consequently the weight-minus-five integration kernel is zero. A nonzero tangent in that weight, if present, is already primarily obstructed. No volume bound or vanishing of the entire weight-minus-five tangent space is asserted.

## Result

Let

$$
R=P/I=\bigoplus_{n\ge0}H^0(X,nH),\qquad
V=H^3\ge730,\qquad Y=\operatorname{Proj}R
\tag{1}
$$

be the actual nonfibred minimum-selector source, with its minimal weighted polynomial presentation. The accepted [weighted ring theorem](weighted-francia-top-resolution-strand.md#result) gives generator weights at most four. Set

$$
J_5=P\cdot\bigoplus_{d\le5}I_d,\qquad A_5=P/J_5.
\tag{2}
$$

Then the natural closed immersion

$$
\boxed{Y\hookrightarrow\operatorname{Proj}A_5
\text{ is an isomorphism on a nonempty ambient open meeting }Y.}
\tag{3}
$$

In particular, restriction is injective:

$$
\boxed{\operatorname{Hom}_P(I,R)
\longrightarrow\operatorname{Hom}_P(J_5,R).}
\tag{4}
$$

Put \(E_5=(I/P_+I)_5\). Since every variable has weight at most four, there is no ambient derivation of weight minus five. Therefore (4) gives

$$
\boxed{\operatorname{ct}_5:T_R^1(-5)\hookrightarrow E_5^*.}
\tag{5}
$$

Combining (5) with the accepted [quintic integration kernel theorem](quintic-weight-linear-integration-kernel.md#result) yields

$$
\boxed{K_5=\ker\operatorname{ct}_5=0,\qquad
\kappa_2^{-1}(0)=\{0\}.}
\tag{6}
$$

The second equality concerns set-theoretic primary zeros. Thus every nonzero weight-minus-five tangent has a nonzero primary obstruction. This does not prove \(T_R^1(-5)=0\) in the weighted branch.

Moreover \(A_5\) cannot be equidimensional of dimension five: \(Y\) is a three-dimensional component of its projective scheme, and the two schemes agree on the open in (3). Thus the dimension premise of the actual weight-five Gorenstein host criterion is absent in this branch as well. This conclusion does not bound \(V\).

## The quintic coefficient space

Write

$$
L=R_1,\qquad
W_4=\frac{R_4}{R_1R_3+R_2R_2},\qquad
w=\dim W_4,\qquad
M_5=\frac{R_5}{R_2R_3}.
\tag{7}
$$

Multiplication induces a well-defined surjection

$$
\mu:L\otimes W_4\twoheadrightarrow M_5.
\tag{8}
$$

Indeed multiplication by \(R_1\) sends \(R_1R_3+R_2R_2\) into \(R_2R_3\). Every weight-five monomial in generators of weights at most four either uses a quartic and a linear generator or belongs to \(R_2R_3\).

Choose a general two-dimensional linear parameter space

$$
T=\langle s_1,s_2\rangle\subset L,
\tag{9}
$$

and complete it by general quadratic parameters \(\theta_1,\theta_2\). For the actual Artin quotient \(Q=R/(s_1,s_2,\theta_1,\theta_2)\), the accepted [moving-curve multiplication theorem](weighted-francia-top-resolution-strand.md#moving-curve-multiplication-kills-a-different-linear-annihilator) gives \(Q_5=Q_2Q_3\). Lifting this equality gives

$$
R_5=R_2R_3+TR_4,\qquad
\boxed{\mu(T\otimes W_4)=M_5,\quad \dim M_5\le2w.}
\tag{10}
$$

The quadratic-parameter terms are already in \(R_2R_3\), and the image of \(TR_4\) in \(M_5\) depends only on \(W_4\).

Let

$$
\Lambda_5=\ker\mu\subset L\otimes W_4.
\tag{11}
$$

Choose quartic variable lifts \(w_1,\ldots,w_w\), and let \(P_{\le3}\subset P\) denote the polynomial subring on variables of weights at most three. Every \(\rho\in\Lambda_5\) has an actual quintic equation

$$
F_\rho=\sum_{a=1}^w\ell_{\rho a}w_a-f_\rho\in I_5,
\qquad
\ell_{\rho a}\in L,\quad
f_\rho\in(P_{\le3})_5.
\tag{12}
$$

Such \(f_\rho\) exists because the indicated product belongs to \(R_2R_3\). The coefficient vectors of these equations are exactly \(\Lambda_5\).

## Full quartic rank on the parameter section

For a nonzero functional \(\lambda\in L^*\), consider evaluation of the linear coefficients:

$$
\operatorname{ev}_\lambda:\Lambda_5\longrightarrow W_4,
\qquad
\sum_a\ell_a\otimes w_a\longmapsto
\sum_a\lambda(\ell_a)w_a.
\tag{13}
$$

The key linear-algebra consequence of (10) is

$$
\boxed{\lambda|_T=0,\quad\lambda\ne0
\quad\Longrightarrow\quad
\operatorname{ev}_\lambda\text{ is surjective}.}
\tag{14}
$$

Suppose it is not surjective. Some \(0\ne\alpha\in W_4^*\) annihilates its image. Then the nonzero tensor \(\lambda\otimes\alpha\) annihilates \(\ker\mu\), so

$$
\lambda\otimes\alpha=\mu^*(\eta)
\quad\text{for some }\eta\in M_5^*.
\tag{15}
$$

Its restriction to \(T\otimes W_4\) is zero. Surjectivity in (10) therefore forces \(\eta=0\), a contradiction.

For \(w=1\), the projective coefficient-rank failure locus is the linear space \(\mathbf P(\operatorname{im}\mu^*)\subset\mathbf P(L^*)\), of dimension at most one. The same dimension bound holds for arbitrary \(w\), although the locus need not be linear. Indeed the closed determinantal locus

$$
\mathcal D_5=
\{[\lambda]\in\mathbf P(L^*):
\operatorname{rank}\operatorname{ev}_\lambda<w\}
\tag{16}
$$

is disjoint from the codimension-two linear space \(\mathbf P(T^\perp)\) by (14). Projective dimension then gives \(\dim\mathcal D_5\le1\) whenever it is nonempty.

In particular, at every point of the actual parameter section \(s_1=s_2=0\) where some linear section is nonzero, the coefficient matrix of (12) has rank \(w\). A nonvanishing \(w\times w\) minor permits all quartic variables to be solved from the actual quintic equations. No generic matrix assumption is used.

## Canonical recovery below weight four

Use the actual canonical curve setup

$$
G=R/(s_1,s_2),\qquad
D=C_0+Z\in|K_\Sigma|,\qquad
G_n=H^0(D,nK_\Sigma|_D),\qquad
B=G_2=H^0(D,\omega_D).
\tag{17}
$$

Here \(C_0\) is the integral moving component and \(Z\) is the full fixed divisor. The [full-section identification](moving-canonical-trace-deformation-cutoff.md#full-section-space-on-the-canonical-member) uses the same actual regular pair as (9).

The trace and Petri construction in [the moving canonical theorem](moving-canonical-trace-deformation-cutoff.md#trace-on-the-full-nonreduced-member) supplies a nonzero \(e\in B\) such that the canonical quadratic ring

$$
S=\operatorname{Sym}B/
\ker(\operatorname{Sym}^2B\longrightarrow G_4)
\tag{18}
$$

recovers the open \(D_e\) scheme-theoretically; the elements of \(B\) have degree one in \(S\). This part of that proof does not require the no-Francia condition. Its inputs are the smooth normalization \(C\to C_0\), the full residual trace \(H^0(C,\omega_C)\to B\), and the actual estimates

$$
\operatorname{gon}(C)\ge\frac{V-40}{16},\qquad
h^0(C,\omega_C(-\Delta))\ge\frac V4-14>0.
\tag{19}
$$

Here \(\Delta\) is the conductor-plus-attachment divisor on \(C\). These estimates and the trace identities retain arbitrary fixed multiplicities. The [quadratic reconstruction argument](moving-canonical-trace-deformation-cutoff.md#quadratic-reconstruction-on-a-moving-open), through its canonical-coordinate isomorphism, consequently applies to the present weighted branch as well.

What is needed to recover cubic variables is also weaker than absence of Francia cycles. The accepted [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md#result) identifies the natural map

$$
\frac{G_4}{B^2}
\longrightarrow
\frac{G_4}{G_1G_3+B^2}
\simeq W_4
\tag{20}
$$

as an isomorphism. Therefore

$$
\boxed{G_1G_3\subset B^2.}
\tag{21}
$$

This holds even when \(W_4\ne0\). It replaces the stronger no-Francia identity \(G_4=B^2\), which is not asserted here.

## Recover the entire weighted curve by quintics

Put

$$
P'=P/(s_1,s_2),\qquad
I_G=\ker(P'\to G),\qquad
B_5=P'/(I_{G,\le5})=A_5/(s_1,s_2).
\tag{22}
$$

Choose a surviving linear section \(b\in G_1\) nonzero on \(C_0\), and a point \(p\) of the nonempty moving open \(D_e\cap D_b\). Evaluation of \(R_1\) at \(p\), after trivializing the polarization, gives a nonzero \(\lambda\in T^\perp\). By (14), choose a coefficient minor \(\delta\) of (12) nonzero at \(p\).

All canonical quadrics in (18) have original weight four, so they hold in \(B_5\). On the \(b\)-chart, variables \(z_i\) of weights one, two and three are recovered from canonical-coordinate ratios by

$$
\frac{z_1}{b}=\frac{bz_1}{b^2},\qquad
\frac{z_2}{b^2},\qquad
\frac{z_3}{b^3}=\frac{bz_3}{b^4}.
\tag{23}
$$

The first two expressions use \(B=G_2\), and (21) writes the numerator in the last expression as a quadratic in \(B\), modulo an actual weight-four equation. These equalities therefore hold in \(B_5\), not only in \(G\).

Divide the selected equations (12) by \(b^5\). They become

$$
\sum_a\frac{\ell_{\rho a}}b\,\frac{w_a}{b^4}
=\frac{f_\rho}{b^5}.
\tag{24}
$$

Every coefficient and right-hand side is already expressed by canonical-coordinate ratios through (23). The selected coefficient determinant is \(\delta/b^w\), a unit near \(p\). Thus (24) expresses every \(w_a/b^4\) in those same ratios. This is exact elimination in the localized quotient.

Consequently the canonical quadratic coordinate ring, after restricting to this open, surjects onto the degree-zero \(b\)-chart of \(B_5\). Its composite with the natural quotient to the corresponding chart of \(G\) is the canonical reconstruction isomorphism from (18). Both maps are therefore isomorphisms. This proves

$$
\boxed{\operatorname{Proj}B_5
\text{ agrees with }\operatorname{Proj}G
\text{ on a nonempty moving open}.}
\tag{25}
$$

For \(w=0\), no matrix elimination is needed and the same argument ends with (23). For \(w>0\), (24) is the additional step.

## Ambient recovery and the obstruction consequence

Apply the [local ambient-lift lemma](moving-canonical-trace-deformation-cutoff.md#ambient-lift-without-host-regularity) to the degree-zero \(b\)-chart of \(A_5\twoheadrightarrow R\), at the point used in (25). The functions \(s_1/b,s_2/b\) form an \(R\)-regular sequence. The quotient by that pair is an isomorphism by (22) and (25). The lemma gives equality of the two ambient local rings. Finite generation then gives the nonempty ambient open in (3).

For completeness, the lemma needs no regularity on the low-equation ring. If \(A\twoheadrightarrow A/N\) is a local surjection, \(x,y\) are regular on \(A/N\), and the quotient map modulo \(x,y\) is an isomorphism, every \(n=xa+yb\in N\) has a Koszul coefficient relation after passing to \(A/N\). Subtracting a lift of that relation gives \(n\in(x,y)N\). Nakayama then makes \(N=0\).

Now a \(P\)-linear map \(I\to R\) killing \(J_5\) factors through \(I/J_5\). This module vanishes on the open in (3), so all values of the map vanish there. Since \(R\) is a domain, every value is zero. This proves (4).

A degree-minus-five conormal map has zero values below equation weight five; zero quintic constants make it kill \(J_5\) as well. Formula (4) proves (5). The accepted primary-obstruction identity \(\kappa_2^{-1}(0)=\ker\operatorname{ct}_5\) now gives (6). Thus the earlier finite kernel criterion remains valid but has zero kernel on every actual large-volume minimum-selector source covered here. No nonzero weight-five direction is available to produce the Fano volume bound.

The theorem neither excludes nonzero obstructed tangent vectors in weight minus five nor resolves the lower negative weights or the original absolute Hodge bound.
