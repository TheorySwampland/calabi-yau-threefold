# Purely nonsymplectic quotient residual

Date: 2026-10-14. Status: new deduction and exact finite enumeration, pending independent review. The prime-order terminal quotient result is known; the composite-order reduction and its application to the completed uniruled-quotient bound are derived below. The tables give necessary data, not an existence classification.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold. Let $G\subset\operatorname{Aut}(X)$ be nontrivial and finite, and suppose its character on $H^0(X,K_X)$ is faithful. Then $G$ is cyclic; write $G=\langle g\rangle$ and $n=|G|$. This is the purely nonsymplectic hypothesis.

Exactly one of the following alternatives applies.

* The quotient $X/G$ is uniruled. The completed [uniruled-quotient theorem](rationally-connected-quotient-bound.md) gives a uniform Hodge bound for all such $X$, independently of $n$. Its finite-fundamental-group rank-one subclass has bounded primitive ample cube and second-Chern pairing.
* The quotient is not uniruled. Every nonidentity element has a nonempty finite fixed locus, the quotient has only isolated terminal cyclic quotient singularities, and
  \[
  n\in\{2,3,4,5,6,8,10,12\}.
  \tag{1}
  \]
  Its stabilizer-order multiset is the corresponding row of the table below.

In particular, purely nonsymplectic actions of every order outside (1), including every prime order at least seven, belong to the already Hodge-bounded uniruled class. This does not assert that such an action exists on every threefold.

In the table, $r^b$ means $b$ quotient singularities with stabilizer order $r$. The column $N_n$ counts fixed points of a generator upstairs. Put
\[
h=h^{2,1}(X),\qquad h_G=\dim H^{2,1}(X)^G.
\]
The last column assumes $\rho(X)=1$.

| $n$ | Necessary stabilizer multiset | $N_n$ | $C_n$ | Rank-one relation |
| --- | --- | ---: | ---: | --- |
| $2$ | $2^{16}$ | $16$ | $16$ | $h=2h_G+5$ |
| $3$ | $3^9$ | $9$ | $18$ | $h=3h_G+4$ |
| $4$ | $2^6,4^4$ | $4$ | $24$ | $h=4h_G+5$ |
| $5$ | $5^5$ | $5$ | $20$ | $h=5h_G+1$ |
| $6$ | $2^5,3^4,6$ | $1$ | $36$ | $h=6h_G+7$ |
| $8$ | $2^3,4,8^2$ | $2$ | $32$ | $h=8h_G+1$ |
| $10$ | $2^3,5^2,10$ | $1$ | $40$ | $h=10h_G+1$ |
| $12$ | $2^2,3^2,4,12$ | $1$ | $48$ | $h=12h_G+1$ |

The general Hodge relation, without a Picard-rank assumption, is
\[
h^{2,1}(X)
=\rho(X)-n\bigl(1+\dim H^{1,1}(X)^G-h_G\bigr)+\frac{C_n}{2}.
\tag{2}
\]
It leaves $h_G$ uncontrolled. Neither the finite basket list nor the order bound gives Hodge boundedness for this residual class.

## From nonuniruledness to terminal points

A finite subgroup of $\mathbf C^*$ is cyclic, proving the first assertion about $G$. Choose $\zeta$ so that
\[
g^*\Omega=\zeta\Omega,\qquad \operatorname{ord}(\zeta)=n.
\]
The representation on $H^3(X,\mathcal O_X)$ has character $\zeta^{-1}$. Thus the holomorphic Lefschetz number of $g^k$ is
\[
L(g^k,\mathcal O_X)=1-\zeta^{-k}\ne0
\qquad(0<k<n).
\tag{3}
\]
The fixed-point theorem therefore implies that every nonidentity element has a fixed point. No simple-connectedness hypothesis is used.

