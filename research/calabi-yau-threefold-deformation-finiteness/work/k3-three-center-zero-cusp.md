# A three-center nef boundary with non-effective normal class

Date: 2026-10-14. Status: a derived geometric example and a separate exclusion for its use as an escaping common polarization. No normal-matched second block or Calabi–Yau smoothing is constructed.

## Result

There is a smooth quartic K3 surface \(S\subset\mathbf P^3\) containing three pairwise disjoint smooth curves: an elliptic quartic \(E\), a line \(R_1\), and a twisted cubic \(R_2\). On their blowup \(Y\), the pencil of quadrics through \(E\) defines a nonzero semiample class

\[
D=2P-\mathcal E,
\]

where \(P\) is the pullback of a plane and \(\mathcal E\) is the elliptic exceptional divisor. Its boundary restriction \(F=D|_S\) and the normal class \(n_2=S|_S\) satisfy

\[
D^2=0,\qquad F^2=Fn_2=0,\qquad n_2^2=-4.
\tag{1}
\]

Neither \(n_2\) nor \(-n_2\) is pseudoeffective. Thus the low-genus non-pseudoeffectivity condition does not eliminate this genuine zero-cubic boundary, even with only three centers on one block.

The same K3 lattice has infinitely many ample integral quartic polarizations of fixed normal pairing and unbounded mutual degree. Nevertheless, the exceptional-coefficient signs required by a common ample divisor exclude this particular boundary from an escaping gluing with a one-center first block. Both statements are proved below.

## Quartic K3 lattice

Consider the even lattice with ordered basis \((H,E,L_1,L_2)\) and Gram matrix

\[
M=
\begin{pmatrix}
4&4&1&1\\
4&0&0&0\\
1&0&-2&0\\
1&0&0&-2
\end{pmatrix}.
\tag{2}
\]

It has signature \((1,3)\) and determinant \(-64\). It occurs as the full Néron–Severi lattice of a complex projective K3 surface by the small-rank realization theorem [Huybrechts, Corollary 14.3.1](https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=293). We choose the marking so that the root chamber containing \(H\) is the ample chamber.

Here are the arithmetic checks that this choice is possible and that \(H\) gives a quartic embedding. For

\[
T=aH+bE+cL_1+dL_2,\qquad h=HT=4a+4b+c+d,
\]

one has

\[
T^2=2ah-4a^2-2(c^2+d^2).
\tag{3}
\]

A root \(T^2=-2\) therefore satisfies

\[
ah=2a^2+c^2+d^2-1.
\tag{4}
\]

If also \(h=0\), then \(a=0\) and \((c,d)\) is one of \((\pm1,0),(0,\pm1)\), contradicting \(4b+c+d=0\). Thus no root is perpendicular to \(H\).

