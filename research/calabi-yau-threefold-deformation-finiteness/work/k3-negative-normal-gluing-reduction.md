# Negative-normal gluing from fixed local data

Date: 2026-10-16. Status: a complete mixed-degree bound when the fixed normal has negative square and either its pairing with the opposite polarization is nonnegative or its perpendicular plane has a rational isotropic ray. The remaining branch is described explicitly below. This note does not assert a bound for that branch.

## Setup

Use the rank-\((3,2)\) two-plus-one sequential-center format. The [opposite-degree bound](k3-fixed-first-opposite-degree.md) allows us to fix

\[
\operatorname{Gram}(J,C_1,C_2),\qquad
H^2=g,\qquad Hn=B,\qquad
n=J-C_1-C_2=C_3-H,\qquad n^2=k=-K<0.
\tag{1}
\]

The first Gram matrix is nondegenerate, with determinant \(\Delta\). In the remaining coefficient chamber an actual common ample restriction has the form

\[
\ell=J-pC_1-qC_2=\delta(H-rn),
\qquad p\ge1,\quad 0<q<p,\quad \delta,r>0.
\tag{2}
\]

The conclusion about rational perpendicular rays below does not require the coefficient chamber. The exclusion of a vanishing transverse cubic uses only nonnegative limiting coefficients; the stated residual chamber gives the sharper final description.

Write \(X\) for the first threefold block, \(S\subset X\) for its anticanonical K3 divisor, and \(\mathcal J,E_1,E_2\) for the divisor classes restricting to \(J,C_1,C_2\). Thus \(S=\mathcal J-E_1-E_2\) and \(S|_S=n\). Identify the three-dimensional rational divisor space of \(X\) with its restriction image. Denote its cubic form by \(\mathcal T\), its polarized trilinear form by the same letter, and the K3 pairing by \(G\). Then

\[
\mathcal T(S,x,y)=G(x,y).
\tag{3}
\]

All tensors in (3) are fixed by the first local data. In particular they remain fixed even if the geometric first block varies. Limits of its actual ample classes have nonnegative mixed intersections with the fixed nef class \(\mathcal J\). Their limiting Hodge forms have at most one positive eigenvalue.

## Rational perpendicular ray

Suppose that \(n^\perp\) contains a nonzero rational isotropic class. Because it is a rational plane of signature \((1,1)\), both of its null rays are rational. Choose future integral generators \(F,G_0\) of these two rays, after clearing denominators in the fixed span of \(J,C_1,C_2\). Put \(c=FG_0>0\).

Projecting \(H\) orthogonally to \(n^\perp\) gives

\[
H-\frac Bk n
=\frac{HG_0}{c}F+\frac{HF}{c}G_0.
\]

Taking squares yields

\[
\boxed{2K(HF)(HG_0)=c(Kg+B^2).}
\tag{4}
\]

Both factors on the left are positive integers. The right side is fixed. There are therefore finitely many possibilities for \((HF,HG_0)\), and these pairings together with \(Hn=B\) determine \(H\). In particular \(JH\) is bounded. This is a factorization argument in the fixed lattice; an unbounded Pell family cannot occur in this split perpendicular plane.

## Shape of an escaping limit

Assume now that \(t=JH\to\infty\). The preceding paragraph forces the perpendicular plane to be anisotropic over \(\mathbb Q\). Positivity of \((H-rn)^2\) gives the uniform bound

\[
0<r<\frac{-B+\sqrt{B^2+Kg}}K.
\tag{5}
\]

The normalized coefficients in (2) are bounded, since \(J\ell=h-pd_1-qd_2>0\). Moreover

\[
J\ell=\delta(t-rJn)
\]

implies \(\delta=O(t^{-1})\). Passing to a subsequence, the restrictions and their first-block lifts converge to nonzero classes

\[
f=J-p_0C_1-q_0C_2,\qquad
D_0=\mathcal J-p_0E_1-q_0E_2,
\tag{6}
\]

with \(p_0\ge1\) and \(0\le q_0\le p_0\). The limit is nonzero because its \(J\)-coordinate is one. Equations (1), (2), and (5) give

