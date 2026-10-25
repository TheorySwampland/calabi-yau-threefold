# Endpoint theta Artinian multiplication obstruction

Date: 2026-10-25. Status: new exact Hilbert-function calculation and a strengthened gonality bound, pending separate mathematical review. The calculation also identifies a near-maximal-gonality range where the proposed multiplication-cokernel bound of at most one cannot hold. It does not construct an endpoint curve or a Calabi–Yau threefold in that range.

Subsequent endpoint conclusion: the [Petri quadratic closure](endpoint-theta-petri-quadratic-closure.md) excludes the remaining actual bands by $h^0(2E)\ge119$ and $h^0(2E)\le9$. The [quadratic-hull closure](endpoint-theta-quadratic-hull-closure.md), using the [double-pencil section bound](endpoint-theta-double-pencil-section-bound.md), gives an independent exclusion. Combined with the [final-band reduction](endpoint-theta-final-gonality-band.md) and [full theta-family closure](endpoint-theta-rank-six-closure.md), this closes the established nonfibred minimum-selector endpoint, pending review. The abstract cokernel and socle calculations below do not assert a universal bound on $Q_{\mathrm{mov}}$ or dependence of arbitrary formal normal classes.

## Result

Retain the endpoint notation

$$
K_C=2A,\qquad d=\deg A=3b+6,\qquad
g(C)=d+1,\qquad h^0(A)=b+2,\qquad b\ge242.
\tag{1}
$$

Let $E$ be a gonality pencil of degree $k$, let $F$ be the fixed divisor of $|A-E|$, and put

$$
f=\deg F,\qquad P=E+F,\qquad M=A-P,\qquad
n=h^0(M),\qquad \varepsilon=2n+k-2(b+2).
\tag{2}
$$

