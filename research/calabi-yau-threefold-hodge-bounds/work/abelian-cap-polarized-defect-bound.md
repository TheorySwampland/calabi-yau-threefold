# Abelian cap polarized defect bound

Date: 2026-10-27. Status: completed defect bound for two directly glued caps whose polarized minimal model programs end in del Pezzo Mori fibrations, pending separate mathematical review. The actual polarization supplies bounded blowup weights, which force a uniform bound on the total boundary defect, including the number of elliptic centres. The theorem includes terminal normals with negative square and arbitrary effective centre classes. Internal links and conic Mori outputs are not included.

## Result

Let $A$ be an abelian surface and let $C_-,C_+\subset A$ be elliptic subgroup classes satisfying

$$
C_-^2=C_+^2=0,\qquad C_-\cdot C_+=1.
\tag{1}
$$

Thus the two connected Albanese fibre classes give an actual product decomposition. The [product-cover reduction](rational-abelian-chain-product-cover.md) is the intended geometric source of this normalization.

For each sign $i\in\{-,+\}$, choose the [minimal model program with the actual polarization](rational-abelian-cap-polarized-mmp.md) on a smooth rational-type cap. Suppose both programs end in smooth del Pezzo Mori caps $W_i\to E_i$. The original cap is obtained from $W_i$ by successive blowups of smooth curves $B_{ij}$ in the unchanged abelian boundary. Write

$$
N_i=\mathcal O_A(A\subset W_i),\qquad
d_i=N_i\cdot C_i\in\{1,\ldots,9\}.
\tag{2}
$$

All classes are transported to the same $A$ using the actual boundary identifications. Assume that the two modified caps glue directly, with no internal component, and that normal matching gives

$$
S:=N_-+N_+=\sum_{i,j}[B_{ij}].
\tag{3}
$$

Let an actual ample polarization on the glued pair restrict to the common ample class $H$ on $A$. Its ample pushdowns to the terminal caps have restrictions

$$
H_i^0=t_iN_i+u_iC_i
=H+\sum_j a_{ij}[B_{ij}],
\qquad t_i>0,
\tag{4}
$$

and the chosen polarized program gives

$$
\boxed{0<a_{ij}\le t_i\quad\text{for every }i,j.}
\tag{5}
$$

