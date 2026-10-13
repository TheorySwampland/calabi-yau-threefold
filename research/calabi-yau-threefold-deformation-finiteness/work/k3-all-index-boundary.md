# Three-center finiteness at arbitrary Fano index

Date: 2026-10-13. Status: a derived finiteness theorem, with a separate general K3 root criterion. This continues [k3-low-genus-boundary.md](k3-low-genus-boundary.md).

## Result

Let the first rank-one Fano block be blown up along one smooth rational or elliptic curve. Let the second rank-one Fano block be blown up along one smooth elliptic curve and one disjoint smooth rational curve. Under the projective central-gluing, normal-matching, smooth-total-space semistable smoothing, and Picard-one smooth-fiber hypotheses of [k3-disjoint-center.md](k3-disjoint-center.md), only finitely many smooth projective deformation classes occur.

Both Fano indices are arbitrary. No genus or Hodge bound is added. The theorem strengthens the index-one result of the preceding note.

The new proof does not need the individual Fano degrees or a search for roots. A possible escape has a binary quadratic boundary direction. If that direction is rational, an integer factorization bounds the possible gluing polarizations. If it is irrational, the threefold cubic has a nonzero rational part, although the limit of ample divisors would force that cubic to vanish. A more general root criterion, developed along the way, is recorded separately below.

## Limit of the intersection form

