# Moving an apex in the positive collar

Date: 2026-10-12. Status: new positive collar and exterior families with unbounded integral parameters; a uniform fourteen-line obstruction for their marked attachment. This does not cover all positive collar or exterior models.

## Positive apex motion

The following elementary observation preserves actual regular unit-cell models. Suppose a finite integral vertex configuration has a strict integral height on a specified tetrahedral subcomplex. Let \(a\) be one vertex, and let an integral affine function \(\ell\) satisfy

\[
\ell(a)=1,\qquad \ell(v)\le0\quad(v\ne a).
\tag{1}
\]

Assume every tetrahedron containing \(a\) has its other three vertices in \(\ell=0\). Then \(a\) may be moved by any integral vector parallel to that plane. All specified tetrahedral determinants remain unchanged, and raising the height of the moved apex sufficiently gives strict support for every specified tetrahedron again.

For a tetrahedron not containing \(a\), its interpolating affine function is unchanged; increasing the new apex height makes its support inequality at the apex strict. For a tetrahedron containing \(a\), write its new interpolant as

\[
F_\sigma=q_\sigma+T\ell,
\]

where \(q_\sigma\) agrees with the old heights on its three base vertices and is zero at the new apex. At a vertex in \(\ell=0\), the old strict inequality is unchanged. At a vertex with \(\ell<0\), the inequality improves as \(T\) increases. There are only finitely many inequalities. All tetrahedra remain unit simplices, so integral heights give integral interpolants and an integral \(T\) can be chosen. Strict global support also proves that the resulting cells form an embedded regular subcomplex.

This argument gives a finite maximum formula for a sufficient apex height; it requires no assumption that the new apex stays near its old position.

## Collar family

In [flag-bent-collar.md](flag-bent-collar.md), put \(n=L-1\ge1\) and restrict the bend vector to

\[
w=(t,1-t),\qquad t\in\mathbf Z.
\]

All vertices other than \(a_2\) have \(x+y\le1\). Every neighbor of \(a_2=(1,1,0)\) lies in \(x+y=1\). The preceding observation therefore permits

\[
a_2=(s,2-s,d),\qquad s,d\in\mathbf Z,
\tag{2}
\]

while preserving all collar tetrahedra, primitive polarization, positive integral smoothing orders, and a normal toric algebraic local model.

The ten interface vertices of this three-parameter collar are

\[
\begin{aligned}
(a_6,a_7,a_0,a_1,a_2)
&=((0,-2,0),(0,-1,0),(0,0,n),(1,0,0),(s,2-s,d)),\\
(b_{21},b_{22},b_0,b_1,b_2)
&=((2,-1,1),(2,-1,0),(t,1-t,-1),(-1,2,0),(-1,2,1)).
\end{aligned}
\tag{3}
\]

The old retained collar is contained in this family at \(s=1,d=0\). For \(s=2,d=-n\), the path \(a_0,a_1,a_2\) becomes straight and two previously nonzero interface determinants vanish. Thus the new freedom genuinely changes the boundary quotient-ray data.

## Exterior family

The same observation applies twice to [flag-positive-exterior.md](flag-positive-exterior.md). The vertex \(a_0\) is the only vertex in \(x>0\), and the other vertices in every tetrahedron containing it lie in \(x=0\). The vertex \(b_0\) is the only vertex in \(x<-1\), and the other vertices in every tetrahedron containing it lie in \(x=-1\). Their stars have no common tetrahedron. Hence the two apex motions can be performed successively.

For arbitrary integers \(\alpha,\beta,\gamma,\delta\), a positive full exterior has interface coordinates

\[
\begin{aligned}
(a_6,a_7,a_0,a_1,a_2)
&=((-1,-2,0),(0,-1,0),(1,\alpha,\beta),(0,1,0),(-1,2,0)),\\
(b_{21},b_{22},b_0,b_1,b_2)
&=((0,0,19),(-1,0,1),(-2,\gamma,\delta),(-1,0,-1),(0,0,0)).
\end{aligned}
\tag{4}
\]

