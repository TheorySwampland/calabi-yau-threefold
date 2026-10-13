# The canonical boundary and first-order obstruction of the retained union

Date: 2026-10-14. Status: exact canonical-module calculation and complete degree-zero projected obstruction target at the integrated fiber \(t=1\). The target has dimension three and the actual global first-order map to it is zero. This does not prove preservation of the union at higher order.

Continuation: the [single-syzygy functional](flag-coupled-union-functional.md) gives the exact inhomogeneous source of these three classes. The [global detecting-head calculation](flag-coupled-quadratic-union-persistence.md) now proves that every global deformation through order two preserves the union. A first unrestricted departure must occur at order at least three; selected generated-base sectors preserve it at every order.

## Result

Let \(R=S/I\) be the integrated homogeneous coordinate ring, with 34 variables and 329 quadratic generators, and set

\[
J=(B,C,E,z_0,\ldots,z_{18})\subset R,
\qquad N=R/J.
\]

Here \(z_0,\ldots,z_{18}\) are the long-path coordinates, not the numerical variable labels used by the certificates. This union restricts to the two-component union \(E=0\) of the specified completed local germ. Its basic invariants are

\[
\dim N=4,\qquad \deg N=23,\qquad
h_N(t)=1+8t+12t^2+2t^3.
\tag{1}
\]

The ring \(N\) is reduced and Cohen–Macaulay of type four, and

\[
\operatorname{ann}_R(J)=(p,T,by,vy)\cong\omega_N.
\tag{2}
\]

The image of (2) in \(N\) defines the intersection with the complementary union of components. Its quotient is reduced and arithmetically Gorenstein:

\[
\dim N/(p,T,by,vy)=3,\qquad
\deg N/(p,T,by,vy)=16,
\qquad h(t)=1+7t+7t^2+t^3.
\tag{3}
\]

There is a canonical three-dimensional quotient target \(Q_0\) for the first-order obstruction to moving this union inside a deformation of \(R\), with an injection

\[
Q_0\hookrightarrow\operatorname{Ext}^2_R(N,N)_0.
\tag{4}
\]

The global restriction map to \(Q_0\) is zero. We do not identify the whole Ext group in (4), and we do not infer all-order component preservation from this vanishing.

## Canonical boundary

After imposing \(J\), the ring has a presentation \(N=P/I_0\) in 12 variables with 24 quadrics. In the numerical labels of the certificate, the retained variables are

\[
z_0,z_1,z_2,z_3,z_7,z_8,z_9,z_{10},z_{30},z_{31},z_{32},z_{33},
\]

and the four elements in (2) are \(z_{31},z_{33},z_9z_2,z_8z_2\). The [small resolution certificate](flag-coupled-union-canonical-calculation.m2) resolves this 12-variable presentation, not a module over the full ring \(R\). Its minimal resolution has length eight, total Betti numbers

\[
(1,24,86,201,333,323,166,42,4),
\]

and final shifts \((10,10,11,11)\). It follows that \(N\) is Cohen–Macaulay and its canonical module has two minimal generators of degree one and two of degree two. The inherited squarefree monomial initial ideal shows that \(N\) is reduced.

The full ring \(R\) is Gorenstein with \(a\)-invariant zero. Since \(N\) is a Cohen–Macaulay quotient of the same dimension, canonical duality gives

\[
\omega_N\cong\operatorname{Hom}_R(N,R)
=\operatorname{ann}_R(J).
\]

The [normal-form certificate](flag-coupled-union-obstruction-calculation.py) checks that each of \(p,T,by,vy\) annihilates every one of the 22 linear generators of \(J\). It also checks that \(by,vy\) are independent modulo the degree-two multiples of \(p,T\). Together with the four canonical generator degrees, graded Nakayama proves equality in (2).

Reducedness of \(R\) gives \(J\cap\operatorname{ann}_R(J)=0\), so the annihilator embeds in \(N\). The quotient in (3) has a length-nine resolution whose last free module is \(P(-12)\); the certificate also verifies that its defining ideal is radical. These checks prove (3). The ideal is the conductor for separating the selected union from its complementary union; no normalization claim is needed.

On the completed chart \(b=1\), put \(H=W+vx\). The known presentation is

\[
\widehat R=\mathbf Q[[c,W,E,v,x]]/(cW,EH).
\]

Here \(J\widehat R=(E)\), and its annihilator is \((H)\). Thus the local boundary in the retained union is

\[
\mathbf Q[[c,W,v,x]]/(cW,H)
\cong\mathbf Q[[c,v,x]]/(cvx).
\tag{5}
\]

## Obstruction target

Write \(S=P[x_1,\ldots,x_{22}]\), where the \(x_i\) are the discarded coordinates, and let \(K=I_0+(x_1,\ldots,x_{22})\), so \(N=S/K\). Mark the 305 quadratic heads involving at least one \(x_i\). There are 54 standard quadratic monomials in \(N\) and 6741 shared-head pairs involving the marked ideal.

The marked tails stay in \((x_1,\ldots,x_{22})\). In every mixed syzygy, the coefficient of an unmarked core generator also lies in that ideal. These assertions are checked in the certificate. Consequently

