# Two original conifold cusps force exponential rank-two decay

Date: 2026-10-16. Status: a derived estimate for an actual polarized horizontal VHS of weight three and Hodge numbers \((1,1,1,1)\) on a two-conifold pair leaf and its outgoing plumbing collar. The two conifold directions are assumed independent and symplectically orthogonal. Their outgoing square-zero rank-two logarithm has exponentially small second exterior power in the collar modulus. Combined with the [integral minor anchor](period-integral-collar-anchor.md), this excludes such an edge at the largest relevant plumbing scale. No zero-outer component hypothesis is needed.

The two original infinite cusps are essential. The [positive rank-two annulus model](period-positive-rank-two-collar.md) does not include them and therefore does not contradict this estimate.

## Statement

Let a pair leaf have two original conifold punctures and one outgoing node. On a nearby smooth curve, include the leaf and the half of its outgoing collar up to the collar center. Suppose its two positively oriented peripheral monodromies are

\[
T_u=I+N_u,\qquad T_v=I+N_v,\qquad
N_u=uu^tJ,\quad N_v=vv^tJ,
\qquad Q(u,v)=u^tJv=0,
\tag{1}
\]

where \(u,v\) are independent real flat vectors. They are primitive integral vectors in the arithmetic application. Put

\[
N=N_u+N_v.
\tag{2}
\]

Then \(N^2=0\), \(\operatorname{rank}N=2\), and \(T_uT_v=I+N\). The opposite boundary orientation replaces \(N\) by \(-N\), without changing any singular-value conclusion.

Let \(L\to\infty\) be the modulus of the full outgoing period-one collar. At a fixed point \(p\) in the leaf core and at the collar center \(p_{\mathrm{mid}}\), there are constants \(C,k,c>0\), independent of the VHS and of \(L\), such that

\[
\boxed{
\begin{aligned}
\|u\wedge v\|_{h(p)}&\le C(1+L)^k e^{-cL},\\
\|\wedge^2N\|_{h(p)}&\le C(1+L)^{2k}e^{-2cL},\\
\|\wedge^2N\|_{h(p_{\mathrm{mid}})}&\le C(1+L)^k e^{-cL}.
\end{aligned}}
\tag{3}
\]

The exponent and constants in the final line may differ from those in the first two lines. Polynomial factors can be absorbed into a smaller exponential rate. In particular, \(\sigma_2(N)\) is exponentially small in either frame.

The proof uses the two exact cusp zeros, positive curvature of the top Hodge line, and polynomial transport of flat-vector norms. It does not require an affine period chart over the whole leaf and collar, a bounded integral frame, or a prescribed limiting top line.

## Source disk

Normalize the limiting three-pointed leaf as \((\mathbf P^1;0,1,\infty)\). Its punctures are \(0,1\), and its outgoing node is \(\infty\). A plumbing coordinate on this side can be chosen as \(q=1/t\) near the node. If the plumbing parameter is \(\zeta\), the center of the outgoing collar has \(|q|=|\zeta|^{1/2}\), up to the fixed cutoff convention.

Consequently the leaf and the first half of the collar form a punctured disk

\[
D_R\setminus\{0,1\},\qquad D_R=\{|t|<R\},
\qquad R\ge C^{-1}e^{c_0L}.
\tag{4}
\]

In the exact plumbing coordinate, \(L=(2\pi)^{-1}\log(c/|\zeta|)\) and \(R=|\zeta|^{-1/2}\); thus \(\log R=\pi L+O(1)\). Bounded changes of cutoff or plumbing coordinate only change the constants in (4). One may choose a circle a fixed distance before the center if needed to keep its closure inside the smooth region. The three-pointed leaf has no complex-structure modulus, and the argument allows arbitrary argument of \(\zeta\).

Both \(u\) and \(v\) are globally defined flat sections over this punctured disk. Indeed each is fixed by both generators in (1), by their symplectic orthogonality. The same holds for the covectors \(Q(u,-)\) and \(Q(v,-)\).

## Exact cusp zero and metric extension

Write \(\mathcal L=F^3=E^{3,0}\) for the top Hodge line. At a genuine rank-one conifold cusp, its canonical extension has the following two properties:

\[
Q(u,F^3_\infty)=0,\qquad
\text{a nonzero canonical top section has a finite positive limiting Hodge norm.}
\tag{5}
\]

Here \(u\) is that cusp's vanishing vector. These assertions follow directly from the local limiting mixed Hodge structure. Its primitive weight-four part has dimension one and type \((2,2)\); its primitive weight-three part has types \((3,0)+(0,3)\). Since \(N\) is a morphism of type \((-1,-1)\),

