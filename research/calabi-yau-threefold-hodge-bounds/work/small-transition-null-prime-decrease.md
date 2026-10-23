# A small transition removes a null prime

Date: 2026-10-23. Status: new conditional reduction theorem, pending separate mathematical review. An actual small cDV smoothing reduces the number of exceptional primes of the carried ample model by the rank of an explicit intersection matrix. In particular, a primitive small contraction whose ray has nonzero intersection with a null prime gives a further nondecreasing operation within the finite exceptional-prime budget, provided its target is not a single ordinary double point. This supplies a mechanism that can remove a residual degree-seven/eight divisor without smoothing its primitive divisorial contraction. The existence of such a small ray is an additional hypothesis.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, with a nef-big Cartier divisor and full-ring morphism

$$
f:X\longrightarrow Y,\qquad H=f^*A,
\qquad \dim f^{-1}(y)\le1.
\tag{1}
$$

Write $E_1,\ldots,E_e$ for all $f$-exceptional prime divisors. Suppose there is a projective small crepant contraction over $Y$,

$$
X\xrightarrow{p}Z\xrightarrow{h}Y,
\qquad f=h\circ p,
\tag{2}
$$

and an actual projective smoothing $Z\rightsquigarrow T$. Let $C_1,\ldots,C_n$ be all irreducible curves contracted by $p$, and define

$$
M=(E_j\cdot C_i)_{1\le i\le n,\ 1\le j\le e},
\qquad k=\operatorname{rank}_{\mathbf Q}M.
\tag{3}
$$

Choose a sufficiently general smooth fibre. It carries a Cartier nef-big continuation $H_T$ whose full-ring morphism $f_T:T\to Y_T$ has fibres of dimension at most one and satisfies

$$
\boxed{
\begin{gathered}
H_T^3=H^3,\qquad c_2(T)H_T=c_2(X)H,\\
h^0(T,mH_T)=h^0(X,mH)\quad(m\ge1),\\
e_T:=\#\{\text{$f_T$-exceptional primes}\}\le e-k.
\end{gathered}}
\tag{4}
$$

If $X$ has no fibred smooth projective birational model and

$$
H^3=\mu_{\mathrm{mov}}(X)=V>48,
\tag{5}
$$

then $\mu_{\mathrm{mov}}(T)=V$ as well. Thus the same continued divisor remains an actual minimum.

The target $Z$ has isolated terminal Gorenstein, hence cDV hypersurface, singularities. No ordinary-node assumption is needed for (4). Smoothability is assumed in this general statement; the primitive corollary below supplies it in a concrete class.

## A primitive small contraction gives a new eligible step

Assume in addition that $p$ is primitive and that its ray has nonzero intersection with at least one $E_j$. Then $k=1$ because all its contracted curves are numerically proportional. If $Z$ does not have exactly one ordinary double point as its entire singular locus, it has a projective smoothing.

