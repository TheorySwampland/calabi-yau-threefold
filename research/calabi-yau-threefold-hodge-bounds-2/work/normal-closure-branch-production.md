# Branch control and degree reduction for a normal closure

Date: 2026-10-28. Status: new deductions with proofs below, pending separate mathematical review. The first theorem gives uniform singularity and volume control for the branch divisor of every bounded-degree **finite smooth** map to a rationally connected threefold. The second produces a smaller-degree rationally connected quotient from a specific inertia configuration. Neither theorem supplies that configuration or a finite smooth map for every strict Calabi–Yau threefold.

## Setting

Let $X$ be a smooth strict projective Calabi–Yau threefold, put $F=\mathbf C(X)$, and let $K\subset F$ have finite degree $e$. Assume that $K$ has a rationally connected projective model. Write

$$
L/K\text{ for the normal closure},\qquad
G=\operatorname{Gal}(L/K),\qquad
H=\operatorname{Gal}(L/F),\qquad
d=[L:F].
\tag{1}
$$

Let $B_L$ be the reduced divisorial branch support of the normalization of the original smooth $X$ in $L$. The proved [branch identity](orbifold-tensor-descent.md#branch-theorem) says

$$
\kappa(L)=\kappa(X,B_L).
\tag{2}
$$

The present note studies extra information supplied by the fact that $L$ is an actual normal closure of $F/K$, rather than an arbitrary auxiliary Galois extension of $F$.

## Uniform control for a finite smooth map

**Theorem.** Fix $M\ge2$. There is a constant $v(M)$ with the following property. Suppose the field inclusion is realized by a finite surjective morphism

$$
f:X\longrightarrow S
$$

of degree $2\le e\le M$, where $S$ is smooth, projective, and rationally connected. Then

$$
\boxed{(X,M^{-2}B_L)\text{ is }M^{-2}\text{-lc},}
\tag{3}
$$

and, for every smooth projective model $Y$ of $L$,

$$
\boxed{
\frac{\operatorname{vol}(K_Y)}d\le Mv(M),
\qquad
\operatorname{vol}_X(B_L)\le8M^7v(M).
}
\tag{4}
$$

The theorem bounds the branch divisors and normal closures of all maps in this finite smooth class, not just the Hodge numbers of their sources. No canonical-singularity assumption on the finite normalization of $L$ is made.

### Singularity control

The complementary [local theorem](normal-closure-local-constraint.md) proves more generally that a finite degree-$e$ morphism between smooth complex varieties satisfies

$$
\operatorname{lct}(R_f)\ge\frac1{e-1},
\qquad
(X,e^{-2}f^*D)\text{ is }e^{-2}\text{-lc},
\tag{5}
$$

where $R_f$ is the ramification divisor and $D$ is the reduced target branch divisor. The dimension and a trivial canonical bundle are not needed for this local statement. Here is the mechanism retained in the application.

At a source point, the fiber algebra is an Artinian complete intersection of length $m\le e$. The Jacobian is a nonzero socle element, so its ordinary vanishing order is at most $m-1$. This is the [Jacobian-socle theorem of Eisenbud–Ulrich, Theorem 8.5](https://arxiv.org/html/1309.2050v6), combined with the elementary nilpotence bound for an Artinian local algebra. The lower bound $\operatorname{lct}_x(g)\ge1/\operatorname{ord}_x(g)$ is [Mustaţă, Property 1.18](https://www.impan.pl/~pragacz/mustata1.pdf). These yield the first inequality in (5).

For a source valuation $w$ restricting to a target valuation $v$ with ramification index $r$, the finite discrepancy formula gives

$$
rA_S(v)=A_X(w)+w(R_f)\le eA_X(w).
\tag{6}
$$

Set $\Gamma=f_*R_f/e$. The finite norm calculation gives

$$
\Gamma\ge D/e,
\qquad
A_{S,\Gamma}(v)=\frac1e\sum_i s_i A_X(w_i)\ge\frac1e,
\tag{7}
$$

where $s_i$ are the residue degrees of the extensions of $v$. Consequently

$$
eA_X(w)\ge\frac1e w(f^*D)+\frac re,
\qquad
A_{X,e^{-2}f^*D}(w)\ge\frac1{e^2}.
\tag{8}
$$

The normal closure is étale above the étale locus of the original map, so $B_L\le(f^*D)_{\rm red}\le f^*D$. Decreasing the boundary proves (3). The full finite cover is essential in (7): smoothness of only one sheet would not justify the estimate for every extension of a target valuation.

### Target support control

Since $K_X\sim0$, the same norm identity gives

$$
K_S+\Gamma\sim_{\mathbf Q}0.
\tag{9}
$$

At a target prime with intermediate ramification indices $r_i$ and residue degrees $s_i$,

$$
\gamma_D=1-\frac1e\sum_i s_i.
$$

Every nonzero coefficient therefore belongs to $\{1/e,2/e,\ldots,(e-1)/e\}$. Equations (7) and (9) make $(S,\Gamma)$ a rationally connected $1/M$-lc log Calabi–Yau threefold pair whose positive coefficients are at least $1/M$. Its boundary is nonzero: otherwise $K_S\sim_{\mathbf Q}0$, contradicting rational connectedness of smooth $S$.

The accepted bounded-target input, [Chen–Di Cerbo–Han–Jiang–Svaldi, arXiv:1804.09127v2, Theorem 1.6](https://arxiv.org/pdf/1804.09127v2), gives log boundedness modulo flops. Thus there is a bounded marked model $(S',\Gamma')$ isomorphic to $(S,\Gamma)$ in codimension one. Write $C'$ for its reduced boundary support.

Boundedness of these marked supports gives a uniform very ample Cartier divisor $A$ with $A^3\le v(M)$ and an effective member containing $C'$. One can obtain this by embedding the bounded family projectively, twisting its boundary ideal by one sufficiently large uniform degree, and taking a section. Consequently every effective rational divisor $T'$ with $T'\le C'$ satisfies

$$
\operatorname{vol}_{S'}(T')\le v(M).
\tag{10}
$$

This argument uses only the support, so varying the ramification labels inside that support causes no problem.

### Closure and branch volume

Let $\Delta_G$ be the branch boundary of the normalization of $S$ in $L$. Its support is exactly the support of $\Gamma$: inertia is nontrivial in the faithful action on the $e$ sheets precisely when some intermediate sheet ramifies. With closure inertia order $r$, the comparison already proved in [the orbifold note](orbifold-map-reduction.md#branch-comparison) specializes to

$$
T:=\Delta_G-\Gamma\ge0,
\qquad T\le\operatorname{Supp}\Gamma,
\qquad K_S+\Delta_G\sim_{\mathbf Q}T.
\tag{11}
$$

Its strict transform $T'$ satisfies $T'\le C'$. A small birational map preserves the rational-section inequalities at every prime divisor, so it preserves the section ring of divisible multiples and hence the volume. Equation (10) yields $\operatorname{vol}_S(T)\le v(M)$.

If $Z\to S$ is the finite normalization in $L$, then

$$
K_Z=q^*(K_S+\Delta_G).
$$

Regular pluriforms on a smooth resolution inject into the reflexive pluriform spaces on $Z$. Therefore

$$
\operatorname{vol}(K_Y)
\le |G|\operatorname{vol}_S(K_S+\Delta_G)
\le |G|v(M).
\tag{12}
$$

Equality with the normalization's canonical volume is not assumed. Since $|G|=ed$, (12) proves the first inequality in (4).

The branch-volume comparison from (2), together with (3), gives

$$
\frac{d}{8e^6}\operatorname{vol}_X(B_L)
\le\operatorname{vol}(K_Y).
\tag{13}
$$

Combining (12) and (13) proves $\operatorname{vol}_X(B_L)\le8e^7v(M)$ and completes the theorem.

Thus an unbounded sequence of normal-closure volumes at fixed degree cannot stay in the class of finite morphisms between smooth projective varieties with a rationally connected target. The known rational-map counterfamily does not contradict this theorem. No assertion that degree minimization makes a rational map finite is being made.

## Degree reduction from inertia in the normalizer

Return to a rational field inclusion as in (1). The following result does not require a finite smooth target model.

**Theorem.** Assume that $\pi_1(X)$ is finite and $F/K$ is non-Galois. Put $N=N_G(H)$. Let $w$ be a divisorial valuation of $L$ whose primitive restriction to $F$ is represented by an actual prime divisor $P\subset X$, and let $I\subset G$ be its inertia group over $K$. Define

$$
A=I\cap H,\qquad J=I\cap N.
\tag{14}
$$

If $J\ne A$, there is an intermediate field $K'$, with a rationally connected projective model, such that

$$
K\subsetneq K'\subsetneq F,
\qquad
\boxed{[F:K']=|J/A|<[F:K].}
\tag{15}
$$

This is an actual lower-degree quotient of the same Calabi–Yau source. In particular, a non-Galois field $K$ realizing the minimum degree of a rationally connected target must satisfy

$$
\boxed{I\cap N_G(H)=I\cap H}
\tag{16}
$$

for every such source-prime valuation. The condition applies in particular to components of $B_L$, where $A\ne1$, but it does not require $A\ne1$.

### The cyclic action on the source

Galois theory gives

$$
\operatorname{Aut}_K(F)=N_G(H)/H.
\tag{17}
$$

The image of $J$ is the cyclic group $C=J/A$, because characteristic-zero divisorial inertia is cyclic. It acts faithfully on $F$. Every element of $J$ fixes the valuation $w$ and acts trivially on its residue field. Consequently $C$ fixes the restricted source valuation and its residue field $\mathbf C(P)$.

Thus $C\subset\operatorname{Bir}(X)$ fixes $P$ generically pointwise. The extension $F/F^C$ has ramification index $|C|$ at $P$: its whole decomposition group $C$ is inertia, and tame inertia has order equal to the ramification index. This is a genuine divisorially ramified cyclic quotient. The valuation facts are those of [Stacks Project, Section 15.114](https://stacks.math.columbia.edu/tag/09E3).

Set $K'=F^C$. Since $C$ fixes $K$, this field contains $K$, and $[F:K']=|C|$. The normal-closure action has trivial core $\bigcap_g gHg^{-1}=1$. If $N_G(H)=G$, then $H$ would be normal and hence trivial, making $F/K$ Galois. The assumed non-Galoisness therefore gives

$$
|C|\le[N_G(H):H]<[G:H]=e.
\tag{18}
$$

It remains to prove rational connectedness of a model of $K'$.

### Geometry of the quotient

Apply the inherited [finite birational quotient regularization](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md) to $C$. It supplies a projective terminal Gorenstein model $W$ with $K_W\sim0$, isomorphic to $X$ in codimension one, on which $C$ acts regularly. The source prime $P$ survives on $W$ and remains divisorially ramified in $W\to W/C$.

[Kollár–Larsen, *Quotients of Calabi–Yau varieties*, Theorem 10](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf) implies that $W/C$ is uniruled: a non-uniruled quotient would have to be unramified in codimension one and canonical. Equivalently, its nonzero branch boundary $\Delta$ satisfies $K_{W/C}+\Delta\sim_{\mathbf Q}0$, contradicting the non-uniruled alternative in their Theorem 11.

Let $\widetilde X\to X$ be the finite étale universal cover. It is a smooth simply connected projective Calabi–Yau threefold with no nontrivial Calabi–Yau product decomposition: such a decomposition in dimension three would have an elliptic factor. Compose the dominant rational map from $\widetilde X$ to a model of $K'$ with that model's MRC fibration. The MRC base is nonuniruled and has dimension less than three. [Kollár–Larsen, Theorem 3](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf#page=2) forces the map to such a base to factor through a direct factor of $\widetilde X$. Hence that base is a point. This proves rational connectedness and (15).

If $\pi_1(X)$ is infinite, rational connectedness of the quotient need not follow from this argument. That source class already has the inherited uniform Hodge bound. Even without the finite-fundamental-group assumption, the constructed cyclic quotient is uniruled, so the inherited finite birational quotient theorem places $X$ in its Hodge-bounded class.

### Scope of the reduction

The condition $J>A$ says that some inertia visible in the full normal closure also preserves the chosen intermediate field and survives as a nontrivial automorphism of it. The reduction fails when the inertia only acts between different conjugate copies of $F$, or when its normalizer intersection lies inside $H$.

In particular, if $H$ is self-normalizing, (16) is automatic. This includes the usual primitive nonregular permutation situation. The theorem does not prove that a minimal rationally connected subfield has imprimitive monodromy, nor that some useful inertia group exists. Those would be additional production statements.

## Location of the remaining singularity problem

For any rational map $X\dashrightarrow S$, call an open subset $U\subset X$ a full finite smooth region if there is an open subset $V\subset S$ such that the field inclusion is realized by a finite surjective map $U\to V$ of degree $e$, with both varieties smooth. Let $U_{\rm fin}$ be the union of all such source regions. It is nonempty.

The local theorem gives

$$
\boxed{(U_{\rm fin},e^{-2}B_L|_{U_{\rm fin}})\text{ is }e^{-2}\text{-lc}.}
\tag{19}
$$

Thus every valuation violating this uniform discrepancy bound has center contained in $X\setminus U_{\rm fin}$. This is more precise than treating the log canonical threshold of an arbitrary Galois branch divisor as completely free.

There is a direct relation with the intrinsic extraction divisor. Choose a smooth source-saturated target $S$ as in [extraction-production.md](extraction-production.md#source-divisor-saturation), and let $D_X$ be the represented-sheet divisor defined in [big-extraction-geometry.md](big-extraction-geometry.md#setup). Then

$$
\boxed{\text{the divisorial part of }X\setminus U_{\rm fin}\text{ is exactly }D_X.}
\tag{20}
$$

To prove this, let $P\subset X$ be a prime divisor and let $D\subset S$ be its divisorial center, which exists by saturation. If any normalization prime over $D$ is exceptional over $X$, no neighborhood of the generic point of $P$ can participate in a full finite cover over a neighborhood of the generic point of $D$: uniqueness of finite normalization would require that missing prime to occur on $X$ as well. Thus $P\subset D_X$ excludes the generic point of $P$ from $U_{\rm fin}$.

Conversely, if $D$ has no exceptional extension, all normalization primes above it are represented on $X$. The birational comparison with the normalization is an isomorphism near their generic points. On a common resolution, every other exceptional component has image avoiding the generic point of $D$. Remove those finitely many images and shrink the target neighborhood. The entire finite normalization there is an open subset of smooth $X$, giving a full finite smooth region containing the generic point of $P$. This proves (20).

Equation (20) does not eliminate the additional codimension-two or codimension-three part of the complement. Valuations centered there can still control a global threshold. Nor does it make the generally big divisor $D_X$ nonbig. The prior equality $\kappa(X,D_X)=\kappa_{\rm exc}(X/K)$ remains the appropriate measure of its size.

## Production target after these reductions

Two requirements are now separated.

* If a bounded-degree map can be made a finite morphism between smooth projective varieties while retaining a rationally connected target, both the source branch volume and the normalized canonical volume of its normal closure are uniformly controlled by (3)–(4).
* If actual inertia extends outside $H$ inside its normalizer, the cyclic quotient construction (14)–(18) produces a smaller-degree rationally connected field, or places the source directly in the inherited uniruled-quotient bounded class.

The unresolved optimized map can avoid both mechanisms: it may have self-normalizing source stabilizer, big intrinsic extraction support, and valuations over the nonfinite locus that are not controlled by (19). No argument here shows that this residual configuration exists, or that it is impossible. In particular, minimum degree alone has not been converted into a global branch-threshold or branch-volume bound.

The original uniform Hodge bound remains unresolved. The new progress is a uniform geometric restriction on actual finite normal closures and a concrete inertia condition that produces a lower-degree map of the same source.