There is no isotropic class of \(H\)-degree one or two. Indeed, \(T^2=0\) gives \(ah=2a^2+c^2+d^2\). For \(h=1,2\), either \(a=0\), which makes \(h=4b\), or \(a>0\) and \(2a\le h\). The only remaining possibility is \(a=1,h=2,c=d=0\), again incompatible with \(h=4a+4b\). The primitive ample class \(H\) is consequently very ample by the K3 linear-system criterion: base points and a degree-two projective model would require such a low-degree isotropic class. The criterion is recalled in [Garbagnati–Sarti, §3](https://sarti.pages.math.cnrs.fr/home/ottonodali1312.pdf). Since \(H^2=4\), the image is a smooth quartic in \(\mathbf P^3\).

## Two elliptic pencils and the center

Set

\[
F=2H-E.
\tag{5}
\]

Both \(E\) and \(F\) are primitive nef isotropic classes. To check nefness, it suffices to test roots of positive \(H\)-degree. For such a root, (4) rules out \(a<0\), so \(ET=4a\ge0\).

Also \(FT=2h-4a\). If this were negative, then \(a>0\) and (4) would force \(c=d=0\), \(a=1\), and \(h=1\); this contradicts \(h=4a+4b\). Moreover,

\[
FT=0,\quad T^2=-2
\]

would imply \(h=2a\), \(c^2+d^2=1\), and \(2a+4b+c+d=0\), which is impossible by parity. Therefore

\[
\boxed{FT>0\text{ for every effective root }T.}
\tag{6}
\]

The primitive nef isotropic classes define genus-one pencils; see [Huybrechts, Proposition 2.3.10](https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=32). Choose a smooth member of \(|E|\), again denoted \(E\).

The effective roots \(L_1,L_2\) have \(H\)-degree one, so they are irreducible smooth rational curves, embedded as two disjoint lines. The class

\[
R_2=E-L_2
\tag{7}
\]

is an effective root of \(H\)-degree three. It is irreducible. To see this, any component is perpendicular to the nef class \(E\). A root perpendicular to \(E\) has \(a=0\) and \(c^2+d^2=1\); the only effective such roots of degree at most three are

\[
L_1,\quad L_2,\quad E-L_1,\quad E-L_2.
\]

A nontrivial decomposition of \(E-L_2\) would have to use degree-one roots only, which cannot produce its \(E\)-coefficient. An isotropic component would have degree at least four. Thus \(R_2\) is a smooth rational cubic, and the quartic embedding makes it a twisted cubic.

Take \(R_1=L_1\). The pairings

\[
ER_1=ER_2=R_1R_2=0
\]

show that the three chosen smooth curves are disjoint. Their degrees are \(4,1,3\), respectively.

## Actual blowup and normal class

A smooth elliptic quartic in \(\mathbf P^3\) is a complete intersection of two quadrics. The pencil becomes base point free after blowing up \(E\), and remains so after blowing up the disjoint \(R_1,R_2\). Its divisor is \(D=2P-\mathcal E\). Since it is pulled back from \(\mathbf P^1\), it has numerical square zero. The proper transform of \(S\) is still isomorphic to \(S\), and

\[
D|_S=F,
\qquad
n_2=4H-E-R_1-R_2=2F-L_1+L_2.
\tag{8}
\]

Equation (1) follows directly from (2).

Non-pseudoeffectivity of both signs can be proved by explicit ample test classes. Put \(A=L_1-L_2\). Then \(AF=0\), \(A^2=-4\), and the integral isometry

\[
g_A(x)=x+(xF)A-(xA)F-\frac{A^2}{2}(xF)F
\tag{9}
\]

fixes \(F\) and preserves the future positive cone. It preserves the ample chamber: by (6), the effective sign of every root is determined by its positive pairing with \(F\), and this pairing is unchanged by \(g_A\). Hence

\[
g_A^k(H)=H+4kA+8k^2F
\]

is ample for every integer \(k\). Since

\[
n_2H=8,\qquad n_2g_A^{-1}(H)=-8,
\tag{10}
\]

each sign of \(n_2\) has negative intersection with an ample class. Neither sign is pseudoeffective. This proof does not depend on identifying a limiting face of the effective cone.

## Unbounded K3 polarization at fixed normal pairing

There is also a different parabolic direction which fixes the normal itself. Set

\[
B=H-L_1-L_2.
\]

Then \(BF=Bn_2=0\), \(B^2=-4\), and \(HB=2\). The isometry (9), with \(A\) replaced by \(B\), fixes both \(F\) and \(n_2\), and again preserves the ample chamber. Its orbit

\[
H_k=H+4kB+(8k^2-2k)F
\tag{11}
\]

satisfies

\[
H_k^2=4,\qquad H_kn_2=8,\qquad HH_k=4+32k^2.
\tag{12}
\]

Thus fixed norm and fixed normal pairing do not bound ample K3 classes in this rank-four lattice. This gives a concrete limitation of the binary factorization used in the rank-three finiteness theorem.

No claim is made that the classes (11) are common ample restrictions of normal-matched blowups. In fact, in the center basis \((H,E,R_1,R_2)\), their two rational-center coefficients have opposite leading signs. The next argument explains the obstruction more generally.

## Exceptional coefficient excludes the cusp from one-center gluing

Consider any second block with one elliptic center \(E\) and disjoint rational centers \(R_j\). Write \(J\) for its anticanonical Fano polarization, \(q=JE\), and \(r_j=JR_j\). Suppose its numerical boundary is

\[
f=J-2E,\qquad q=\sum_jr_j,\qquad J^2=4q,
\qquad n=-J+E+\sum_jR_j.
\tag{13}
\]

Suppose a one-center first block has fixed \(X^2=h>0\), \(Xn=a\), and common ample restriction \(\ell=X+bn\) with \(b>0\). The one-center normalization and boundedness of \(b\) are those of [k3-all-index-boundary.md](k3-all-index-boundary.md#three-center-reduction-at-arbitrary-index).

Write in the second block's rational restriction basis

\[
X=\alpha J+\beta E+\sum_j\gamma_jR_j.
\]

The exceptional coefficients of \(\ell\) force \(\gamma_j+b<0\), hence \(\gamma_j<0\). Set \(z=fX\). The fixed future null vector \(f\) and ample \(X\) give \(z>0\), and integrality gives \(z\ge1\). Equations (13) imply

\[
a=-z-2\sum_j\gamma_j,
\qquad
h=2\alpha z-2\sum_j\gamma_j^2.
\tag{14}
\]

Consequently

\[
\sum_j|\gamma_j|=\frac{a+z}{2},
\qquad
\frac\alpha z
\le\frac{h}{2z^2}+\frac14\left(1+\frac az\right)^2
\le\frac h2+\frac{(1+|a|)^2}{4}.
\tag{15}
\]

An escape toward the ray \(f\), normalized by the \(J\)-coefficient, would require \(X/\alpha\to f\) and therefore \(z/\alpha\to f^2=0\). This contradicts (15).

The exclusion holds for any number of rational centers in (13), not just the two in the geometric example. Thus a real nef boundary with a non-pseudoeffective normal can survive every one-block zero-cubic test and still be inaccessible to a common ample polarization. This distinction is material to extending the gluing theorem beyond rank three.
