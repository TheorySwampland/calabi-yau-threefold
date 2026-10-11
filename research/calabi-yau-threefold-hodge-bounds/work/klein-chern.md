# The Chern cycle of the Klein quotient resolution

This note proves the following statement for the Klein model \(X_7\):

\[
c_2(X_7)=4\sum_{p=1}^{7}\sum_{i=1}^{3}[C_{p,i}]
\quad\text{in }\mathrm{CH}_1(X_7)_{\mathbf Q},
\qquad
\min_{H\ \mathrm{very\ ample}}c_2(X_7)\cdot H=84.
\]

Here the 21 curves \(C_{p,i}\simeq\mathbf P^1\) are the pairwise intersections of the exceptional surfaces. In particular, \(c_2(X_7)\cdot H=12\) is impossible for an ample integral divisor \(H\). The minimum 84 is attained by primitive very ample divisors of unbounded cube on this one fixed threefold.

The local exceptional configuration and the classification of \(X_7\) are cited below. The Chern-cycle calculation and the ordinary-blowup calculation are given in full. This is a result about a fixed threefold and its polarizations; it does not establish unbounded Hodge numbers.

## Model

Let \(\zeta=\exp(2\pi i/7)\), let

\[
C=(x_0x_1^3+x_1x_2^3+x_2x_0^3=0)\subset\mathbf P^2,
\qquad A_7=\operatorname{Jac}(C),
\]

and let \(g\) be induced by

\[
[x_0:x_1:x_2]\longmapsto[\zeta x_0:\zeta^2x_1:\zeta^4x_2].
\]

Put \(Y_7=A_7/\langle g\rangle\), and write

\[
f:X_7\longrightarrow Y_7
\]

for its unique crepant resolution. Oguiso–Sakurai, Theorem (3.4)(1), identifies this as a birational \(c_2\)-contraction and states

\[
\rho(X_7)=24,\qquad \rho(Y_7)=3,\qquad \pi_1(X_7)=1.
\]