This is the primitive case of the global criterion recorded in [mixed-cdv-node-period-obstruction.md](mixed-cdv-node-period-obstruction.md), based on [Namikawa, Theorem 2.5](https://archive.mpim-bonn.mpg.de/3412/1/preprint_1995_6.pdf#page=12). If a nonnodal point occurs, its exceptional classes already span the primitive ray, so all node classes vanish in the required quotient. If every singular point is a node, two or more proportional exceptional classes have a relation with every coefficient nonzero. A single node has no such relation and is the excluded case.

For every actual smoothing of this primitive contraction, the established [small-transition formula](primitive-transition.md#positive-genus-type-iii-divisor) gives

$$
\Delta h^{1,1}=-1,\qquad
\Delta h^{2,1}=\frac{n+\mu-2}{2},\qquad
\Delta S=\frac{n+\mu-4}{2}\ge0,
\tag{6}
$$

where $\mu$ is the sum of the isolated Milnor numbers and $S=h^{1,1}+h^{2,1}$. The lower bound follows because the only $n+\mu=2$ case is the nonsmoothable single-node contraction, and $n+\mu$ is even.

Together with (4), this proves

$$
\boxed{e_T\le e-1,\qquad S(T)\ge S(X).}
\tag{7}
$$

When the exceptional locus consists of two disjoint $(-1,-1)$-curves on the same ray, this is the particularly simple neutral operation

$$
\Delta(h^{1,1},h^{2,1})=(-1,+1),
\qquad \Delta S=0.
\tag{8}
$$

The contraction must actually be projective and small; merely displaying two local curves does not provide it.

## Carry the minimum through the small target

Set $L=h^*A$ on $Z$, so $p^*L=H$. Rational singularities give $H^2(Z,\mathcal O_Z)=0$, and hence $L$ extends across a sufficiently small smoothing. Choose a generated positive multiple $qL$. Kawamata–Viehweg vanishing and base change preserve generation on nearby fibres, making the continued $L_t$ nef and big. Vanishing for every positive multiple and flatness preserve its full Hilbert polynomial.

The relative full section ring defines the family of contractions extending $h$. The closed locus of fibres of dimension at least two misses the central fibre and can be excluded after shrinking. These are precisely the continuation arguments in [finite-minimum-type-iii-smoothing.md](finite-minimum-type-iii-smoothing.md#carry-the-same-polarization); they use rationality and the carried Cartier divisor, rather than a divisorial hypothesis on $p$.

Finally the [reflexive specialization theorem](reflexive-floor-polarization-transport.md) gives

$$
\mu_{\mathrm{mov}}(X)
\le\max\{48,\mu_{\mathrm{mov}}(T)\}.
$$

Under (5), the carried divisor gives the reverse inequality $\mu_{\mathrm{mov}}(T)\le V$, proving equality. These statements concern the same polarization throughout the operation, without selecting a new minimum.

## The smoothing total space is locally factorial

Make a finite base change defining the finitely many geometric generic exceptional divisors whose closures will be used below. The central fibre is still $Z$. A deformation of an isolated hypersurface singularity is locally a hypersurface over the smooth base curve. Its total space has dimension four and is smooth outside the finite singular set of the central fibre, after shrinking so all noncentral fibres are smooth. Flatness and the normal central fibre give normality of the total space.

Thus every possibly singular total local ring is a four-dimensional local complete intersection with regular punctured spectrum. [Grothendieck parafactoriality, Stacks Project, Proposition 52.27.6](https://stacks.math.columbia.edu/tag/0F2I), makes every line bundle on that punctured spectrum trivial. A Weil divisor is Cartier there by regularity, and the resulting trivialization extends its principal equation across the normal local ring. The total space is therefore locally factorial near the entire central fibre.

The finite base change does not alter this argument: the family remains a hypersurface, its central singular set is finite, and its general fibres are smooth. At an ordinary double point the local equation is, more explicitly,

$$
uv-wz=t^a
\tag{9}
$$

after absorbing a unit, for some $a\ge1$. The total space is smooth when $a=1$ and has an isolated hypersurface singularity when $a>1$. Arbitrary contact order therefore causes no Cartier-index loss.

In particular, every generic prime-divisor closure is Cartier near the central fibre. This is stronger than merely knowing that the generic smooth fibre is factorial, and it requires no fourfold minimal-model modification of the central target.

## The local Cartier constraint removes a dimension

Let $D_j=p_*E_j$. Since $p$ is small, these are exactly the $h$-exceptional prime divisors on $Z$. Let $F_{1,t},\ldots,F_{s,t}$ be all exceptional primes of the geometric generic full-ring morphism, and close them on the chosen smoothing total space.

By local factoriality, their central restrictions are nonzero effective Cartier divisor cycles $F_{a,0}$ on $Z$. Flat intersection gives

$$
L^2F_{a,0}=L_t^2F_{a,t}=0.
\tag{10}
$$

Every prime whose image under $h$ is a surface has strictly positive $L^2$-degree. Consequently

$$
F_{a,0}=\sum_{j=1}^e v_{aj}D_j,
\qquad v_{aj}\ge0.
\tag{11}
$$

Because $F_{a,0}$ is Cartier and $p$ is small, its pullback is exactly the strict transform of this cycle, with no exceptional divisorial correction:

$$
p^*F_{a,0}=\sum_jv_{aj}E_j.
$$

It has degree zero on every contracted curve $C_i$. Therefore each coefficient vector $v_a$ belongs to the explicit kernel

$$
\boxed{Mv_a=0,
\qquad v_a\in\ker(M)\subset\mathbf Q^e.}
\tag{12}
$$

The vectors $v_a$ are linearly independent. On the generic smooth fibre the matrix

$$
\bigl(L_tF_{a,t}F_{b,t}\bigr)_{a,b}
\tag{13}
$$

is negative definite, by cutting with a general sufficiently divisible member of $L_t$ and using the negative-definite exceptional curve matrix of the resulting surface resolution. Distinct primes restrict to independent sums of exceptional curves. Flat triple intersection identifies (13) with the corresponding matrix of their Cartier specializations. A relation among the cycles in (11) would therefore give a kernel vector for (13), which is impossible.

It follows that

$$
s\le\dim\ker(M)=e-k,
$$

proving (4). As in the earlier finite-step argument, the smoothing fibre is chosen sufficiently general for geometric generic divisor behaviour. No constant-count assertion for all special smooth fibres is needed.

There is a stronger conclusion when every $C_i$ is contained in none of the null primes $E_j$. All entries of $M$ are then nonnegative. Let $J$ be the set of null primes meeting at least one contracted curve, equivalently the columns of $M$ with a positive entry. Since the specialization vectors in (11) are also nonnegative, $Mv_a=0$ forces $v_{aj}=0$ for every $j\in J$. The same independence argument gives $e_T\le e-|J|$. Thus an external small contraction can remove every null prime it meets, even when its curve rank is one.

## Why the residual divisor can disappear

Suppose a particular residual prime $E$ has $E\cdot C_i\ne0$. Its image $p_*E$ cannot be $\mathbf Q$-Cartier near all the singular points: the pullback of any Cartier multiple would equal that multiple of $E$, because $p$ is small, and would have degree zero on $C_i$.

Thus the central target contains the residual surface as a non-$\mathbf Q$-Cartier Weil divisor. The divisor-persistence theorem for a rational Cartier divisor in a smooth family does not apply to this partial resolution. On the smoothing total space, Cartier closures impose (12), and this missing Cartier direction is exactly the dimension consumed from the null-prime budget.

For a residual divisor already exposed as a primitive type-III contraction over $Y$, a small contracted curve over $Y$ cannot lie inside $E$: every $H$-null curve contained in $E$ is a component of a primitive conic fibre and belongs to its divisorial ray. Hence a small ray meeting this $E$ has positive intersection with it. An adjoining small contraction with more than the single-node exception can therefore remove the residual direction through (7), even though the primitive contraction of $E$ itself is nonsmoothable.

The count theorem does not require tracking one named divisor on the smooth fibre. Generic primes may specialize to combinations of several central primes. Equation (12) controls their entire span and proves a strict decrease despite this possibility.

## An all-order local model for the partial resolution

The following neighbourhood construction explains the distinction between primitive divisorial rigidity and a smoothing after adding small curves. It is a local model, not a claimed compact Calabi–Yau example or a substitute for the global relation criterion.

Let $C=\mathbf P^1$, let $B$ be any line bundle on $C$, and work in

$$
\operatorname{Tot}\bigl(B\oplus(K_C\otimes B^{-1})\oplus K_C\bigr),
$$

with fibre coordinates $x,y,z$. Choose $s\in H^0(C,K_C^{-1})$ with two simple zeros. The globally defined family of hypersurfaces

$$
\mathcal Z_\tau=\{xy-sz^2+\tau z=0\}
\tag{14}
$$

has trivial canonical bundle by adjunction. Every nonzero fibre is smooth: a singular point would have $x=y=0$, $\tau-2sz=0$, and $z(\tau-sz)=0$, which are incompatible with $\tau\ne0$.

The central fibre is an ordinary double curve away from the two zeros of $s$, with local equation $xy-tz^2=0$ at each zero. Blowing up its reduced singular curve gives the smooth conic exceptional surface with two ordinary reducible fibres and cube six. There is a different partial resolution: blow up the ideal $(x,z)$. On its two charts, the proper-transform family has equations

$$
y=sx\lambda^2-\tau\lambda,
\qquad
\mu y=sz-\tau.
\tag{15}
$$

At $\tau=0$, the second chart has one ordinary double point over each zero of $s$. The exceptional ruled surface is smooth but non-Cartier at those points. Locally, one small resolution of each node preserves that ruled surface and places an external $(-1,-1)$-curve against it; the other blows up the surface at that point. Thus the degree-eight surface plus adjoining small curves and the degree-six conic surface occur as different resolved descriptions of this same local configuration.

Formula (14) integrates the simultaneous local deformation to every order. A compact realization still needs an actual projective small contraction and the global exceptional-curve relation. The primitive corollary provides precisely that global condition when the adjoining curves lie on one small ray and the target is not the single-node exception.

## Consequence for the finite reduction

In the actual high-volume minimum-selector branch, the initial null-prime count is at most five. Each normal rational primitive type-III smoothing of degree at most six decreases that count by at least one by [finite-minimum-type-iii-smoothing.md](finite-minimum-type-iii-smoothing.md). The primitive small operation (7) is another such step, preserving the same minimum and not decreasing the Hodge sum. Their combined number is therefore at most five, with the same allowed intermediate generic deformations and relative flops.

The new operation changes the target through a genuine small transition, so the fixed-target cube invariance of [primitive-type-iii-cube-flop-invariance.md](primitive-type-iii-cube-flop-invariance.md) does not obstruct it.

This does not force an eligible small ray to exist. A small contraction whose curves have zero intersection with every null prime has $M=0$ and consumes no part of this budget. A primitive contraction of one ordinary double point is not smoothable projectively. Nonprimitive actual smoothings satisfy the count bound (4), but their Hodge-sum change requires its separate calculation. These are genuine remaining restrictions; no universal elimination of the residual degree-seven/eight case is claimed.
