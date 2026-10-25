# Cartier Francia cycle and cover character

Date: 2026-10-25. Status: new geometric restrictions, pending separate mathematical review. Every degree-two Francia cycle on the actual invariant cover section descends as a nef Cartier cycle. If that cycle is the complete base scheme near its support, its normal bundle has order two, including when the cycle is reducible or nonreduced. A separate ADE calculation sharpens the ramification bound over a source elliptic base curve to two. These statements do not remove the higher-neighbourhood obstruction to a pencil.

## Setting and result

Use the actual even-scroll cover of [the source base-curve calculation](source-base-curve-cover-ramification.md). Write

$$
U=X^{\dagger},\quad L=H^{\dagger},\quad L^3=2V,\quad V\ge730.
$$

For a general invariant section, let $D\in|L|$ be its normal Du Val divisor and let $\rho:S\to D$ be the minimal resolution. The [quartic fixed-cycle theorem](even-cover-quartic-fixed-cycle.md) gives

$$
K=K_S=\rho^*(L|_D),\quad W=K^2=2V\ge1460,
\quad q(S)=0.
\tag{1}
$$

Let $Z$ denote the full fixed divisor of $|K|$. Suppose an actual subcycle $0<A\le Z$ has

$$
KA=2,\qquad A^2=0,\qquad p_a(A)=2.
\tag{2}
$$

Then $A$ is nef, primitive and numerically one-connected. It is orthogonal to every resolution curve. There is an effective Cartier divisor $\bar A$ on the actual surface $D$ such that

$$
A=\rho^*\bar A.
\tag{3}
$$

Put $N=\mathcal O_A(A)$. It has degree zero on every irreducible component, and $H^0(A,N)=0$. If the complete base ideal of $|L|$ equals $I_{\bar A/U}$ on a neighbourhood of the entire support of $\bar A$, then

$$
\boxed{N^{\otimes2}\simeq\mathcal O_A,
\qquad N\not\simeq\mathcal O_A.}
\tag{4}
$$

No reducedness or smoothness assumption on $A$ is made in this statement. The clean-base hypothesis is a scheme-theoretic equality; generic equality along the positive-degree components is insufficient.

## Nefness and numerical connectivity

For any two divisor classes $B,C$, Hodge index applied to their projections orthogonal to $K$ gives

$$
\left|BC-\frac{KB\,KC}{W}\right|^2
\le
\left(\frac{(KB)^2}{W}-B^2\right)
\left(\frac{(KC)^2}{W}-C^2\right).
\tag{5}
$$

Every $K$-null prime curve $R$ is a smooth rational $(-2)$-curve. Equations (2) and (5) imply

$$
|AR|^2\le\frac8W<1,
\qquad AR=0.
\tag{6}
$$

Next let $\Gamma$ be a positive-degree prime component of $A$ and put $e=K\Gamma\in\{1,2\}$. Adjunction gives $\Gamma^2\ge-e-2$. Hence

$$
|A\Gamma|
\le\frac{2e+2\sqrt{e^2+W(e+2)}}{W}<1,
\qquad A\Gamma=0.
\tag{7}
$$

All components of $A$ are therefore orthogonal to $A$. A prime curve outside its support has nonnegative intersection with the effective divisor $A$. This proves nefness.

For any decomposition $A=B+C$ into nonzero effective cycles, $AB=AC=0$ and $B^2=C^2=-BC$. The intersection form on $A^\perp$ is negative semidefinite, with its only numerical null direction spanned by $A$. If $B^2=0$, then $B$ and $C$ are numerically proportional to $A$. Their positive integral canonical degrees sum to two, so both have degree one. This contradicts the adjunction parity $B^2+KB\in2\mathbf Z$. Thus

$$
BC=-B^2\ge1.
\tag{8}
$$

This proves one-connectedness, in particular connected support and $h^0(\mathcal O_A)=1$. The coefficient gcd is one: a possible common divisor would be two, and $A=2B$ would again give $B^2=0$, $KB=1$, contradicting parity. The cycle is consequently primitive.

## Cartier descent through the actual Du Val surface

