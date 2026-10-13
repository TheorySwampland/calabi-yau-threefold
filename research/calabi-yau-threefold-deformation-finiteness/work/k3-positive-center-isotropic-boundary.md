# An isotropic normal with a positive-square center

Date: 2026-10-14. Status: a complete estimate for the correction terms at zero normal square when the fixed block has a higher-genus center. It excludes both the isotropic-normal branch of a local genus escape and a fixed-data gluing graph escape.

## Fixed block and positive projection

Let a smooth Picard-one Fano threefold be blown up along a smooth curve \(C\) of genus at least two and pairwise disjoint smooth rational curves \(R_1,\ldots,R_m\), all lying on an anticanonical K3 surface. Fix the Fano type and all center degrees and genera. Write

\[
J=-K_V|_S,\quad v=J^2,\quad c=C^2>0,
\quad d=JC,\quad r_j=JR_j,
\]

\[
s=J-C-\sum_jR_j,\qquad s^2=0.
\tag{1}
\]

Assume that \(J,C,R_1,\ldots,R_m\) are independent in the K3 restriction space. In the stated Picard-one gluing format this follows from the restriction-rank formula: the two local rank upper bounds sum to the combined rank plus two, while the common ample restriction and the nonzero null normal are independent and belong to both local spaces.

The center span

\[
V=\langle C,R_1,\ldots,R_m\rangle_{\mathbf R}
\]

has signature \((1,m)\), with diagonal Gram matrix \(\operatorname{diag}(c,-2,\ldots,-2)\). Its orthogonal complement in

\[
U=\langle J,C,R_1,\ldots,R_m\rangle_{\mathbf R}
\]

is a negative line. Since \(s\notin V\), the orthogonal projection \(a\) of \(s\) to \(V\) satisfies

\[
\boxed{a^2=-(s-a)^2>0.}
\tag{2}
\]

Explicitly,

\[
a=\frac{d-c}{c}C-\frac12\sum_j(r_j+2)R_j,
\]

\[
a^2=\frac{(d-c)^2}{c}-\frac12\sum_j(r_j+2)^2
=\frac{d^2}{c}-v-\frac12\sum_jr_j^2>0.
\tag{3}
\]

The second equality uses \(s^2=0\). Thus positivity is equivalently the strict local Gram inequality. It provides the missing control when the center square term has positive sign.

## Correction estimate

Let \(L\) be an actual ample divisor on a marked block with the fixed numerical datum, and write its K3 restriction and its lift as

\[
\ell=\alpha J-\beta C-\sum_j\beta_jR_j
=\alpha s+uC+\sum_ju_jR_j,
\]

\[
L=\alpha S+u\mathcal C+\sum_ju_j\mathcal R_j,
\qquad u=\alpha-\beta,\quad u_j=\alpha-\beta_j.
\tag{4}
\]

Here \(S\) is the strict anticanonical divisor and \(\mathcal C,\mathcal R_j\) are exceptional divisors. Suppose \(s\) is future isotropic and put

\[
P=s\ell>0,\qquad h_\ell=\ell^2>0,
\qquad z=uC+\sum_ju_jR_j\in V.
\]

The exact linear and quadratic identities are

\[
az=sz=P,
\qquad
z^2=h_\ell-2\alpha P.
\tag{5}
\]

Decompose \(z=(P/a^2)a+z_\perp\), with \(az_\perp=0\). The form on \(a^\perp\cap V\) is negative definite, and

\[
-z_\perp^2
=\frac{P^2}{a^2}-h_\ell+2\alpha P
\le\frac{P^2}{a^2}+2\alpha P.
\tag{6}
\]

All norms on the fixed coordinate space are equivalent. Therefore every exceptional correction in (4) satisfies

\[
\boxed{|u|+\sum_j|u_j|
=O\!\left(\sqrt{\alpha P+P^2}\right).}
\tag{7}
\]

The implicit constant depends only on the fixed local datum. This is a direct quadratic estimate, without a boundary limit or a sign assumption on the individual corrections.

## Cubic estimate

For a center of self-intersection \(c_j\) and anticanonical degree \(d_j\), the blowup tensor gives