The [extra-net exclusion](endpoint-theta-extra-net-double-cover-exclusion.md#result), using the [almost-minimal residual bound](endpoint-theta-almost-minimal-residual-bound.md#result), gives $h^0(P)=2$ for every gonality pencil. The accepted [residual-series theorem](endpoint-theta-residual-birationality.md#result) makes $M$ basepoint-free and birational, and gives $k+f+\varepsilon\le b+6$. The [residual Castelnuovo refinement](endpoint-theta-residual-castelnuovo-refinement.md#result) improves its remaining bound to $f+\varepsilon\le2$. Write

$$
m=\deg M=3b+6-k-f,\qquad
s=m-2b=b+6-k-f.
\tag{3}
$$

For the map in the [boundary multiplication criterion](endpoint-theta-boundary-multiplication-defect.md#a-fixed-divisor-without-extra-pencil-sections), set

$$
\mu_F:H^0(M)\otimes H^0(K_C-P)
\longrightarrow H^0(K_C+M-P),\qquad
\kappa=\dim\operatorname{coker}\mu_F.
\tag{4}
$$

Then

$$
\boxed{\max\{0,b-2-(n-2)s\}\le\kappa\le b-n.}
\tag{5}
$$

The upper bound is proved in the [Koszul multiplication bound](endpoint-theta-multiplication-koszul-bound.md). The new lower bound follows from the exact Artinian Hilbert vector

$$
\boxed{(2,\ b-2,\ s,\ b-2,\ 2).}
\tag{6}
$$

Combining the two bounds with a perfect balanced pairing on the Artinian module yields the strengthened gonality inequality

$$
\boxed{k+f\le b+4.}
\tag{7}
$$

At the remaining numerical boundary $k+f=b+4$, the two-dimensional middle piece has a forced isotropic structure, and the cokernel is exactly

$$
\boxed{\kappa=b-n=\frac{b-f-\varepsilon}{2}\ge120.}
\tag{8}
$$

Thus the sufficient criterion $\kappa\le1$ cannot cover that numerical boundary. This is a limitation of that criterion, not an assertion that the boundary is realized geometrically.

## The complete section module

Consider the graded module over $\operatorname{Sym}H^0(M)$

$$
N=\bigoplus_{j\ge0}N_j,\qquad
N_j=H^0(C,P+jM).
\tag{9}
$$

The multiplication is multiplication of sections on $C$. The degree inequality

$$
\deg(M-P)=d-2(k+f)\ge b-6>0
\tag{10}
$$

shows that $H^0(P-M)=0$, so there are no omitted negative-degree sections. It also shows $H^1(P+jM)=0$ for $j\ge3$, because

$$
K_C-(P+jM)=P+(2-j)M
$$

has negative degree in that range.

Riemann–Roch and $K_C=2(P+M)$ therefore give the complete Hilbert function

$$
\dim N_0=2,\qquad \dim N_1=b+2,\qquad
\dim N_2=m+2,\qquad
\dim N_j=(j-1)m\quad(j\ge3).
\tag{11}
$$

For the third entry, $P+2M=K_C-P$ and $h^1(K_C-P)=h^0(P)=2$ are essential. In particular, replacing that entry by its nonspecial Riemann–Roch value would give the wrong Artinian vector.

## Artinian reduction

Choose two sections $u,v\in H^0(M)$ with no common zero. Such a choice exists because $M$ is basepoint-free: after choosing $u$, choose $v$ nonzero at every point of its finite zero divisor.

Multiplication by $u$ is injective on $N$. Multiplication by $v$ is injective on $N/uN$ as well. Indeed, if $vx=uy$ for sections of the appropriate line bundles, the fact that $v$ is a unit at every zero of $u$ makes $x$ divisible by $u$ there, with the full vanishing multiplicity. Hence $x/u$ is a global section of the preceding graded piece. This is exactly the required injectivity.

Consequently $u,v$ form a regular sequence on $N$. Set

$$
\overline N=N/(u,v)N,\qquad
\overline T=H^0(M)/\langle u,v\rangle,
\qquad \dim\overline T=n-2.
\tag{12}
$$

Taking second differences of (11) gives

$$
\dim\overline N_j=
\begin{cases}
2,&j=0,4,\\
b-2,&j=1,3,\\
m-2b=s,&j=2,\\
0,&j\ge5.
\end{cases}
\tag{13}
$$

This proves (6) directly, without requiring projective normality of the residual image or generation of $N$ in degree zero.

## The balanced pairing

The Artinian module has perfect pairings

$$
\overline N_j\times\overline N_{4-j}\longrightarrow\mathbf C
\tag{14}
$$

compatible with its module action. In particular, for $x\in\overline T$, $a\in\overline N_j$, and $c\in\overline N_{3-j}$, they satisfy

$$
\langle xa,c\rangle=\langle a,xc\rangle.
\tag{15}
$$

Here is a direct construction. The basepoint-free pencil $\langle u,v\rangle$ has the exact Koszul sequence

$$
0\longrightarrow P+(j-2)M
\longrightarrow\bigl(P+(j-1)M\bigr)^{\oplus2}
\longrightarrow P+jM\longrightarrow0.
$$

Its boundary realizes $\overline N_j$ as the kernel of the induced map on $H^1$ from the first term to the second. Since $K_C=2P+2M$, Serre duality identifies the dual of this kernel with

$$
\operatorname{coker}\!\left[
H^0(P+(3-j)M)^{\oplus2}
\longrightarrow H^0(P+(4-j)M)\right]
=\overline N_{4-j}.
$$

This proves perfection of (14). The Koszul boundary commutes with multiplication by any section of $M$, and the Serre pairing is compatible with that multiplication. These two compatibilities prove (15). The pairing can equivalently be written, up to a common nonzero scalar, as the sum of residues along $(u)_0$ of $ac/(uv)$; the identity $K_C=2P+2M$ makes this a meromorphic canonical form. In particular the pairing on $\overline N_2$ is symmetric. Thus symmetry of the Hilbert vector is accompanied by an actual balanced duality, not merely a numerical resemblance.

## The degree-three generator

By $K_C-P=P+2M$ and $K_C+M-P=P+3M$, the map (4) is the multiplication $H^0(M)\otimes N_2\to N_3$. Thus its cokernel measures the generators of $N$ in degree three.

Passing to the quotient (12) preserves this cokernel:

$$
\operatorname{coker}\mu_F
\simeq
\overline N_3\big/\bigl(\overline T\,\overline N_2\bigr).
\tag{16}
$$

Indeed, the subspace $uN_2+vN_2$ already lies in the image of the original multiplication map. Quotienting the source by $\langle u,v\rangle$ and quotienting $N_2$ by $uN_1+vN_1$ does not change its induced image in $\overline N_3$.

By (13), the target of the reduced multiplication has dimension $b-2$, and its source has dimension $(n-2)s$. Hence

$$
\kappa\ge b-2-(n-2)s.
\tag{17}
$$

Nonnegativity gives the lower half of (5).

## Gonality consequence

The upper half of (5) gives

$$
b-2-(n-2)s\le b-n,
\qquad n-2\le(n-2)s.
\tag{18}
$$

The accepted residual dimension bound has $n>2$, so $s\ge1$. The value $s=1$ is also impossible, as follows.

Suppose $\overline N_2=\mathbf C e$. The lower and upper bounds in (5) then give $\kappa=b-n$. By (16), the multiplication map

$$
\beta:\overline T\longrightarrow\overline N_3,
\qquad x\longmapsto xe
\tag{19}
$$

has image dimension $(b-2)-(b-n)=n-2=\dim\overline T$. Hence $\beta$ is injective. This dimension is at least two.

For any $a\in\overline N_1$, write $xa=c_x(a)e$. Commutativity of the module action gives

$$
c_y(a)\beta(x)=x(ya)=y(xa)=c_x(a)\beta(y).
\tag{20}
$$

Choose $x,y$ with independent images under $\beta$. Equation (20) forces $c_x(a)=c_y(a)=0$. Comparing the same nonzero $x$ with an arbitrary $z\in\overline T$ then forces $c_z(a)=0$. Thus $\overline T\,\overline N_1=0$.

But the balanced pairing gives, for every $a\in\overline N_1$,

$$
\langle a,\beta(x)\rangle
=\langle a,xe\rangle
=\langle xa,e\rangle=0.
\tag{21}
$$

Perfection of $\overline N_1\times\overline N_3$ forces $\beta(x)=0$ for every $x$, contradicting injectivity. Therefore $s\ge2$, proving (7). Compared with $k+f+\varepsilon\le b+6$, the improvement is by two when $\varepsilon=0$ and by one when $\varepsilon=1$; the Castelnuovo refinement already gives $\varepsilon\le2$.

## The two-dimensional middle piece

Suppose now that $s=2$. Put $V_1=\overline N_1$, $S=\overline N_2$, and $U=\overline T$. Let $B$ be the perfect symmetric pairing on the two-dimensional space $S$. Multiplication gives maps

$$
A_x:V_1\longrightarrow S\quad(x\in U),\qquad
\beta:U\otimes S\longrightarrow\overline N_3=V_1^*.
\tag{22}
$$

By balance, $\beta(x,-)$ is the adjoint of $A_x$. Moreover, associativity and balance give the identity

$$
B(A_xv,A_yw)=B(A_yv,A_xw)
\qquad(x,y\in U,\ v,w\in V_1).
\tag{23}
$$

The upper bound in (5) implies $\operatorname{rank}\beta\ge n-2=\dim U\ge3$.

No $A_x$ can have rank two. If it did, take $v\in\ker A_x$ in (23). Since $A_x$ is surjective and $B$ is nondegenerate, this gives $A_yv=0$ for every $y$. All adjoint images would then lie in the two-dimensional annihilator of $\ker A_x$, contradicting $\operatorname{rank}\beta\ge3$.

Thus the linear space of maps $\{A_x:x\in U\}$ consists of maps of rank at most one. Such a space has either a common image line or a common kernel hyperplane. To see this directly, write its nonzero maps as rank-one tensors. Two such tensors can have a sum of rank at most one only when their image vectors or their row functionals are proportional. If two image lines differ, comparison with any third tensor forces all row functionals to be proportional. Otherwise all images lie in one line. A common kernel hyperplane would give $\operatorname{rank}\beta\le1$, which is impossible here.

There is therefore a line $L=\mathbf C\ell\subset S$ such that $A_x=\ell\otimes\alpha_x$ for linear forms $\alpha_x\in V_1^*$. The line is isotropic for $B$. Otherwise (23) would force all $\alpha_x$ to be proportional, again giving $\operatorname{rank}\beta\le1$. We have proved

$$
U\,\overline N_1=L,\qquad B(L,L)=0,\qquad
\beta(x,e)=B(\ell,e)\alpha_x.
\tag{24}
$$

The last formula makes $\operatorname{rank}\beta=\dim\langle\alpha_x:x\in U\rangle\le\dim U=n-2$. The reverse inequality was already proved, so equality holds. Equation (16) now gives

$$
\kappa=(b-2)-(n-2)=b-n.
\tag{25}
$$

Since $s=2$ means $k+f=b+4$, substitution of (2) proves (8). Its lower bound uses $b\ge242$ and $f+\varepsilon\le2$.

This also identifies the middle generator and socle: $L$ is the one-dimensional degree-two socle, $\overline N_2/(U\overline N_1)$ has dimension one, and the induced map $U\otimes(S/L)\to\overline N_3$ is injective. These conclusions do not give a dependence relation between the two normal classes of the actual threefold.

The exact formula in the [Koszul multiplication bound](endpoint-theta-multiplication-koszul-bound.md) additionally makes its connecting map $\partial_Z$ zero for every admissible point set $Z$ in this boundary case. No contradiction with that vanishing is established here.

## Scope

The identity $h^0(E+F)=2$ now holds for every gonality pencil by the [extra-net exclusion](endpoint-theta-extra-net-double-cover-exclusion.md#result) and its [almost-minimal residual input](endpoint-theta-almost-minimal-residual-bound.md#result). Consequently the gonality bound (7) and all the Artinian conclusions here apply unconditionally within the established endpoint; no extra-section alternative remains outside their scope.

The [conditional Hodge-closure corollary](endpoint-theta-boundary-multiplication-defect.md#conditional-hodge-closure) remains valid: when $h^0(E+F)=2$ and $\kappa\le1$, the entire theta family has rank at most six and the accepted full-family closure applies. The present calculation excludes the two largest values of $k+f$ permitted when $\varepsilon=0$, proves the additional gonality restriction (7), and identifies the remaining obstruction (8) to that sufficient condition.

The exact cokernel in (8) does not assert the existence of a rank-eight member. A large cokernel permits the two normal classes to be independent but does not force their independence. The [normal-Gaussian factorization](endpoint-theta-normal-gaussian-factorization.md) isolates the weaker target: rank at most one on the restriction involving the actual two normal classes. That rank bound remains unresolved, including at the boundary (8). No unconditional volume or Hodge bound is obtained here.
