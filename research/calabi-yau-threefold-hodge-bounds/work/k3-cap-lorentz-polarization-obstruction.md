# K3 cap and Lorentz polarization obstruction

Date: 2026-10-27. Status: a new local construction and necessary projectivity condition, pending separate mathematical review. The cap examples below are actual smooth rational threefolds with smooth anticanonical K3 boundary. They do not give a projective semistable Calabi–Yau smoothing with unbounded Hodge number.

## Result

There is a fixed projective K3 surface \(S\) and a fixed nonzero class \(V\in\operatorname{Pic}(S)\) such that neither \(V\) nor \(-V\) is pseudo-effective, and there are smooth rational caps \((W_m,S)\) with

\[
S\in|-K_{W_m}|,\qquad N_{S/W_m}=V,\qquad b_2(W_m)=2,\qquad b_3(W_m)\longrightarrow\infty.
\tag{1}
\]

Every anticanonical multiple is rigid: \(h^0(W_m,-kK_{W_m})=1\) for every integer \(k\ge1\). For every ample real divisor \(P\) on any of these caps,

\[
V\cdot P|_S<0.
\tag{2}
\]

There is a corresponding family with normal \(-V\) and the same property for its own normal. Two caps having property (2) cannot be the endpoints of any projective, normally matched path of smooth threefolds with disjoint double boundaries. This obstruction uses the actual ample restriction on each component and applies to arbitrary internal links; no morphism from a link to its K3 base is needed.

The surface assumptions that both endpoint normals are non-big and that their sum is effective do not force an elliptic ray, a root configuration, or a bounded effective divisor. Explicit examples below show this both when the normals are not pseudo-effective and when they are effective. Also, rigidity of the cap anticanonical system alone does not imply (2).

## Lorentz sign on a link

Let \(Y\) be a smooth projective threefold, let \(D_0,D_\infty\) be disjoint nonzero effective Cartier divisors, and let \(P\) be ample. The generalized Hodge index theorem says that

\[
q_P(A,B)=A\cdot B\cdot P
\tag{3}
\]

has signature \((1,\rho(Y)-1)\) on \(N^1(Y)_{\mathbb R}\). For an integral ample \(P\), this also follows by restriction to a smooth surface in a sufficiently large multiple of \(|P|\), weak Lefschetz, and the surface Hodge index theorem. The real ample case follows from the same Hodge–Riemann theorem.

The two divisor classes are nonzero, since \(D_i\cdot P^2>0\), and disjointness gives \(q_P(D_0,D_\infty)=0\). Put

\[
a=D_0^2\cdot P=N_{D_0/Y}\cdot P|_{D_0},\qquad
b=D_\infty^2\cdot P=N_{D_\infty/Y}\cdot P|_{D_\infty}.
\tag{4}
\]

Lorentz linear algebra gives

\[
a>0\Longrightarrow b<0,\qquad
a=0\Longrightarrow b\le0.
\tag{5}
\]

Indeed, the orthogonal complement of a positive vector is negative definite. The orthogonal complement of a nonzero isotropic vector is negative semidefinite, with radical equal to that vector's span. If \(a=b=0\), it follows that \(D_\infty\equiv cD_0\) for some \(c>0\). Restricting this relation to either boundary and using disjointness yields

\[
N_{D_0/Y}\equiv0,\qquad N_{D_\infty/Y}\equiv0.
\tag{6}
\]

Now take a projective SNC path with smooth components, no triple intersection, endpoint caps \(W_-,W_+\), and any number of two-boundary internal components. Assume normal matching at every double surface: the two normal line bundles tensor to the trivial line bundle. This is the condition supplied by a smooth-total-space semistable degeneration. A global ample line bundle restricts to ample divisors on all components and to the same ample divisor on the two copies of each double surface.

If the left endpoint's normal has negative degree against this restriction, the incoming normal of the first link has positive degree. Equation (5) makes its outgoing degree negative. Normal matching changes this to a positive incoming degree on the next link. Induction gives

\[
N_{S_-/W_-}\cdot P|_{S_-}<0
\quad\Longrightarrow\quad
N_{S_+/W_+}\cdot P|_{S_+}>0.
\tag{7}
\]

With no internal component, this is immediate from normal matching. In particular, two endpoint caps whose normal degree is negative for every ample restriction cannot occur in such a projective path. This argument is independent of K3 geometry. It supplies a necessary sign condition, not a bound on the cap topology.

## Root-free K3 surface

Choose a projective complex K3 surface with

\[
\operatorname{NS}(S)=\mathbb ZH\oplus\mathbb ZV,
\qquad H^2=4,\quad H\cdot V=0,\quad V^2=-12,
\tag{8}
\]

