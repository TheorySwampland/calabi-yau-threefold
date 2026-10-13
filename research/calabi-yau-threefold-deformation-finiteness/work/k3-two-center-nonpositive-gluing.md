# Two intersecting centers with nonpositive total square

Date: 2026-10-14. Status: a new deformation-finiteness subclass of sequential K3 gluing. The proof adds exact local boundary calculations for a rational pair and an elliptic–rational pair, together with analytic approach estimates. Each new finite calculation has been executed once; this result has not received an independent review.

## Result

Use the projective, normal-matched, smooth-total-space Picard-one Calabi–Yau smoothing format of [the sequential-center note](k3-sequential-center.md). The initial anticanonical K3 surfaces and all successive center curves are smooth. On each block write

\[
A_i=\sum_j C_{ij},\qquad J_i=-K_{V_i}|_S,\qquad n_i=J_i-A_i.
\]

Assume

\[
A_1^2\le0,\qquad A_2^2\le0,
\tag{1}
\]

and assume that each block satisfies at least one of the following conditions:

* Its centers are pairwise disjoint, with arbitrary genera.
* It has at most two centers, with intersections allowed and no initial genus restriction.

Then the mixed polarization degree \(J_1J_2\) is uniformly bounded. All local and combined center Gram data are bounded, and only finitely many deformation classes of the prescribed projective Picard-one Calabi–Yau smoothings occur.

In particular this proves finiteness for the two-plus-one and two-plus-two sequential formats under (1), without an additional restriction-rank hypothesis. Intersections may be tangential: only the scheme-theoretic intersection number enters the argument.

For two intersecting centers, (1) implies

\[
g(C_1)+g(C_2)+C_1C_2\le2.
\]

Thus the only new local configurations are a rational pair with intersection one or two, and an elliptic–rational pair with intersection one.

The theorem does not settle arbitrary intersecting center configurations with (1).

## Accepted reduction

The [nonpositive total-center bound](k3-nonpositive-center-sum.md) gives:

\[
\sum_jJ_iC_{ij}\le2547,\qquad
g(C_{ij})\le20,\qquad
n_1^2=n_2^2=-K,\quad K\ge4.
\tag{2}
\]

All local marked numerical data therefore range over finite sets. The total center classes are independent. After fixing these data, let

\[
U_i=\langle J_i,C_{i1},\ldots,C_{im_i}\rangle_{\mathbb Q}.
\]

Each \(J_i\) is independent of its own center classes. Indeed, if \(J_1\) lay in their span, normal matching and the independent center classes on the other side would force its common ample restriction to be proportional to \(n_1\), impossible because \(n_1^2<0\). Hence

\[
\dim U_i=m_i+1,\qquad
\dim(U_1+U_2)=m_1+m_2,\qquad
\dim(U_1\cap U_2)=2.
\tag{3}
\]

The common intersection \(W=U_1\cap U_2\) is the hyperbolic plane spanned by the common ample restriction and the matched normal. Both local spaces have fixed nondegenerate integral Gram matrices.

Normalize actual ample restrictions by their original Fano coefficient:

\[
\ell_i=J_i-\sum_j b_{ij}C_{ij},\qquad b_{ij}>0.
\]

Since \(J_i\ell_i>0\), their coefficients belong to a bounded set. Put \(n=n_1=-n_2\), and let

\[
w_i=\ell_i+\frac{n\ell_i}{K}n,\qquad
\delta_i=w_i^2=\ell_i^2+\frac{(n\ell_i)^2}{K}>0.
\tag{4}
\]

The two \(w_i\) have the same future ray in \(W\cap n^\perp\). The standard negative-definite Cauchy–Schwarz estimate, already used in [the graph argument](k3-high-genus-elliptic-graph.md), gives

\[
J_1J_2\le C_0+\frac{C_1}{\sqrt{\delta_1\delta_2}}.
\tag{5}
\]

Thus an unbounded mixed degree forces \(\delta_i\to0\) on at least one side. Its normalized limit \(f\) is nonzero, future null, and satisfies \(nf=0\). It obeys all limiting positivity tests of the actual ample divisors.

