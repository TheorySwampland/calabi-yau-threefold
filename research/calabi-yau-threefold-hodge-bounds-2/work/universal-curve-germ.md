# A universal ruled divisor with a nonnegative normal summand

Date: 2026-10-28. Starting state: f74f431. Status: a new projective equivariant curve blowdown with automatic descent of all source maps and nef pushforward, pending separate mathematical review. The total normal degree may be negative. A disjoint full group orbit and the displayed intrinsic ruled-divisor condition are retained.

The [previous supplied-curve criterion](transfer-threshold-production.md#a-separate-supplied-curve-operation) assumed a smooth blowdown, descent of every source map along its fibres, and nonnegative total normal degree. The theorem below produces the blowdown and source descent in a different explicit sector, and replaces the sign of the total normal degree by the sign of its larger summand.

## Intrinsic condition and result

Let $Z$ be the actual smooth projective common model of the quartic normal closure, with its finite $G$-action and the four morphisms

$$
\rho_i:Z\longrightarrow X_i.
$$

Let $\{E_j\}$ be a full $G$-orbit of pairwise disjoint smooth prime divisors. Assume that each is universally exceptional, meaning

$$
\dim\rho_i(E_j)\le1
\qquad\text{for every }i,j.
\tag{1}
$$

Suppose its intrinsic surface and normal line bundle are

$$
E_j\simeq\mathbb F_{e_j},\qquad
e_j>0,\qquad
E_j|_{E_j}\sim-S_j+b_jf_j,
\qquad
a_j:=e_j+b_j\ge0.
\tag{2}
$$

Here $S_j^2=-e_j$ is the negative section and $f_j$ is a ruling fibre. The integer $b_j$ is allowed to be negative.

**Theorem.** These data produce a projective $G$-equivariant morphism

$$
p:Z\longrightarrow U
\tag{3}
$$

to a smooth projective threefold. It is the simultaneous blowup inverse along disjoint smooth rational curves $C_j\subset U$, and contracts each $E_j$ by its ruling. All four morphisms $\rho_i$ descend to $U$. The actual normal bundles of the new centres are

$$
\boxed{
N_{C_j/U}\simeq
\mathcal O_{\mathbf P^1}(a_j)\oplus
\mathcal O_{\mathbf P^1}(b_j),
\qquad
n_j:=\deg N_{C_j/U}=a_j+b_j.
}
\tag{4}
$$

For any integral nef divisor $M$ on $Z$, put

$$
M_U=p_*M,\qquad
w_j=Mf_j\ge0,\qquad
d_j=M_UC_j.
$$

Then $M_U$ is integral Cartier and nef, with

$$
\boxed{d_j\ge w_ja_j\ge0.}
\tag{5}
$$

If $M=\operatorname{Mov}|m_3K_Z|$ is the retained big birational complete canonical moving divisor, then $M_U=\operatorname{Mov}|m_3K_U|$ is again nef, big and birational, and

$$
\boxed{
M_U^3-M^3
=\sum_j\bigl(3w_j^2d_j-w_j^3n_j\bigr)
\ge\sum_jw_j^3(a_j+e_j)\ge0,
}
\tag{6}
$$

$$
\boxed{
M_U^3\le m_3^3\operatorname{vol}(\mathscr L).
}
\tag{7}
$$

No finite-base or generation hypothesis on $|M|$ is needed. In particular, the operation can be used after earlier contractions have created base curves, provided the current moving divisor is nef and the new orbit satisfies (1)–(2).

The negative-total-degree sector is explicitly included: $n_j<0$ is allowed when $b_j<-a_j$. It is the larger normal summand $a_j$, not $n_j$, which is used in (5).

## The unique ruling supplies source descent

Let $\varphi:E=\mathbb F_e\to B$ be any morphism with one-dimensional image, and assume $e>0$. Pull back an ample divisor from its image and write the resulting nonzero nef class as

$$
T=\alpha S+\beta f.
$$

It has $T^2=0$. The nef conditions are $\alpha\ge0$ and $\beta\ge e\alpha$, while

$$
T^2=\alpha(2\beta-e\alpha).
$$

If $\alpha>0$, the right side is at least $e\alpha^2>0$, a contradiction. Therefore $\alpha=0$, so $T$ has degree zero on every ruling fibre. The morphism is constant on each such fibre.

Apply this to every nonconstant restriction $\rho_i|_{E_j}$; a constant restriction already has the same property. Assumption (1) consequently makes all four source maps constant on every fibre of the ruling in (2). This supplies the required fibrewise descent before any blowdown is assumed.

It also makes the ruling invariant under the stabilizer of $E_j$: every automorphism of $\mathbb F_{e_j}$ with $e_j>0$ preserves its unique ruling. Thus a full group orbit carries compatible ruling contractions.

## Constructing the projective blowdown

Choose a $G$-invariant ample Cartier divisor $A$ on $Z$. Write

$$
A|_{E_j}\sim r_jS_j+t_jf_j,
\qquad
r_j>0,\quad t_j>e_jr_j.
$$

The numbers are constant under transport around the orbit. Set

$$
L=A+\sum_jr_jE_j.
\tag{8}
$$

Disjointness and (2) give

$$
L|_{E_j}\sim\lambda_jf_j,
\qquad
\lambda_j=t_j+r_jb_j
>r_j(e_j+b_j)=r_ja_j\ge0.
\tag{9}
$$

Thus $L$ has degree zero precisely on the ruling fibres inside the $E_j$. On every curve not contained in their union, $A$ has positive degree and the effective $E_j$ have nonnegative intersection. Hence $L$ is nef. It is big because it is the sum of an ample divisor and an effective divisor.

Adjunction computes

$$
K_Z|_{E_j}
=K_{E_j}-E_j|_{E_j}
\sim-S_j-(a_j+2)f_j.
\tag{10}
$$

Choose a sufficiently large integer $N$ such that $NA-K_Z$ is ample and

$$
N\lambda_j+a_j+2\ge e_j
\qquad\text{for every }j.
$$

Then

$$
(NL-K_Z)|_{E_j}
\sim S_j+(N\lambda_j+a_j+2)f_j
$$

is nef. Outside the $E_j$, nefness follows from
$NL-K_Z=(NA-K_Z)+\sum_jNr_jE_j$.
This expression also proves bigness. The [base-point-free theorem, for example Fujino, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1), therefore makes a multiple of $L$ generated.

Its Stein contraction is projective and birational, and its positive-dimensional fibres are exactly the ruling fibres just identified. They have $K_Z$-degree $-1$ by (10). The smooth-curve case of [Mori's classification of smooth threefold contractions](https://annals.math.princeton.edu/1982/116-1/p04) makes the target smooth and identifies the contraction as the blowup of a smooth curve. The centres are disjoint, since the exceptional divisors are disjoint and the contraction has connected fibres. Their normalization, and hence each smooth centre, is $\mathbf P^1$.

The $G$-linearization of (8) gives an action on its complete section ring, making the contraction equivariant. All four source morphisms descend because they are constant on its fibres, as proved above. Equivalently, the image of each source graph is proper and quasi-finite over the normal $U$, hence is an isomorphic graph.

Finally, the normal line bundle in (2) is the tautological normal line of a curve blowup. Its degree on the negative section is $e_j+b_j=a_j$, and the difference of its two normal summand degrees is $e_j$. This recovers (4).

The auxiliary multiple of $L$ constructs the morphism $p$. The canonical moving divisor $M$ is pushed without scaling.

## Nef pushforward with either sign of total normal degree

The target is smooth, so $M_U$ is integral Cartier. The exceptional fibre degree gives the exact relation

$$
M=p^*M_U-\sum_jw_jE_j.
\tag{11}
$$

Restrict it to the negative section $S_j\subset E_j$, which maps isomorphically to $C_j$. Since $E_jS_j=a_j$,

$$
0\le MS_j=d_j-w_ja_j.
\tag{12}
$$

This proves (5). It uses the individual section of the ruled surface and is stronger here than the earlier square inequality involving $n_j$.

For any integral curve $C'\subset U$ different from the new centres, its strict transform $\widehat C$ is not contained in an $E_j$. Formula (11) gives

$$
M_UC'=M\widehat C+\sum_jw_jE_j\widehat C\ge0.
\tag{13}
$$

The centres themselves have nonnegative degree by (5). Therefore $M_U$ is nef. This argument uses intersections directly and remains valid when the moving system has base curves.

If $M$ is the complete canonical moving divisor, birational invariance of pluricanonical sections and identification of the fixed prime divisors off the exceptional locus give

$$
M_U=\operatorname{Mov}|m_3K_U|.
$$

Its section ratios are unchanged, so it is big and birational. For a smooth curve blowup,

$$
E_j^3=-n_j,\qquad
(p^*M_U)E_j^2=-d_j,\qquad
(p^*M_U)^2E_j=0.
$$

Expanding (11) proves the equality in (6). Inequality (5) then gives

$$
3w_j^2d_j-w_j^3n_j
\ge w_j^3(3a_j-a_j-b_j)
=w_j^3(a_j+e_j).
$$

The fixed divisor of $|m_3K_U|$ is effective, so nefness yields

$$
M_U^3=\operatorname{vol}(M_U)
\le m_3^3\operatorname{vol}(K_U)
=m_3^3\operatorname{vol}(\mathscr L),
$$

which proves (7). The cube increase is retained and charged to the unchanged complete canonical volume.

## Scope of the operation

The theorem produces a smooth projective curve blowdown, produces descent of all four source maps, and proves nefness of the unscaled pushed canonical moving divisor even when the total normal degree is negative. It uses the full nef moving divisor and does not require generation or a finite base locus.

A disjoint full $G$-orbit is an actual hypothesis. The argument makes no contraction claim for an overlapping orbit, for $\mathbb F_0$ with two competing rulings, or for a negative larger normal summand. Those cases are not converted into an Atiyah flop here. This is one source-preserving curve operation, not a bound for all remaining transfer thresholds.
