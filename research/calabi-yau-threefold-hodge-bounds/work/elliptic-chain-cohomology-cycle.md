# Untwisted cohomology of the surviving elliptic chain

Date: 2026-10-27. Status: direct proof, pending separate mathematical review. The fixed multiplicity of the genus-one component, rather than the number or multiplicities of its null attachments, bounds the untwisted first cohomology. A degree-zero normal character sharpens the bound. The proof retains every nonreduced cycle and does not require a contraction.

## Result

Work on the actual smooth canonical resolution from [the fixed-cycle classification](atomic-fixed-cycle-multiplicity.md). Write its canonical divisor as $K$, and suppose the surviving connected selected block is

$$
E-R_1-\cdots-R_n,
\qquad
p_a(E)=1,\quad E^2=-1,\quad KE=1,
\qquad
R_i\cong\mathbf P^1,\quad R_i^2=-2,\quad KR_i=0.
\tag{1}
$$

All displayed intersections have multiplicity one, and there are no other intersections within the block. The integral curve $E$ is allowed to be singular away from its attachment to the chain. The case $n=0$ is included.

For every effective cycle

$$
D=mE+\sum_{i=1}^n a_iR_i,
\qquad m,a_i\in\mathbf Z_{\ge0},
\tag{2}
$$

one has

$$
\boxed{
\begin{aligned}
m=0&\quad\Longrightarrow\quad H^1(D,\mathcal O_D)=0,\\
m>0&\quad\Longrightarrow\quad
1\le h^1(D,\mathcal O_D)\le\min(m,n+1).
\end{aligned}}
\tag{3}
$$

In particular,

$$
\boxed{h^1(E+N,\mathcal O_{E+N})=1}
\tag{4}
$$

for every effective null cycle $N$ supported on the attached chain, without a bound on its coefficients or on the chain length. An isolated $E$ likewise satisfies $h^1(mE,\mathcal O_{mE})=1$ for every $m>0$.

When $n\ge1$, put $p=E\cap R_1$ and define the actual line bundle

$$
L=\mathcal O_E(-E-R_1)
  =(K|_E)\otimes\mathcal O_E(-p)
  \in\operatorname{Pic}^0(E).
\tag{5}
$$

The second identity follows from adjunction: an integral Gorenstein genus-one curve has trivial dualizing sheaf. The point $p$ is smooth on $E$ because the intersection multiplicity is one. Then (3) sharpens to

$$
\boxed{
h^1(D,\mathcal O_D)
\le
1+\#\{1\le k\le\min(m-1,n):L^{\otimes k}\cong\mathcal O_E\}
\qquad(m>0).
}
\tag{6}
$$

Thus, if $L$ has finite order $r$, the right side is $1+\lfloor\min(m-1,n)/r\rfloor$. If $L$ has infinite order, or finite order greater than $n$, every cycle containing $E$ has first cohomology exactly one, at every multiplicity. No torsion assertion for the actual $L$ is assumed here.

## Numerical input and vanishing

For any effective cycle $A=bE+\sum_i c_iR_i$, set $c_0=b$, $c_{n+1}=0$, and $d_i=c_i-c_{i+1}$ for $0\le i\le n$. The intersection calculation in the fixed-cycle classification gives

$$
A^2=-\sum_{i=0}^n d_i^2,
\qquad
KA=b=\sum_{i=0}^n d_i,
\qquad
p_a(A)=1-\frac12\sum_{i=0}^n d_i(d_i-1)\le1.
\tag{7}
$$

Every nonzero pure null cycle has $p_a(A)\le0$. Indeed, equality $p_a(A)=1$ would require every $d_i$ to be zero or one; their sum $b=0$ would then force $A=0$.