The following numerical-limit version of [the cubic-vanishing lemma](k3-nef-boundary-cube.md#intersection-form) works with varying blocks of one fixed numerical type. It does not require the limiting coefficient vector to be nef on one fixed smooth threefold.

Suppose ample real divisor classes \(D_j\) on smooth projective threefolds have coefficient vectors converging, in identified numerical bases with the same intersection tensor, to \(D\). Let \(S\) be the class of their smooth K3 boundary, and suppose the restriction vector \(f=D|_S\) satisfies

\[
f\ne0,\qquad f^2=0,\qquad f\,n_S=0,
\tag{1}
\]

where \(n_S=S|_S\). Assume there is a fixed numerical class \(P\) with \(f(P|_S)>0\). Then

\[
\boxed{D^3=0.}
\tag{2}
\]

Indeed, \(D_j^3>0\) gives \(D^3\ge0\). For each \(j\), the Hodge index theorem for an ample divisor says that the bilinear form

\[
Q_{D_j}(A,B)=D_jAB
\]

has exactly one positive eigenvalue. The limiting form \(Q_D\) has at most one. If \(D^3=Q_D(D,D)>0\), its restriction to \(D^\perp\) is negative semidefinite. But (1) says

\[
Q_D(D,S)=D^2S=f^2=0,
\qquad
Q_D(S,S)=DS^2=f\,n_S=0.
\]

Thus \(S\) is a null vector in that negative semidefinite restriction and belongs to its radical. Since \(S\) is already orthogonal to \(D\), it is orthogonal to every class for \(Q_D\). This contradicts

\[
Q_D(S,P)=DSP=f(P|_S)>0.
\]

Consequently \(D^3>0\) is impossible, proving (2). This strengthens the inequality \(D^3\ge0\); a positive boundary cube is an obstruction too. Semiampleness, a morphism defined by \(D\), and compactness of a family of smooth blocks are not required.

## Three-center reduction at arbitrary index

Use the setup and all the geometric hypotheses of the three-center result in [k3-low-genus-boundary.md](k3-low-genus-boundary.md), but now allow arbitrary indices \(i_1,i_2\) for the two rank-one Fano threefolds. The first center \(C_1\) is smooth rational or elliptic. The second centers are a smooth elliptic curve \(E\) and a disjoint smooth rational curve \(R\). Let

\[
J_i=i_iH_i,\qquad v_i=J_i^2=(-K_{X_i})^3,
\qquad c=C_1^2\in\{-2,0\}.
\]

Normal matching gives

\[
n=J_1-C_1=-J_2+E+R.
\tag{3}
\]

The low-genus argument in the preceding note shows that neither sign of \(n\) is pseudoeffective, so \(K=-n^2\ge4\) is even. Local degree data lie in a finite list by [k3-disjoint-center.md](k3-disjoint-center.md#center-of-genus-at-most-one). Put

\[
q=J_2E,\qquad r=J_2R,\qquad s=r+2.
\]

Both \(q,r\) are positive multiples of \(i_2\). The Gram matrix in the rational basis \((n,E,R)\), and the anticanonical volume identity, are

\[
M=
\begin{pmatrix}
-K&-q&-s\\
-q&0&0\\
-s&0&-2
\end{pmatrix},
\qquad
\det M=2q^2,
\qquad
\boxed{v_2=2q+2r+2-K.}
\tag{4}
\]

This lattice has signature \((1,2)\). The combined restriction-rank formula places \(J_1\) in its rational span, and

\[
a=J_1n=\frac{v_1-K-c}{2}.
\tag{5}
\]

Define

\[
A=-n+\frac KqE,\qquad B=\frac{2s}{q}E-2R.
\]

Then \(A^2=K\), \(B^2=-8\), \(AB=0\), and \(AJ_2=q+s>0\). Write

\[
J_1=-\frac aK n+UA+VB,
\qquad U>0,\qquad KU^2-8V^2=v_1+\frac{a^2}{K}.
\tag{6}
\]

The common ample restriction has the form

\[
\ell=\alpha_1J_1-b_1C_1=\alpha_2J_2-b_EE-b_RR,
\qquad \alpha_1,\alpha_2,b_1,b_E,b_R>0.
\]

Its projection to \(n^\perp\) forces \(\alpha_1-b_1>0\). Normalize that coefficient to one. Then

\[
\ell=J_1+bn,\qquad
0<b<\frac{a+\sqrt{a^2+Kv_1}}{K}\le\frac{v_1+2}{K}.
\tag{7}
\]

Comparison in the basis \((n,E,R)\) gives exactly the same coefficient formula as before:

\[
\alpha_2=U+\frac aK-b,\qquad
b_E=\alpha_2-\frac{KU+2sV}{q},\qquad
b_R=\alpha_2+2V.
\tag{8}
\]

If the graph degree is unbounded at fixed local data, then \(U\to\infty\) along a subsequence and \(V/U\to\pm\sqrt{K/8}\). The negative sign makes \(b_R/\alpha_2\to1-\sqrt{K/2}<0\), which is impossible. The positive sign requires

\[
\boxed{q\ge K+(r+2)\sqrt{K/2}.}
\tag{9}
\]

Thus the same necessary escape inequality holds for all indices on both sides. The first Fano index only changes the bounded values \(v_1,a\).

The integral lattice known on the second block is

\[
L_2=\mathbf ZH_2+\mathbf ZE+\mathbf ZR,
\qquad H_2=\frac{E+R-n}{i_2}.
\tag{10}
\]

Coordinates of integral classes in its rational span have denominators bounded by its determinant. This applies even if the full K3 Picard rank is larger than three.

## Rational boundary direction

Set \(t=\sqrt{K/2}\). If \(t\) is rational, the plane \(n^\perp\) is split. For example, (6) factors as

\[
K\left(U-\frac{2V}{t}\right)\left(U+\frac{2V}{t}\right)
=v_1+\frac{a^2}{K}>0.
\tag{11}
\]

The two factors have bounded denominators and fixed nonzero product. They therefore have only finitely many possibilities. In particular \(U,V\) and the gluing degree are bounded. This is the split case of the root criterion; no roots are needed.

## Irrational boundary direction

Suppose now that \(t\) is irrational and that an escape exists. Divide the common ample restrictions, and their ample lifts on the second block, by \(\alpha_2\) from (8). Since \(\alpha_2/U\to1\), the restriction converges to

\[
f=A+\sqrt{K/8}\,B
=J_2-(1-p)E-(1+t)R,
\qquad
p=\frac{K+(r+2)t}{q}.
\tag{12}
\]

This is a nonzero future isotropic vector in \(n^\perp\). In particular \(fH_2>0\). Let \(\mathcal E\) and \(\mathcal R\) be the exceptional divisors over the two centers, and use \(J_2\) also for the pullback of the anticanonical divisor of the second Fano threefold. The limiting lift is

\[
D=J_2-(1-p)\mathcal E-(1+t)\mathcal R.
\tag{13}
\]

All intersection tensors are fixed at the chosen local numerical type. The limit-intersection lemma applies with \(S|_S=-n\) and \(P\) the pullback of \(H_2\), so it gives \(D^3=0\).

For blowups along these disjoint centers, the cubic is

\[
\begin{aligned}
D^3={}&v_2-3q(1-p)^2+q(1-p)^3\\
&-3r(1+t)^2+(r-2)(1+t)^3.
\end{aligned}
\tag{14}
\]

Use \(v_2=2q+2r+2-K\), \(t^2=K/2\), and \(qp=K+(r+2)t\). The expression simplifies to

\[
\boxed{D^3=-K-\frac{(K+(r+2)t)^3}{q^2}+(r-2)t^3.}
\tag{15}
\]

Writing \(s=r+2\), its expansion in the rational basis \(1,t\) is

\[
\begin{aligned}
D^3={}&-K-\frac{K^3+\tfrac32K^2s^2}{q^2}\\
&+t\left[\frac{(r-2)K}{2}-\frac{3K^2s+\tfrac K2s^3}{q^2}\right].
\end{aligned}
\tag{16}
\]

The rational coefficient in the first line is strictly negative. Since \(t\) is irrational, (16) cannot vanish. This contradicts the limit-intersection lemma and excludes the remaining escape.

This argument uses the Fano boundedness theorem only to fix finitely many local numerical types. It does not inspect the individual degrees in the classification. In particular, the missing index-one degree twenty that mattered to the earlier root proof is immaterial to this stronger cubic proof.

## Graph bound and finiteness

Both boundary directions are excluded or arithmetically bounded. Thus \(J_1J_2\), and equivalently \(H_1H_2\), is bounded. Integral classes have bounded coordinate denominators, so the graph data lie in a finite list at each local numerical type.

The blocks and their marked centers were already bounded in finite-type families. The graph-family and finite polarization-selection argument of [k3-fano-gluing.md](k3-fano-gluing.md#bound-on-the-gluing-graph) now gives finitely many smooth projective smoothing deformation classes. An unblown first component is impossible by the non-pseudoeffectivity of the normal class, as in the preceding note.

The companion result [k3-two-rational-center.md](k3-two-rational-center.md) treats two rational second centers. Two disjoint elliptic second centers would be numerically proportional on a K3 surface and violate the required independence of the block's restriction classes. Together, these results cover a first block with one low-genus center and a second block with any two disjoint low-genus centers.

The general disjoint-center finiteness problem is still open. More centers, or a center of genus at least two, are not covered by this theorem.

## Root criterion

Let \(L\) be an integral lattice of signature \((1,2)\) contained in the Néron–Severi lattice of a projective K3 surface. Let \(n\in L\) satisfy \(n^2=-K<0\), and fix an ample class \(P\in L_{\mathbf Q}\). Consider ample integral classes \(H\in L_{\mathbf Q}\) with prescribed values

\[
H^2=h>0,\qquad Hn=a.
\tag{17}
\]

The integrality condition means integrality on the actual K3 surface, not necessarily membership in \(L\). Their coordinates in a fixed basis of \(L\) nevertheless have bounded denominators, because their pairings with \(L\) are integral.

There are only finitely many such \(H\) if either of the following conditions holds:

* The rational plane \(n^\perp\subset L_{\mathbf Q}\) is split, meaning that it contains a nonzero rational isotropic vector.
* The lattice \(L\) contains a root \(D\), meaning \(D^2=-2\), whose normal pairing satisfies

    \[
    \boxed{(nD)^2<2K.}
    \tag{18}
    \]

The assertion is uniform when \(L,n,P,h,a\) range over finite numerical lists. The argument does not require \(L\) to be the full Néron–Severi lattice or to be primitively embedded. It does not require a lattice isometry to arise from an automorphism of the surface.

For the split case, decompose

\[
H=-\frac aK n+v,\qquad v\in n^\perp,\qquad v^2=p:=h+\frac{a^2}{K}>0.
\tag{19}
\]

Choose two rational isotropic basis vectors for \(n^\perp\). The equation for the coordinates of \(v\) becomes \(xy=c\) for a fixed nonzero rational number \(c\). Both coordinates have bounded denominators. Clearing one common denominator reduces this to an integer factorization of one fixed nonzero integer, so there are finitely many possibilities.

For the second case, it remains to treat the nonsplit rational plane. Pell's equation produces an infinite-order rational isometry of \(n^\perp\) that preserves its future positive component. A positive power preserves \(L\) after extending it by \(g(n)=n\). Here is the denominator argument: start with a rational diagonalization, use a Pell unit on its coordinate lattice, and take a power congruent to the identity modulo a common denominator for the changes of lattice. Both that power and its inverse then preserve \(L\). The restriction of \(g\) to the positive hyperbola is a translation by a nonzero real parameter \(\tau\).

Put \(m=nD\) and

\[
d=D+\frac mK n,\qquad d^2=-\delta,
\qquad \delta=2-\frac{m^2}{K}>0.
\tag{20}
\]

For \(D_j=g^jD\), the value \(nD_j=m\) is fixed and its projection is \(d_j=g^jd\). Choose orthonormal Lorentz coordinates on \(n^\perp_{\mathbf R}\), with the positive coordinate future-pointing. After replacing \(D\) by its negative if necessary,

\[
v=\sqrt p(\cosh s,\sinh s),\qquad
d_j=\sqrt\delta(\sinh t_j,\cosh t_j),
\qquad t_j=t_0+j\tau.
\tag{21}
\]

The relevant pairings are

\[
HD_j=\sqrt{p\delta}\sinh(t_j-s)-\frac{am}{K}.
\tag{22}
\]

The analogous expression for the fixed ample class \(P\) tends to opposite signs as \(t_j\) tends to the two infinities. Choose \(j_-\) and \(j_+\) with \(t_{j_-}<t_{j_+}\) such that

\[
PD_{j_-}<0<PD_{j_+}.
\]

Each \(D_j\) is an integral root on the actual K3 surface. K3 Riemann–Roch says that one sign is effective, and the sign is determined by its pairing with \(P\). Thus every ample \(H\) satisfies

\[
HD_{j_-}<0<HD_{j_+}.
\]

By (22), these inequalities imply

\[
t_{j_-}-\operatorname{arsinh}\!\left(\frac{am}{K\sqrt{p\delta}}\right)
<s<
t_{j_+}-\operatorname{arsinh}\!\left(\frac{am}{K\sqrt{p\delta}}\right).
\tag{23}
\]

Hence \(s\), the coordinates of \(v\), and the coordinates of \(H\) are bounded. Their bounded denominators give finiteness. Only these two effective root inequalities are needed. The roots need not be irreducible.

Condition (18) is exactly the condition that the projection of the root to \(n^\perp\) be negative. The earlier perpendicular-root argument is its special case \(m=0\). The underlying K3 root-effectivity fact is recalled in [Huybrechts, Chapter 1, §2 and Chapter 8, §1–2](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

## Arithmetic byproduct

Before the structural cubic argument was found, the necessary escape inequality (9) was enumerated against all Fano indices, and the generalized root criterion was applied to the generated lattice \(L_2\). That work is retained in [k3-all-index-root-arithmetic.md](k3-all-index-root-arithmetic.md) and its [calculation script](k3-all-index-root-calculation.py).

There are thirteen numerical escape types in that calculation. Three have split \(n^\perp\); eight further types have a root satisfying (18). Exactly two types have a certified gap for such roots in \(L_2\):

\[
(i_2,v_2,K,q,r)=(2,32,6,16,2),\qquad (4,64,10,32,4).
\]

Their boundary cubes are already strictly negative, so they cause no exception to the theorem. The calculation also finds two actual zero-cube boundary types, both split. They demonstrate why strict negativity of every boundary cube would be an unnecessarily strong intermediate claim.

This finite calculation is a byproduct rather than a premise of the structural proof. Searching only \(\mathbf Zn+\mathbf ZE+\mathbf ZR\), instead of \(L_2\), would incorrectly leave additional root gaps when \(i_2>1\).