\[
f^2=0,\qquad nf=0,\qquad Jf>0.
\tag{7}
\]

The last inequality follows from the Lorentzian form and the future orientation of the ample classes. Thus \(f\) lies on one of the two irrational null rays of \(n^\perp\).

The limiting cubic also vanishes:

\[
D_0^3=0.
\tag{8}
\]

Indeed let \(Q_{D_0}(A,A')=D_0AA'\). This form has at most one positive eigenvalue. If \(D_0^3>0\), its restriction to the orthogonal complement of \(D_0\) is negative semidefinite. But (7) gives

\[
Q_{D_0}(D_0,S)=0,\qquad
Q_{D_0}(S,S)=0,\qquad
Q_{D_0}(S,\mathcal J)=fJ>0.
\]

A null vector in that negative semidefinite complement must lie in the radical of the whole form, contradicting the last equality. Nonnegativity of \(D_0^3\) then proves (8).

## Binary cubic factorization

Use the rational decomposition

\[
N^1(X)_{\mathbb Q}=\mathbb QS\oplus U,
\qquad U=n^\perp,
\qquad Q(w)=G(w,w).
\]

Equation (3) gives the exact cubic expression

\[
\mathcal T(zS+w)=kz^3+3zQ(w)+\mathcal T_U(w).
\tag{9}
\]

The binary quadratic \(Q\) is irreducible over \(\mathbb Q\). By (7) and (8), the rational binary cubic \(\mathcal T_U\) vanishes on one of its irrational null rays. Hence \(Q\) divides \(\mathcal T_U\), so a rational linear form \(L\) on \(U\) satisfies

\[
\boxed{\mathcal T(zS+w)=kz^3+Q(w)\bigl(3z+L(w)\bigr).}
\tag{10}
\]

Polarizing at \(D_0=f\in U\) gives

\[
D_0^2=\lambda D_0S,
\qquad \lambda=\frac23L(f)\ge0.
\tag{11}
\]

Here equality means equality of linear functionals on the first divisor space. The sign follows by pairing with \(\mathcal J\), since \(D_0^2\mathcal J\ge0\) and \(fJ>0\).

In fact \(L(f)>0\). If \(L(f)=0\), irrationality of the ray and rationality of \(L\) force \(L=0\). Formula (10) would then become

\[
\mathcal T(x)=\frac{3(nx)G(x,x)}k-\frac{2(nx)^3}{k^2}.
\tag{12}
\]

Put \(A=nJ\) and \(h=J^2=\mathcal J^3>0\). Evaluating (12) on \(J\), and setting \(u=A/k\), \(v=h/k<0\), gives

\[
v=\frac{2u^3}{3u-1}.
\]

Thus \(0<u<1/3\), so \(A<0\). On the other hand \(\mathcal J^2E_i=0\) for each sequential exceptional divisor. Polarizing (12) therefore gives

\[
\frac{nC_i}{JC_i}
=\frac{-2Ak}{hk-2A^2}>0.
\tag{13}
\]

Both \(nC_i\) are positive. But (6) would imply

\[
nf=A-p_0nC_1-q_0nC_2<0,
\]

contrary to (7). This proves \(L(f)>0\) and \(\lambda>0\).

## Positive opposite pairing

Suppose \(B>0\). Divide the first ample divisor by \(\delta\), and let \(T_H\) be the rational lift of \(H\). Then

\[
D=T_H-rS
\]

is ample. Set

\[
P=DS^2=B+Kr\ge B,
\qquad E=D^2S=g-2Br-Kr^2\le g.
\]

The threefold Hodge index inequality gives

\[
0<D^3\le\frac{E^2}{P}\le\frac{g^2}{B}.
\tag{14}
\]

Write \(T_H=(B/k)S+w_H\), so

\[
Q(w_H)=g-\frac{B^2}{k}>0.
\]

Formula (10) yields

\[
D^3=k\left(\frac Bk-r\right)^3
+\left(g-\frac{B^2}{k}\right)
\left(3\left(\frac Bk-r\right)+L(w_H)\right).
\tag{15}
\]

The terms involving \(r\) stay bounded by (5). Meanwhile \(w_H/t\to f/(Jf)\), and \(L(f)>0\), so \(L(w_H)\to+\infty\). This contradicts (14). Thus an unbounded mixed degree is impossible when \(B>0\).

## Zero opposite pairing

The case \(B=0\) follows from a fixed adjoint perturbation. First, the rational lift \(T_H\) is itself ample. Indeed \(T_H=D+rS\), where \(D\) is the actual ample divisor used above and \(T_H|_S=H\) is ample. Choose \(0<\varepsilon<1\) so that \(H-\varepsilon D|_S\) remains ample. For a curve outside \(S\),

\[
(T_H-\varepsilon D)\Gamma
=(1-\varepsilon)D\Gamma+rS\Gamma>0;
\]

for a curve inside \(S\), positivity follows from the chosen restriction. Consequently \(T_H-\varepsilon D\) is nef, and its sum with the ample class \(\varepsilon D\) is ample.

The fixed denominator bound gives an integral ample Cartier class \(A=|\Delta|T_H\). Every \(K_X\)-negative extremal ray contains a rational curve \(\Gamma\) with \(0<-K_X\Gamma\le6\), by [Fujino's cone-length theorem, Theorem 1.2](https://www.math.kyoto-u.ac.jp/~fujino/length-v2.pdf). Since \(A\Gamma\ge1\), the cone theorem implies that \(K_X+6A\) is nef. Therefore

\[
T_H-\frac{1}{6|\Delta|}S\quad\text{is nef},
\qquad
D'=T_H-\rho S\quad\text{is ample},
\qquad \rho=\frac{1}{12|\Delta|}.
\]

When \(B=0\), this fixed perturbation satisfies

\[
D'S^2=K\rho>0,\qquad
D'^2S=g-K\rho^2>0.
\]

Hodge index bounds \(D'^3\) by the fixed number \((g-K\rho^2)^2/(K\rho)\). But (15), now with \(r=\rho\), again gives \(D'^3\to+\infty\). This contradiction excludes \(B=0\).

## Intermediate Fano block

In the negative-normal residual chamber, the first intermediate blowup is Fano. To see this, put

\[
M=J-C_1,\qquad m=M^2,\qquad b=MC_2.
\tag{16}
\]

The [first-anticanonical reduction](k3-residual-first-anticanonical.md) gives the identity

\[
pM=\ell+(p-1)J+qC_2,
\tag{17}
\]

and shows that \(M\) is positive on every irreducible curve other than \(C_2\). If \(b<0\), that reduction forces \(b=-1\), \(C_2^2=-2\), and \(m\ge0\). But then

\[
n^2=(M-C_2)^2=m-2b+C_2^2=m\ge0,
\]

contrary to (1). If \(b=0\), the same reduction makes \(M\) nef and big, so its positive even square satisfies \(m\ge2\); again \(n^2=m+C_2^2\ge0\). Therefore \(b>0\). Equation (17) now shows that \(M\) is nef and big and positive on every irreducible curve, hence ample on the K3 surface. In particular

\[
\boxed{MC_2>0,\qquad m=h-2d_1+c_1>0.}
\tag{18}
\]

Let \(Y=\operatorname{Bl}_{C_1}V_1\) be the first intermediate threefold, and let \(S_0=-K_Y\) be its strict anticanonical K3 divisor. Its restriction is \(M\). Every curve in \(S_0\) has positive intersection with \(S_0\), and every curve outside this effective divisor has nonnegative intersection with it. Thus \(S_0\) is nef; its cube is \(m>0\), so it is big. The base-point-free theorem makes it semiample.

If \(S_0\) were not ample, its morphism would contract a curve \(\Gamma\) with \(S_0\Gamma=0\). Ampleness of \(M\) prevents \(\Gamma\) from lying in \(S_0\). Its zero intersection with the effective divisor \(S_0\) then makes it disjoint from \(S_0\), and hence from the later blowup center \(C_2\subset S_0\). On the final block, the actual ample divisor in (2) would satisfy

\[
(\mathcal J-pE_1-qE_2)\widetilde\Gamma
=(1-p)\mathcal J\Gamma\le0,
\]

because \(\mathcal J\) is nef. This is a contradiction. Hence \(-K_Y=S_0\) is ample and \(Y\) is Fano.

## Exact residual branch

Any escape not excluded above must satisfy all of the following conditions:

\[
\boxed{
\begin{gathered}
k=-K<0,\qquad B=Hn<0,\\
\operatorname{Bl}_{C_1}V_1\text{ is Fano},\qquad
(J-C_1)^2>0,\quad (J-C_1)C_2>0,\\
n^\perp\text{ has no rational null ray},\\
f=J-p_0C_1-q_0C_2,\qquad p_0>1>q_0>0,\\
f^2=nf=0,\qquad fC_1>0,\quad fC_2>0,\\
\mathcal T_U=QL,\qquad L(f)>0.
\end{gathered}}
\tag{19}
\]

For the strict center pairings, a rational class \(C_i\) perpendicular to the irrational ray would have to be proportional to \(n\): otherwise the two rational independent classes \(n,C_i\) would determine a rational perpendicular line. Such proportionality is impossible because \(J,C_1,C_2\) are independent. The limiting nonnegative pairings are therefore strictly positive.

Now \(nf=0\) is equivalent to

\[
(p_0-1)fC_1+(q_0-1)fC_2=0.
\]

Since \(p_0\ge1\), it forces \(p_0>1>q_0\); equality \(p_0=q_0=1\) would give \(f=n\), contradicting their different squares. Finally, the [sequential cubic](k3-sequential-center.md) gives \(D_0^2E_2=0\) when \(q_0=0\), whereas (11) gives \(D_0^2E_2=\lambda fC_2>0\). Thus \(q_0>0\).

The opposite smooth center imposes the additional fixed numerical restrictions

\[
HC_3=g+B>0,\qquad
C_3^2=g+2B-K\ge-2,
\qquad K\le g+2B+2.
\tag{20}
\]

These restrictions and (19) are necessary, not sufficient, for actual gluing. In particular this note produces no geometric example in the residual branch. A remaining argument must exclude its irrational cubic factorization, exploit actual ample-cone geometry beyond the conditions used here, or exhibit realizable data that survive those conditions.

## Thirty-second-batch continuation

The residual identified here is now excluded by [negative-normal gluing finiteness](k3-negative-normal-gluing-finiteness.md). The [fixed-fiber construction](k3-fixed-fiber-nef-limit.md), [anticanonical section bound](k3-anticanonical-section-volume.md) and [Mori argument](k3-irrational-boundary-mori-obstruction.md) close the specified smooth-initial-K3 two-plus-one format. A separate [finite factorization certificate](k3-irrational-factorization-certificate.md) excludes the same irrational alternative in the geometrically bounded arithmetic list. Larger intersecting-center formats remain outside this result.

## Thirty-third-batch continuation

For larger center configurations, the [rank-free nef identity](k3-rank-free-nef-boundary.md) gives \(D_0^2=\lambda D_0S\) with \(\lambda\ge0\), and \(\lambda=0\) means numerical dimension one. An actual anticanonical K3 bundle example realizes that zero coefficient. The [rank-four constant-volume model](k3-higher-rank-bounded-volume-model.md) also shows why unbounded mixed degree does not formally force unbounded lift cube. The [higher-rank entry](k3-higher-rank-gluing-entry.md) separates these two cases. The [birational section filtration](k3-birational-section-filtration.md), [divisorial step](k3-irrational-boundary-divisorial-step.md) and [MMP transport](k3-irrational-boundary-mmp-transport.md) retain the nef restriction and K3 boundary through specified steps, but do not establish preservation of negative-normal pseudoeffectivity through every step. The completed two-plus-one theorem is unchanged; an unrestricted higher-rank theorem is not obtained here.
