# A Chern budget for the full finite small Wilson group

Date: 2026-10-23. Status: new deduction from the uniform-ADE geometry and the accepted orbifold Chern formula, pending independent mathematical review. The bound allows diagram monodromy and nonnormal quasi-ruled roots. No global covering of the threefold or linearization of an analytic neighbourhood is assumed.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with finite small Wilson group. Let $r$ be the number of its small root primes, equivalently the relative Picard rank of their simultaneous contraction. For every integral ample divisor $H$, put $c=c_2(X)H$. Then

$$
\boxed{r\le\left\lfloor\frac{4c}{3}\right\rfloor.}
\tag{1}
$$

If $H$ is very ample, the stronger bound is

$$
\boxed{r\le\left\lfloor\frac{4c}{9}\right\rfloor.}
\tag{2}
$$

Thus the [earlier unramified split ADE estimate](elliptic-ade-budget.md) now applies to the entire finite-small configuration, including its folded and nonnormal cases. The group rank in (1)–(2) is not the whole Picard number. In particular a root-free model contributes $r=0$ regardless of its Picard rank, so this does not settle fixed-Chern or unrestricted Hodge boundedness.

## Uniform geometry and a split cover of the exceptional union

The [uniform-ADE theorem](finite-small-wilson-uniform-ade.md) gives a simultaneous crepant contraction $f:X\to Y$ whose singular locus consists of disjoint embedded smooth elliptic curves. Over one such curve $B$, its constant transverse type is an ADE diagram $R$ of rank $N$. The diagram monodromy is a subgroup

$$
\Gamma\subset\operatorname{Aut}(R).
$$

Write $r_B$ for its number of vertex orbits. These orbits correspond to the global exceptional primes over $B$, and $r=\sum_Br_B$.

Since $\pi_1(B)$ is abelian, its finite image $\Gamma$ is abelian. The nontrivial possibilities are the diagram involutions of $A_N$, $D_N$ and $E_6$, or cyclic triality of $D_4$. In particular

$$
k:=|\Gamma|\in\{1,2,3\}.
\tag{3}
$$

Take the connected degree-$k$ étale cover $B'\to B$ killing this monodromy. Base change of the reduced exceptional union to $B'$ splits it into smooth $\mathbf P^1$-bundles $E'_1,\ldots,E'_N$ over $B'$, meeting along disjoint sections with graph $R$. There are no further intersections or enhanced fibres.

All the required normal-bundle intersection calculations can be made after lifting this finite étale cover to the formal neighbourhood of the exceptional union. Such a lift exists compatibly through every nilpotent thickening by [Stacks, Theorem 41.15.2](https://stacks.math.columbia.edu/tag/06NE). The lifted ambient formal space is smooth and has trivial canonical class. The compact surfaces and their curves are projective, being finite over the original projective exceptional union. No extension to a global étale cover of $X$ is needed.

Put $H'=H|_{\text{split union}}$. It is integral and ample on each component. Set

$$
\mu=\begin{cases}
1,&H\text{ integral ample},\\
3,&H\text{ very ample}.
\end{cases}
\tag{4}
$$

Every elliptic curve in a split component which is horizontal over $B'$ has $H'$-degree at least $\mu$. In the very ample case its image in $X$ has normalization of positive genus, because it still maps nontrivially to $B$. Its degree in the embedding given by $H$ is therefore at least three; the finite map from the upstairs curve can only multiply that degree. A curve mapping with degree $s$ to such an image has $H'$-degree at least $s\mu$.

For a split ruling fibre $F_i$, set $d_i=H'F_i$. The ruled-surface number

$$
s_i=\frac{(H'|_{E'_i})^2}{d_i}
\tag{5}
$$