By (6), both $\mathcal O_S(A)$ and its inverse are numerically trivial over $\rho$. For a resolution of a rational surface singularity, a relatively nef line bundle is relatively generated and has vanishing first direct image. This is [Nakayama, Theorem 3.1, printed pp. 320–321](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms140301.pdf#page=28).

Here relative generation and degree zero on the connected exceptional tree give a local section nonvanishing on that entire tree. After shrinking downstairs, it trivializes the line bundle over the inverse image. Thus $\mathcal O_S(A)$ descends to a line bundle on $D$. Its defining section descends as well, proving (3) with $\bar A$ effective and Cartier. This is integral Cartier descent, not only numerical or rational Cartier descent.

Applying the same relative vanishing to $-A$ and pushing forward the divisor sequence gives

$$
\rho_*\mathcal O_A=\mathcal O_{\bar A},\qquad
R^1\rho_*\mathcal O_A=0.
\tag{9}
$$

In particular $p_a(\bar A)=2$ and $h^0(\mathcal O_{\bar A})=1$. Adjunction and crepancy identify the pullbacks of $\omega_{\bar A}$ and $\mathcal O_{\bar A}(\bar A)$ with $\omega_A$ and $N$, respectively.

Since $A$ is a subcycle of the fixed divisor of the complete canonical system, $h^0(S,\mathcal O_S(A))=1$. The sequence

$$
0\longrightarrow\mathcal O_S\longrightarrow\mathcal O_S(A)
\longrightarrow N\longrightarrow0
$$

and $q(S)=0$ then give $H^0(A,N)=0$. In particular, the normal bundle is nontrivial before any clean-base assumption.

## Clean generation on the whole cycle

The Cartier divisor $\bar A\subset D\subset U$ is a local complete intersection of codimension two, even at a singular point of $D$. Under the clean-base hypothesis, first-order sections globally generate the rank-two bundle

$$
E=(I_{\bar A/U}/I_{\bar A/U}^2)\otimes L|_{\bar A}.
$$

The equation of $D$ gives a subbundle $\mathcal O_{\bar A}\subset E$. Pullback to $A$ gives an exact sequence

$$
0\longrightarrow\mathcal O_A\longrightarrow\rho^*E
\longrightarrow B\longrightarrow0,
\qquad
B=\omega_A\otimes N^{-2}.
\tag{10}
$$

Indeed, the conormal quotient is $\mathcal O_{\bar A}(L-\bar A)$, and adjunction writes this as $\omega_{\bar A}\otimes\mathcal O_{\bar A}(-2\bar A)$. Thus $B$ is globally generated and has total degree two. A globally generated line bundle with only one section is trivial, so $h^0(B)\ge2$.

Riemann–Roch and duality for the Gorenstein curve $A$ now give

$$
h^0(A,B)=1+h^0(A,N^2).
\tag{11}
$$

The line bundle $N^2$ is numerically trivial on the one-connected cycle. Such a line bundle has a nonzero section only when it is trivial; this statement includes nonreduced cycles. See [Konno, the opening of Section 2, printed p. 472](https://www.jstage.jst.go.jp/article/jmath/62/2/62_2_467/_pdf/-char/en#page=6). Equations (11) and $h^0(B)\ge2$ prove $N^2\simeq\mathcal O_A$. The preceding fixedness argument proves $N\ne\mathcal O_A$, giving (4).

By (9) and the projection formula, the same order-two statement holds for $\mathcal O_{\bar A}(\bar A)$. It is therefore a statement about the actual Cartier cycle, not only its resolution.

This does not prove that $|2A|$ moves. The relevant sequence has a connecting map

$$
H^0(A,N^2)\longrightarrow H^1(S,\mathcal O_S(A)),
\tag{12}
$$

and both spaces are one-dimensional. The target dimension follows from surface Riemann–Roch, $h^0(A)=1$, and $h^0(K-A)=p_g(S)$. No vanishing of (12) is asserted. Likewise, if the involution sends $A$ to another degree-two Francia cycle, (5) gives $A\cdot\iota A=0$ and $A\equiv\iota A$, but numerical equivalence does not establish linear equivalence.

## Sharp contact for a source curve of square minus one

Return to the source $X$, its even exceptional divisor $E_X=2D_X$, and a general normal Du Val section. Let $\Sigma$ be the minimal resolution of that source section. Suppose a positive-degree source base curve has strict transform $C\subset\Sigma$ with

$$
e=K_\Sigma C\le3,\qquad C^2=-1.
\tag{13}
$$

The [ADE contact calculation](source-base-curve-cover-ramification.md#an-ade-contact-inequality) expresses its exceptional contact as a sum of terms $2v^tG e_j$, where $G$ is an inverse ADE Cartan matrix, $j$ is the surviving ruling-fibre node, and $v$ records nonnegative integral intersections with the root curves. The total projection energy satisfies

$$
\sum v^tGv\le1+\frac{e^2}{V}
\le1+\frac9{730}<1.013.
\tag{14}
$$

The minimum inverse-Cartan diagonal is $1/2$. Therefore every nonzero coordinate of $v$ is one, and at most two coordinates occur across all blocks. The only nodes with diagonal at most $1+9/730$ are the following.

| Root type and node | Diagonal | Largest entry in that row |
| --- | --- | --- |
| $A_n$, endpoint | $n/(n+1)$ | $n/(n+1)$ |
| $A_3$, middle | $1$ | $1$ |
| $D_n$, end of the long arm | $1$ | $1$ |
| $D_4$, either remaining end | $1$ | $1$ |

For $A_n$, use $G_{ij}=\min(i,j)(n+1-\max(i,j))/(n+1)$. For $D_n$, the long-chain diagonal is $1,2,\ldots,n-2$ and the two short-end diagonals are $n/4$. The smallest exceptional-type diagonal is $4/3$, attained in $E_6$; $E_7,E_8$ are larger. These formulas give the table.

If there is one contact coordinate, its contribution $2G_{ij}$ is at most two. If there are two, (14) forces them to be in distinct $A_1$ blocks: the next smallest diagonal is $2/3$, and two distinct nodes in a single block have larger energy. Each $A_1$ contributes one. Consequently

$$
E_X\Gamma\le2.
$$

Since $E_X=2D_X$ is twice an integral Cartier divisor,

$$
\boxed{E_X\Gamma\in\{0,2\}.}
\tag{15}
$$

Adjunction in (13) gives $(e,p_a(C))=(1,1)$ or $(3,2)$. Thus the normalization of a degree-two lift has genus at most two in the elliptic case and at most four in the genus-two case. The estimate is independent of the ADE rank and of null-fibre multiplicity.

## The ramified elliptic character

Suppose specifically that $e=1$ and $C$ is smooth elliptic. If the normalization of its double lift has two branch points, then (15) gives $E_X\Gamma=2$ with no even part in the restricted branch divisor. Write

$$
\pi:F\longrightarrow C,\qquad
\mathcal D=\mathcal O_X(D_X)|_C,\quad
\mathcal H=\mathcal O_X(H)|_C,
\qquad \deg\mathcal D=\deg\mathcal H=1.
$$

Here restriction means pullback to the strict transform $C$. The double-cover formula gives $g(F)=2$ and $\omega_F=\pi^*\mathcal D$.

The strict transform of the lifted curve on the cover resolution has canonical degree two and normalization genus two. Hodge index and adjunction force it to be smooth with square zero. Equation (6) then makes it disjoint from every resolution curve, so it is a smooth curve on the actual Cartier section as well. Its normal bundle there is

$$
N_F=\omega_F\otimes(L|_F)^{-1}
=\pi^*(\mathcal D\otimes\mathcal H^{-1}).
\tag{16}
$$

If $\mathcal D\simeq\mathcal H$, then $N_F$ is trivial. Since $q(S)=0$, the divisor sequence gives a free pencil $|F|$ on the resolution. Every resolution curve is vertical, so it descends to the actual Cartier section. Its general fibre has $L$-degree two. The [Cartier-section pencil theorem](canonical-section-pencil-descent.md#the-pencil-lemma-for-a-singular-cartier-section), with $2<\sqrt{2V}-1$, puts the cover and then the source in the accepted fibred Hodge-bounded branch.

In the residual nonfibred branch, therefore,

$$
\eta:=\mathcal D\otimes\mathcal H^{-1}\ne\mathcal O_C.
\tag{17}
$$

The unique odd section restricts to a section of $\mathcal H\otimes\mathcal D^{-1}$ on $C$. This degree-zero line bundle has no section by (17), while invariant sections already vanish on the source base curve. Thus the lifted curve is a complete cover base curve.

If this cover base is clean near $F$, (4) applies and gives $\pi^*\eta^2\simeq\mathcal O_F$. Pullback on $\operatorname{Pic}^0(C)$ is injective for this branched double cover: from $\pi_*\mathcal O_F=\mathcal O_C\oplus\mathcal D^{-1}$, a degree-zero line bundle $M$ satisfies $h^0(F,\pi^*M)=h^0(C,M)$ because $\deg(M\mathcal D^{-1})=-1$. Hence

$$
\boxed{\eta\text{ is a nontrivial line bundle of order two}.}
\tag{18}
$$

When the normalized lift is unramified, it is instead either a connected elliptic double cover or two elliptic components. If the restricted branch divisor has a double zero, its even part must first be removed when computing this unramified character. Formula (18) is asserted only in the two-branch-point case and with the stated clean cover-base hypothesis.

The degree-one Francia cycle, nonclean base structure, the null-root quartic alternative, and the connecting map (12) remain outside these exclusions. No unconditional quartic vanishing, finite-base theorem, or volume bound is claimed here.