For a disjoint-center side, the [accepted complete boundary classification and approach estimate](k3-disjoint-center-finiteness.md) already supply an integral nef pencil \(F\) with

\[
nF=0,\qquad 0<F\ell_i\le C\delta_i.
\tag{6}
\]

Only the intersecting two-center side needs a new argument.

## Local rational pair

Suppress the block label and write

\[
J^2=h,\qquad JC_1=d_1,\qquad JC_2=d_2,\qquad
C_1^2=C_2^2=-2,\qquad C_1C_2=\kappa\in\{1,2\}.
\]

The blowup order is \(C_1\), then \(C_2\). An actual ample class is

\[
L=\pi^*J-b_1E_1-b_2E_2,\qquad b_1>b_2>0.
\]

At a perpendicular null limit the closed inequalities are \(b_1\ge b_2\ge0\). With \(D=d_1+d_2\), the two boundary equations are

\[
0=nf=h-D-(d_1+2-\kappa)b_1-(d_2+2-\kappa)b_2,
\tag{7}
\]

\[
0=f^2=h-2d_1b_1-2d_2b_2-2b_1^2-2b_2^2
+2\kappa b_1b_2.
\tag{8}
\]

The coefficients in (7) are positive. Therefore such a boundary requires \(D<h\). Also

\[
K=-n^2=2D+4-2\kappa-h\ge4.
\tag{9}
\]

