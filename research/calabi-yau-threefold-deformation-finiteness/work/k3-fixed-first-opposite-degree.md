# Opposite degree from a fixed first restriction lattice

Date: 2026-10-16. Status: a complete bound for the opposite center degree and genus in the remaining two-plus-one chamber. The proof uses the Hodge index theorem on the actual ample first block and discreteness of its cubic form. It does not require a classification of local boundary rays. A bound for the remaining negative-normal gluing graph is not asserted here.

## Setup

Use the smooth sequential-center, projective two-block gluing format of [the preceding residual argument](k3-residual-opposite-fano.md). The first block has two centers and restriction rank three; the opposite block has one center and restriction rank two. On the common K3 surface write

\[
J+H=C_1+C_2+C_3,\qquad
n=J-C_1-C_2=C_3-H,\qquad n^2=k.
\tag{1}
\]

The [first local bound](k3-late-center-pencil-limit.md), together with the preceding coefficient chambers, lets us fix the integral Gram matrix of the independent classes \(J,C_1,C_2\). Its determinant \(\Delta\) is nonzero. The square \(g=H^2\) also belongs to a fixed finite set.

Consider an actual common ample restriction

\[
\ell=aJ-b_1C_1-b_2C_2
=\alpha H-\beta C_3,
\qquad \alpha>\beta>0.
\tag{2}
\]

No further inequality between \(a,b_1,b_2\) is needed in this note. Since \(\alpha-\beta>0\), equation (2) puts \(H\) in the rational span of \(J,C_1,C_2\). More precisely, its three integral pairings with these generators determine its coordinates through the inverse Gram matrix, so

\[
H\in\frac1{|\Delta|}
\bigl(\mathbb ZJ+\mathbb ZC_1+\mathbb ZC_2\bigr).
\tag{3}
\]

Let \(X\) be the first threefold block and \(S\subset X\) its anticanonical K3 divisor. The first restriction map is an isomorphism on the three-dimensional rational divisor space. Let \(T\) be the rational divisor class on \(X\) restricting to \(H\). The threefold generators lifting \(J,C_1,C_2\) are integral, and their cubic tensor is fixed by the local sequential-center data. Therefore

\[
\boxed{T^3\in\frac1{|\Delta|^3}\mathbb Z.}
\tag{4}
\]

This assertion does not require \(T\) to be nef or ample.

## Normalize the common ample class

Divide both ample divisors in (2) by \(\alpha-\beta\), and put

\[
r=\frac{\beta}{\alpha-\beta}>0.
\]

The scaled first ample divisor is then

\[
D=T-rS,\qquad D|_S=H-rn.
\tag{5}
\]

Set

\[
B=Hn=HC_3-g,\qquad
P=DS^2=B-rk,\qquad
E=D^2S=g-2rB+r^2k.
\tag{6}
\]

The K3 class \(D|_S\) is ample. In particular \(E>0\), and its pairing with the ample class \(H\) gives

\[
g-rB>0.
\tag{7}
\]

Suppose \(B\to+\infty\). Equation (7) gives \(0<r<g/B\). For all sufficiently large \(B\), for example when \(B^2>2g|k|\),

\[
\frac B2<P<\frac{3B}{2},\qquad 0<E\le g.
\tag{8}
\]

Indeed \(|rk|<B/2\), while \(E-g=r(-2B+rk)<0\).

## Hodge index bounds the first volume

Because \(D\) is an actual ample divisor on the smooth threefold, the bilinear form

\[
Q_D(A,A')=DAA'
\]

has one positive direction. Its restriction to \(D,S\) gives

\[
(D^2S)^2\ge D^3(DS^2).
\tag{9}
\]

Here \(DS^2=P>0\) by (8). Consequently

\[
0<D^3\le\frac{E^2}{P}\le\frac{2g^2}{B}.
\tag{10}
\]

The divisor \(S\) is not assumed nef. Inequality (9) is an application of the Hodge index form for the ample divisor \(D\).

Expanding \(T=D+rS\) now gives the exact identity

\[
T^3=D^3+3rE+3r^2P+r^3k.
\tag{11}
\]

Equations (7)–(10) imply

\[
|T^3|\le\frac{10g^2}{B}
\tag{12}
\]

once \(B^2>2g|k|\). In particular \(T^3\to0\). The discrete set in (4) therefore forces \(T^3=0\) for every sufficiently late term.

But (11) would then give

\[
D^3=-r\bigl(3E+3rP+r^2k\bigr)
=-r\bigl(3E+r(3B-2rk)\bigr)<0,
\tag{13}
\]

since \(E>0\) and \(|rk|<B/2\). This contradicts ampleness of \(D\).

Thus \(B\) is bounded above. The argument gives the coarse explicit bound

\[
B\le
\max\!\left\{\sqrt{2g|k|},\;10g^2|\Delta|^3\right\}
\tag{14}
\]

whenever \(B>0\).

## Local conclusion

The opposite center satisfies

\[
HC_3=g+B,\qquad C_3^2=g+2B+k.
\tag{15}
\]

Its smoothness gives \(C_3^2\ge-2\), which bounds \(B\) below as well. Consequently both the opposite degree and genus range over finite sets.

Together with the first-block bound and [the opposite-Fano result](k3-residual-opposite-fano.md), both local Gram matrices are now bounded throughout the rank-\((3,2)\) two-plus-one format. This conclusion is distinct from boundedness of the mixed degree \(JH\). The latter is automatic for a nonzero positive-square normal after the local data are fixed, and the [isotropic-normal argument](k3-isotropic-sequential-gluing.md) handles a nonzero square-zero normal. A negative-square normal requires the remaining gluing argument.
