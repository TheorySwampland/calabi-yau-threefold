# One arbitrary-genus center versus rational center

Date: 2026-10-14. Status: a derived finiteness theorem in the projective, normal-matched, smooth-total-space Picard-one Fano gluing format. It removes the first-center genus assumption from the one-center-versus-rational-center result. No assertion is made about arbitrary Calabi–Yau threefolds.

Update, 2026-10-14: [the one-arbitrary-to-low-genus theorem](k3-one-arbitrary-to-low-genus.md) allows an additional elliptic second center. [The higher-genus local bound](k3-high-genus-rational-local-bound.md) permits rational companions on the first block, and [the one-sided collision argument](k3-one-sided-pencil-collision.md) closes its stated graph subrange.

## Result

Use the [disjoint-center format](k3-disjoint-center.md). Suppose the first block is the blowup of a smooth Picard-one Fano threefold along one smooth connected curve of arbitrary genus. Suppose the second block is the blowup of another smooth Picard-one Fano threefold along any number of disjoint smooth rational curves. All centers lie on the respective smooth anticanonical K3 surfaces.

Then there are finitely many smooth projective deformation classes of Picard-one Calabi–Yau threefolds arising from projective normal-matched central gluings with smooth-total-space semistable smoothings.

The total anticanonical degree of the second-block centers is at most \(63\). The first-center degree and genus and the gluing graph degree are uniformly bounded as well. Their bounds are obtained by excluding every unbounded sequence; this note does not give a numerical value for the genus bound.

The new ingredients are a degree bound that does not use the first genus, a fiber-surface inequality at the two rational-pencil limits, and a cubic obstruction when the second normal is isotropic. The already established negative-square rational-boundary classification is used as an input.

## Coordinate and degree bound