We use the [all-subcurve duality criterion](thick-base-residual-section-comparison.md#a-criterion-retaining-every-thick-subcurve): if an invertible sheaf $F$ on an effective surface cycle $T$ satisfies

$$
\deg(F|_A)>2p_a(A)-2
\qquad\text{for every nonzero subcycle }A\le T,
\tag{8}
$$

then $H^1(T,F)=0$. Its subcycle condition includes nonreduced subcycles.

Consequently, a line bundle of nonnegative degree on every component of a pure null cycle has vanishing first cohomology. In particular $H^1(N,\mathcal O_N)=0$ for every pure null cycle $N$.

## A finite cycle controls every thickness

Set

$$
B_j=E+R_1+\cdots+R_j\quad(0\le j\le n),
\qquad
P_s=\sum_{j=n-s+1}^{n}B_j
   =sE+\sum_{i=1}^n\min(s,n+1-i)R_i
\quad(1\le s\le n+1).
\tag{9}
$$

In particular,

$$
C=P_{n+1}=(n+1)E+nR_1+(n-1)R_2+\cdots+R_n.
\tag{10}
$$

The divisor $C$ has

$$
CE=-1,\qquad CR_i=0,\qquad C^2=-(n+1),\qquad KC=n+1.
\tag{11}
$$

Thus $-C$ has the same intersection degree as $K$ on every cycle supported on the block. For every such effective cycle $A$, criterion (8) and (7) give

$$
H^1(A,\mathcal O_A(-C))=0:
\tag{12}
$$

the degree on a subcycle containing $E$ is positive while its arithmetic genus is at most one, and the degree on a pure null subcycle is zero while its arithmetic genus is at most zero. The exact sequence

$$
0\longrightarrow\mathcal O_A(-C)
\longrightarrow\mathcal O_{C+A}
\longrightarrow\mathcal O_C\longrightarrow0
\tag{13}
$$

therefore yields the stabilization

$$
\boxed{H^1(C+A,\mathcal O_{C+A})\xrightarrow{\ \sim\ }H^1(C,\mathcal O_C)}.
\tag{14}
$$

For an arbitrary cycle $D$, enlarge it coefficientwise to $D\vee C$. Restriction onto $D$ is surjective on $H^1$, since its kernel is supported in dimension one. Hence

$$
h^1(D,\mathcal O_D)\le h^1(C,\mathcal O_C).
\tag{15}
$$

The cycle $C$ is a uniform controlling cycle; it need not be the smallest cycle carrying the limiting cohomology.

There is a sharper controlling cycle when the coefficient of $E$ is known. For $1\le s\le n$, direct intersection gives

$$
P_sR_i=
\begin{cases}
-1,&i=n+1-s,\\
0,&i\ne n+1-s.
\end{cases}
\tag{16}
$$

Thus $-P_s$ has nonnegative degree on every null component. If $m=s\le n$, then $(D\vee P_s)-P_s$ is pure null, and (8), (16), and the analogue of (13) show

$$
h^1(D,\mathcal O_D)\le h^1(P_s,\mathcal O_{P_s}).
\tag{17}
$$

For $m\ge n+1$, use (15). Altogether, with $s=\min(m,n+1)$,

$$
\boxed{h^1(D,\mathcal O_D)\le h^1(P_s,\mathcal O_{P_s})}.
\tag{18}
$$

This is the step that removes arbitrary null multiplicities from the bound.

## The normal character and the connecting map

The reduced curve $P_1=B_n$ is obtained from $E$ by attaching a rational tree. Therefore

$$
h^0(P_1,\mathcal O_{P_1})=h^1(P_1,\mathcal O_{P_1})=1.
\tag{19}
$$

For $1\le k\le n$, use the exact sequence of actual cycle schemes

$$
0\longrightarrow
\mathcal O_{B_{n-k}}(-P_k)
\longrightarrow\mathcal O_{P_{k+1}}
\longrightarrow\mathcal O_{P_k}
\longrightarrow0.
\tag{20}
$$

The first sheaf has degree zero on every component of the reduced curve $B_{n-k}$, and its restriction to $E$ is $L^{\otimes k}$. Removing rational terminal components through the normalization sequence identifies its $H^0$ and $H^1$ with those of $L^{\otimes k}$ on $E$. For any integral Gorenstein genus-one curve, a degree-zero line bundle has a nonzero section exactly when it is trivial. Serre duality therefore gives

$$
h^0(B_{n-k},\mathcal O_{B_{n-k}}(-P_k))
=h^1(B_{n-k},\mathcal O_{B_{n-k}}(-P_k))
=\epsilon_k,
\qquad
\epsilon_k=
\begin{cases}
1,&L^{\otimes k}\cong\mathcal O_E,\\
0,&\text{otherwise}.
\end{cases}
\tag{21}
$$

Let $\delta_k$ be the connecting homomorphism from $H^0(P_k,\mathcal O_{P_k})$ to the layer's $H^1$ in (20). The long exact sequence gives the exact formula

$$
\boxed{
h^1(P_s,\mathcal O_{P_s})
=1+\sum_{k=1}^{s-1}\bigl(\epsilon_k-\operatorname{rank}\delta_k\bigr).
}
\tag{22}
$$

Each rank is between zero and $\epsilon_k$. Constants lift to $P_{k+1}$, so $\delta_k$ annihilates constants. It can act only on nilpotent global functions on $P_k$. Thus $\delta_1=0$, and if $r\le n$ is the first index with $L^{\otimes r}$ trivial, then $\delta_r=0$ as well: all preceding layers have zero $H^0$ and $H^1$, leaving $H^0(P_r,\mathcal O_{P_r})=\mathbf C$.

Equations (18) and (22) prove (3) and (6). The lower bound in (3) follows from the surjection $H^1(D,\mathcal O_D)\to H^1(E,\mathcal O_E)$ whenever $m>0$. This also proves the exact multiplicity-one assertion (4).

In particular,

$$
h^1(C,\mathcal O_C)=1
\quad\Longleftrightarrow\quad
L^{\otimes k}\not\cong\mathcal O_E\text{ for every }1\le k\le n.
\tag{23}
$$

If $L$ has order $r\le n<2r$, then $h^1(C,\mathcal O_C)=2$. In general, the maximal value $h^1(C,\mathcal O_C)=n+1$ occurs exactly when $L$ is trivial and every $\delta_k$ is zero. Triviality of $L$ alone has not been shown to eliminate the higher connecting maps.

Every $P_s$ has arithmetic genus one: the $B_j$ have square $-1$ and distinct $B_j$ are mutually orthogonal, so $P_s^2=-s$ and $KP_s=s$. Consequently $h^0(P_s,\mathcal O_{P_s})=h^1(P_s,\mathcal O_{P_s})$. The possible growth in (22) is precisely growth of nilpotent global functions; replacing $P_s$ by its reduced support loses it.

## Singularity interpretation and source boundary

For a contraction with this exceptional block, $C$ is the numerical anticanonical cycle and $B_n,B_{n-1},\ldots,B_0$ is its elliptic sequence when $E$ is smooth. Formal functions and (14) identify the local geometric genus with $h^1(C,\mathcal O_C)$. These interpretations are not needed for the direct proof, which also covers singular $E$.

[Yau, *On Maximally Elliptic Singularities*, Definition 3.3 and Theorem 3.9, pp. 284–291](https://homepages.math.uic.edu/~yau/35%20publications/On%20maximally.pdf#page=16), gives the elliptic-sequence upper bound. His Example 3 on p. 291 is the hypersurface $z^2=y(x^4+y^6)$ with exceptional graph $E(-1)-A_2$ and geometric genus two, although the sequence has length three. Thus Gorensteinness alone does not force maximal cohomology for the graph here. The rational-homology-sphere hypothesis in [Nagy–Némethi, arXiv:1901.06224](https://arxiv.org/pdf/1901.06224) excludes a smooth elliptic exceptional component, so results requiring that hypothesis cannot be applied directly to this block.

If such a contraction is Gorenstein, its canonical generator pulls back with divisor $-C$. Hence $\mathcal O_E(K+C)$ is trivial. Adjunction and (5) give the necessary condition

$$
\mathcal O_E(K+C)=L^{\otimes(-n)}\cong\mathcal O_E.
\tag{24}
$$

This conditional torsion statement neither proves that the actual contraction is Gorenstein nor removes the higher connecting maps. An algebraic contraction in the global source is not constructed here.

## Consequence for the actual fixed scheme

Let $D$ be the portion of the actual fixed cycle supported on one surviving selected block, and let $m$ be its coefficient at $E$. Then (3) bounds its full untwisted first cohomology by $m$, independently of the null rank. In the coefficient-one branch, the block contributes exactly one at every allowed null thickness. This removes the possible growth with chain length from this particular cohomological term.

For higher fixed multiplicity, a bound on $m$, a restriction on the order of the actual character $L$, or control of the connecting maps is still required for a uniform estimate. The componentwise statement also does not by itself control gluing to other positive fixed components. No bound on the number of such blocks, the total canonical moving defect, or the unrestricted Hodge sum is claimed.
