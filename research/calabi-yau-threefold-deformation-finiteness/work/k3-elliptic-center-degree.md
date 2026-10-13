# Elliptic center degree on a Picard-one Fano threefold

Date: 2026-10-14. Status: an independent geometric degree lemma and an alternative exclusion of the open negative elliptic branch in the one-center gluing problem. The degree lemma applies without a chosen K3 section.

## Degree lemma

Let \(V\) be a smooth complex Fano threefold with

\[
\operatorname{Pic}(V)=\mathbf Z[H],\qquad -K_V=iH,
\qquad i\in\{1,2\},
\]

where \(H\) is ample. For every smooth nonempty elliptic curve \(E\subset V\),

\[
\boxed{4HE\ge i^2H^3.}
\tag{1}
\]

Equivalently, with \(J=-K_V\), \(q=JE\), and \(v=J^3\), one has \(4q\ge v\). This does not require \(H\) to be very ample, a general Fano threefold, or a general curve.

### Serre construction

Put \(L=\mathcal O_V(iH)=\omega_V^{-1}\). The curve \(E\) is a codimension-two local complete intersection and adjunction gives

\[
\det N_{E/V}\otimes L^{-1}|_E\simeq\omega_E\simeq\mathcal O_E.
\]

Moreover, Kodaira vanishing and Serre duality give

\[
H^2(V,L^{-1})=H^2(V,\omega_V)
\simeq H^1(V,\mathcal O_V)^*=0.
\]

The Hartshorne–Serre correspondence therefore supplies a rank-two vector bundle \(F\) in an exact sequence

\[
0\longrightarrow\mathcal O_V\longrightarrow F
\longrightarrow\mathcal I_E(iH)\longrightarrow0,
\qquad c_1(F)=iH,\qquad c_2(F)=[E].
\tag{2}
\]

