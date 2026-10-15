# Irrational boundary under a divisorial contraction

Date: 2026-10-16.

This note treats one \(D\)-trivial, \(K_X\)-negative divisorial contraction from a smooth threefold. It preserves the numerical boundary identities, describes the induced K3 contraction, and gives a sufficient condition for preservation of the negative normal class. It does not establish a terminal minimal model program or eliminate its remaining curve case.

## Setup

Let \(X\) be a smooth projective threefold, let \(S\in|-K_X|\) be a smooth K3 surface, and let \(D\in N^1(X)_{\mathbb R}\) be nef. Assume

\[
D^3=D^2S=DS^2=0,
\qquad
D^2=\lambda DS\ne0,
\qquad \lambda>0.
\tag{1}
\]

Write

\[
f=D|_S,
\qquad n=S|_S,
\qquad R=-n.
\tag{2}
\]

Assume that \(f\ne0\), its ray contains no nonzero rational class, and \(R\) is pseudoeffective. Thus \(f^2=fn=0\). No rank-three hypothesis on the ambient divisor space or on \(\operatorname{NS}(S)\) is imposed.

Let

\[
\phi:X\longrightarrow X'
\tag{3}
\]

be the contraction of a \(K_X\)-negative extremal ray on which \(D\) vanishes, and suppose that \(\phi\) is divisorial. Denote its exceptional divisor by \(E\), put \(S'=\phi(S)\), and write \(g=\phi|_S:S\to S'\).