The [smooth Mori reduction](rational-abelian-cap-mori-reduction.md) gives (2), the form of (4), and ample pushdown. The [absolute nef-threshold construction](rational-abelian-cap-polarized-mmp.md#absolute-nef-threshold) proves (5) for the chosen program. This condition is not inferred for an arbitrary preselected blowdown presentation. No bound on the number of centres is assumed.

Then, putting $r=\#\{(i,j)\}$, one has

$$
\boxed{S^2\le646,\qquad r\le46655,\qquad
\sum_{i,j}(2g(B_{ij})-2)\le646.}
\tag{6}
$$

These deliberately coarse constants are independent of the gluing isomorphism, complex multiplication, centre genus, intersection between successive centres, and initial blowup count. Repeated centres are counted with their actual multiplicity in the blowup sequence. The result bounds the blowup contribution to cap topology. It does not by itself bound the topology of the terminal Mori fibrations.

## Isotropic normal decomposition

The [individual-cap normal obstruction](abelian-interface-albanese-constraint.md#endpoint-normal-obstruction) says that $N_i$ is not big. If $N_i^2>0$, one sign would be ample on $A$, and $N_i\cdot C_i=d_i>0$ would select the positive sign. This contradiction proves $N_i^2\le0$. Define

$$
n_i=-\frac{N_i^2}{2d_i}\ge0,
\qquad
Q_i=\frac{N_i+n_iC_i}{d_i}.
\tag{7}
$$

Then

$$
Q_i^2=0,\qquad Q_i\cdot C_i=1,
\qquad N_i=d_iQ_i-n_iC_i.
\tag{8}
$$

The isotropic class $Q_i$ lies in the nef cone: its positive intersection with the nef class $C_i$ selects the positive component of the isotropic cone on an abelian surface. It is rational, but it need not be a primitive integral elliptic class and need not define a product decomposition with $C_i$.

Set

$$
b_i=u_i-t_in_i.
\tag{9}
$$

Equation (4) becomes $H_i^0=t_id_iQ_i+b_iC_i$. Since $H_i^0$ is ample, $b_i>0$, hence $u_i>0$.

## Convex comparison

Every effective curve on an abelian surface is nef. Thus (5) gives an inequality in the nef order,

$$
\sum_j\frac{a_{ij}}{t_i}[B_{ij}]
\le\sum_j[B_{ij}].
\tag{10}
$$

Sum (4), divided by $t_i$, and use (3). With

$$
\tau=\frac1{t_-}+\frac1{t_+},
\qquad
H_0=\frac{(u_-/t_-)C_-+(u_+/t_+)C_+}{\tau},
\tag{11}
$$

one obtains

$$
H-H_0\text{ is nef},\qquad
H_i^0-H\text{ is nef},\qquad
H_i^0-H_0\text{ is nef}.
\tag{12}
$$

Put

$$
x=Q_-\cdot C_+,\qquad y=Q_+\cdot C_-.
\tag{13}
$$

Intersect the two last nef classes in (12) with $Q_-$ and $Q_+$, respectively. After cancelling positive factors, the resulting inequalities are

$$
u_-\ge u_+x+(t_-+t_+)n_-,
\qquad
u_+\ge u_-y+(t_-+t_+)n_+.
\tag{14}
$$

In particular $xy\le1$. Equality is impossible. Indeed, if $xy=1$, both inequalities force $n_-=n_+=0$ and equality throughout. The nef class $H_-^0-H_0$ then has zero intersection with $Q_-$. A nef class with zero intersection with a nonzero nef isotropic class on a surface is proportional to that class. Equation (11) would therefore make

$$
u_-C_--u_+C_+
\tag{15}
$$

proportional to $Q_-$. But its square is $-2u_-u_+<0$, whereas $Q_-^2=0$. Consequently

$$
\boxed{xy<1.}
\tag{16}
$$

This is the crucial use of the actual common polarization and its bounded blowup weights. Normal matching by itself does not imply (16).

## Intersection estimate

Under (1), choose complex product coordinates and normalizations in which divisor classes are represented by Hermitian matrices, the two fibre classes are the coordinate rank-one matrices, and intersection is the polarized determinant. The nef rank-one classes in (8) can be written

$$
Q_-\longleftrightarrow
\begin{pmatrix}1&z\\\bar z&|z|^2\end{pmatrix},
\qquad
Q_+\longleftrightarrow
\begin{pmatrix}|w|^2&w\\\bar w&1\end{pmatrix}.
\tag{17}
$$

The possible algebraic off-diagonal entries may lie in a smaller subspace; the following inequality only uses the Hermitian form and so includes the complex-multiplication case. One has $x=|z|^2$, $y=|w|^2$, and

$$
J:=Q_-\cdot Q_+
=1+|z|^2|w|^2-2\operatorname{Re}(z\bar w)
\le(1+\sqrt{xy})^2<4.
\tag{18}
$$

Moreover $J>0$. If $J=0$, the two nef isotropic classes are proportional, and their normalizations in (8) force $xy=1$, contrary to (16).

Set

$$
M=d_-Q_-+d_+Q_+.
\tag{19}
$$

This class is ample. By (3), (7), and (8), both $S$ and $M-S=n_-C_-+n_+C_+$ are nef. Therefore

$$
0\le S^2\le M^2=2d_-d_+J<648.
\tag{20}
$$

Intersecting $S$ with $Q_-$ and $Q_+$ also gives

$$
n_-\le d_+J<36,
\qquad
n_+\le d_-J<36.
\tag{21}
$$

Thus the terminal negative normal squares are bounded as well: $-N_i^2=2d_in_i<648$.

## Integral degree and centre count

The intersection form of an abelian surface is even. Hence $N_i^2/2\in\mathbf Z$, and (7) gives $n_i\in d_i^{-1}\mathbf Z$. Put

$$
\ell=\operatorname{lcm}(d_-,d_+)\le72,
\qquad H_*=\ell M.
\tag{22}
$$

Since $d_iQ_i=N_i+n_iC_i$, the ample class $H_*$ is integral. Consequently every actual centre has positive integral degree against it. Using $M-S$ nef,

$$
r\le\sum_{i,j}H_*\cdot B_{ij}
=H_*\cdot S
\le\ell M^2<46656.
\tag{23}
$$

The centre-count assertion in (6) follows. Since all pairwise intersections of centre classes are nonnegative,

$$
\sum_{i,j}B_{ij}^2\le S^2.
\tag{24}
$$

Adjunction on $A$ gives $B_{ij}^2=2g(B_{ij})-2$. Both sides of (20) involving integral classes are even integers, so $S^2\le646$, proving the remaining assertions of (6).

The integral ample majorant is necessary for the count. A square bound alone would leave arbitrarily many square-zero elliptic centres uncontrolled.

## Topological consequence

The [terminal boundedness theorem](del-pezzo-abelian-cap-terminal-bound.md) applies to $n_i<36$. It gives a bounded family of terminal caps and the explicit estimate $b_3(W_i)\le45934856354$ for each one. The ordinary smooth-curve blowup formula, together with (6), therefore gives $b_2(V_-)+b_2(V_+)\le46659$ and $b_3(V_-)+b_3(V_+)\le91869806664$ for the two original caps. These are uniform cap-topology bounds for this branch. Passing to a smoothing uses the degeneration argument separately.

## Product-cone rigidity

There is also a simpler statement that requires no normal matching. Suppose $A$ has two genuine product decompositions into elliptic subgroup classes $(E_1,E_2)$ and $(F_1,F_2)$, with

$$
E_1\cdot E_2=F_1\cdot F_2=1.
\tag{25}
$$

If an ample class is a positive combination of each pair, then the unordered decompositions coincide. To prove this, write $H=aE_1+bE_2=cF_1+dF_2$, with all four coefficients positive, and set $D_{ij}=E_i\cdot F_j\in\mathbf Z_{\ge0}$. Squaring gives $ab=cd$, while intersecting with $E_1,E_2$ gives

$$
ab=(cD_{21}+dD_{22})(cD_{11}+dD_{12})
\ge cd(D_{21}D_{12}+D_{22}D_{11}).
\tag{26}
$$

All four $D_{ij}$ cannot be positive. A zero intersection identifies one elliptic subgroup in the two pairs. If, for example, $E_1=F_1$, intersecting the common polarization with this class gives $b=d$, hence $F_2=E_2+qE_1$ numerically. Squaring forces $q=0$. Numerical equality of elliptic subgroup classes identifies the same subgroup, up to the translations irrelevant here.

This result includes arbitrary product isomorphisms and complex multiplication. Genuine product decompositions are essential: the rational classes $Q_i$ in the main theorem need not satisfy that stronger integrality condition. Nonuniqueness of product decompositions without a common positive class is discussed in [Ma, *Decompositions of an Abelian surface and quadratic forms*](https://aif.centre-mersenne.org/articles/10.5802/aif.2627/).

## Fibre-square limitation

The weight control cannot be replaced by positive square on the rational fibre. The following exact numerical family records the failure without asserting geometric realizability.

Take $A=E\times E$ with $E$ without complex multiplication. In the symmetric matrix convention, set

$$
C_-=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
C_+=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
Q_-=\begin{pmatrix}1&m\\m&m^2\end{pmatrix},\quad
Q_+=\begin{pmatrix}m^2&-m\\-m&1\end{pmatrix}.
\tag{27}
$$

Let $(s,m)$ run through the positive Pell solutions $s^2-18m^2=1$, starting with $(17,4)$, and write $M=m^2+1$. The integral positive definite centre budgets

$$
D_-=\begin{pmatrix}2&s\\s&9M-2\end{pmatrix},
\qquad
D_+=\begin{pmatrix}9M-2&-s\\-s&2\end{pmatrix}
\tag{28}
$$

satisfy $\det D_-=\det D_+=13$ and $D_-+D_+=9(Q_-+Q_+)$. Put

$$
t=\frac ms,\qquad h=1-2t>0,
\qquad b=1-m^2+t(9M-4).
\tag{29}
$$

Then $b>0$ and the formal compatible restrictions are

$$
Q_-+bC_--tD_-
=Q_++bC_+-tD_+=hI.
\tag{30}
$$

Both pre-blowup restrictions and the common class are ample on $A$. On a plane fibre, the pre-blowup class with boundary degree one is $\frac13$ times a line. Two point blowups with coefficient $t$ have square

$$
\frac19-2t^2=\frac1{9s^2}>0.
\tag{31}
$$

Nevertheless the proper transform of a line through the two points has degree $\frac13-2t<0$. This also applies when the two points are infinitely near, using the corresponding effective line class. Thus the proposed classes are not ample on the cap.

In fact no compatible polarization can work if the two centre budgets in (28) each occur with one common weight. For arbitrary pre-blowup fibre degrees $a,c>0$ and weights $t_-,t_+>0$, the off-diagonal compatibility equation is $m(a+c)=s(t_-+t_+)$. The two effective-line inequalities would give $t_-<a/6$ and $t_+<c/6$, hence $m/s<1/6$, contrary to the Pell equation. This is an obstruction for the whole family of such candidate polarizations, not only (30).

## Scope

The main theorem treats arbitrary smooth centre classes and their true positive polarization weights. Its proof uses the bound (5) supplied by the polarized program, the del Pezzo terminal form (4), the direct common boundary polarization, and the actual product normalization (1). It does not replace these inputs by fibre-square positivity.

The unresolved extension is to conic Mori outputs and internal abelian links, where terminal invariant classes and polarization transport must be retained. No unconditional bound for the both-rational-endpoint branch follows from this note alone.
