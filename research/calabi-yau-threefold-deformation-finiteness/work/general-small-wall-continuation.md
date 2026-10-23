# Continuation through a small face

Date: 2026-10-23. Status: a new common-face smoothing construction preserving the intrinsic ample ray, an ancestry bound on sections, and a source-curve obstruction. These arguments await independent review. They do not establish a uniform primitive-volume bound.

## Setup and two distinct selections

Retain the free positive-genus quotient endpoint of [intrinsic transition selection](general-intrinsic-transition-selection.md). On a sufficiently very general marked endpoint \(M\),

\[
\begin{aligned}
D^3&=x\bigl(ax^2-6Q(y)\bigr),
&Q(y)&=\sum_{i=1}^e\delta_i y_i^2,\\
c_2(M)D&=c_Ax,
&c_A&=2a+c,\\
D&=xA+\sum_i y_iD_i,
&s&=\frac a3+\frac c{12},\qquad 0\le c\le24.
\end{aligned}
\tag{1}
\]

The full group of independent sign changes in the \(D_i\) preserves the marked nef cone. The integral \(x\)-coordinate and positivity of \(x\) on nonzero effective divisors are retained.

Choose a nonempty subset \(J\) satisfying

\[
\frac a6<\delta_J:=\sum_{j\in J}\delta_j\le s-2.
\tag{2}
\]

The previous note supplies an actual movable class

\[
G=A-\sum_{j\in J}D_j,\qquad G^3<0.
\tag{3}
\]

Its directed flop program selects an initial big small face, with a bound on the degrees of actual exceptional components. This note makes a different selection: the nearest nef boundary inside the coordinate subspace determined by \(J\). The new selection preserves the intrinsic polarization after a full-face smoothing. The previous degree bound is not automatically a degree bound for this new face.

The argument below also works if some other actual movable effective class of negative cube is available in the same coordinate subspace. Condition (2) is one established way to supply it.

## A negative-cube movable class gives a big boundary

The directed-flop argument has a useful general form. Let \(A\) be ample on a smooth projective Calabi–Yau threefold and let \(G\) be effective and movable with

\[
G^3=-L<0,\qquad U=AG^2.
\]

Run the terminating \(G\)-flop program with scaling of \(A\). The positive cubic corrections and effectivity of the final transform of \(A\) give

\[
\sum n_jb_j^3\ge L,\qquad
\sum n_j\alpha_jb_j^2\le U,
\qquad
0<t_0\le t_j=\frac{\alpha_j}{b_j}.
\]

Thus \(U>0\) and \(t_0\le U/L\). At the initial support \(P_0=A+t_0G\),

\[
P_0^3
=A^3+3t_0A^2G+3t_0^2U-t_0^3L>0.
\tag{4}
\]

Every contracted curve is \(G\)-negative, so the movable system excludes a contracted divisor. Each actual component of a chosen first primitive fiber satisfies

\[
A\cdot C\le\frac{U}{L^{2/3}}.
\tag{5}
\]