The descent of divisor classes and the classification used below are the smooth-threefold contraction results of [Mori, *Threefolds whose canonical bundles are not numerically effective*, Theorems 3.2–3.3, pp. 146–147](https://annals.math.princeton.edu/1982/116-1/p04). The exceptional divisor list also appears in [Mori's original announcement, Theorem 5, p. 3125](https://pmc.ncbi.nlm.nih.gov/articles/PMC349565/pdf/pnas00493-0067.pdf).

## Numerical preservation

The class \(D\) descends to a nef real class \(D'\), and

\[
D=\phi^*D',
\qquad
K_X=\phi^*K_{X'}+aE,
\qquad
S=\phi^*S'-aE,
\qquad a>0.
\tag{4}
\]

The target is terminal, \(S'\sim-K_{X'}\), and the pullbacks involving \(S'\) are rational Cartier pullbacks. In the standard notation for the five divisorial types, the discrepancy is

\[
a=
\begin{cases}
1,&E1\text{ (curve)},\\
2,&E2,\\
1,&E3\text{ or }E4,\\
\tfrac12,&E5.
\end{cases}
\tag{5}
\]

Since \(\phi(E)\) has dimension at most one, the projection formula gives \(D^2E=0\). Equation (1) then gives

\[
DSE=0.
\tag{6}
\]

Also \((\phi^*D')(\phi^*S')E=0\), because the pushforward of the divisor cycle \(E\) is zero. Substituting (4) into (6) proves the useful additional identity

\[
DE^2=0.
\tag{7}
\]

Pushing forward the curve identity in (1), and expanding the triple intersections using (6)–(7), gives

\[
D'^3=D'^2S'=D'S'^2=0,
\qquad
D'^2=\lambda D'S'.
\tag{8}
\]

The nonzero square is preserved under birational pullback of a nef class, so \(D'^2\ne0\). In particular, the numerical dimension remains two. Put

\[
f'=D'|_{S'},
\qquad
n'=S'|_{S'}.
\tag{9}
\]

Then \(g^*f'=f\), and the ray of \(f'\) is still irrational.

## K3 image

Choose compatible canonical divisors. Equation (4) gives the crepant equality

\[
K_X+S=\phi^*(K_{X'}+S').
\tag{10}
\]

The smooth pair \((X,S)\) is purely log terminal. Equality (10), including discrepancy zero for \(E\), transfers this property to \((X',S')\). Hence \(S'\) is normal. The normality and adjunction statements used here are recorded in [Fujino, *Adjunction for purely log terminal pairs*, §2, p. 3](https://www.math.kyoto-u.ac.jp/~fujino/adjunction-for-plt.pdf#page=3).

The terminal threefold \(X'\) is smooth in codimension two. Consequently, the different in adjunction to \(S'\) has no divisorial support and is zero. Adjunction gives \(K_{S'}\sim0\); it is Cartier because \(K_{X'}+S'\) is the trivial Cartier divisor. The klt surface \(S'\) with Cartier canonical divisor has only Du Val singularities. Thus \(g\) is its crepant minimal resolution by the smooth K3 surface \(S\).

The following elementary consequence of irrationality will be used repeatedly:

\[
0\ne v\in\operatorname{NS}(S)_{\mathbb Q},
\quad fv=0
\quad\Longrightarrow\quad
v^2<0.
\tag{11}
\]

Indeed, the Hodge index theorem makes the form on \(f^\perp\) negative semidefinite with radical \(\mathbb Rf\). Equality would put a nonzero rational vector on the irrational ray. In particular, every irreducible curve perpendicular to \(f\) is a smooth rational curve of square \(-2\).

The divisor

\[
B=E|_S
\tag{12}
\]

is effective and nonzero in each contraction type. Equation (6) gives \(fB=0\), so every irreducible component of \(B\) is such a \((-2)\)-curve.

## Curve center

In type \(E1\), the target is smooth and \(\phi\) is the blowup of a smooth curve \(C\subset X'\). The exceptional divisor is a ruled surface over \(C\), \(a=1\), and \(S\) has degree one on every ruling fiber.

Set \(s=(-K_{X'})C=S'C\). The blowup formulas give

\[
E^3=-\deg N_{C/X'},
\qquad
\deg N_{C/X'}=s+2g(C)-2,
\qquad
B^2=SE^2=2g(C)-2.
\tag{13}
\]

Since \(B\) is a nonzero rational class perpendicular to \(f\), equation (11) makes its square negative. Therefore \(g(C)=0\), and

\[
C\simeq\mathbb P^1.
\tag{14}
\]

The degree-one intersection with the ruling implies that \(B\) has one horizontal component \(B_0\), a section mapping isomorphically to \(C\). Its other components are ruling fibers. Write initially

\[
B=B_0+\sum_{i=1}^r m_i\Gamma_i,
\qquad m_i\ge1.
\tag{15}
\]

Each component is a smooth \((-2)\)-curve on \(S\). Distinct ruling fibers are disjoint. A section meets a ruling fiber transversely on the smooth surface \(E\); since \(S\) is smooth, the same two curves have intersection one on \(S\). Thus

\[
B_0^2=\Gamma_i^2=-2,
\qquad B_0\Gamma_i=1,
\qquad \Gamma_i\Gamma_j=0\quad(i\ne j).
\tag{16}
\]

For completeness, the local assertion uses coordinates on \(E\) in which the intersection divisor has equation \(uv^{m_i}=0\). Smoothness of \(S\) makes its derivative in the direction normal to \(E\) nonzero at the crossing, so these coordinates remain local coordinates on \(S\), and the two reduced branches meet once.

The exceptional normal bundle has \(E\Gamma_i=-1\). Consequently,

\[
-1=B\Gamma_i=1-2m_i,
\qquad
m_i=1.
\tag{17}
\]

There can be at most three fibers. If four were present, the effective integral class \(2B_0+\Gamma_1+\cdots+\Gamma_4\) would be nonzero, perpendicular to \(f\), and have square zero, contradicting (11). Therefore

\[
B=B_0+\Gamma_1+\cdots+\Gamma_r,
\qquad 0\le r\le3.
\tag{18}
\]

The full intersection graph of \(B\) is \(A_1,A_2,A_3,D_4\) for \(r=0,1,2,3\), respectively. The exceptional locus of \(g\) consists only of the disjoint fibers \(\Gamma_i\), while \(B_0\) maps onto \(C\). Accordingly, \(S'\) has exactly \(r\) singular points along this center, each of type \(A_1\). The full graph of \(B\) must not be confused with the exceptional graph of \(g\).

Thus irrationality excludes every positive-genus curve center and limits the singularity introduced on \(S'\) to at most three disjoint \(A_1\) points.

## Point center

For a point contraction, the exceptional divisor and its normal bundle are as follows. The last two columns are obtained from adjunction on \(E\).

| Type | Exceptional divisor \(E\) | \(\mathcal O_E(E)\) | \(a\) | \(\mathcal O_E(S)\) |
| --- | --- | --- | --- | --- |
| \(E2\) | \(\mathbb P^2\) | \(\mathcal O(-1)\) | \(2\) | \(\mathcal O(2)\) |
| \(E3\) | Smooth quadric | \(\mathcal O(-1,-1)\) | \(1\) | \(\mathcal O(1,1)\) |
| \(E4\) | Quadric cone | \(\mathcal O(-1)\) | \(1\) | \(\mathcal O(1)\) |
| \(E5\) | \(\mathbb P^2\) | \(\mathcal O(-2)\) | \(\tfrac12\) | \(\mathcal O(1)\) |

In each case

\[
B^2=SE^2=-2.
\tag{19}
\]

For \(E2,E3,E4\), the intersection \(B\) is a plane conic or a quadric hyperplane section. It is either a smooth rational curve or two distinct lines. A double line is impossible: its reduced line would have square \(-2\) on \(S\), making \(B^2=-8\), contrary to (19). If \(B=L_1+L_2\), then (19) gives \(L_1L_2=1\). The exceptional configuration on \(S\) is therefore \(A_1\) or \(A_2\). For \(E5\), it is one line and the configuration is \(A_1\).

All these curves map to the contraction point. Irrationality of \(f\) by itself does not exclude any of these point types: it permits orthogonality to a negative definite rational root configuration.

## Negative normal class

Restricting (4) to \(S\) gives the exact update

\[
R=g^*R'+aB,
\qquad R'=-n'.
\tag{20}
\]

First replace the pseudoeffective rational class \(R\) by an effective rational representative. The surface Zariski decomposition writes \(R=P+N\), with \(P\) nef and rational and \(N\) effective and rational; see [Fujita, *Zariski decomposition and canonical rings of elliptic threefolds*, Remark 1.20, p. 25](https://www.jstage.jst.go.jp/article/jmath1948/38/1/38_1_19/_pdf#page=7). Since \(fR=0\) and both \(fP\) and \(fN\) are nonnegative, \(fP=0\). The nef class \(P\) must be proportional to \(f\), and rationality then forces \(P=0\). Thus

\[
R\equiv N,\qquad N\ge0\text{ a rational divisor}.
\tag{21}
\]

Every component of \(N\) is perpendicular to \(f\), hence is a smooth \((-2)\)-curve. The intersection form on their rational span is negative definite. In what follows \(R\) denotes this effective rational representative when coefficients are discussed.

For a point contraction, \(g_*B=0\), so (20) gives

\[
R'=g_*R.
\tag{22}
\]

Therefore the negative normal class remains numerically represented by an effective rational divisor.

For the curve contraction, \(a=1\) and \(g_*B=C\), so instead

\[
R'=g_*R-C=g_*(R-B).
\tag{23}
\]

This subtraction requires coefficient control; effectivity is not obtained from pushforward alone.

Write the effective rational representative as

\[
R=t_0B_0+\sum_{i=1}^r t_i\Gamma_i+R_{\mathrm{out}},
\qquad t_i\ge0,
\tag{24}
\]

where \(R_{\mathrm{out}}\) is effective and contains none of the displayed curves. Set

\[
u_0=R_{\mathrm{out}}B_0\ge0,
\qquad
u_i=R_{\mathrm{out}}\Gamma_i\ge0.
\tag{25}
\]

Because \(S\Gamma_i=1\) and \(SB_0=s-BB_0=s+2-r\), one has

\[
R\Gamma_i=-1,
\qquad RB_0=-s-2+r.
\tag{26}
\]

Equations (16) and (24)–(26) imply

\[
t_i=\frac{t_0+1+u_i}{2},
\qquad
\left(2-\frac r2\right)t_0
=s+2-\frac r2+u_0+\frac12\sum_{i=1}^r u_i.
\tag{27}
\]

Since \(r\le3\), the coefficient \(2-r/2\) is positive. In particular,

\[
s\ge0
\quad\Longrightarrow\quad
t_0\ge1,\quad t_i\ge1
\quad\Longrightarrow\quad
R-B\ge0
\quad\Longrightarrow\quad
R'\text{ has an effective rational divisor representative}.
\tag{28}
\]

More precisely, the coefficient calculation shows that \(R-B\ge0\) is equivalent to

\[
s+u_0+\frac12\sum_{i=1}^r u_i\ge0.
\tag{29}
\]

## Remaining case

All the identities in (8) survive this single smooth-source divisorial step. The K3 image is normal with Du Val singularities. Point contractions preserve pseudoeffectivity of the negative normal class, and a curve contraction does so under the sufficient condition \(s=(-K_{X'})C\ge0\).

For a curve center with \(s<0\), equation (29) may still hold, but the argument above does not force it. No geometric counterexample to preservation is asserted. A general iteration must supply the missing coefficient control or re-establish pseudoeffectivity on the target by another argument; it must also handle contractions and flips after the ambient threefold becomes singular. These questions are outside this single-step result.
