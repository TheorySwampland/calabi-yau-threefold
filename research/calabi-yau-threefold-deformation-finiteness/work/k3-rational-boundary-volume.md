# Volume obstruction for a rational-center boundary

Date: 2026-10-14. Status: a structural lower bound on the original Fano anticanonical volume at a perpendicular isotropic nef limit. It gives a finite gluing subclass with arbitrarily many rational centers of arbitrary degree. The quadric and projective-space boundary cases require additional arguments.

Continuation: [k3-many-rational-center.md](k3-many-rational-center.md) supplies those additional arguments and proves the one-low-genus-first-center versus arbitrary-rational-second-center theorem at every Fano index. The sharp [fixed-heavy-degree inequality](k3-fixed-heavy-volume.md), [residual conic obstruction](k3-heavy-conic-obstruction.md), and common-ample coefficient bound close the two higher-index cases left by this volume estimate.

## Result

Let \(V\) be a smooth Picard-one Fano threefold, \(J=-K_V\), and \(v=J^3\). Blow up finitely many disjoint smooth rational curves \(R_j\) on a smooth anticanonical K3 surface. Write \(\mathcal E_j\) for their exceptional divisors, retain \(J\) for its pullback, and put

\[
r_j=J R_j>0,\qquad
D=J-\sum_j c_j\mathcal E_j,\qquad c_j\ge0.
\]

Suppose \(D\) is nef and its restriction \(f\) to the strict K3 surface \(S\) satisfies

\[
f\ne0,\qquad f^2=0,\qquad nf=0,\qquad n^2<0,
\qquad n=S|_S.
\tag{1}
\]

Then

\[
\boxed{v\ge54.}
\tag{2}
\]

The same conclusion holds for a limit of normalized ample classes on varying blocks with fixed center degrees and genera. In this version only the limiting cubic form, its Hodge-index signature, and positivity against the Fano pullback are used; a nef class on one fixed block is not asserted.

Equality is rigid. There is exactly one center with

\[
r_0=6,\qquad c_0=3,
\]

all other coefficients are zero, and

\[
\sum_{j\ne0}r_j=24.
\tag{3}
\]

The Fano threefold is then the smooth quadric, and \(R_0\) is a conic in its primitive polarization. The divisor is three times the pencil class obtained by blowing up that conic.