\[
S^2\mathcal E_j=d_j-c_j,
\qquad S\mathcal E_j^2=c_j,
\qquad \mathcal E_j^3=-(d_j+c_j).
\]

Distinct exceptional divisors have zero mixed intersections. Since \(S^3=s^2=0\), substitution of (5) gives

\[
\boxed{
L^3=-3\alpha^2P+3\alpha h_\ell
-(d+c)u^3-\sum_j(r_j-2)u_j^3.
}
\tag{8}
\]

Suppose a sequence has

\[
0<h_\ell\le h_0,\qquad
\alpha\longrightarrow\infty,\qquad
\frac P\alpha\longrightarrow0,\qquad
\alpha P\longrightarrow\infty.
\tag{9}
\]

Equation (7) becomes \(|u|+\sum|u_j|=O(\sqrt{\alpha P})\), so the absolute value of the cubic correction in (8) is

\[
O((\alpha P)^{3/2})
=o(\alpha^2P).
\]

Also \(\alpha h_\ell=o(\alpha^2P)\). Hence \(L^3<0\) for all sufficiently late terms, contradicting ampleness.

Thus no sequence of actual ample divisors with the fixed datum can satisfy (9).

## Local genus escape

In a local genus-bound argument, the opposite block can be normalized so that \(0<\ell^2<h_0\), while its genus escape gives

\[
P=s\ell\longrightarrow\infty.
\]

If the fixed block's proposed normalized limit is the isotropic anticanonical ray \(\ell/\alpha\to s\), then

\[
\alpha\to\infty,\qquad
P/\alpha=s(\ell/\alpha)\to0.
\]

All hypotheses of (9) hold, so (8) excludes that branch. This application uses the positive-square center span to control its cubic term; the rational-center square identity alone would not control \(u\).

There is no extra assumption that the opposite higher-genus center remains in a bounded family. Only the numerical datum of the block carrying \(L\) is fixed.

## Fixed-data graph escape

Now fix the local numerical data on both blocks in the projective, normal-matched, smooth-total-space Picard-one gluing format, and suppose each block has a higher-genus center with possible rational companions. Orient the common isotropic normal \(s\) to be future-pointing, and call its block the second block. Its opposite normal on the first block is \(-s\).

Normalize the common ample restriction on the first block as

\[
\ell=X-bC_1-\sum_at_aA_a,
\qquad b,t_a>0,
\qquad X=-K_{V_1}|_S.
\tag{10}
\]

Positivity against \(X\) bounds the coefficients. Positivity against the positive-square curve \(C_1\) gives \(0<\ell^2<X^2\). The restriction-rank formula makes the marked first classes independent, so every coefficient limit is nonzero and future causal.

Normal matching gives

\[
s=-X+C_1+\sum_aA_a.
\]

A coefficient limit of (10) cannot be a positive multiple of \(s\), since their \(X\)-coefficients have opposite signs. Consequently there are constants \(\varepsilon,M>0\) with

\[
\varepsilon\le P=s\ell\le M.
\tag{11}
\]

Indeed, a zero limiting pairing with a future null vector would force proportionality of the two nonzero future causal vectors.

Let \(J\) be the second anticanonical polarization. Set \(w=\ell+s\). Then \(w^2\ge2\varepsilon\), \(Xw\) is bounded, and Lorentzian Cauchy–Schwarz gives

\[
XJ\le\frac{2(Xw)(Jw)}{w^2}
\le C(J\ell+Js).
\tag{12}
\]

The number \(Js\) is fixed. An unbounded graph degree would therefore force \(J\ell\to\infty\). In the second expression (4), positivity of all original exceptional coefficients gives \(J\ell\le\alpha J^2\), so \(\alpha\to\infty\).

Equations (11) imply the remaining conditions in (9). More concretely, (7) gives every correction as \(O(\sqrt\alpha)\), and (8) becomes

\[
L^3\le-3\varepsilon\alpha^2+O(\alpha^{3/2})<0.
\]

This contradiction proves the fixed-data graph bound at zero normal square for the two-higher-genus format. The complementary elliptic-center estimate is recorded in [k3-high-genus-elliptic-graph.md](k3-high-genus-elliptic-graph.md#zero-normal-square).
