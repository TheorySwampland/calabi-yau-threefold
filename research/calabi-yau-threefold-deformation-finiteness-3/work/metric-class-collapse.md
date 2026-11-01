# Diameter selection and unavoidable local collapse

Date: 2026-11-01. Status: quantitative reformulation of the remaining selector, with elementary estimates; awaiting independent review. No uniformly thick representative is produced.

## Setting

For one exact rank-one deformation class \(\mathfrak c\) in the [specified problem](../input/56-calabi-yau-threefold-deformation-finiteness.md), give each member its Ricci-flat metric with

\[
[\omega_X]=d(\mathfrak c)^{-1/3}c_1(H_X),
\qquad d(\mathfrak c)=H_X^3,
\qquad \int_X\omega_X^3=1.
\]

Its real dimension is six and its Riemannian volume is \(V=1/6\). Retain the [classwise diameter infimum](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-deformation-diameter.md)

\[
\Delta(\mathfrak c)=\inf_{X\in\mathfrak c}\operatorname{diam}(X,\omega_X).
\]

The question is whether \(\sup_{\mathfrak c}\Delta(\mathfrak c)<\infty\). The estimates below identify two equivalent existence targets: one unit ball of uniformly positive volume on some representative of each class, or a uniformly positive first scalar eigenvalue on some representative. They do not establish either target.

## One thick ball bounds the diameter

**Proposition 1.** Let \(M\) be a compact connected Riemannian six-manifold with \(\operatorname{Ric}\ge0\), total volume \(V\), and diameter \(D\). If \(D>2\), then every \(p\in M\) satisfies

\[
\operatorname{Vol}B(p,1)
\le V\left[\left(\frac{D+2}{D-2}\right)^6-1\right].
\tag{1}
\]

Consequently, the existence of one point with \(\operatorname{Vol}B(p,1)\ge v>0\) implies

\[
D\le 2+\frac{4}{(1+v/V)^{1/6}-1}.
\tag{2}
\]

**Proof.** Choose \(q\) with \(R=d(p,q)\ge D/2\); such a point exists by applying the triangle inequality to endpoints of a diameter. For \(D>2\), the ball \(B(p,1)\) lies in the annulus centered at \(q\) with radii \(R-1\) and \(R+1\). Bishop–Gromov comparison gives

\[
\begin{aligned}
\operatorname{Vol}B(p,1)
&\le \operatorname{Vol}B(q,R+1)-\operatorname{Vol}B(q,R-1)\\
&\le\left[\left(\frac{R+1}{R-1}\right)^6-1\right]
\operatorname{Vol}B(q,R-1)\\
&\le V\left[\left(\frac{D+2}{D-2}\right)^6-1\right].
\end{aligned}
\]

The displayed rational function decreases with \(R>1\), proving (1). Solving (1) for \(D\) gives (2) when \(D>2\). The right side of (2) exceeds two, so the remaining case is automatic. ∎

Conversely, Bishop–Gromov applied to a ball of radius \(D+1\) containing all of \(M\) gives

\[
\operatorname{Vol}B(p,1)\ge\frac{V}{(D+1)^6}
\qquad\text{for every }p\in M.
\tag{3}
\]

The useful feature of (2) is that its hypothesis concerns one ball at one point; it does not require an a priori lower bound for all balls.

## Collapse throughout a deformation class

Define the best unit-ball volume available in a class by

\[
T(\mathfrak c)=\sup_{X\in\mathfrak c}\ \sup_{p\in X}
\operatorname{Vol}_{\omega_X}B(p,1).
\tag{4}
\]

Every \(T(\mathfrak c)\) belongs to \((0,V]\). Taking metrics with diameters approaching \(\Delta(\mathfrak c)\) in (3), and applying (1) to every member, gives

\[
\frac{V}{(\Delta(\mathfrak c)+1)^6}
\le T(\mathfrak c)
\le V\left[\left(\frac{\Delta(\mathfrak c)+2}{\Delta(\mathfrak c)-2}\right)^6-1\right]
\quad\text{if }\Delta(\mathfrak c)>2.
\tag{5}
\]

The lower inequality holds without the final restriction. Therefore

\[
\sup_{\mathfrak c}\Delta(\mathfrak c)<\infty
\quad\Longleftrightarrow\quad
\inf_{\mathfrak c}T(\mathfrak c)>0.
\tag{6}
\]