\[
\operatorname{Hom}_S(I,N)_0
=\operatorname{Hom}_P(I_0,N)_0\oplus H,
\]

where \(H\) is the kernel of the projected mixed-syzygy equations on marked heads. On the other hand,

\[
\operatorname{Hom}_S(K,N)_0
=\operatorname{Hom}_P(I_0,N)_0\oplus N_1^{22}.
\]

The second summand acts by linear translations of the discarded coordinates into retained coordinates. Hence

\[
Q_0=\operatorname{coker}
\left[\operatorname{Hom}_S(K,N)_0
\longrightarrow\operatorname{Hom}_S(I,N)_0\right]
=H/\operatorname{im}(N_1^{22}).
\tag{6}
\]

The change-of-rings five-term sequence contains

\[
\operatorname{Ext}^1_S(N,N)
\longrightarrow\operatorname{Hom}_S(I,N)
\longrightarrow\operatorname{Ext}^2_R(N,N)
\longrightarrow\operatorname{Ext}^2_S(N,N).
\]

Since \(\operatorname{Ext}^1_S(N,N)=\operatorname{Hom}_S(K,N)\), this proves (4). Moreover, \(\operatorname{Ext}^1_R(N,N)=\operatorname{Hom}_R(J,N)=0\): the annihilator of \(J\) contains an element avoiding every minimal prime of the reduced union \(N\), hence a nonzerodivisor on \(N\). An \(R\)-linear map from \(J\) to \(N\) must therefore vanish. No resolution over \(R\) is used in these deductions.

## Complete character calculation

The projected equations split into 300 characters of the residual lattice ordered as \((u,E,z_0,z_{18},p)\), with 16470 possible coefficients. The sum of projected kernel dimensions is 267, and the sum of translation ranks is 264. Exactly three quotient characters survive:

| Character | Projected coefficient count | Projected Hom dimension | Translation rank | Target dimension | Global coefficient count | Global Hom dimension | Global derivation rank |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| \((2,0,0,-1,-1)\) | 52 | 3 | 2 | 1 | 133 | 2 | 2 |
| \((0,0,0,-1,1)\) | 74 | 6 | 5 | 1 | 312 | 5 | 5 |
| \((1,0,0,-1,0)\) | 74 | 6 | 5 | 1 | 173 | 6 | 6 |

Solving the full global Hom system in these three characters is exhaustive for its image in \(Q_0\): all other characters have zero target. Each displayed global quotient \(T^1\) is zero. In particular,

\[
\operatorname{im}\bigl[\operatorname{Hom}_S(I,R)_0\longrightarrow Q_0\bigr]=0.
\tag{7}
\]

The first row was already established in the [projected-ideal limitation](flag-coupled-mixed-weight-barrier.md). Its extra projected representative has \(bz_{18}\mapsto2cT\), but full compatibility eliminates it. The present calculation completes all remaining projected characters and the two new global systems. Exact rational arithmetic is used throughout.

## Higher-order scope

In a marked formal presentation, suppose a moving linear ideal has been straightened and is preserved through parameter order \(n-1\). Every forced mixed S-pair remainder formed solely from those lower-order tails still lies in that ideal. Projecting the order-\(n\) equations therefore places the first possible correction outside the ideal in \(H\); linear motion changes it by a translation. Thus a first departure, if one occurs, must have a nonzero class in one of the three characters of \(Q_0\).

This reduces the possible first departure, but (7) only treats the homogeneous first-order global systems. At higher parameter order the full global equations have inhomogeneous terms from earlier coefficients. Their projected parts may vanish while other compatibility equations acquire nonzero right-hand sides. Vanishing of the first-order image consequently does not eliminate the three possible higher-order classes.

The character grading alone also fails to exclude a higher-order contribution. For known quotient-tangent characters

\[
q=(17,1,-16,-1,-1),\quad
\tau=(1,-1,1,0,-1),\quad
\alpha=(-1,1,0,0,0),\quad
\epsilon=(-1,0,0,0,1),
\]

one has

\[
(1,0,0,-1,0)=q+16\tau+15\alpha+17\epsilon.
\tag{8}
\]

This degree-49 character identity does not assert that the associated parameter monomial survives the global obstruction equations. It shows why tangent-character support without those equations cannot prove preservation of this union. An actual higher-order escape or an all-order structural vanishing remains unresolved.

## Certificate provenance

The [Python certificate](flag-coupled-union-obstruction-calculation.py) combines the annihilator check, the full projected scan, and the three targeted global comparisons. The recorded result is `temp/section-ring/coupled-union-obstruction.json`. The 158 previously computed projected characters and their known global comparison were retained; the remaining 142 characters and two new global comparisons were computed for this continuation. The promoted combined script passed syntax validation, and its `--annihilator-only` mode was executed successfully. Its full scan was not repeated merely to promote the script.

The [Macaulay2 certificate](flag-coupled-union-canonical-calculation.m2) retains the small core and boundary presentations and assertions. The two constituent resolution calculations and the boundary radical check ran successfully before promotion; the combined file was not rerun. No full Ext calculation over \(R\) was attempted.
