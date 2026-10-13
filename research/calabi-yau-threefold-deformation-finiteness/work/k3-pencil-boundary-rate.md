# Approach rate at a pencil boundary

Date: 2026-10-14. Status: a local estimate for normalized ample sequences at every surviving low-genus pencil boundary. It supplies the rate needed to extend the arithmetic transfer and collision argument beyond a two-dimensional local normal complement.

## Result

Fix the numerical data of a smooth Picard-one Fano threefold blown up along pairwise disjoint smooth rational curves and at most one smooth elliptic curve on an anticanonical K3 surface. The marked blocks and K3 surfaces may vary. Put

\[
\nu=-J+\sum C_j,\qquad \nu^2=-K<0,
\]

where \(J\) is the anticanonical polarization restricted to the K3 surface. Suppose \(f_k\) are restrictions of ample divisors, normalized so that the coefficient of the Fano polarization is a fixed positive number. Their exceptional coefficients are therefore negative. Assume that their coefficient vectors tend to one of the pencil endpoints specified below.

For each \(k\), set

\[
p_k=\nu f_k,\qquad
w_k=f_k+\frac{p_k}{K}\nu,
\qquad
\delta_k=w_k^2=f_k^2+\frac{p_k^2}{K}>0.
\tag{1}
\]

Let \(F\) be the indicated integral future isotropic generator of the limiting ray. Then there is a constant \(C>0\), depending only on the fixed numerical data and normalization, such that

\[
\boxed{0<Fw_k=Ff_k\le C\delta_k}
\tag{2}
\]

for every sufficiently large \(k\).

The estimate holds for both rational pencil endpoints, including an additional light elliptic center, and for the elliptic pencil endpoint with arbitrarily many rational centers. It concerns numerical classes of actual ample divisors on varying blocks; no common nef cone or fixed nef threefold divisor is assumed.

Changing the sign of \(\nu\) leaves \(w_k\) and \(\delta_k\) unchanged. Changing the normalization by a fixed positive scalar changes only the constant in (2). Consequently the local sign and normalization used in each proof cause no restriction in a gluing application.

## Rational pencil endpoint

Let \(H\) be the primitive Fano polarization, and let \(R_0\) be the heavy rational center. The two [surviving rational endpoints](k3-many-rational-center.md#the-possible-heavy-center) have

\[
F=H-R_0,
\qquad
(i,k,H^2)=
\begin{cases}
(3,2,6),&V\text{ is the quadric},\\
(4,1,4),&V=\mathbb P^3,
\end{cases}
\qquad k=HR_0.
\tag{3}
\]

Here \(F^2=F\nu=0\) and \(FH=k+2>0\). If an elliptic light center \(E\) is present, write \(e=HE\). Put \(d_j=HR_j\) for the other rational centers. The endpoint incidence identities are

\[
e+\sum_{j\ne0}d_j=
\begin{cases}
8,&i=3,\\
9,&i=4.
\end{cases}
\tag{4}
\]

Terms involving \(E\) are omitted when no elliptic center is present.

Normalize the coefficient of \(H\) to one and suppress the sequence index. Write

\[
f=H+zR_0+yE+\sum_{j\ne0}a_jR_j,
\qquad y<0,\quad a_j<0,
\qquad f\longrightarrow F.
\tag{5}
\]

Put

\[
T=1+z,\qquad \tau=Ff,\qquad p=\nu f,\qquad h=f^2>0.
\]

The fixed local intersection matrix, disjointness of the centers, and (3)–(4) give the exact identities

\[
\tau=(k+2)T+ey+\sum_{j\ne0}d_ja_j,
\tag{6}
\]

\[
p+2\tau
=-(i-2)ey-\sum_{j\ne0}\bigl((i-2)d_j+2\bigr)a_j,
\tag{7}
\]

\[
h=2\tau-2T^2-2\sum_{j\ne0}a_j^2.
\tag{8}
\]

All weights on the right side of (7) are positive. The coefficient signs therefore imply

\[
|y|+\sum_{j\ne0}|a_j|\le C_0(|p|+\tau).
\]

Equation (6) gives the same bound for \(|T|\). Thus, for a fixed constant \(C_1\),

\[
2T^2+2\sum_{j\ne0}a_j^2\le C_1(p^2+\tau^2).
\tag{9}
\]

Since \(F\) is future isotropic and \(f\) is ample, \(\tau>0\). The coefficient convergence in (5) gives \(\tau\to F^2=0\). Also (1) gives

\[
h\le\delta,\qquad p^2\le K\delta.
\]

Combining (8)–(9),

\[
2\tau\le (1+C_1K)\delta+C_1\tau^2.
\tag{10}
\]

For all sufficiently late terms, \(C_1\tau\le1\). Absorb the last term in (10) to obtain

\[
0<\tau\le(1+C_1K)\delta.
\]

Because \(F\nu=0\), one has \(Fw=Ff=\tau\), proving (2).

## Elliptic pencil endpoint

Let the centers be one elliptic curve \(E\) and rational curves \(R_1,\ldots,R_m\). Put

\[
q=JE,\qquad r_j=JR_j.
\]

The [negative elliptic endpoint](k3-one-to-many-low-genus.md#the-negative-endpoint-and-the-common-ample-coefficients) has

\[
F=J-2E,\qquad
J^2=4q,\qquad \sum_jr_j=q,\qquad K=2m.
\tag{11}
\]

These identities give \(F^2=F\nu=0\) and \(FJ=2q>0\). Normalize the coefficient of \(J\) to one and write

\[
f=J+\beta E+\sum_j\gamma_jR_j,
\qquad \gamma_j<0,
\qquad f\longrightarrow F.
\tag{12}
\]

For \(\tau=Ff\), \(p=\nu f\), and \(h=f^2>0\), direct intersection gives

\[
p=-\tau-2\sum_j\gamma_j,
\qquad
h=2\tau-2\sum_j\gamma_j^2.
\tag{13}
\]

The coefficient signs imply

\[
\sum_j|\gamma_j|=\frac{p+\tau}{2}.
\]

Consequently

\[
\begin{aligned}
2\tau
&=h+2\sum_j\gamma_j^2\\
&\le h+\frac{(p+\tau)^2}{2}\\
&\le h+p^2+\tau^2\\
&\le (1+K)\delta+\tau^2.
\end{aligned}
\tag{14}
\]

Again \(\tau>0\) and \(\tau\to0\). Once \(\tau\le1\), equation (14) gives

\[
0<Fw=\tau\le(1+K)\delta,
\]

which proves (2) for the elliptic endpoint.

## Use in gluing

In a higher-dimensional local normal complement, rationality of a limiting null ray alone does not imply (2): transverse negative directions can approach it too slowly. Here the exceptional-coefficient signs control the transverse coefficients by \(|p|+\tau\). Their squares can therefore be absorbed using \(p^2\le K\delta\) and \(\tau\to0\).

This supplies precisely the estimate used in the [two-center transfer and collision argument](k3-two-by-two-center.md#transfer-to-the-other-block). Both the estimate and the integral generator depend only on fixed local numerical data. They remain available when either block has more than two centers; no binary local-plane assumption is needed.