For the reverse direction, if \(T(\mathfrak c)\ge v_0\) in every class, choose a member and a point with unit-ball volume greater than \(v_0/2\), and use (2). Supremum attainment is unnecessary.

More precisely, for any sequence of classes,

\[
\Delta(\mathfrak c_j)\longrightarrow\infty
\quad\Longleftrightarrow\quad T(\mathfrak c_j)\longrightarrow0.
\tag{7}
\]

Thus failure of uniform diameter selection yields local collapse uniformly over **every representative and every point** in the selected classes. The upper bound in (5) is asymptotic to \(24V/\Delta(\mathfrak c_j)\). This is stronger than finding a collapsing degeneration inside a fixed class: changing its complex structure cannot produce a thick point in a class with small \(T\).

The estimate does not convert that collapse into a holomorphic fibration. In particular, the [inherited rank-one fibration obstruction](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-deformation-diameter.md#why-collapse-does-not-give-a-nef-boundary-on-the-same-fiber) remains intact. A real SYZ collapse is compatible with that obstruction.

## Spectral formulation

Let \(\lambda_1(M)\) be the first positive eigenvalue of the nonnegative scalar Laplacian. For a compact Ricci-nonnegative six-manifold,

\[
\frac{\pi^2}{D^2}\le\lambda_1(M)\le\frac{4096}{D^2}.
\tag{8}
\]

The lower estimate is Zhong–Yang's inequality, recorded and refined by [Hang–Wang, *A remark on Zhong–Yang's eigenvalue estimate*, introduction and Theorem 1](https://math.nyu.edu/~fengbo/eigenvalue1.pdf). The upper constant here is elementary and not optimized. Choose diameter endpoints \(p,q\), put \(r=D/4\), and take the disjointly supported tent functions \(\phi_p=(1-d(p,\cdot)/r)_+\) and \(\phi_q\). Each satisfies

\[
\frac{\int|d\phi_p|^2}{\int\phi_p^2}
\le\frac{4}{r^2}\frac{\operatorname{Vol}B(p,r)}{\operatorname{Vol}B(p,r/2)}
\le\frac{2^8}{r^2}=\frac{4096}{D^2}.
\]

A nonzero linear combination of the two tents with integral zero has Rayleigh quotient no larger than the maximum of their individual quotients, because their supports are disjoint. The variational principle proves the upper estimate in (8).

Consequently, with

\[
\Lambda(\mathfrak c)=\sup_{X\in\mathfrak c}\lambda_1(X,\omega_X),
\]

one has

\[
\frac{\pi^2}{\Delta(\mathfrak c)^2}
\le\Lambda(\mathfrak c)
\le\frac{4096}{\Delta(\mathfrak c)^2}.
\tag{9}
\]

Uniform diameter selection is therefore also equivalent to \(\inf_{\mathfrak c}\Lambda(\mathfrak c)>0\). This is an existence assertion about the best available eigenvalue in each class, not a spectral-gap assertion for every metric or a consequence of \(H^1(X,\mathcal O_X)=0\).

## Geometric input still needed

The [Kähler-limit degree theorem](metric-kahler-limit.md) now leaves the selector as a separate global issue. Equations (6)–(9) give concrete local-volume and spectral objectives with the same quantifiers. To advance the global problem, one must produce a uniformly thick point or a uniformly positive spectral supremum in every actual deformation class, or show that unavoidable whole-class collapse has an algebraic consequence that bounds its primitive degree.

None of those existence statements is proved here. Finite Weil–Petersson volume on each fixed moduli space, classwise canonical GH completion, and a prescribed collapsing family do not provide the required lower bound for \(T\) or \(\Lambda\) across different classes. The quantitative estimates clarify the alternative that must be excluded; they are not a new uniform selector theorem.

For arbitrary Picard rank, the same estimates apply after taking the infimum and suprema over both the smooth member of the class and all its unit-volume Ricci-flat Kähler metrics. The rank-one normalization above is the special case in which the numerical Kähler ray is unique. With this enlarged choice set, the one-ball and scalar-eigenvalue formulations are suitable for the arbitrary-rank [holomorphic-selector theorem](metric-holomorphic-selector.md), without fixing an integral polarization in advance.