Thus (3)–(4) vary seven unbounded integer parameters, in addition to \(L\), through actual positive regular local models.

## Marked attachment obstruction

Suppose a proposed algebraic Calabi–Yau smoothing with \(c_2H=12\) retains the two marked toric sector structures (3)–(4), including the labelled primitive quotient rays on both sides of each interface edge. Then the attachment is impossible for every choice of these parameters.

For an interface edge \(e=\{u,v\}\), write

\[
\kappa(e)=\left|\det(v-u,c-u,d-u)\right|,
\tag{5}
\]

where \(c,d\) are the third vertices of its two interface triangles. As in [flag-positive-exterior.md](flag-positive-exterior.md), zero generic charge on the full edge requires the two values (5) to agree. An incompatible value therefore forces at least one unit of generic charge on that coordinate line.

Eleven edges disagree for every parameter choice:

| Interface edge | Collar value | Exterior value |
| --- | --- | --- |
| \(a_6a_7\) | \(3\) | \(19\) |
| \(a_7a_0\) | \(3(2n-1)\) | \(19\) |
| \(a_0a_1\) | \(3\) | \(19\) |
| \(a_1a_2\) | \(3\) | \(19\) |
| \(a_0b_2\) | \(4n-1\) | \(0\) |
| \(a_0b_{21}\) | \(2n+1\) | \(38\) |
| \(a_2b_0\) | \(3\) | \(4\) |
| \(a_6b_0\) | \(9\) | \(4\) |
| \(a_2b_2\) | \(2\) | \(1\) |
| \(a_2b_{21}\) | \(1\) | \(37\) |
| \(a_6b_{21}\) | \(2\) | \(37\) |

At the two end edges of the near \(B\)-path, agreement requires respectively

\[
\begin{aligned}
|3s+4|=4&\quad\Longleftrightarrow\quad s=0,\\
|8-3s|=4&\quad\Longleftrightarrow\quad s=4.
\end{aligned}
\tag{6}
\]

At least one of these two additional edges therefore disagrees.

Two further disjoint pairs each force a mismatch by parity. Their signed determinants, whose absolute values enter (5), are

| Interface edge | Collar determinant | Exterior determinant |
| --- | --- | --- |
| \(a_2b_1\) | \(t+1\) | \(\gamma-2\delta-4\) |
| \(a_6b_{22}\) | \(3(t-2)\) | \(\gamma-2\delta-34\) |
| \(a_2b_{22}\) | \(2-t\) | \(\gamma+2\delta+34\) |
| \(a_6b_1\) | \(-3(t+1)\) | \(\gamma+2\delta+4\) |

In each displayed pair the two exterior determinants have the same parity, while the two collar determinants have opposite parities. Taking absolute values does not change parity. Each pair thus contains at least one additional incompatible edge.

All these edges are distinct. The total is at least

\[
11+1+1+1=14>12.
\tag{7}
\]

The nonnegative charge budget excludes the proposed marked attachment. The result uses no bounds on \(t,s,d,\alpha,\beta,\gamma,\delta\).

## Scope

Apex motion is a genuine positive-model freedom, and it can remove individual mismatches from the previously fixed table. Nevertheless, the full edge table gives the uniform obstruction (7) for this larger pair of families. The hypotheses retain their specified ring and sector structures. Other ring configurations, exterior bends, or changed sector markings remain outside the conclusion.

The parity step here is a restriction of these particular families. It is not an all-model parity obstruction: [flag-binary-interface.md](flag-binary-interface.md) gives compatible binary determinant data on every tetrahedron of the entire flag sphere for every \(L\).

## Calculation record

The tables were obtained by symbolic expansion of (5) using only the ten interface coordinates (3) and (4). The sixteen interface triangles are the joins of either endpoint of one ordered four-edge path with the edges of the other. The proof retains the symbolic parameters; no finite search is used to extrapolate (7).