Write \(X=-K_{V_1}|_S\), \(J=-K_{V_2}|_S\), and let \(C\) be the first center and \(R_1,\ldots,R_m\) the second centers. Assume \(m\ge1\); the unblown second block is covered by [the earlier one-center theorem](k3-fano-gluing.md#an-unblown-component). Put

\[
h=X^2=(-K_{V_1})^3\le64,
\quad v=J^2=(-K_{V_2})^3\le64,
\quad r_j=JR_j>0,
\quad R=\sum_jr_j,
\]

\[
s=J-\sum_jR_j=C-X,
\qquad k=s^2=v-2R-2m,
\qquad B=Xs.
\tag{1}
\]

Here \(s\) is the second block's normal class. In particular

\[
C^2=h+2B+k\ge-2.
\tag{2}
\]

The Picard-one semistable rank formula says that the combined restriction image has rank \(m+1\). The classes \(J,R_1,\ldots,R_m\) are independent, because the rational-center span is negative definite and \(J\) has positive square. Thus they form a basis of that image and

\[
X=\alpha J-\sum_jx_jR_j.
\tag{3}
\]

Initially the signs of the \(x_j\) are not assumed. However, \(\alpha>0\): the class \(J+\frac12\sum_jr_jR_j\) is future positive and orthogonal to every \(R_j\), so pairing it with the ample class \(X\) gives this sign.

A common ample boundary restriction has expressions

\[
\ell=A X-bC=(A-b)X-bs
=A_2J-\sum_jb_jR_j,
\qquad A,b,A_2,b_j>0.
\]

Comparing \(J\)-coefficients gives \((A-b)\alpha-b=A_2>0\), hence \(A-b>0\). After rescaling, the same common restriction can therefore be written

\[
\boxed{\ell=X-ts,
\qquad t>0,
\qquad \alpha-t>0,
\qquad x_j-t>0.}
\tag{4}
\]

In particular every \(x_j>0\). From (1) and (3),

\[
B=\alpha(v-R)-\sum_j(r_j+2)x_j.
\tag{5}
\]

If \(R<v\), then \(R\le63\). If \(R\ge v\), equation (5) gives \(B<0\), and (2) gives

\[
R<\frac{h+v+2}{2}-m\le65-m\le64.
\]

Thus in all cases

\[
\boxed{\sum_j(-K_{V_2})R_j=R\le63.}
\tag{6}
\]

Consequently the second Fano type, the number and degrees of its rational centers, and \(k\) range over a finite list. This argument used only \(C^2\ge-2\), not an upper bound on the genus of \(C\).

## Escape normalization

Fix one second-block numerical datum and one value of \(h\). Equation (2) gives the uniform lower bound

\[
B\ge b_0:=\frac{-2-h-k}{2}.
\tag{7}
\]

The parameter \(t\) in (4) is uniformly bounded. If \(k<0\), use

\[
0<\ell^2=h-2tB+kt^2\le h-2tb_0+kt^2.
\]

If \(k\ge0\), then \(s\) is a nonzero future causal class, because

\[
Js=v-R=\frac{v+2m+k}{2}>0.
\]

Thus \(B=Xs\) is a positive integer. Since \(X\ell=h-tB>0\), one has \(0<t<h/B\le h\).

Suppose now that \(\alpha\) is unbounded. Positivity of \(XJ=\alpha v-\sum_jr_jx_j\), together with \(x_j>0\), bounds every \(x_j/\alpha\). After taking a subsequence, put

\[
c_j=\lim\frac{x_j}{\alpha}\ge0,
\qquad f=J-\sum_jc_jR_j.
\tag{8}
\]

The fixed \(J\)-coefficient makes \(f\ne0\). The classes \(X/\alpha\) are future positive, and their squares tend to zero, so \(f\) is future isotropic. Moreover,

\[
f^2=0,
\qquad sf=\lim\frac B\alpha\ge0.
\tag{9}
\]

The actual second-block ample lift of (4) is

\[
L=(\alpha-t)\widetilde J-\sum_j(x_j-t)\mathcal E_j.
\tag{10}
\]

Here \(\widetilde J\) is the anticanonical Fano pullback and \(\mathcal E_j\) is the exceptional divisor. Since \(t\) is bounded, \(L/\alpha\) tends numerically to

\[
D=\widetilde J-\sum_jc_j\mathcal E_j,
\qquad D|_S=f.
\tag{11}
\]

Thus the limit comes from actual ample lifts; nefness of a lift of \(X\) has not been assumed.

The second-block intersection tensor is fixed. The [numerical limiting intersection-form argument](k3-nef-boundary-cube.md#numerical-limit-across-varying-blocks) gives \(D^3\ge0\), at most one positive direction for \(Q_D(U,V)=DUV\), and, from (9),

\[
\boxed{D^3=0.}
\tag{12}
\]

Indeed, a positive cube together with \(D^2S=f^2=0\) would force \(DS^2=sf<0\), contrary to (9).

## Boundary classification

If \(sf>0\), then \(S\) is a positive vector for \(Q_D\), while \(D\) is null and \(Q_D(D,S)=D^2S=0\). The negative semidefiniteness on \(S^\perp\) makes \(D\) radical, so

\[
D^2=0.
\tag{13}
\]

Testing this on the exceptional divisors gives

\[
c_j\bigl(2r_j-(r_j-2)c_j\bigr)=0.
\]

Every nonzero coefficient therefore has \(r_j>2\), \(c_j=2r_j/(r_j-2)\), and \(Q_D(\mathcal E_j,\mathcal E_j)=r_j>0\). Distinct exceptional divisors are orthogonal, so there is exactly one nonzero coefficient. Testing (13) on \(\widetilde J\) gives

\[
v=\frac{4r_0^3}{(r_0-2)^2}.
\tag{14}
\]

The right side is at least \(54\), with equality only at \(r_0=6\), excluding the index-one and index-two Fanos and forcing \(r_0=6\) on the quadric. For projective space, equation (14) becomes \((r_0-4)(r_0^2-12r_0+16)=0\), whose only integer root is \(r_0=4\). Thus the only possibilities are a line in \(\mathbf P^3\), with \((v,r_0,c_0)=(64,4,4)\), or a plane conic in \(Q^3\), with \((v,r_0,c_0)=(54,6,3)\).

If \(sf=0\) and \(k<0\), the [rational volume argument](k3-rational-boundary-volume.md), [fixed-heavy-degree estimate](k3-fixed-heavy-volume.md), and [effective plane-conic obstruction](k3-heavy-conic-obstruction.md) give the same two possibilities. Their local proofs require only \(k<0\); the stronger condition \(k\le-4\) in the earlier gluing application is not used in that boundary classification. In particular \(k=-2\) is included here.

If \(sf=0\) and \(k>0\), the future null class \(f\) cannot be perpendicular to the future timelike class \(s\). If \(sf=k=0\), the two nonzero future isotropic classes are proportional; comparing their \(J\)-coefficients forces

\[
f=s,
\qquad c_j=1\quad\text{for all }j,
\qquad D=S.
\tag{15}
\]

This isotropic anticanonical case is a genuine additional numerical possibility and will be excluded separately by its cubic.

## Pencil fiber

Consider either of the two rational-pencil limits. Relabel the distinguished center \(R_0\) and let the remaining rational centers be indexed by \(j\ne0\). Write \(J=iH\), and set

\[
F=H-R_0,
\qquad d_j=HR_j,
\qquad M=\sum_{j\ne0}d_j,
\]

\[
X=i\alpha F+yR_0-\sum_{j\ne0}x_jR_j,
\qquad y=i\alpha-x_0,
\qquad z=FX.
\tag{16}
\]

The relevant constants are

| Second Fano | \(i\) | \(FR_0\) | \(H_T^2\) | \(sF\) |
| --- | --- | --- | --- | --- |
| \(\mathbf P^3\), line \(R_0\) | \(4\) | \(3\) | \(1\) | \(9-M\) |
| \(Q^3\), plane conic \(R_0\) | \(3\) | \(4\) | \(2\) | \(8-M\) |

The pencil of planes through the line, or of hyperplanes through the plane of the conic, resolves on the second block. The boundary class \(F\) is integral and nef, so

\[
z\in\mathbf Z_{>0},
\qquad \frac z\alpha\longrightarrow0.
\tag{17}
\]

Writing \(a_0=FR_0\), one has

\[
z=a_0y-\sum_{j\ne0}d_jx_j,
\qquad
h=2i\alpha z-2y^2-2\sum_{j\ne0}x_j^2.
\tag{18}
\]

By (9), \(M\le9\) in projective space and \(M\le8\) on the quadric.

### Subcritical fiber

Suppose \(sF>0\). A general pencil fiber \(T\) is a plane or a smooth quadric surface, blown up at \(d_j\) distinct points for every other center \(R_j\). Indeed, disjointness from \(R_0\) makes the pencil map on \(R_j\) have degree \(d_j\); a general fiber meets it transversally. The points need not be in general position.

The ample divisor (10) restricts to

\[
L|_T=aH_T-\sum_{j\ne0}\sum_{k=1}^{d_j}\beta_j e_{j,k},
\qquad
a=y-(i-1)t>0,
\qquad \beta_j=x_j-t>0.
\]

Set \(\delta=H_T^2\in\{1,2\}\). Positive square and Cauchy–Schwarz give

\[
\delta a^2>\sum_{j\ne0}d_j\beta_j^2,
\qquad
\sum_{j\ne0}d_j\beta_j<\sqrt{\delta M}\,a.
\tag{19}
\]

Also

\[
0<F\ell=z-t(sF)
=a_0a-\sum_{j\ne0}d_j\beta_j
>(a_0-\sqrt{\delta M})a.
\tag{20}
\]

The last coefficient is positive precisely in this subcritical case: \(M<9\) for \(\mathbf P^3\), or \(M<8\) for \(Q^3\). Equations (19)–(20) imply

\[
t<\frac z{sF},
\qquad a=O(z),
\qquad y=O(z),
\qquad x_j=O(z),
\tag{21}
\]

with constants depending only on the fixed second-block datum. Equation (18), together with \(z\ge1\), now bounds \(\alpha/z\). This contradicts (17).

### Critical fiber

Suppose \(sF=0\), so \(M=9\) or \(8\). Since \(R_0s=2a_0\), equations (16) and (18) give the exact identity

\[
B=Xs
=2z-\sum_{j\ne0}\bigl((i-2)d_j+2\bigr)x_j.
\tag{22}
\]

All coefficients in this sum and all \(x_j\) are positive. The fixed lower bound (7) therefore implies \(x_j=O(z+1)=O(z)\), and (18) gives \(y=O(z)\). Its norm identity again bounds \(\alpha/z\), contradicting (17).

Thus neither rational-pencil limit permits an unbounded sequence, for any genus of the first center.

## Isotropic anticanonical limit

It remains to treat (15). In this case

\[
k=0,
\qquad v=2R+2m,
\qquad s=J-\sum_jR_j.
\]

Put \(u_j=\alpha-x_j\). Then

\[
X=\alpha s+\sum_ju_jR_j,
\qquad
B=Xs=\sum_j(r_j+2)u_j\in\mathbf Z_{>0}.
\tag{23}
\]

Let \(a=\alpha-t>0\), and write the actual ample lift as

\[
L=aS+\sum_ju_j\mathcal E_j.
\]

Here \(S\) denotes the anticanonical K3 divisor on the blown-up second block. Since \(x_j/\alpha\to1\) and \(t\) is bounded,

\[
a\longrightarrow\infty,
\qquad \frac{\max_j|u_j|}{a}\longrightarrow0.
\tag{24}
\]

Write \(h_\ell=\ell^2\). The boundary intersection form gives

\[
0<h_\ell=h-2tB\le h,
\qquad
\sum_ju_j^2=aB-\frac{h_\ell}{2}.
\tag{25}
\]

The needed threefold intersections are

\[
S^3=0,
\quad S^2\mathcal E_j=r_j+2,
\quad S\mathcal E_j^2=-2,
\quad \mathcal E_j^3=-(r_j-2),
\]

with zero mixed terms between distinct exceptional divisors. Hence

\[
\begin{aligned}
L^3
&=3a^2B-6a\sum_ju_j^2-\sum_j(r_j-2)u_j^3\\
&=-3a^2B+3a h_\ell-\sum_j(r_j-2)u_j^3.
\end{aligned}
\tag{26}
\]

For the fixed constant \(C_0=\max_j|r_j-2|\), equation (25) bounds the final term by

\[
\left|\sum_j(r_j-2)u_j^3\right|
\le C_0\max_j|u_j|\sum_ju_j^2
\le C_0\max_j|u_j|\,aB.
\]

Consequently

\[
L^3\le a^2B\left(-3+\frac{3h}{aB}
+C_0\frac{\max_j|u_j|}{a}\right)<0
\]

for all sufficiently large terms of the sequence, by (24) and \(B\ge1\). This contradicts ampleness of \(L\). The isotropic normal case is therefore excluded as well.

## Bounded family

All possible limits of an unbounded \(\alpha\)-sequence have been excluded. Thus \(\alpha\) is bounded at every fixed second-block datum and fixed \(h\), and (6) leaves only finitely many such data. Since

\[
0<\sum_jr_jx_j<\alpha v,
\]

the \(x_j\), \(B\), and \(XJ\) are bounded. The first-center degree and genus satisfy

\[
XC=h+B,
\qquad 2g(C)-2=h+2B+k,
\]

so they are uniformly bounded. If \(X=i_1H_1\) and \(J=i_2H_2\), the graph degree \(H_1H_2=XJ/(i_1i_2)\) is bounded as well.

The bounded marked-block, bounded gluing-graph, and finite polarization-selection argument in [k3-fano-gluing.md](k3-fano-gluing.md#bound-on-the-gluing-graph) now applies. This yields the stated finiteness theorem without a first-genus or Hodge-number cutoff.