and choose the sign of \(H\) so that \(H\) is ample. Such a surface exists by the realization of even hyperbolic lattices of rank at most ten; see [Huybrechts, *Lectures on K3 surfaces*, Chapter 14, Corollary 3.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Explicitly, the lattice embeds primitively into \(U\oplus U\) using \(H=e_1+2f_1\), \(V=e_2-6f_2\), with \(e_i\cdot f_i=1\); a generic compatible period gives precisely this Néron–Severi lattice.

Every lattice square is \(4(x^2-3y^2)\). Hence there is no class of square \(-2\), and the equation \(x^2=3y^2\) gives no nonzero rational isotropic class. Every integral curve has square at least \(-2\) by adjunction; consequently every nonzero effective class here has positive square and lies in the component of the positive cone containing \(H\). The ample cone is that entire component, and the pseudo-effective cone is its closure. The K3 cone description is recalled in [Huybrechts, Chapter 8, §1 and §3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

In particular, \(V\), \(-V\), and every nonzero multiple of either are not pseudo-effective. Every ample divisor on this surface is base point free: the exception in the K3 base point freeness theorem would require an elliptic class and a \((-2)\)-curve, neither of which exists; see [Huybrechts, Chapter 2, Corollary 3.15](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

Every primitive ample class \(A\) of square four is very ample. Here is a direct check of the relevant quartic criterion. The base point free system has four sections and gives a finite map to \(\mathbb P^3\), because \(A\) is ample. The K3 linear-system theorem gives degree one or two. In degree two its image is a quadric. A smooth quadric pulls a ruling back to a nonzero isotropic class, which is impossible. On a quadric cone the hyperplane Weil divisor is twice a ruling; pullback would make \(A\) divisible by two, also impossible. The degree-one case is an embedding by the projective normality theorem for a non-hyperelliptic K3 linear system. These are precisely the arguments of [Huybrechts, Chapter 2, Corollary 2.5, Remark 3.8, and Example 3.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), with the two lattice exclusions replacing the rank-one hypothesis of that example.

## Fixed normal and unbounded cap topology

For each integer \(m\ge1\), write

\[
a_m+b_m\sqrt3=(2+\sqrt3)^m,\qquad
A_m=a_mH+b_mV.
\tag{9}
\]

Then \(a_m^2-3b_m^2=1\), \(a_m,b_m>0\), and \(b_m\to\infty\). The class \(A_m\) is primitive, has square four, and lies in the positive component because \(A_m\cdot H=4a_m>0\). It therefore realizes the fixed abstract surface \(S\) as a smooth quartic

\[
S\hookrightarrow\mathbb P^3_m,\qquad
\mathcal O_{\mathbb P^3_m}(1)|_S=A_m.
\tag{10}
\]

Set \(C_m=4A_m-V\). The intersection calculations are

\[
A_m\cdot V=-12b_m,\qquad
C_m^2=52+96b_m,\qquad
C_m\cdot A_m=16+12b_m.
\tag{11}
\]

Thus \(C_m\) is ample and base point free. Choose a smooth connected curve in \(|C_m|\); Bertini and ampleness give such a curve. Its genus is

\[
g(C_m)=1+\frac{C_m^2}{2}=27+48b_m.
\tag{12}
\]

Blow up this curve in the corresponding projective space:

\[
\pi_m:W_m=\operatorname{Bl}_{C_m}\mathbb P^3_m\longrightarrow\mathbb P^3_m.
\tag{13}
\]

Write \(L_m=\pi_m^*\mathcal O(1)\) and \(E_m\) for the exceptional divisor. The strict transform of \(S\) is again isomorphic to \(S\), since the center is a Cartier divisor on \(S\). The blowup canonical formula gives

\[
S\sim4L_m-E_m=-K_{W_m},\qquad
N_{S/W_m}=4A_m-C_m=V.
\tag{14}
\]

The threefold \(W_m\) is smooth and rational. The blowup cohomology formula yields

\[
b_2(W_m)=2,\qquad
b_3(W_m)=2g(C_m)=54+96b_m.
\tag{15}
\]

For every integer \(k>0\), \(H^0(S,kV)=0\). Applying sections to

\[
0\longrightarrow\mathcal O_{W_m}((k-1)S)
\longrightarrow\mathcal O_{W_m}(kS)
\longrightarrow\mathcal O_S(kV)
\longrightarrow0
\tag{16}
\]

and inducting from \(H^0(W_m,\mathcal O_{W_m})=\mathbb C\) proves \(h^0(W_m,-kK_{W_m})=1\). Thus \(\kappa(W_m,-K_{W_m})=0\) despite (15).

## Actual ample restriction of the cap

Every ample real divisor on \(W_m\) has a unique expression

\[
P=aL_m-tE_m,\qquad t>0.
\tag{17}
\]

The strict inequality follows by intersecting an exceptional fiber. Restriction to the boundary gives

\[
P|_S=\alpha A_m+tV,\qquad \alpha=a-4t.
\tag{18}
\]

Since \(P|_S\) and \(A_m\) are ample,

\[
0<(P|_S)\cdot A_m=4\alpha-12b_mt,
\tag{19}
\]

so \(\alpha>0\). Therefore

\[
N_{S/W_m}\cdot P|_S
=V\cdot(\alpha A_m+tV)
=-12b_m\alpha-12t<0.
\tag{20}
\]

This proves the claimed property for every ample real divisor, rather than only a selected polarization.

Replacing \(A_m\) by \(A'_m=a_mH-b_mV\) and \(C_m\) by \(C'_m=4A'_m+V\) gives the corresponding actual caps with normal \(-V\), the same genus and Betti number, and negative degree against every ample restriction. By (7), any two caps chosen from these two families, or indeed from either one, are excluded as endpoints of a projective normally matched path whenever the required boundary identifications exist. Allowing arbitrary internal links or changing the gluing isomorphism does not remove the obstruction, since (7) follows along the actual identifications themselves.

In particular, opposite fixed normal classes satisfy the surface normal-matching equation directly, but the actual ample restriction cones do not intersect in the required way. Unbounded topology of individual rigid caps is therefore insufficient for an unbounded smoothing construction.

## Limit of a surface-cone reduction

On the same root-free surface, let

\[
N_{-,m}=m(H+V),\qquad N_{+,m}=m(H-V).
\tag{21}
\]

Both squares equal \(-8m^2\), so neither normal is pseudo-effective; in particular, both are non-big. Nevertheless,

\[
N_{-,m}+N_{+,m}=2mH
\tag{22}
\]

is ample and grows without bound. The surface has neither a rational elliptic ray nor a root. Thus non-bigness of the individual normals and effectivity of their sum alone cannot imply the proposed common-elliptic-ray or bounded-root-support dichotomy. This is a surface calculation; no simultaneous realization as endpoints of a projective path is asserted for (21).

Requiring the two normals to be effective does not repair that implication on a K3 surface. For an explicit example, take a smooth double plane whose branch sextic has equation

\[
p_3(x,y)^2+zq_5(x,y,z)=0,
\tag{23}
\]

where \(p_3\) has three distinct roots and \(q_5\) is general and nonzero at those roots on \(z=0\). The branch is smooth at those points and is smooth elsewhere for a general choice. On the resulting K3 surface the inverse image of \(z=0\) splits into two smooth rational curves \(R_1,R_2\), given there by \(w=\pm p_3\). They meet transversely in the three branch points, so

\[
R_1^2=R_2^2=-2,\qquad R_1\cdot R_2=3,
\qquad B=R_1+R_2\text{ is ample},\quad B^2=2.
\tag{24}
\]

Each \(mR_i\) is effective and rigid, hence non-big, whereas \(mR_1+mR_2=mB\) is ample. Here \(B\) is the pullback of a line by the finite double-cover morphism. This example shows precisely why addition of effective non-big classes is not controlled by the nef-cone argument available on an abelian surface.

There is a conditional surface statement if the total effective defect \(F\) itself is assumed non-big. Write its Zariski decomposition \(F=P+Z\).

* If \(P=0\), the support of \(F=Z\) has negative definite intersection matrix. Its components are smooth rational \((-2)\)-curves, and there are at most \(\rho(S)-1\le19\) of them. Their multiplicities remain unrestricted.
* If \(P\ne0\), then \(P^2=0\), and a positive integral multiple of \(P\) defines a genus-one fibration. Since \(P\cdot F=0\), every component of \(F\) is vertical. The root lattice of all reducible fibers has rank at most \(\rho(S)-2\le18\). A reducible fiber with \(r+1\) components contributes rank \(r\ge1\), so all reducible fibers together have at most \(36\) distinct rational components. The number or multiplicity of irreducible fiber divisors occurring in \(F\) is still unrestricted.

This conditional statement uses the rational Zariski decomposition of an effective integral divisor, the K3 genus-one fibration criterion, and the negative definiteness of fiber components modulo the fiber class. It gives no numerical bound for repeated blowup centers. Equations (22) and (24) show that its extra hypothesis does not follow from non-bigness of the two endpoint normals.

## Rigidity does not determine the sign

Finally, still use (8), but embed \(S\) as the quartic defined by \(H\). Set

\[
N=H+V,\qquad C=4H-N=3H-V.
\tag{25}
\]

The class \(C\) is ample, with \(C^2=24\), so choose a smooth curve in \(|C|\) and let \(W=\operatorname{Bl}_C\mathbb P^3\). Its boundary normal is \(N\), and \(N^2=-8\); both signs of \(N\) are not pseudo-effective. The same exact-sequence argument proves that every anticanonical multiple is rigid.

However, \(P=aL-E\) is ample for all sufficiently large integers \(a\), because \(-E\) is relatively ample for the blowup. Its restriction satisfies

\[
P|_S=(a-3)H+V,\qquad
N\cdot P|_S=4a-24>0
\tag{26}
\]

for such \(a\). Thus the cap is rigid and rationally connected, with both signs of its normal non-big, but it admits an actual ample restriction of positive normal degree. The universal statement that all rigid caps satisfy (2) is false.

The remaining projective K3-path problem therefore requires control of actual endpoint chambers together with their global matching and the effective internal defect. Neither individual cap boundedness, rigidity alone, nor the two non-bigness assumptions supply that control. This note supplements [K3 interface propagation](k3-interface-propagation.md), [the cap reduction](cap-boundedness.md), and [the link divisor budget](link-divisor-budget.md); it does not enlarge their established smoothing scope.