Suppose now that $Y=X/G$ is not uniruled. [Kollár–Larsen, Theorem 2](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf#page=1) says that every stabilizer representation satisfies the Reid–Tai condition. Its Theorem 10 equivalently gives the absence of divisorial ramification and canonical quotient singularities.

For a nonidentity stabilizer element, the determinant of the tangent action is its nontrivial volume character. Its age is therefore not an integer. The Reid–Tai lower bound consequently improves to
\[
\operatorname{age}(g^k)>1.
\tag{4}
\]
If its fixed locus had positive dimension, the sum of the ages of $g^k$ and $g^{-k}$ would be the number of nontrivial tangent eigenvalues, at most two. This contradicts (4). Thus all these fixed loci are finite, and every nonidentity tangent eigenvalue condition is nondegenerate. The strict age criterion makes $Y$ terminal.

For a cyclic stabilizer of order $r$, choose its generator whose volume character is $\xi$, a primitive $r$th root. The three-dimensional terminal cyclic quotient classification gives tangent eigenvalues
\[
(\xi,\xi^a,\xi^{-a}),\qquad \gcd(a,r)=1.
\tag{5}
\]
One can use the equivalent determinant-eigenvalue criterion in [Favale, Theorem 1.2](https://arxiv.org/pdf/1306.3555#page=3): one eigenvalue is the determinant, and the other two multiply to one. They must be primitive, since a nonidentity power with eigenvalue one would have a positive-dimensional fixed locus. This proves (5) with the chosen volume character, rather than after an unspecified change of generator.

Favale's Lemma 1.1 and Theorem 1.5 supply the known fixed-point and prime-order statements. The composite-order calculation below uses the same holomorphic fixed-point formula but averages over the entire group.

## Exact stabilizer charge

Let $r_1,\ldots,r_t$ be the stabilizer orders at the singular points of $Y$. Averaging (3), including the identity whose Lefschetz number is $\chi(\mathcal O_X)=0$, gives
\[
\frac1n\sum_{k=0}^{n-1}L(g^k,\mathcal O_X)=1.
\tag{6}
\]

A quotient point with stabilizer order $r$ lifts to $n/r$ points. Its total contribution to the left side of (6) is
\[
\frac1r\sum_{j=1}^{r-1}
\frac1{(1-\xi^j)(1-\xi^{aj})(1-\xi^{-aj})}.
\tag{7}
\]
Pair $j$ with $r-j$. The identity
\[
\frac1{1-z}+\frac1{1-z^{-1}}=1
\]
shows that the sum before the factor $1/r$ is
\[
\frac12\sum_{j=1}^{r-1}
\frac1{(1-\xi^{aj})(1-\xi^{-aj})}
=\frac{r^2-1}{24}.
\tag{8}
\]
This remains valid for the self-paired term when $r$ is even.

For an elementary verification of the last equality, set
\[
P(t)=1+t+\cdots+t^{r-1}
=\prod_{j=1}^{r-1}(t-\xi^j).
\]
Its first two logarithmic derivatives at $t=1$ give
\[
\sum_{j=1}^{r-1}\frac1{1-\xi^j}=\frac{r-1}{2},
\qquad
\sum_{j=1}^{r-1}\frac1{(1-\xi^j)^2}
=\frac{(r-1)(5-r)}{12}.
\]
Subtract the second identity from the first and use
\[
\frac1{(1-z)(1-z^{-1})}
=\frac1{1-z}-\frac1{(1-z)^2}.
\]
Multiplication by the unit $a$ permutes the roots. This proves (8).

Equations (6)–(8) give the exact charge identity
\[
\boxed{\sum_{i=1}^t\left(r_i-\frac1{r_i}\right)=24.}
\tag{9}
\]
This is also the terminal threefold Riemann–Roch basket identity in this setting, but no additional Riemann–Roch input is needed here.

Every summand is at least $3/2$, so $t\le16$. Each $r_i\le24$, since $25-1/25>24$. Moreover
\[
r_i\mid n
\quad\hbox{for every }i,\qquad
r_i=n\quad\hbox{for at least one }i.
\tag{10}
\]
The second assertion follows from the nonempty fixed locus of the generator in (3). In particular the group order is the largest local stabilizer order, a stronger assertion here than a mere least-common-multiple relation.

## Exhaustive arithmetic reduction

The retained [exact enumeration](pure-quotient-basket.py) checks all nonnegative multiplicities of $r=2,\ldots,24$ in (9), using rational arithmetic. The recursion is exhaustive: for each $r$ its multiplicity ranges from zero through the integer part of the remaining charge divided by $r-1/r$. Its pruning conditions omit no positive solution.

There are exactly eleven multisets satisfying (9). Eight are the rows of the main table. The other three are
\[
\{3^4,4^2,6\},\qquad
\{2,4^6\},\qquad
\{2^{11},4^2\}.
\tag{11}
\]
The first cannot satisfy (10): its largest order is six, which is not divisible by four.

For either remaining multiset, (10) forces $n=4$. The involution $g^2$ acts with eigenvalues $(-1,-1,-1)$ at all its fixed points. Each local contribution to its holomorphic Lefschetz number is $1/8$, and the global number is two. Thus it has exactly sixteen fixed points. A quotient singularity of stabilizer order $r$ divisible by two contributes $4/r$ fixed points upstairs. The second and third multisets in (11) would give respectively
\[
2+6=8,\qquad 22+2=24,
\]
so both are excluded. This proves the eight necessary baskets and (1).

The script also checks the prime-order subgroup counts $16,9,5$ in every surviving row. It completed exactly, with eleven total charge solutions and three exclusions. Those consistency checks do not prove that every surviving row is geometrically realized.

## Euler and Hodge relation

Define
\[
C_n=n\sum_{i=1}^t\left(1-\frac1{r_i}\right).
\tag{12}
\]
The union of the nontrivial fixed loci upstairs has, over the $i$th quotient singularity, $n/r_i$ points. Each is fixed by exactly $r_i-1$ nonidentity elements. Counting these pairs gives
\[
\sum_{k=1}^{n-1}\#\operatorname{Fix}(g^k)=C_n.
\tag{13}
\]
The values in the main table follow immediately from its baskets.

The topological fixed-point formula or equivariant cell counting gives
\[
e(Y)=\frac{e(X)+C_n}{n}.
\tag{14}
\]
With rational coefficients, the cohomology of a finite quotient is the invariant cohomology of its source. Here this follows from exactness of finite-group invariants and the finite quotient map; equivalently an equivariant triangulation computes it. The action preserves Hodge decomposition. The invariant parts in degree zero and six have dimension one, those in degrees one and five vanish, and those in degree two and four both have dimension $\rho_G=\dim H^{1,1}(X)^G$. Faithfulness of the nontrivial volume character removes $H^{3,0}$ and $H^{0,3}$ from the invariant degree-three cohomology. Hence
\[
e(Y)=2+2\rho_G-2h_G.
\tag{15}
\]
Combine (14)–(15) with $e(X)=2(\rho(X)-h^{2,1}(X))$ to obtain (2). If $\rho(X)=1$, an invariant ample class forces $\rho_G=1$, giving the final table column.

The parameter $h_G$ is the dimension of the invariant $(2,1)$ cohomology, not automatically the dimension of the equivariant deformation space: contraction with $\Omega$ changes the group character. No identification of these two spaces is used.

## Remaining limitation

This is a dichotomy between a completed bounded subclass and a sharply constrained residual, not a proof of the universal Hodge proposition. The table directly concerns faithful volume characters. A nontrivial kernel can contain symplectic stabilizers, for which age one is possible and this terminal-point argument fails on the original quotient. The companion [volume-character reduction](volume-character-quotient-bound.md) resolves that kernel equivariantly and proves the same restriction on the order of the volume character for arbitrary finite regular actions. Its basket then belongs to the resulting terminal model, not necessarily the original quotient.

Even in rank one, the table retains the unbounded formal parameter $h_G$. At the level of cohomological character constraints, adding one regular representation to $H^{2,1}(X)$ and its conjugate to $H^{1,2}(X)$ raises $h^{2,1}$ by $n$ and $h_G$ by one, while changing no nonidentity trace. It therefore preserves every local fixed-point trace equation and (2). This is only formal representation data; no threefold realizing such additions is constructed. It demonstrates the precise missing global input rather than an unbounded geometric family.

The eight baskets do not provide a bounded polarization or bounded family of quotient varieties. A Hodge bound for this nonuniruled residual still requires control of its global invariant cohomology or an independent geometric reduction.