For the projective, normal-matched, smooth-total-space Picard-one semistable gluing format of [k3-disjoint-center.md](k3-disjoint-center.md), this proves the following consequence: if the first block has one smooth rational or elliptic center and the second block is an index-one or index-two Fano blown up along any number of disjoint smooth rational centers, then there are finitely many smoothing deformation classes. There is no degree restriction on the rational centers and no Hodge cutoff. This extends the anticanonical-degree-at-most-two corollary in [k3-nef-boundary-cube.md](k3-nef-boundary-cube.md#rational-center-finiteness).

## A stronger consequence of the limiting intersection form

Write \(Q(B,C)=DBC\). The cubic lemma in [k3-nef-boundary-cube.md](k3-nef-boundary-cube.md) gives \(D^3=0\). The form \(Q\) has at most one positive eigenvalue, while

\[
Q(S,S)=nf=0,\qquad
Q(D,S)=f^2=0,\qquad
Q(S,J)=fJ>0.
\]

The plane spanned by \(S,J\) is nondegenerate with signature \((1,1)\). Its orthogonal complement is negative semidefinite. Decompose \(D\) using this plane. Orthogonality to \(S\) removes its \(J\)-coefficient; the equality \(Q(D,D)=0\) then forces its perpendicular part into the radical. Therefore there is a real number \(\lambda\) such that

\[
\boxed{D^2B=\lambda\,DSB
\quad\text{for every divisor class }B.}
\tag{4}
\]

Moreover,

\[
\lambda=\frac{D^2J}{DSJ}\ge0.
\tag{5}
\]

The numerator is nonnegative by nefness. For numerical limits, it is the limit of nonnegative intersections of actual ample classes with the nef Fano pullback. This explains why all steps, including (4), survive varying blocks.

The blowup intersections for a rational center give

\[
J^2\mathcal E_j=0,\quad
J\mathcal E_j^2=-r_j,\quad
\mathcal E_j^3=-(r_j-2),
\]

and distinct exceptional divisors have zero mixed intersections. Testing (4) on \(\mathcal E_j\) gives

\[
\boxed{c_j\bigl(2r_j-(r_j-2)c_j\bigr)
=\lambda(r_j+2c_j).}
\tag{6}
\]

The two equations in (1), evaluated on the K3 surface, also give

\[
v=\sum_j\bigl(r_j+(r_j+2)c_j\bigr),
\tag{7}
\]

\[
\sum_j(r_j+2c_j)(1-c_j)=0.
\tag{8}
\]

These identities use the full limiting Hodge-index form rather than cubic vanishing alone.

## Exactly one coefficient exceeds one

For \(0\le c<1\) and \(r>0\),

\[
\frac{c(2r-(r-2)c)}{r+2c}<1.
\]

Indeed the denominator minus the numerator equals

\[
r(1-c)^2+2c(1-c)>0.
\]

If \(\lambda\ge1\), equation (6) would force every \(c_j\ge1\). Equation (8) would then force all \(c_j=1\), giving \(f=n\), contrary to the hypotheses \(f^2=0\) and

\[
\boxed{n^2<0.}
\tag{9}
\]

The negative-square hypothesis is essential to this argument and is automatic for every low-genus matched gluing in [k3-low-genus-boundary.md](k3-low-genus-boundary.md#normal-class-outside-the-effective-cone). Thus \(0\le\lambda<1\).

For a fixed \(r\), equation (6) has one solution in \(0\le c<1\). Its only possible additional nonnegative solution has

\[
r>2,\qquad c>\frac r{r-2}>1.
\tag{10}
\]

The corresponding diagonal entry of \(Q\) is

\[
Q(\mathcal E_j,\mathcal E_j)=(r_j-2)c_j-r_j.
\tag{11}
\]

It is positive for a coefficient in (10). Since the exceptional divisors are mutually \(Q\)-orthogonal and \(Q\) has at most one positive eigenvalue, there is at most one such coefficient. Equation (8) requires at least one. Thus there is exactly one, which we label \(c_0\).

Put

\[
s=\sqrt{1-\lambda}\in(0,1],\qquad
t=c_0-1>0,\qquad
u_j=1-c_j>0\quad(j\ne0).
\]

For a light coefficient, (6) gives

\[
s^2=\frac{u_j((r_j-2)u_j+2)}{r_j+2-2u_j},
\qquad
s^2\le u_j\le s.
\tag{12}
\]

For the lower bound, note that \(\lambda-c_j=r_jc_j(1-c_j)/(r_j+2c_j)\ge0\). For the upper bound, subtract \(u_j^2\) from (12):

\[
s^2-u_j^2
=\frac{2u_j(1-u_j)^2}{r_j+2-2u_j}\ge0.
\]

For the heavy coefficient,

\[
s^2=\frac{t((r_0-2)t-2)}{r_0+2+2t},
\qquad
t>s.
\tag{13}
\]

The last assertion follows from

\[
t^2-s^2=\frac{2t(t+1)^2}{r_0+2+2t}>0.
\]

## Volume per unit incidence

For \(j\ne0\), define

\[
I_j=(r_j+2c_j)(1-c_j)>0,\qquad
V_j=r_j+(r_j+2)c_j.
\]

An elementary substitution using (12) gives

\[
\frac{V_j}{I_j}
=\frac2{u_j}-\frac{s^2}{u_j^2}
\ge\frac2s-1.
\tag{14}
\]

The function on the middle expression is decreasing for \(u_j\ge s^2\), and \(u_j\le s\).

Set

\[
A=-I_0=t(r_0+2+2t)>0.
\]

Equations (7)–(8), followed by (13)–(14), give

\[
\begin{aligned}
v
&=V_0+\sum_{j\ne0}V_j\\
&\ge A\left(\frac2t+\frac{s^2}{t^2}+\frac2s-1\right).
\end{aligned}
\tag{15}
\]

Here \(V_0/A=2/t+s^2/t^2\), and \(\sum_{j\ne0}I_j=A\).

Eliminating \(r_0\) from (13) yields

\[
A=\frac{2t^2(t+1)^2}{t^2-s^2}.
\]

With \(z=t-s>0\), the last expression in (15) simplifies to

\[
\boxed{
v\ge 2(z+s+1)^2\left(\frac2s+\frac2z-1\right).
}
\tag{16}
\]

## The scalar inequality

For \(0<s\le1\) and \(z>0\),

\[
(z+s+1)^2\left(\frac2s+\frac2z-1\right)\ge27,
\tag{17}
\]

with equality only at \(s=z=1\).

To prove this, set \(a=s+1\) and \(b=2/s-1\). The derivative with respect to \(z\) of \((z+a)^2(b+2/z)\) has the sign of

\[
bz^2+z-a.
\]

For \(z\ge1\), this is at least

\[
b+1-a=\frac2s-s-1\ge0.
\]

Thus, if \(z>1\), lowering \(z\) to one cannot increase the expression. It remains to treat \(s,z\le1\). Put \(p=s+z\le2\). Since \(sz\le p^2/4\),

\[
\begin{aligned}
(p+1)^2\left(\frac{2p}{sz}-1\right)
&\ge(p+1)^2\left(\frac8p-1\right)\\
&=27+\frac{4(1-p/2)^3}{p/2}
\ge27.
\end{aligned}
\]

Equality requires \(p=2\) and \(s=z\), hence \(s=z=1\). Equations (16)–(17) prove (2).

Equality in the volume bound gives \(\lambda=0\), \(t=2\), and, by (13), \(r_0=6\). Every light coefficient is zero by (6), and (8) gives their total degree twenty-four. This proves (3).

## One additional elliptic center

The same volume bound applies when there is one elliptic center \(E\), provided its normalized coefficient satisfies

\[
D=J-c_E\mathcal E_E-\sum_jc_j\mathcal E_j,
\qquad p=1-c_E>0.
\]

Write \(q=JE>0\). Equation (4), tested on the elliptic exceptional divisor, gives

\[
\lambda=1-p^2,\qquad 0<p\le1.
\tag{18}
\]

The rational-center equations (6) remain unchanged. Equations (7)–(8) acquire an elliptic contribution

\[
V_E=q(2-p),\qquad I_E=qp>0.
\]

Its ratio is exactly

\[
\frac{V_E}{I_E}=\frac2p-1.
\]

Consequently it can be included among the positive-incidence terms in (15), with \(s=p\). There is again exactly one heavy rational coefficient, and the proof of \(v\ge54\) is identical. At equality \(p=1\), the elliptic coefficient is zero and \(q+\sum_{j\ne0}r_j=24\).

This extension does not address \(p\le0\); those branches need separate coefficient and integrality arguments.

## Consequence for gluing

With one low-genus center on the first block, [the normalization argument](k3-nef-boundary-cube.md#rational-center-finiteness) shows that an unbounded gluing graph would yield exactly a nonzero limit satisfying (1) and (9) on the rational-center second block. Its normalized coefficients are nonnegative. The finite local-data argument supplies a fixed cubic form after passing to a subsequence, so the numerical version of (4)–(17) applies.

The [smooth rank-one Fano list](k3-fano-positive.md) has anticanonical volume at most twenty-two in index one, at most forty in index two, fifty-four in index three, and sixty-four in index four. Thus index one and two cannot support such an escaping limit. The graph degree is bounded; the bounded-block, bounded-graph and finite polarization-selection argument in [k3-fano-gluing.md](k3-fano-gluing.md#bound-on-the-gluing-graph) gives finitely many smoothing deformation classes.

The equality description narrows the quadric case to a conic-pencil boundary but does not, by itself, bound its gluing graph. The projective-space case admits a genuine all-rational zero-cube block, as shown in [k3-rational-zero-cusp.md](k3-rational-zero-cusp.md). A one-block nef boundary is not a matched gluing or a smoothing.