The [accepted sequential tensor](k3-sequential-center.md#exact-intersection-tensor) supplies the necessary limiting inequalities

\[
\begin{aligned}
L^3={}&h-3d_1b_1^2-3d_2b_2^2
+(d_1-2)b_1^3+(d_2-2)b_2^3
+\kappa b_2^2(3b_1-b_2)\ge0,\\
L^2E_1={}&2d_1b_1-(d_1-2)b_1^2-\kappa b_2^2\ge0,\\
L^2E_2={}&2b_2(d_2-\kappa b_1)-(d_2-2-\kappa)b_2^2\ge0,\\
L^2\pi^*J={}&h-d_1b_1^2-d_2b_2^2\ge0.
\end{aligned}
\tag{10}
\]

Also \(fC_1,fC_2\ge0\).

## Exact boundary certificate

The new script [k3-two-rational-intersection-boundary.py](k3-two-rational-intersection-boundary.py) enumerates precisely the necessary finite parameter range

\[
\begin{array}{c|c}
\text{Fano index }i& h\\ \hline
1&2,4,6,8,10,12,14,16,18,22\\
2&8,16,24,32,40\\
3&54\\
4&64
\end{array}
\]

with \(d_1,d_2\) positive multiples of \(i\), \(D<h\), \(\kappa=1,2\), and (9). It uses integer and rational arithmetic, including exact signs in quadratic extensions; no floating-point comparison enters the certificate.

For clarity, set

\[
p=d_1+2-\kappa,\quad q=d_2+2-\kappa,\quad r=h-D.
\]

Substituting \(b_1=(r-qb_2)/p\) into \(p^2f^2\) gives the quadratic \(Ab_2^2+Bb_2+C\), where

\[
\begin{aligned}
A&=-2(q^2+p^2+\kappa pq),\\
B&=2d_1pq-2d_2p^2+4rq+2\kappa rp,\\
C&=hp^2-2d_1rp-2r^2.
\end{aligned}
\tag{11}
\]

Both real roots are tested. Thus no root is lost by elimination: \(p>0\) and \(A<0\). Exact signs filter the closed proximity chamber, \(fC_j\ge0\), and the cubic.

There are 1,777 coarse rows and 163 boundary points after the first chamber and curve tests. Only the following three points with \(b_2>0\) have nonnegative cubic:

| \(i\) | \(h\) | \(\kappa\) | \(d_1\) | \(d_2\) | \(K\) | Sign of \((L^2E_1,L^2E_2,L^2J)\) |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 64 | 1 | 8 | 28 | 10 | \((- ,+,+)\) |
| 4 | 64 | 2 | 8 | 28 | 8 | \((+,+,+)\) |
| 4 | 64 | 2 | 8 | 32 | 16 | \((- ,+,-)\) |

The middle row has

\[
b_1=\frac73,\qquad b_2=\frac13,\qquad L^3=\frac83.
\]

It is excluded by an actual effective curve class. Here \(V=\mathbf P^3\), \(J=4H\), and \(C_1\) is a smooth degree-two rational curve, hence a plane conic. Its plane cuts the quartic K3 in \(C_1+R\), with \(R\) an effective residual conic of class \(H-C_1\). But

\[
fR=\frac{h-d_1b_1-d_2b_2}{4}
-\bigl(d_1+2b_1-\kappa b_2\bigr)=-3,
\]

contradicting limits of ample restrictions. Consequently no interior point survives.

The certificate leaves exactly four endpoints:

| Fano | \(\kappa\) | \(d_1\) | \(d_2\) | \(K\) | \((b_1,b_2)\) |
| --- | --- | --- | --- | --- | --- |
| \(Q^3\) | 1 | 6 | 27 | 14 | \((3,0)\) |
| \(Q^3\) | 2 | 6 | 30 | 18 | \((3,0)\) |
| \(\mathbf P^3\) | 1 | 4 | 40 | 26 | \((4,0)\) |
| \(\mathbf P^3\) | 2 | 4 | 44 | 32 | \((4,0)\) |

In each case \(L^3=0\), and \(f=iF\), where

\[
F=H-C_1,\qquad F^2=0,\qquad nF=0.
\tag{12}
\]

For \(Q^3\), \(C_1\) is a plane conic and \(F\) is the pencil induced by hyperplanes through that plane. For \(\mathbf P^3\), \(C_1\) is a line and \(F\) is the pencil induced by planes through the line. These are the actual integral nef pencils already constructed in [the pencil note](k3-pencil-boundary-rate.md). Blowing up the second curve does not change \(F\) or its nefness on the K3 surface.

The following execution passed once, with precisely the counts and rows above:

    uv run python research/calabi-yau-threefold-deformation-finiteness/work/k3-two-rational-intersection-boundary.py

## Approach estimate

Near any of these four endpoints write the normalized common restriction as

\[
\ell=iF+yC_1-\beta C_2,\qquad
y=i-b_1,\quad \beta=b_2\ge0,
\]

and set

\[
\tau=F\ell>0,\qquad P=n\ell,\qquad
\delta=\ell^2+\frac{P^2}{K}.
\]

Define \(r_0=FC_1\) and \(q_0=FC_2\). They are

\[
(r_0,q_0)=
\begin{cases}
(4,8),&V=Q^3,\\
(3,9),&V=\mathbf P^3.
\end{cases}
\]

Thus

\[
\tau=r_0y-q_0\beta.
\tag{13}
\]

In particular \(y>0\). Eliminating \(y\) from the normal pairing gives

\[
P=\frac{d_1+2-\kappa}{r_0}\tau-B\beta,
\qquad
B=
\begin{cases}
10+4\kappa,&V=Q^3,\\
20+6\kappa,&V=\mathbf P^3.
\end{cases}
\tag{14}
\]

Both values of \(B\) are positive. Equations (13)–(14) therefore imply

\[
0\le\beta,\ y\le C(\tau+|P|).
\tag{15}
\]

The square of the common restriction is

\[
2i\tau=\ell^2+2(y^2+\beta^2+\kappa y\beta)
\le C_1\delta+C_2\tau^2.
\tag{16}
\]

Here \(P^2\le K\delta\) was used. At the endpoint \(\tau\to0\), so the quadratic term can be absorbed. Consequently

\[
\boxed{0<F\ell=\tau\le C\delta.}
\tag{17}
\]

Since \(nF=0\), the same estimate holds with \(\ell\) replaced by its projection \(w\). This proves the precise rate needed in (6).

## Elliptic–rational pair

Suppose now that \(E^2=0\), \(R^2=-2\), and \(ER=1\), with either blowup order. Put \(q=JE\), \(d=JR\). The total center square is zero and

\[
n^2=h-2(q+d)=-K,\qquad K\ge4.
\]

We use one further necessary property of a perpendicular null limit:

\[
D^3=0,
\tag{18}
\]

where \(D\) denotes its divisor class on the sequential threefold, expressed in the fixed marked basis. This is the general [limiting intersection-form argument](k3-nef-boundary-cube.md#intersection-form), and does not require disjoint centers. Here is the short justification. The limit form \(Q_D(A,B)=DAB\) has at most one positive direction. We have

\[
Q_D(S,S)=nf=0,\qquad Q_D(S,D)=f^2=0,\qquad
Q_D(S,\pi^*J)=fJ>0.
\]

If \(D^3>0\), the vector \(D\) would be positive for \(Q_D\). Its orthogonal complement is negative semidefinite, and the isotropic vector \(S\) in that complement would lie in the radical of \(Q_D\), contrary to the last positive pairing. On the other hand \(D^3\ge0\) is the limit of positive ample cubes. This proves (18).

In the actual order write \(C_1^2=c_1\), \(C_2^2=c_2\), so \((c_1,c_2)\) is \((0,-2)\) or \((-2,0)\), and put \(d_j=JC_j\). The two boundary equations and the sequential positivity expressions are

\[
\begin{aligned}
0&=h-d_1-d_2-(d_1-c_1-1)b_1-(d_2-c_2-1)b_2,\\
0&=h-2d_1b_1-2d_2b_2+c_1b_1^2+c_2b_2^2+2b_1b_2,\\
0=D^3&=h-3d_1b_1^2-3d_2b_2^2
+(d_1+c_1)b_1^3+(d_2+c_2)b_2^3+b_2^2(3b_1-b_2),\\
D^2E_1&=2d_1b_1-(d_1+c_1)b_1^2-b_2^2\ge0,\\
D^2E_2&=2b_2(d_2-b_1)-(d_2+c_2-1)b_2^2\ge0,\\
D^2\pi^*J&=h-d_1b_1^2-d_2b_2^2\ge0.
\end{aligned}
\tag{19}
\]

The normal coefficients in the first line are nonnegative, and one is positive. Hence \(d_1+d_2\le h\); equality is retained in this calculation.

The new [elliptic–rational certificate](k3-elliptic-rational-intersection-boundary.py) enumerates only these two orders. It loads the exact quadratic arithmetic definitions from the rational-pair script without executing that script's enumeration. With

\[
p=d_1-c_1-1,\quad q'=d_2-c_2-1,\quad r=h-d_1-d_2,
\]

the case \(p>0\) substitutes \(b_1=(r-q'b_2)/p\) into the second equation of (19). Its coefficients are

\[
\begin{aligned}
A&=c_1(q')^2+c_2p^2-2pq',\\
B&=2d_1pq'-2d_2p^2-2c_1rq'+2rp,\\
C&=hp^2-2d_1rp+c_1r^2.
\end{aligned}
\tag{20}
\]

The linear case \(A=0\) is handled explicitly. If \(p=0\), the elliptic center is first with \(d_1=1\); then \(b_2=r/q'\), and the remaining equation is linear in \(b_1\), with denominator \(2(1-b_2)>0\). Indeed \(K\ge4\) gives \(r\le d_2-3\), while \(q'=d_2+1\). Thus no division by zero or omitted root occurs.

The exact run processes 2,098 coarse rows and 150 boundary points. No point with \(b_2>0\) survives (18)–(19). The eleven retained endpoints belong to just three forms:

| Earlier center | Fano datum | Later center degree | Boundary and normal depth |
| --- | --- | --- | --- |
| \(E\) | \(h=4q,\ JE=q\) | \(JR=q+2\) | \(f=J-2E,\ K=4\) |
| \(R\) | \(Q^3,\ h=54,\ JR=6\) | \(JE=27\) | \(f=3(H-R),\ K=12\) |
| \(R\) | \(\mathbf P^3,\ h=64,\ JR=4\) | \(JE=40\) | \(f=4(H-R),\ K=24\) |

The first form has four index-one rows \(q=1,2,3,4\), and five index-two rows \(q=2,4,6,8,10\). Some coarse rows may not occur geometrically. They can safely be retained, because all have the integral future null class required below. No existence claim is made for those rows.

The following execution passed once:

    uv run python research/calabi-yau-threefold-deformation-finiteness/work/k3-elliptic-rational-intersection-boundary.py

## Elliptic–rational approach estimate

For an elliptic-first endpoint set \(F=J-2E\). Then \(F^2=nF=0\), \(JF=2q>0\), and \(FE=FR=q\). Thus \(F\) is an integral future null class. Nefness on every varying K3 is unnecessary for the lattice argument: its positive pairing with the ample class follows already from their common future cone.

Write

\[
\ell=F+yE-\beta R,\qquad \tau=F\ell=q(y-\beta)>0.
\]

The normal pairing is

\[
P=n\ell=(q-1)y-(q+3)\beta
=\frac{q-1}{q}\tau-4\beta.
\tag{21}
\]

Hence \(y,\beta\ge0\) and \(y,\beta=O(\tau+|P|)\). The norm identity is

\[
2\tau=\ell^2+2\beta^2+2y\beta.
\tag{22}
\]

With \(\delta=\ell^2+P^2/K\), this implies \(\tau=O(\delta+\tau^2)\), and therefore \(\tau=O(\delta)\) near the endpoint.

For a rational-first endpoint set \(F=H-R\), and write

\[
\ell=iF+yR-\beta E.
\]

The values \((FR,FE)\) are \((4,8)\) on the quadric and \((3,9)\) in projective space. The same elimination as before gives

\[
P=\frac{JR+1}{FR}\tau-B\beta,\qquad
B=
\begin{cases}
12,&V=Q^3,\\
24,&V=\mathbf P^3.
\end{cases}
\tag{23}
\]

Now \(2i\tau=\ell^2+2y^2+2y\beta\). Again the positive \(B\) controls both corrections by \(\tau+|P|\), so

\[
0<F\ell\le C\delta.
\tag{24}
\]

This establishes (6), with an integral future null class, for every possible two-center configuration allowed by (1).

## Integral projection excludes graph escape

For completeness, the short lattice step applies without disjointness. Choose a side with \(\delta_i\to0\), and let \(F\) be its integral future null class supplied by the accepted disjoint classification or by the two new local calculations. Its orthogonal projection to \(W\) has square

\[
\left(\operatorname{pr}_W F\right)^2
=\frac{(Fw_i)^2}{\delta_i}=O(\delta_i)\longrightarrow0.
\]

Project next to the opposite local space \(U_j\), obtaining \(v\). The ambient Néron–Severi space has only one positive direction. Since \(W\subset U_j\) is hyperbolic, its orthogonal complement is negative definite, and

\[
0\le v^2\le \left(\operatorname{pr}_W F\right)^2.
\]

The fixed integral Gram matrix of \(U_j\) bounds the denominator of \(v^2\), because \(F\) is integral. Hence \(v^2=0\) eventually. The component \(F-v\) belongs to the negative-definite orthogonal complement of \(U_j\), and \(F^2=0\) now forces \(F=v\). Thus \(F\in U_i\cap U_j=W\).

This is impossible: in the hyperbolic plane \(W\), the orthogonal complement of the negative-square vector \(n\) is a positive line, whereas \(F\ne0\), \(F^2=0\), and \(nF=0\).

Therefore the mixed degree is bounded.

## Deformation consequence and limit

Local boundedness comes from (2). Bounded \(J_1J_2\) also bounds all cross-block center pairings: the ample class

\[
P_0=J_1+J_2=\sum_{i,j}C_{ij}
\]

has bounded square, each positive integer \(P_0C_{ij}\) is bounded by that square, and every center has square at least \(-2\). Distinct effective centers consequently have bounded pairwise intersection.

The original Fano blocks, K3 boundaries, and smooth center curves lie in bounded Hilbert families. Taking their specified successive relative blowups allows the prescribed intersections. The bounded K3 gluing graph and the [established finite-type gluing and polarization argument](k3-fano-gluing.md#bound-on-the-gluing-graph) then give finitely many smoothing deformation classes.

The new local calculations cover every intersecting pair compatible with nonpositive total center square, including the elliptic–rational case in both orders. Larger intersecting graphs still require a boundary classification or another geometric obstruction. No numerical escape in those remaining cases is asserted here.
