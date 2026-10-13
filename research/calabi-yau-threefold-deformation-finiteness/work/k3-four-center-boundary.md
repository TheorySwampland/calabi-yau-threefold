# One first center and an elliptic three-center second block

Subsequent result (2026-10-14): the [one-to-many low-genus theorem](k3-one-to-many-low-genus.md) extends the first-one-versus-elliptic-and-two-rational result to any number of rational companions, at every Fano index.

Date: 2026-10-14. Status: a derived finiteness theorem using a structural boundary classification. The original exact finite arithmetic certificate is retained as an independent calculation; the [later many-rational-center argument](k3-many-rational-center.md#finiteness-and-the-elliptic-extension) replaces that step and excludes the entire positive elliptic branch with any number of rational centers. This note extends [k3-all-index-boundary.md](k3-all-index-boundary.md).

## Result

Suppose the first rank-one Fano block is blown up along one smooth rational or elliptic curve. Suppose the second is blown up along one smooth elliptic curve and two disjoint smooth rational curves, with all three centers disjoint. Under the projective central-gluing, normal-matching, smooth-total-space semistable smoothing, and Picard-one smooth-fiber hypotheses used in [k3-disjoint-center.md](k3-disjoint-center.md), only finitely many smooth projective deformation classes occur.

All Fano indices are allowed. No genus or Hodge bound is added. The proof bounds the K3 gluing degree. It does not rule out genuine zero-volume boundary classes on the second block: [k3-three-center-zero-cusp.md](k3-three-center-zero-cusp.md) constructs such a class with neither sign of the normal pseudoeffective. The additional obstruction is supplied by the signs of the exceptional coefficients in a common ample divisor.

## Escape normalization

Write \(J_i=i_iH_i\) for the anticanonical Fano polarizations restricted to the identified K3 surface. Let \(C_1\) be the first center and \(E,R_1,R_2\) the second centers. Set

\[
n=J_1-C_1=-J_2+E+R_1+R_2,
\qquad K=-n^2\ge4,
\]

\[
q=J_2E>0,\qquad r_j=J_2R_j>0,
\qquad v=J_2^2=2q+2r_1+2r_2+4-K.
\tag{1}
\]

The normal inequality follows from non-pseudoeffectivity of both signs in the low-genus setting. All local degree data range over a finite list, by the earlier low-genus degree bound. The combined restriction-rank formula gives rank four, so \(J_1\) belongs to the rational span of \(J_2,E,R_1,R_2\). Integral classes in this span have uniformly bounded coordinate denominators at each local type.

As in the one-center normalization of [k3-all-index-boundary.md](k3-all-index-boundary.md#three-center-reduction-at-arbitrary-index), any common ample restriction can be rescaled to

\[
\ell=J_1+bn,
\qquad 0<b<B,
\tag{2}
\]

where \(B\) depends only on the fixed local numerical type. Put \(h=J_1^2\) and \(a=J_1n\); both are fixed after passing to a subsequence.

If the graph degree is unbounded, normalize the second ample divisor so its \(J_2\)-coefficient is one. Its exceptional coefficients are bounded: the pairing of its ample restriction with \(J_2\) bounds their positive weighted sum. A subsequence therefore has limiting restriction

\[
f=J_2-(1-p)E-(1-u)R_1-(1-w)R_2,
\qquad p,u,w\le1.
\tag{3}
\]

The normalizing coefficient tends to infinity; otherwise all coefficients in (2) would remain bounded. Thus \(f\ne0\) and

\[
f^2=nf=0,
\qquad
u^2+w^2=K/2,
\qquad
qp+(r_1+2)u+(r_2+2)w=K.
\tag{4}
\]

The vector \(f\) is future-pointing. Its lift \(D\) is a numerical limit of actual ample divisors on blocks with a fixed intersection tensor.

## Full intersection-form restriction

The limit-intersection argument gives \(D^3=0\). Its stronger form in [k3-rational-boundary-volume.md](k3-rational-boundary-volume.md) gives

\[
D^2=\lambda DS,
\qquad \lambda\ge0,
\tag{5}
\]

as a numerical curve class. This follows because \(D,S\) are orthogonal null vectors for the limiting form \(Q_D(A,B)=DAB\), which has at most one positive eigenvalue. They are proportional modulo its radical. The formula is valid for a varying sequence of blocks; no nef limit on one fixed threefold is assumed.

Pairing (5) with the elliptic exceptional divisor gives

\[
\lambda=(1-p)(1+p)=1-p^2,
\qquad |p|\le1.
\tag{6}
\]

Pairing with a rational exceptional divisor gives, for \((r,z)=(r_1,u),(r_2,w)\),

\[
(r-2)z^2+2(1+p^2)z-(r+2)p^2=0.
\tag{7}
\]

The exceptional diagonal entries of the limiting form are

\[
Q_D(\mathcal E,\mathcal E)=-qp,
\qquad
Q_D(\mathcal R_j,\mathcal R_j)=-2-(r_j-2)u_j.
\tag{8}
\]

Different exceptional divisors are orthogonal for \(Q_D\). Hence at most one of these diagonal entries is positive.

The value \(p=0\) is impossible. In this case (7) and \(u_j\le1\) make each \(u_j\) either zero or negative. At least one is negative by (4). But (5) would make \(D-S=\sum_j u_j\mathcal R_j\) radical for \(Q_D\), whereas

\[
Q_D(D-S,J_2)=\sum_j u_j(1-u_j)r_j<0.
\]

## Negative elliptic coefficient parameter

Suppose \(p<0\). The elliptic diagonal entry in (8) is positive. The rational entries must be nonpositive, so (7) selects their nonnegative solutions \(0\le u,w\le1\). Since \(u^2+w^2=K/2\ge2\), this forces

\[
K=4,\qquad u=w=1,\qquad p=-1,
\qquad q=r_1+r_2,\qquad v=4q.
\tag{9}
\]

The only possible ray is therefore \(f=J_2-2E\).

This ray cannot be approached by common ample restrictions (2). Write

\[
X:=J_1=\alpha J_2+\beta E+\gamma_1R_1+\gamma_2R_2,
\qquad z=fX>0.
\]

The rational exceptional coefficients of \(\ell=X+bn\) require \(\gamma_j+b<0\), hence \(\gamma_j<0\). As \(f\) and \(X\) are integral, \(z\ge1\). Equations (9) give

\[
a=-z-2(\gamma_1+\gamma_2),
\qquad
h=2\alpha z-2(\gamma_1^2+\gamma_2^2).
\]

Consequently

\[
\frac\alpha z
\le\frac h2+\frac{(1+|a|)^2}{4}.
\tag{10}
\]

An escape toward \(f\) would require \(X/\alpha\to f\), giving \(z/\alpha\to0\), contrary to (10). This argument works for any number of rational centers in the numerical family (9), as recorded separately in [k3-three-center-zero-cusp.md](k3-three-center-zero-cusp.md#exceptional-coefficient-excludes-the-cusp-from-one-center-gluing).

## Positive elliptic coefficient parameter

Now suppose \(0<p\le1\). Exactly one rational coefficient is negative. Indeed, a negative solution of (7) has a positive diagonal entry in (8), so there is at most one. If both were nonnegative, (4) would imply

\[
qp=\sum_j u_j\bigl(2u_j-r_j-2\bigr)<0,
\]

which is impossible. Relabel so that

\[
u=-t<0,\qquad 0\le w\le p\le1,
\qquad r_1>2.
\tag{11}
\]

The volume estimate from [k3-rational-boundary-volume.md](k3-rational-boundary-volume.md) applies and gives \(v\ge54\). Its extension to the elliptic center uses the exact ratio

\[
\frac{\text{elliptic volume contribution}}{\text{elliptic incidence contribution}}
=\frac{q(2-p)}{qp}=\frac2p-1,
\tag{12}
\]

which is the same lower bound used for each light rational center. Hence all index-one and index-two Fano blocks are excluded in this branch. For the quadric volume \(54\), equality forces \(p=1\), \(r_1=6\), \(t=2\), and \(w=1\).

For the remaining Fano \(\mathbf P^3\), \(v=64\) and \(q,r_1,r_2\) are positive multiples of four. The later [fixed-heavy-degree inequality](k3-fixed-heavy-volume.md) leaves only heavy degree four or eight. Degree four forces \(p=1\); degree eight is excluded by the effective [residual-conic argument](k3-heavy-conic-obstruction.md), including its positive elliptic extension. Thus the interior case \(0<p<1\) is excluded structurally. Together with the pencil coefficient argument below, this is also a special case of [the arbitrary-center positive-branch exclusion](k3-many-rational-center.md#finiteness-and-the-elliptic-extension).

An independent exact finite certificate [k3-elliptic-two-rational-boundary.py](k3-elliptic-two-rational-boundary.py) proves the same interior exclusion for the present two-rational-center configuration. Its derivation and output are retained in [the arithmetic note](k3-elliptic-two-rational-boundary.md); the following calculation is no longer needed for the theorem.

The size of that calculation is bounded directly. From (7),

\[
t<\frac{r_1+2}{r_1-2},\qquad w<1,
\]

while (1) gives \(K\equiv4\pmod8\). If \(r_1=4\), only \(K=4,12\) remain. If \(r_1\ge8\), only \(K=4\) remains. Together with

\[
q+r_1+r_2=\frac{64+K-4}{2},
\]

these leave exactly twenty-eight candidate tuples. For each, (7) makes \(t(p)\) and \(w(p)\) strictly increasing. The certificate encloses the unique possible solution of \(t(p)^2+w(p)^2=K/2\), then proves that the last equality in (4) fails throughout that enclosure. It uses exact rational arithmetic and certified square-root intervals, not a floating-point tolerance. The certificate was run successfully with \(\texttt{uv run}\).

At the endpoint \(p=1\), (7) gives

\[
w=1,\qquad t=\frac{r_1+2}{r_1-2},
\qquad v=\frac{4r_1^3}{(r_1-2)^2}.
\tag{13}
\]

The only remaining integral Fano types are

| Second Fano | \(r_1\) | \(K\) | \(q+r_2\) | Boundary ray |
| --- | --- | --- | --- | --- |
| Quadric, index \(3\) | \(6\) | \(10\) | \(24\) | \(J_2-3R_1\) |
| \(\mathbf P^3\), index \(4\) | \(4\) | \(20\) | \(36\) | \(J_2-4R_1\) |

## Rational pencil endpoint

The two rows of the table have a uniform coefficient obstruction. Let \(i=3,4\), let \(H\) be the primitive second Fano polarization, and put

\[
k=HR_1=2,1,\qquad e=HE,\qquad d=HR_2,
\qquad F=H-R_1.
\]

In the quadric case \(e+d=8\); in the projective-space case \(e+d=9\). Both satisfy \(H^2=2k+2\) and \(F^2=0\). The endpoint ray is \(iF\).

Write

\[
X=J_1=xH+yE+zR_1+wR_2,
\qquad T=x+z,
\qquad t=FX\ge1.
\]

The common ample restriction \(X+bn\), \(b>0\), forces \(y<0\) and \(w<0\). Direct intersection gives

\[
t=(k+2)T+ey+dw,
\]

\[
a+2t=-(i-2)ey-\bigl((i-2)d+2\bigr)w.
\tag{14}
\]

Since the coefficients on the right are positive, \(|y|,|w|,|T|\) are bounded by a fixed constant times \(t+|a|\). Also

\[
h=X^2=2xt-2T^2-2w^2.
\tag{15}
\]

With \(t\ge1\), equation (15) bounds \(x/t\). But an escape toward \(F\) would have \(X/x\to F\) and \(t/x\to0\), a contradiction. Thus neither rational pencil endpoint is accessible to an escaping common polarization.

## Finiteness consequence

Every possible limiting ray has been excluded. Hence the graph degree \(H_1H_2\) is bounded at each local numerical type and uniformly over their finite list. The finite-type graph-family and polarization-selection argument of [k3-fano-gluing.md](k3-fano-gluing.md#bound-on-the-gluing-graph) gives the claimed finiteness of smoothing deformation classes.

The result covers one first center versus an elliptic center and two rational second centers. The independent theorem [k3-two-by-two-center.md](k3-two-by-two-center.md) covers two low-genus centers on each block. The later [many-rational-center theorem](k3-many-rational-center.md) covers one first center versus any number of rational second centers and excludes the positive elliptic branch with any number of rational centers. A general many-center theorem allowing both signs of the elliptic parameter is not asserted.