Here the actual-component positivity input is the one already used in [canonical compensation selection](general-canonical-compensation-selection.md). No special shape of the cubic is needed for (4). The existence and termination input is [Kawamata, Theorem 2.3](https://arxiv.org/pdf/alg-geom/9701006#page=7), and the corrections are [Wilson, §2, Proposition 2.1](https://arxiv.org/pdf/alg-geom/9707008#page=3).

In particular, (3) supplies a big nef boundary point in the subspace used next.

## Nearest boundary in a fixed coordinate subspace

Set

\[
V_J=\operatorname{span}_{\mathbb R}(A,D_j:j\in J),
\qquad
K_J=\left\{
y\in V_J\cap\ker x:\ A+y\ \text{is nef}
\right\}.
\tag{6}
\]

This is a compact convex body containing zero in its interior, since it is contained in \(Q(y)\le a/6\). Let \(p\in\partial K_J\) minimize \(Q\), and set \(P=A+p\). By (4), the section has a big boundary point. Therefore

\[
0<Q(p)<a/6.
\tag{7}
\]

**Proposition.** The class \(P\) is rational, nef and big. Its contraction is small. If its relative Picard rank is at least three, the entire target is smoothable. That smoothing preserves the intrinsic ample ray and strictly decreases \(J=A^3/(c_2A)^3\).

**Proof of the geometric selection.** Near \(P\), the nef cone is rational polyhedral because \(P\) is big. The centered \(Q\)-ball of radius \(Q(p)^{1/2}\) is contained in \(K_J\). Every active supporting hyperplane in the section is tangent to that ball at \(p\). The ball has a unique tangent hyperplane there, so all the active curve functionals have proportional restrictions to \(V_J\).

Normalize this common restriction by its value on \(A\):

\[
\beta_0(xA+y)=x+\sum_{j\in J}\lambda_jy_j.
\tag{8}
\]

The \(\lambda_j\) are rational. Write

\[
R=\sum_{j\in J}\frac{\lambda_j^2}{\delta_j}.
\]

The tangent point is the orthogonal projection for \(Q\), hence

\[
p_j=-\frac{\lambda_j}{R\delta_j},
\qquad
Q(p)=\frac1R.
\tag{9}
\]

This proves rationality. An integral multiple of \(P\) is free and defines a birational contraction

\[
q_P:M\longrightarrow Y_P.
\]

Let \(F=\overline{\operatorname{NE}}(M)\cap P^\perp\). The sign subgroup on \(J^c\) fixes \(P\), and therefore preserves this rational polyhedral face. Normalize its nonzero curve rays to have \(A\)-degree one. Averaging any such ray over that subgroup gives the same vector \(\beta_0\), with all coordinates outside \(J\) zero.

Let \(I\subseteq J^c\) be the set of coordinates that occur nontrivially in these curve functionals. Taking the difference between a ray and its \(i\)-th reflection isolates its \(i\)-th coordinate. Consequently

\[
\operatorname{span}F
=\mathbb R\beta_0\oplus
\bigoplus_{i\in I}\mathbb R\,y_i^*,
\qquad
r:=\rho(M/Y_P)=1+|I|.
\tag{10}
\]

Averaging a positive combination of all extremal generators also shows

\[
\beta_0\in\operatorname{relint}F.
\tag{11}
\]

The contraction is small. If \(|J|\ge2\), then

\[
\rho(Y_P)=e-|I|\ge |J|\ge2.
\]

The established nondegeneracy of the intersection form \(\mu_E(U,V)=EUV\) for every effective prime \(E\) excludes a divisor mapping to a curve when the target has Picard rank at least two; divisors mapping to points are excluded as well. This is the [intersection-rank argument](general-intrinsic-quotient-endpoint.md), applied to the original endpoint.

If \(|J|=1\), the section has only one coordinate direction. By sign symmetry choose the negative endpoint. It is exactly the first boundary along (3), so the movable-divisor argument in (4) excludes a divisorial contraction. The same reasoning applies if a different negative-cube movable class supplies that one-dimensional section. \(\square\)

This selection is made on the original endpoint. It does not reuse the original control box on an unexamined later birational model.

## A full relation on the same face

Assume \(r\ge3\), so \(|I|\ge2\). Smallness makes the actual exceptional locus a finite union of rational curves.

There is a relation among normalized curve rays whose positive-part sum is a positive multiple of \(\beta_0\). To see this, first suppose a ray has two nonzero coordinates \(i,k\in I\). Its four reflected rays give

\[
v_{++}+v_{--}-v_{+-}-v_{-+}=0.
\tag{12}
\]

If further outside coordinates are active on this ray, sum (12) over their remaining sign changes. Equivalently, use coefficient \(\epsilon_i\epsilon_k\) on its entire sign orbit. The positive and negative halves then both have average \(\beta_0\).

If every ray uses at most one coordinate of \(I\), choose rays using two distinct coordinates. Each reflected pair has average \(\beta_0\), so subtracting the two pair sums gives the required relation. Representatives of reflected rays can have different degrees; normalization by \(A\)-degree, followed by rescaling coefficients, yields a rational relation among actual curve classes.

One must still include every exceptional component, rather than only the chosen orbit. By (11), express the same positive multiple of \(\beta_0\) as a combination with strictly positive coefficients of every actual exceptional curve. Subtract the positive half of (12), or of the two-pair relation. The resulting relation already has a nonzero coefficient on every component outside the original relation. Adding a general scalar multiple of the original relation avoids the finitely many zero coefficients on its own support. Thus

\[
\sum_\nu a_\nu[C_\nu]=0,\qquad a_\nu\ne0
\quad\text{for every irreducible exceptional component.}
\tag{13}
\]

Because \(h^{2,0}(M)=0\), divisor classes span \(H^2(M,\mathbb C)\). Numerical dependence of these curve classes is therefore dependence in \(H_2(M,\mathbb C)\).

The target has isolated Gorenstein terminal cDV singularities. Partially resolve only its ordinary double points. Pushing (13) to that partial resolution kills the curves over nonnodal singularities and retains a nonzero coefficient at every ordinary double point. [Namikawa, Theorem 2.5](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=12) gives precisely the required smoothing criterion on this partial resolution. Thus the whole \(Y_P\) is smoothable, including when some exceptional curves meet or some fibers are nonnodal.

The descended ample multiple of \(P\) extends over the smoothing. The smoothing is consequently projective. The relation is used on one actual projective contraction; no relation between unrelated walls has been substituted for it.

## Preservation of the intrinsic ray

The rational divisor space of the smoothing is identified with

\[
V=F^\perp
=\{\beta_0=0,\ y_i=0\text{ for }i\in I\}.
\tag{14}
\]

This is the same restriction of divisor classes used in the previous transition argument: the local Milnor fibers of the isolated cDV hypersurfaces have vanishing second cohomology. Cubic intersections and the \(c_2\)-pairing restrict to \(V\).

Every element of \(V\) has a unique expression \(xP+z\), where \(z\in V\cap\ker x\). Equations (8)–(9) give \(Q(p,z)=0\). Therefore

\[
\begin{aligned}
(xP+z)^3
 &=x\left[\left(a-\frac6R\right)x^2-6Q(z)\right],\\
c_2(xP+z)&=c_Ax.
\end{aligned}
\tag{15}
\]

The coefficient \(a-6/R\) is positive by (7). Since \(P\) descends ample and extends ample, it is the new intrinsic ample ray. Hence

\[
\boxed{
J_{\mathrm{new}}
=\frac{a-6/R}{c_A^3}
=J_{\mathrm{old}}-\frac6{Rc_A^3}
<J_{\mathrm{old}}.
}
\tag{16}
\]

This is a genuine continuation of the intrinsic transition when \(r\ge3\). The section-nearest construction supplies both the common-face relation and the required position of the intrinsic ample center.

The original directed-flop selector and this section-nearest selector need not agree when \(|J|>1\). In particular, the bound \(A\cdot C\le(a/2)^{1/3}\) from the previous note cannot be assigned to the curves of \(q_P\) without an additional argument. For a singleton \(J\), the two selectors do agree.

## Exact obstruction inside a small face

A useful general statement isolates what can obstruct every possible factor of a fixed big small contraction.

**Lemma.** Let \(q:M\to Y\) be a big small contraction from a smooth strict projective Calabi–Yau threefold. If no nontrivial small contraction through a subface of its contracted cone has a smoothable target, then its exceptional locus consists of disjoint \((-1,-1)\)-curves whose homology classes are linearly independent.

**Proof.** If the actual exceptional curve classes are dependent, take a relation of minimal support and its positive-part sum \(w\). Let \(F_0\) be the minimal face containing \(w\). Every curve in that relation belongs to \(F_0\), and \(w\) lies in its relative interior. As above, a positive expression using all the exceptional components in \(F_0\), followed by a general multiple of the original relation, gives a relation nonzero on every component.

A sufficiently small rational perturbation of the original nef support contracts exactly \(F_0\); local rational polyhedrality in the big cone ensures that this is a projective contraction. Namikawa's criterion then smooths its target.

If the classes are independent, the contracted cone is simplicial and every subset of its generators spans a face. Were a fiber nonnodal, contract precisely the components of that fiber. Its target has no ordinary double point; Namikawa's criterion is then vacuous on the node set and gives a smoothing. Thus every fiber is a single ordinary double point, with its disjoint \((-1,-1)\)-curve. \(\square\)

Apply this to the section-nearest face. If no sub-contraction can continue by smoothing, (10)–(13) force \(r\le2\). Its independent curve classes then have the form

\[
\boxed{
\begin{array}{ll}
r=1:&\text{one ordinary double point curve},\\
r=2:&\text{two independent ordinary double point curves,
exchanged at the ray level by one outside sign reflection}.
\end{array}}
\tag{17}
\]

For \(r=2\), both rays have the same \(\beta_0\)-component and opposite components along the single active outside coordinate. This is an actual description of the residual configuration, not a proposed realization of it.

When \(r\le2\) and a proper subface is smoothable, the lemma may still provide a transition. Its own intrinsic ample center requires a separate check. Formula (16) has been proved for the full section-nearest contraction, and is not automatically inherited by arbitrary proper subfaces.

## An ancestry bound on fixed parts

The actual source controls more than the \(x=1\) systems. For every integral class \(F\) on a sufficiently very general endpoint with \(x(F)=k\ge1\),

\[
\boxed{
h^0(M,F)\le P_X(k):=\frac{ak^3}{3}+\frac{ck}{12}.
}
\tag{18}
\]

To prove this, transport \(F\) backwards through the initial deformation and smoothing construction to the quotient resolution. The integral ancestry calculation gives, on the blown-up source,

\[
p^*F_0
=b^*(kH\otimes T)+\sum_\ell n_\ell F_\ell,
\tag{19}
\]

where \(T\) is torsion and the \(n_\ell\) are integers. Removing the exceptional contributions gives an injection of sections into \(H^0(X,kH\otimes T)\): positive exceptional powers push forward to \(\mathcal O_X\), and negative powers impose ideal conditions. Pullback by the finite cover is also injective. Kodaira vanishing and Riemann–Roch give the right side of (18), and upper semicontinuity transfers the bound to the endpoint. There are only countably many integral classes, so the bounds can be imposed simultaneously on a sufficiently very general fiber.

Consequently, for \(k\ge2\),

\[
h^0(M,F)>P_X(k-1)
\quad\Longrightarrow\quad |F|\text{ has no fixed divisor}.
\tag{20}
\]

A fixed divisor would consume positive integral \(x\), leaving a moving part of \(x\le k-1\) with the same number of sections, contrary to (18). In particular \(x=2\) and \(h^0>s\) imply movability, without assuming that \(\operatorname{Pic}(X)\) is torsion-free.

For example, the same restriction sequences used for the earlier systems give, for

\[
G_2=2A+\sum_{i\in J}\epsilon_iD_i,
\]

the estimates

\[
h^0(G_2)\ge a+2s-2\delta_J,\qquad
G_2^3=8a-12\delta_J.
\]

Thus when

\[
c=20,\qquad \delta_J=2s-3=\frac{2a+1}{3},
\tag{21}
\]

one has \(h^0(G_2)\ge s+1\) and \(G_2^3=-4\). This supplies an additional actual negative-cube movable input for (4) and for the section-nearest construction. The direct first-wall estimate is

\[
A\cdot C\le\frac{(8a-2)/3}{4^{2/3}}.
\tag{22}
\]

The useful general advance is the section ceiling (18) and the resulting removal of fixed parts. Equation (21) does not prove that the required subset exists.

## A source-curve obstruction

There is a separate way in which a low-degree contracted curve could force a source-volume bound, if its specialization has a suitable embedded lift.

**Lemma.** Let \(X\) be the smooth rank-one source with primitive \(H\). If a nonempty pure locally Cohen–Macaulay curve \(\Gamma\subset X\) satisfies

\[
H^0(\omega_\Gamma(-H))\ne0,
\]

then

\[
\boxed{H^3\le4H\cdot\Gamma.}
\tag{23}
\]

**Proof.** Kodaira vanishing and local duality identify a nonzero section with a nonzero extension

\[
0\longrightarrow\mathcal O_X
\longrightarrow E
\longrightarrow\mathcal I_\Gamma(H)
\longrightarrow0.
\tag{24}
\]

Take the reflexive hull \(F=E^{**}\). The section of \(F\) has no divisorial zero and gives

\[
0\longrightarrow\mathcal O_X
\longrightarrow F
\longrightarrow\mathcal I_Z(H)
\longrightarrow0,
\]

where \(Z\subseteq\Gamma\) is a pure Cohen–Macaulay curve. It is nonempty: if \(Z\) were empty, the latter sequence would split by \(H^1(\mathcal O_X(-H))=0\), and pulling it back along \(\mathcal I_\Gamma(H)\subset\mathcal O_X(H)\) would split (24). Moreover,

\[
\det F=H,\qquad 0<c_2(F)H\le H\Gamma.
\]

This is the extension construction underlying the [Hartshorne–Serre correspondence recalled by Vermeire, Theorem 1](https://msp.org/pjm/2005/219-2/pjm-v219-n2-p12-p.pdf#page=3).

Any saturated rank-one destabilizer of \(F\) has numerical class \(kH\), \(k\ge1\). Twisting the displayed sequence by its inverse gives no sections: negativity handles \(k\ge2\), and \(H^0(\mathcal I_Z\otimes T)=0\) for every torsion \(T\) handles \(k=1\). Thus \(F\) is slope-stable. The classical Bogomolov inequality gives

\[
0\le(4c_2(F)-c_1(F)^2)H,
\]

proving (23). \(\square\)

Suppose now that a selected low-degree curve has an embedded Cohen–Macaulay lift \(\Gamma\subset X\) admitting a finite flat double cover

\[
\pi:\Gamma\longrightarrow T,\qquad
\pi_*\mathcal O_\Gamma=\mathcal O_T\oplus B^{-1},
\tag{25}
\]

where \(T\) is a connected nodal tree of arithmetic genus zero,

\[
H|_\Gamma=\pi^*L,\qquad
\deg L=\alpha,\qquad \deg B=r/2.
\]

Finite duality gives a summand

\[
H^0(T,\omega_T\otimes B\otimes L^{-1})
\subseteq H^0(\Gamma,\omega_\Gamma(-H)).
\]

Its Euler characteristic is \(r/2-\alpha-1\). Therefore

\[
r\ge2\alpha+4\quad\Longrightarrow\quad a\le4\alpha.
\tag{26}
\]

If this is the original first-wall curve in the stronger subset range, so that \(\alpha^3\le a/2\), then \(a^2\le32\). In particular this is incompatible with the residual range \(a\ge9\). No smooth containing hyperplane surface is needed.

There is partial control over the required specialization. Let \(M_0\) be the smooth intermediate model retaining the elliptic ruled divisors. The [Lutz chamber comparison, Proposition 3.10, equation (2)](https://arxiv.org/html/2410.05949v3#S3.SS3) gives

\[
\operatorname{Nef}(M_0)
=\operatorname{Nef}(M)\cap\{y_i\le0\}.
\tag{27}
\]

Indeed every small Wilson root has zero \(c_2\)-pairing, since its reflection reverses its class and preserves \(c_2\). By (1), such a prime has \(x=0\); on \(M_0\) these are exactly the retained \(A\)-exceptional divisors.

The original support

\[
P_0=(1+t_0)A-t_0\sum_{j\in J}D_j
\]

is thus nef and big already on \(M_0\), and \(P_0f_j=2t_0>0\) on each selected ruling fiber. Every component of a stable-map limit of its contracted curve has \(P_0\)-degree zero. Hence no selected ruling fiber can occur in that limit.

In the all-elliptic branch \(M_0\) is the original quotient resolution. In the mixed branch this only reaches the intermediate model after the higher-genus transition. Even in the all-elliptic case, exclusion of those ruling components does not yet produce the embedded finite-flat Cohen–Macaulay double-cover lift (25). That geometric input remains a hypothesis of (26).

## Remaining selection problem

The subsequent [source-curve theorem](general-node-source-selection.md) constructs the embedded pure Cohen–Macaulay lift in the all-elliptic smooth-deformation branch, including nonreduced Hilbert limits and vertical exceptional fibers. It proves \(r\ge2\alpha+4\Rightarrow a\le4\alpha\) for actual smooth rational curves. With the original first-wall bounds, a blocked two-node face requires \(\delta\le3a/10\). The one-node case, mixed ancestry and the comparison between the two selectors remain unresolved.

The new fixed-coordinate nearest-face construction makes actual progress beyond a relation between different walls: an eligible coordinate section yields a rational big small contraction, and relative rank at least three yields a full projective smoothing preserving the intrinsic ample ray and strictly decreasing \(J\).

It remains to force an eligible section and to exclude, or otherwise bypass, its residual one-node or independent two-node configurations. The ancestry section ceiling enlarges the available movable systems but does not prevent concentration of elliptic degree in components too large for the known subset systems. The source-curve lemma supplies a volume bound only after the indicated lift is constructed.

The initial coordinate classes and control systems have not been proved to persist after these new smoothing transitions. The invariant Lorentz form and \(J\) do persist in (15)–(16); they alone do not justify repeating the initial subset selection or asserting a finite terminal collection.