See [Oguiso–Sakurai, arXiv:math/9909175, p.26](https://arxiv.org/pdf/math/9909175). The definition of the Klein pair is on p.4.

The tangent eigenvalues of \(g\) are \(\zeta,\zeta^2,\zeta^4\). Thus \(1-g\) is an isogeny, with

\[
\#\operatorname{Fix}(g)
=\deg(1-g)
=\left|(1-\zeta)(1-\zeta^2)(1-\zeta^4)\right|^2
=\prod_{k=1}^{6}(1-\zeta^k)
=7.
\]

Since the group has prime order, the quotient is smooth away from the images of these seven points. Each singularity has type \(\frac17(1,2,4)\).

## Exceptional configuration

For each singular point \(p\), write the three exceptional surfaces as \(S_{p,1},S_{p,2},S_{p,3}\), with indices taken modulo three, and put

\[
C_{p,i}=S_{p,i}\cap S_{p,i+1}.
\]

The surfaces are isomorphic to \(\mathbb F_2\). The curve \(C_{p,i}\) is the negative section in \(S_{p,i}\) and a ruling fibre in \(S_{p,i+1}\). The three surfaces meet transversely at one point. These assertions follow from [Donovan–Zheng, Propositions 4.3–4.4, p.11](https://arxiv.org/pdf/2512.19140v2); their toric fan is displayed on p.10.

Suppress \(p\) temporarily. Let \(s\) and \(r\) denote the negative section and a fibre on \(\mathbb F_2\), so

\[
s^2=-2,\qquad s\cdot r=1,\qquad r^2=0,
\qquad K_{\mathbb F_2}=-2s-4r.
\]

Since \(K_{X_7}=0\), adjunction gives \(S_i|_{S_i}=K_{S_i}\). Consequently the divisor–curve intersection matrix is

\[
M=(S_i\cdot C_j)_{i,j=1}^{3}
=\begin{pmatrix}
0&1&-2\\
-2&0&1\\
1&-2&0
\end{pmatrix},
\qquad \det(M)=-7.
\]

The diagonal entry is \(K_{\mathbb F_2}\cdot s=0\); the entry corresponding to the fibre contained in \(S_i\) is \(K_{\mathbb F_2}\cdot r=-2\); the remaining entry is the transverse triple intersection, equal to one. Each row and each column sums to \(-1\).

The tangent-normal sequence on a smooth divisor \(S\subset X_7\) yields

\[
c_2(X_7)\cdot S=c_2(S)-c_1(S)^2.
\]

In particular,

\[
c_2(X_7)\cdot S_{p,i}
=e(\mathbb F_2)-K_{\mathbb F_2}^2
=4-8=-4.
\]

## Chern-cycle calculation

Let \(E=\bigcup_{p,i}S_{p,i}\) and \(U=X_7\setminus E\). There is a finite étale cover of degree seven

\[
q:A_7\setminus\operatorname{Fix}(g)\longrightarrow U.
\]

The tangent bundle of the source is trivial and \(q\) is étale, so \(q^*c_2(T_U)=0\). Finite push–pull gives

\[
7c_2(T_U)=q_*q^*c_2(T_U)=0.
\]

Thus \(c_2(T_U)=0\) with rational coefficients. The localization sequence

\[
\mathrm{CH}_1(E)_{\mathbf Q}\longrightarrow
\mathrm{CH}_1(X_7)_{\mathbf Q}\longrightarrow
\mathrm{CH}_1(U)_{\mathbf Q}\longrightarrow0
\]

represents \(c_2(X_7)\) by exceptional curves. The required Chow-group facts are [finite push–pull](https://stacks.math.columbia.edu/tag/02RF) and [localization](https://stacks.math.columbia.edu/tag/0B5Z).

Every irreducible curve in \(E\) lies in one of its components. On each component \(\mathbb F_2\), its section and fibre generate the group of curve classes, and both are among the curves \(C_{p,i}\). Hence there are rational coefficients \(\lambda_{p,i}\) such that

\[
c_2(X_7)=\sum_{p,i}\lambda_{p,i}[C_{p,i}].
\]

Different exceptional fibres are disjoint. Pairing with the three surfaces over a fixed \(p\) gives

\[
M\begin{pmatrix}\lambda_{p,1}\\\lambda_{p,2}\\\lambda_{p,3}\end{pmatrix}
=\begin{pmatrix}-4\\-4\\-4\end{pmatrix}.
\]

The matrix is invertible and has row sums \(-1\), so its unique solution is \(\lambda_{p,i}=4\). Therefore

\[
\boxed{c_2(X_7)=4\sum_{p=1}^{7}\sum_{i=1}^{3}[C_{p,i}]
\quad\text{in }\mathrm{CH}_1(X_7)_{\mathbf Q}.}
\]

For an ample integral divisor \(H\), each \(H\cdot C_{p,i}\) is a positive integer. It follows that

\[
c_2(X_7)\cdot H=4\sum_{p,i}H\cdot C_{p,i}\ge4\cdot21=84.
\]

This also shows that \(c_2(X_7)\cdot H\) is divisible by four for every integral divisor \(H\).

## Ordinary-blowup calculation

We prove that the local crepant resolution is the ordinary blowup of the reduced singular point, rather than merely the normalization of a blowup. This will supply a relatively very ample line bundle attaining the lower bound on every exceptional curve.

Let

\[
R=\mathbf C[x,y,z]^{\mu_7},\qquad
\mathfrak m=R_{>0},\qquad
N=\mathbf Z^3+\mathbf Z\frac{(1,2,4)}7,
\]

where \(\mu_7\) acts with weights \((1,2,4)\). The character lattice is

\[
N^\vee=\{(i,j,k)\in\mathbf Z^3:i+2j+4k\equiv0\pmod7\}.
\]

Write \(u,v,w\) for the coordinate rays and set

\[
a=\frac{(1,2,4)}7,\qquad
b=\frac{(2,4,1)}7,\qquad
c=\frac{(4,1,2)}7.
\]

The maximal cones of the crepant fan are

\[
uvb,\quad vwa,\quad wuc,\quad ubc,\quad vab,\quad wac,\quad abc.
\]

Each determinant has absolute value \(1/7\) in the ambient \(\mathbf Z^3\), hence volume one in \(N\). Thus all seven affine charts are smooth. Every ray has coordinate sum one, so the subdivision is crepant.

Let \(B_{\mathrm{loc}}=S_1+S_2+S_3\). Every nonconstant invariant monomial has positive integral valuation, hence valuation at least one, on each of \(a,b,c\). Its valuation on a coordinate ray is nonnegative. For each maximal cone \(\sigma\), the following monomial \(g_\sigma\in\mathfrak m\) has valuation one on its exceptional rays and zero on its coordinate rays:

| Cone \(\sigma\) | \(g_\sigma\) |
| --- | --- |
| \(uvb\) | \(z^7\) |
| \(vwa\) | \(x^7\) |
| \(wuc\) | \(y^7\) |
| \(ubc\) | \(yz^3\) |
| \(vab\) | \(x^3z\) |
| \(wac\) | \(xy^3\) |
| \(abc\) | \(xyz\) |

For any invariant monomial \(h\in\mathfrak m\), the character \(h/g_\sigma\) has nonnegative valuation on every ray of \(\sigma\), and is therefore regular on the corresponding toric chart. It follows that

\[
\mathfrak m\mathcal O_X=(g_\sigma)
\quad\text{on that chart},
\qquad
\mathfrak m\mathcal O_X=\mathcal O_X(-B_{\mathrm{loc}}).
\]

The universal property gives a morphism from the toric resolution to \(\operatorname{Bl}_{\mathfrak m}(\operatorname{Spec}R)\). The ordinary blowup chart associated with \(g\) has coordinate ring \(R[\mathfrak m/g]\). This ring is contained in the toric chart ring. To prove equality, it suffices to exhibit the three primitive dual-basis coordinates of the smooth cone inside \(R[\mathfrak m/g]\):

| Cone | \(g\) | Primitive dual-basis coordinates |
| --- | --- | --- |
| \(abc\) | \(xyz\) | \(z^2/x=(yz^3)/g,\quad y^2/z=(xy^3)/g,\quad x^2/y=(x^3z)/g\) |
| \(uvb\) | \(z^7\) | \(x/z^2=(xz^5)/g,\quad y/z^4=(yz^3)/g,\quad z^7=z^{14}/g\) |
| \(ubc\) | \(yz^3\) | \(x/z^2=(xyz)/g,\quad y^2/z=(y^3z^2)/g,\quad z^4/y=z^7/g\) |

Every numerator is a nonconstant invariant monomial. Cyclic permutation of \(x,y,z\) supplies the other four charts. The dual coordinates generate the full polynomial coordinate ring of each smooth toric chart, proving equality with its ordinary blowup chart.

These seven charts cover the resolution. Its morphism to the blowup is proper and birational, hence surjective. Since each of the seven charts maps isomorphically to the corresponding open blowup chart, those blowup charts cover as well, and the morphism is an isomorphism. In particular, no normalization step is needed.

For the global quotient, formal linearization of the finite group action identifies the completed local singularities with the completed cyclic quotient just used. Blowup commutes with flat completion, so the blowup of the reduced seven-point singular locus is smooth and crepant. Uniqueness of the crepant resolution identifies it with \(f:X_7\to Y_7\).

Consequently, with \(Z=\operatorname{Sing}(Y_7)_{\mathrm{red}}\) and \(B=\sum_{p,i}S_{p,i}\),

\[
X_7=\operatorname{Bl}_{\mathcal I_Z}(Y_7),\qquad
\mathcal O_f(1)=\mathcal O_{X_7}(-B).
\]

The blowup-chart construction, flat base change, tautological-bundle identity, and universal property are recorded in [Stacks, Section 31.33](https://stacks.math.columbia.edu/tag/01OF), specifically Lemmas 31.33.2–31.33.5. Its tautological bundle is relatively very ample.

## Attainment

Choose a very ample Cartier divisor \(A\) on \(Y_7\). For \(n\) sufficiently large, \(\mathcal I_Z\otimes\mathcal O_{Y_7}((n-1)A)\) is globally generated. A choice of generators gives a closed embedding

\[
j:X_7\hookrightarrow Y_7\times\mathbf P^N,
\]

under which

\[
j^*\operatorname{pr}_2^*\mathcal O_{\mathbf P^N}(1)
=\mathcal O_{X_7}(-B)\otimes f^*\mathcal O_{Y_7}((n-1)A).
\]

Embed \(Y_7\) by \(A\) and apply the Segre embedding. The resulting very ample divisor on \(X_7\) is

\[
H_n=nf^*A-B.
\]

The pullback \(f^*A\) has degree zero on each exceptional curve. The column sums of \(M\) are \(-1\), so

\[
H_n\cdot C_{p,i}=(-B)\cdot C_{p,i}=1.
\]

It follows that \(H_n\) is primitive and

\[
c_2(X_7)\cdot H_n=4\cdot21=84.
\]

Together with the lower bound, this proves

\[
\boxed{\min_{H\ \mathrm{very\ ample}}c_2(X_7)\cdot H
=\min_{H\ \mathrm{ample\ integral}}c_2(X_7)\cdot H=84.}
\]

For completeness, the cube also has an explicit formula. For \(B_p=S_{p,1}+S_{p,2}+S_{p,3}\), the preceding intersection calculation gives

\[
S_{p,i}^3=8,\qquad
\sum_{i\ne j}S_{p,i}^2S_{p,j}=-6,\qquad
S_{p,1}S_{p,2}S_{p,3}=1.
\]

Hence \(B_p^3=24-18+6=12\), and \(B^3=84\). All mixed intersections of \(f^*A\) with exceptional divisors vanish, because \(f^*A\) restricts trivially to every exceptional surface. Therefore

\[
H_n^3=n^3A^3-84\longrightarrow\infty.
\]

## Source

1. Keiji Oguiso and Jun Sakurai, *Calabi–Yau threefolds of quotient type*, Asian Journal of Mathematics **5** (2001), 43–77. [arXiv:math/9909175](https://arxiv.org/pdf/math/9909175), definition of the Klein pair on p.4 and Theorem (3.4)(1) on p.26. This supplies the global model and uniqueness of its crepant resolution.
2. Will Donovan and Luyu Zheng, *Quiver braid group action for a 3-fold crepant resolution*, [arXiv:2512.19140v2](https://arxiv.org/pdf/2512.19140v2), 8 April 2026. Figure 4.1 and Propositions 4.3–4.4, pp.10–11, supply the local fan and exceptional configuration.
3. The Stacks Project, [finite push–pull, Tag 02RF](https://stacks.math.columbia.edu/tag/02RF), [Chow localization, Tag 0B5Z](https://stacks.math.columbia.edu/tag/0B5Z), and [blowing up, Section 31.33, Tag 01OF](https://stacks.math.columbia.edu/tag/01OF).