is a positive integer and satisfies $s_i\ge\mu$. For $\mu=1$ this is integrality and ampleness. For $\mu=3$, use the same elliptic ruled-surface calculation as [the elliptic cost lemma](type-iii-chern-budget.md#elliptic-cost): a normalized ruled invariant at least zero gives $s_i\ge6$ by its minimal elliptic section, whereas invariant $-1$ supplies an elliptic bisection whose degree equals $s_i$. This uses the degree observation above, not very ampleness of the pulled-back bundle $H'$.

## The descended nef correction

Let $\mathsf C_R$ be the ADE Cartan matrix and set

$$
\boldsymbol t=\mathsf C_R^{-1}\boldsymbol d.
\tag{6}
$$

All $t_i$ are positive. The vector $\boldsymbol d$ is monodromy-invariant, so $\boldsymbol t$ is constant on vertex orbits. It therefore defines rational coefficients $t_E$ on the global exceptional primes. Over all blocks define

$$
D=H+\sum_E t_EE.
\tag{7}
$$

On the split cover its transform has degree zero on every $F_i$. Consequently its restriction to each $E'_i$ is numerically pulled back from $B'$. Since adjacent surfaces share a section, that pullback has the same degree $\ell'$ on every component in a block.

The calculations below show $\ell'>0$. It follows that $D$ is nef on every exceptional component. On any other curve it is strictly positive, because it is $H$ plus a positive combination of effective Cartier divisors. It is big for the same reason. Basepoint-freeness gives a contraction with precisely the same fibre curves as $f$, hence the same normal target, and

$$
D=f^*A
\tag{8}
$$

for an ample rational Cartier divisor $A$ on $Y$. If $\ell=AB$, then

$$
\ell'=k\ell.
\tag{9}
$$

No bound on the Cartier index of $A$ is being assumed. Every small root satisfies $c_2(X)E=0$, so

$$
c_2(X)D=c.
\tag{10}
$$

## A split chain

First suppose the diagram is $A_N$. On its consecutive intersection sections write $u_i=H'(E'_i\cap E'_{i+1})$. As in [the split-chain calculation](elliptic-ade-budget.md#chain), elliptic adjunction and disjoint sections give one integer $a$ with

$$
u_i-u_{i-1}=-ad_i,\qquad
s_i=u_{i-1}+u_i,
$$

where $u_0,u_N$ are the numerical endpoint values. The Cartan equations imply

$$
\ell'=\frac{u_0+\cdots+u_N}{N+1}.
\tag{11}
$$

Actual section degrees are at least $\mu$, and endpoint sums are at least $\mu$ by (5). Monotonicity of the $u_i$ therefore gives

$$
\ell'\ge\frac{\mu N}{N+1}.
\tag{12}
$$

For $N=1$, the correction directly gives $\ell'=s_1/2\ge\mu/2$, agreeing with (12).

If the chain has nontrivial diagram monodromy, the deck involution reverses it. It exchanges the two self-intersection signs $a$ and $-a$, so $a=0$. Thus all shared sections have self-intersection zero on both incident surfaces and

$$
\ell'=u_i
\tag{13}
$$

for every actual edge. The following lower bounds now keep track of the finite map of that edge curve.

* For $A_{2q-1}$ with its involution, $q\ge2$ and $r_B=q$. An edge adjacent to the central fixed vertex has a two-element orbit. Its upstairs section maps to a downstairs elliptic intersection curve, giving $\ell'\ge\mu$ and $\ell\ge\mu/2$.
* For $A_{2q}$ with its involution, $r_B=q$. The central edge is fixed setwise while its two vertices are exchanged. Its downstairs image is the smooth double curve of the nonnormal root, and its upstairs section covers this curve with degree two. Hence $\ell'\ge2\mu$ and $\ell\ge\mu$.

These cases include the adjacent folding which produces a nonnormal quasi-ruled prime.

## A branching diagram

For $D_N,E_6,E_7,E_8$, a trivalent component has three disjoint sections. Their self-intersections are zero, and elliptic adjunction propagates this along the tree. Therefore every shared section has zero intersection with every exceptional divisor: its two incident intersections vanish and no third divisor meets it. Consequently

$$
\ell'=H'(E'_i\cap E'_j)
\tag{14}
$$

for every edge.

If $\Gamma$ is trivial, this gives $\ell\ge\mu$. For a diagram involution of $D_N$ or $E_6$, there is an edge fixed pointwise on the diagram. Its upstairs section covers its downstairs elliptic intersection curve with degree two. Thus $\ell'\ge2\mu$ and again $\ell\ge\mu$.

For cyclic triality of $D_4$, the three edges form one orbit. Their upstairs sections have degree at least $\mu$, so

$$
\ell\ge\mu/3,\qquad r_B=2.
\tag{15}
$$

The full nonabelian $S_3$ diagram group cannot be the monodromy image of an elliptic curve. This is why a cover of degree six, with a weaker degree estimate, is unnecessary.

## Orbifold cost for every folded block

The accepted [orbifold localization formula](type-iii-chern-budget.md#orbifold-localization) gives

$$
c=\widehat c_2(Y)A+
\sum_B\left(N_B+1-\frac1{|G_{R_B}|}\right)\ell_B,
\qquad \widehat c_2(Y)A\ge0.
\tag{16}
$$

The transverse rank $N_B$ is the rank before diagram folding, not $r_B$. We show that every block costs at least $3\mu r_B/4$.

For an untwisted $A_N$ block, $|G|=N+1$ and (12) give

$$
\left(N+1-\frac1{N+1}\right)\ell
\ge\mu N\left(1-\frac1{(N+1)^2}\right)
\ge\frac{3\mu}{4}N.
\tag{17}
$$

An untwisted branching block has $\ell\ge\mu$ and coefficient greater than $N$, so satisfies the same bound. For the nontrivial monodromy cases, the explicit estimates are:

| Transverse diagram and monodromy | Root-prime count $r_B$ | Lower bound for the cost in (16) |
| --- | --- | --- |
| $A_{2q-1}$, involution | $q$ | $\mu(q-1/(4q))\ge3\mu q/4$ |
| $A_{2q}$, involution | $q$ | $\mu(2q+1-1/(2q+1))>2\mu q$ |
| $D_N$, involution | $N-1$ | $\mu(N+1-1/[4(N-2)])>\mu(N-1)$ |
| $E_6$, involution | $4$ | $167\mu/24>3\mu$ |
| $D_4$, cyclic triality | $2$ | $13\mu/8>3\mu/2$ |

For the last row the binary dihedral group has order eight, so the coefficient is $5-1/8=39/8$, multiplied by $\ell\ge\mu/3$. Thus even the triality block satisfies the same uniform charge per global root prime.

Summing (17) and the folded cases in (16) yields

$$
\boxed{c\ge\frac{3\mu}{4}\sum_Br_B
=\frac{3\mu}{4}r.}
\tag{18}
$$

Equations (1) and (2) follow from (4).

## Scope

The previously excluded monodromy, nonnormal-root and special-point cases are now settled within the full finite-small contraction: uniform geometry excludes special-point enhancements, and the calculation above treats all remaining folds. The proof controls the rank of this simultaneous exceptional lattice using the original integral polarization, without increasing its Chern degree or assuming a bounded Cartier descent index.

It does not bound ordinary small-ray rank, root-free Picard rank, or arbitrary big roots which are not simultaneously small on the chosen model. Very general deformation can remove the positive-genus conic roots altogether, as shown in [generic-root-free-representative.md](generic-root-free-representative.md); inequalities (1)–(2) remain useful for their special configurations but do not charge the remaining root-free directions.