The precise existence theorem used here is [Arrondo, *A home-made Hartshorne–Serre correspondence*, published Theorem 1.1, preprint Theorem 1](https://arxiv.org/abs/math/0610015). The required generating section of \(\det N_{E/V}\otimes L^{-1}|_E\) is the constant section under the displayed trivialization.

### Semistability

For every integer \(a\ge i\), twisting (2) by \(-aH\) gives

\[
H^0(V,F(-aH))=0.
\tag{3}
\]

Indeed, \(H^0(V,\mathcal O_V(-aH))=0\), and \(H^0(V,\mathcal I_E((i-a)H))=0\): for \(a>i\) the ambient line bundle is negative, while at \(a=i\) a constant function vanishing on the nonempty curve \(E\) is zero.

Suppose a rank-one torsion-free subsheaf \(A\subset F\) had slope strictly larger than that of \(F\). Its double dual is \(A^{**}\simeq\mathcal O_V(aH)\), and

\[
\mu_H(A)=aH^3>\mu_H(F)=\frac{iH^3}{2}.
\]

The inclusion extends to a nonzero map \(\mathcal O_V(aH)\to F\): away from a subset of codimension at least two it is already defined, and sections of the locally free sheaf \(F(-aH)\) extend across such a subset on the smooth variety \(V\). Since \(i=1\) or \(2\), the integer inequality \(a>i/2\) implies \(a\ge i\). This contradicts (3), proving \(\mu_H\)-semistability.

For \(i=1\), equality of slopes is also impossible, so \(F\) is stable. For \(i=2\), semistability is the statement needed below. The anticanonically embedded index-one special case also appears in [Ciliberto–Flamini–Knutsen, *Elliptic curves, ACM bundles and Ulrich bundles on prime Fano threefolds*, Proposition 3.1](https://link.springer.com/article/10.1007/s13348-023-00413-9).

### Discriminant

The characteristic-zero Bogomolov inequality for an \(H\)-slope-semistable rank-two bundle on a smooth projective threefold is

\[
\bigl(4c_2(F)-c_1(F)^2\bigr)H\ge0.
\]

See [Langer, *On boundedness of semistable sheaves*, Theorem 3.13](https://ems.press/content/serial-article-files/26645). Substituting (2) gives (1), and multiplication by \(i\) gives \(4q\ge v\).

## Negative branch application

Consider the second block with one smooth elliptic center \(E\) and disjoint smooth rational centers \(R_1,\ldots,R_m\), all on a smooth anticanonical K3 surface \(S\subset V\). Write

\[
J=-K_V|_S,
\quad q=JE,
\quad r_j=JR_j,
\quad v=J^2=(-K_V)^3,
\quad n=-J+E+\sum_jR_j,
\quad K=-n^2\ge4.
\tag{4}
\]

In the open negative elliptic branch, put \(p=-s\), where \(0<s<1\). The full intersection-form condition gives the nonnegative rational-center parameters \(u_j\) satisfying

\[
(r_j-2)u_j^2+2(1+s^2)u_j-(r_j+2)s^2=0,
\qquad s^2<u_j<s,
\tag{5}
\]

\[
K=2\sum_ju_j^2,
\qquad
\sum_j(r_j+2-2u_j)u_j=qs,
\tag{6}
\]

\[
v=q(2+s)+\sum_j\bigl[r_j+(r_j+2)(1-u_j)\bigr].
\tag{7}
\]

These are the elliptic extension of the intersection and volume identities in [k3-rational-boundary-volume.md](k3-rational-boundary-volume.md). The strict interval in (5) follows by evaluating its polynomial at \(s^2\) and \(s\), where its values are respectively \(-r_js^2(1-s^2)<0\) and \(2s(1-s)^2>0\). On the allowed nonnegative interval the selected root is unique.

For \(I_j=(r_j+2-2u_j)u_j>0\) and \(V_j=r_j+(r_j+2)(1-u_j)\), equation (5) gives

\[
\frac{V_j}{I_j}=\frac2{u_j}-\frac{s^2}{u_j^2}
>\frac2s-1.
\tag{8}
\]

The strict inequality follows because the function \(2/u-s^2/u^2\) decreases strictly for \(u>s^2\) and \(u_j<s\). Equations (6) and (7) therefore imply

\[
\boxed{v>q(2+s)+qs\left(\frac2s-1\right)=4q.}
\tag{9}
\]

When \(i=1\) or \(2\), (9) contradicts the degree lemma. Thus no interior negative-branch limit occurs for either low index.

## High-index count

The same branch can be excluded at index three and four by an elementary integer count. Put

\[
e=HE,\qquad d_j=HR_j\ge1,\qquad
D=\sum_jd_j\ge m,\qquad N=e+D.
\]

Disjointness and adjunction on \(S\) give

\[
K=2iN+2m-v.
\tag{10}
\]

Since every \(u_j<1\), equation (6) gives \(K<2m\), hence \(2iN<v\).

For \(V=\mathbf P^3\), \(i=4\) and \(v=64\), so \(N\le7\). Every smooth elliptic curve has projective degree \(e\ge3\). Consequently

\[
K=8N+2m-64
\le2m-8
\le2(7-e)-8
=6-2e\le0,
\]

contrary to \(K\ge4\).

For the smooth quadric \(V=Q^3\subset\mathbf P^4\), \(i=3\) and \(v=54\), so \(N\le8\). Here \(e\ge4\), giving

\[
K=6N+2m-54
\le2m-6
\le2(8-e)-6
=10-2e\le2,
\]

again contrary to \(K\ge4\).

For completeness, the elementary elliptic degree bounds follow from \(h^0(E,\mathcal O_E(H))=e\). An embedding requires \(e\ge3\). If \(e=3\), the curve spans a plane and is a plane cubic; a quadratic equation vanishing on it vanishes on the entire plane. A smooth quadric threefold contains no plane, since a nondegenerate quadratic form on a five-dimensional vector space has no three-dimensional totally isotropic subspace.

Thus the open branch \(-1<p<0\) is excluded for every Fano index by this alternative geometric argument. The endpoint \(p=-1\) is treated by the common-ample-coefficient argument in [k3-three-center-zero-cusp.md](k3-three-center-zero-cusp.md#exceptional-coefficient-excludes-the-cusp-from-one-center-gluing).