\[
NF^3_\infty\subset F^2_\infty\cap\operatorname{im}N=0.
\tag{6}
\]

The top line projects nontrivially to the polarized \((3,0)\) line in \(\operatorname{Gr}^W_3\). Its norm is positive; adding a vector in \(\operatorname{im}N\) does not change this norm because \(F^3_\infty\subset\ker N=(\operatorname{im}N)^\perp\).

For the extension and limiting mixed Hodge structure, use [Cattani–Kaplan, Theorem 2.1 and Theorem 2.3, printed pp. 73–74](https://www.numdam.org/item/AST_1989__179-180__67_0.pdf). These statements extend the untwisted Hodge filtration holomorphically and identify its limit as a polarized mixed Hodge structure. The sign and rank-one local model are also recorded in the [local polarization calculation](period-local-polarization.md#a-conifold-filtration). Explicitly, a canonical top section has the flat expression

\[
\Omega(t)=e^{\frac{\log t}{2\pi i}N}b(t),
\qquad b(t)\text{ holomorphic},\quad b(0)=\Omega_\infty,
\qquad N\Omega_\infty=0.
\tag{7}
\]

Thus \(\Omega(t)=\Omega_\infty+O(|t|\,|\log|t||)\) on a fundamental sector, and its Hodge norm tends to the positive norm of \(\Omega_\infty\). No uniform asymptotic constant in (7) is needed below.

Extend \(\mathcal L\) across both punctures and choose a nowherezero holomorphic frame \(\Omega\) on the disk \(D_R\). This is possible because a holomorphic line bundle on a disk is trivial. Its flat-coordinate representative may be multivalued; the scalar functions

\[
a(t)=Q(u,\Omega(t)),\qquad b(t)=Q(v,\Omega(t))
\tag{8}
\]

are single-valued. They extend holomorphically across both punctures because both covectors annihilate both local logarithms. Equation (5) gives the two distinct exact zeros

\[
a(0)=0,\qquad b(1)=0.
\tag{9}
\]

Put \(h(t)=\|\Omega(t)\|_h^2\). It extends continuously and positively across \(0,1\). On the punctured disk, top-Hodge curvature gives

\[
-\partial_t\partial_{\bar t}\log h
=|\alpha(\partial_t)|_h^2\ge0,
\tag{10}
\]

up to the fixed positive normalization of the source area form. Hence \(\log h\) is superharmonic. Its bounded extension at each puncture is superharmonic on the whole disk. Equivalently, the local expansion (7) has vanishing limiting boundary flux, so there is no extra puncture term of the wrong sign.

## Boundary gauge and Schwarz estimate

The following elementary argument is the main analytic step. Work on a closed disk whose boundary is the circle selected in (4). Let \(H\) be the harmonic function on this disk with boundary value \(\log h\). Choose a holomorphic function \(g\) with \(2\operatorname{Re}g=-H\), and replace the frame by \(e^g\Omega\). This change is holomorphic and nowherezero on the whole disk. In the new frame,

\[
\log h=0\quad\text{on }|t|=R,\qquad
\log h\ge0\quad\text{on }D_R,
\tag{11}
\]

by the minimum principle for superharmonic functions. Thus

\[
\|\Omega\|_h=1\text{ on the boundary},\qquad
\|\Omega\|_h\ge1\text{ in the interior}.
\tag{12}
\]

This gauge is constructed from the line metric and makes no assertion that the period image lies in one affine chart.

Suppose the two flat vectors satisfy

\[
\sup_{|t|=R}(\|u\|_h+\|v\|_h)\le P.
\tag{13}
\]

The symplectic pairing has uniformly bounded norm in the compatible Hodge metric, so (12) gives \(|a|,|b|\le CP\) on the boundary. The maximum principle and disk Schwarz lemma, using (9), imply at the fixed core point \(t_*=i\), for \(R\ge4\),

\[
\begin{aligned}
|a(i)|&\le CP\frac{|i|}{R},\\
|b(i)|&\le CP
\left|\frac{(i-1)/R}{1-i/R^2}\right|
\le\frac{C'P}{R}.
\end{aligned}
\tag{14}
\]

Divide by \(\|\Omega(i)\|_h\ge1\). For a Hodge-unit vector \(\widehat\Omega\in F^3_i\), this proves the intrinsic bound

\[
\boxed{
|Q(u,\widehat\Omega)|+|Q(v,\widehat\Omega)|
\le \frac{CP}{R}.}
\tag{15}
\]

The choice of the global holomorphic frame has disappeared from (15).

## Polynomial norm bound

Both vectors have uniformly bounded Hodge norm at the fixed core point:

\[
\|u\|_{h(i)}+\|v\|_{h(i)}\le C.
\tag{16}
\]

To see this, choose a fixed cutoff circle in each original conifold cusp. The horizontal Schwarz estimate bounds the period displacement under its peripheral transvection. The rank-one shear calculation bounds the corresponding vanishing vector's norm there. Paths from these two cutoff circles to \(i\) remain in the uniformly bounded leaf core. The flat-vector comparison

\[
|d\log\|w\|_h|\le C\,ds_{\mathrm{hyp}}
\tag{17}
\]

then gives (16).

From the core to the collar center, a radial path has hyperbolic length \(O(1+\log L)\). This follows by integrating the complete annulus density

\[
\frac{\pi}{L}\csc\left(\frac{\pi y}{L}\right)
\]

from a fixed positive depth to \(L/2\). The center circle has uniformly bounded length. Applying (17) gives

\[
\sup_{|t|=R}(\|u\|_h+\|v\|_h)
\le C(1+L)^k.
\tag{18}
\]

These are the short-path estimates used in the [integral collar anchor](period-integral-collar-anchor.md#a-short-geometric-marking). Only the two original cusps, their leaf core, and the first half of this outgoing collar enter the upper bound; no larger exterior modulus enters it. Angular winding causes no ambiguity for these vectors, since both peripheral generators and their product fix them.

Combining (4), (15), and (18) yields

\[
|Q(u,\widehat\Omega)|+|Q(v,\widehat\Omega)|
\le C(1+L)^k e^{-c_0L}=: \delta_L.
\tag{19}
\]

## From two small outer projections to a small exterior power

At \(i\), take the real Hodge-orthogonal symplectic decomposition

\[
V_{\mathbf R}=V_O\oplus V_M,
\tag{20}
\]

where \((V_O)_{\mathbf C}=H^{3,0}\oplus H^{0,3}\) and \((V_M)_{\mathbf C}=H^{2,1}\oplus H^{1,2}\). The real vectors decompose as \(u=u_O+u_M\) and \(v=v_O+v_M\). Equation (19) is equivalent, up to fixed constants, to

\[
\|u_O\|_h+\|v_O\|_h\le C\delta_L.
\tag{21}
\]

Their exact symplectic orthogonality now matters. Since the two Hodge planes in (20) are symplectically orthogonal,

\[
Q(u_M,v_M)=-Q(u_O,v_O).
\]

In the real two-dimensional middle plane, symplectic area equals Hodge exterior norm, up to the fixed normalization. Thus

\[
\|u_M\wedge v_M\|_h\le C\delta_L^2.
\tag{22}
\]

Use (16) to bound the mixed outer-middle terms. Equations (21)–(22) give

\[
\|u\wedge v\|_{h(i)}\le C(\delta_L+\delta_L^2)\le C'\delta_L.
\tag{23}
\]

In an orthonormal symplectic frame, let \(V=(u\ v)\). Then \(N=VV^tJ\), and \(J\) is orthogonal. The two nonzero singular values of \(N\) are the eigenvalues of the Gram matrix \(V^tV\). Consequently

\[
\boxed{\ \|\wedge^2N\|_h=\det(V^tV)=\|u\wedge v\|_h^2.\ }
\tag{24}
\]

This proves the core estimates in (3). Polynomial Hodge-norm transport along the first half-collar applies also to exterior powers, and gives the center estimate. Also \(\sigma_2(N)^2\le\sigma_1(N)\sigma_2(N)=\|\wedge^2N\|\), proving exponential decay of the second singular value itself.

## Integral consequence and scope

Suppose the pair leaf lies in a fixed-topological-type subtree whose original conifold vectors span the full rational fiber. Let \(M\) be the largest internal collar modulus of that subtree, with \(M\ge2\). Since \(N\) in (2) is a nonzero integral rank-two operator, the [subtree integral minor estimate](period-integral-collar-anchor.md#anchor-inside-a-subtree) gives, at the same core point or collar center,

\[
\|\wedge^2N\|_h\ge C^{-1}M^{-A}
\tag{25}
\]

for fixed constants. Combining with (3) gives

\[
L\le C_1\log M+C_2.
\tag{26}
\]

In particular, an independent orthogonal two-conifold pair leaf cannot have an outgoing collar attaining the largest diverging modulus within that subtree. For the constant side with five conifolds and group \(H\), the original vanishing vectors span an index-three lattice, so the subtree anchor applies without using the exterior \(Q\)-collar.

The estimate does not classify every stable tree. At a smaller scale, (26) still permits another collar to be exponentially longer. It also does not apply to an annulus without its two original cusps, to a branch whose boundary directions have only emerged after component normalization, or to a pair with nonzero symplectic pairing. The new input is the exact pair of zeros (9), together with a positive metric extending across both original punctures.
