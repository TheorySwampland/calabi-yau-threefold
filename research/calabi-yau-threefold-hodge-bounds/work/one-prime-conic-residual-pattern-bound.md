# A finite conic residual for one null prime

Date: 2026-10-25. Status: new consequence of the actual one-prime movable-cone reduction and the local conic flop geometry, pending separate mathematical review. In the clean ordinary scope, failure of the new removal leaves at most three simple conic fibres, at most four relative curve directions involving the divisor, and at most twenty-seven local configurations of that divisor across the fixed-target flop models. This does not bound the separate ordinary-node directions disjoint from it.

## Result

Let $f:X\to Y$ be the carried projective birational morphism from a smooth strict Calabi–Yau threefold, with fibres of dimension at most one. Suppose it has exactly one exceptional prime divisor $E$.

Assume the [one-prime movable-face reduction](one-prime-movable-face-production.md) reaches a smooth projective flop model $X_*$ on which

$$
-E_*\text{ is nef over }Y,
\qquad
E_*\longrightarrow C
\text{ is a smooth rational conic surface with }N\text{ simple line-pair fibres}.
\tag{1}
$$

Retain that theorem's ordinary outside-fibre hypothesis: every exceptional curve outside $E_*$ is an isolated ordinary-node curve, and each such fibre is disjoint from $E_*$. These conclusions hold under its stated clean transverse hypotheses on the negative steps of the $(-E)$ program; they are not inferred from primitive and rank-two exhaustion alone.

If no controlled conic removal exists, then

$$
\boxed{N\le3,\qquad E_*^3=8-N\ge5.}
\tag{2}
$$

Let $V_E$ be the span of the vertical curve classes of $E_*$ in $N_1(X_*/Y)_{\mathbf Q}$. It satisfies

$$
\boxed{\dim V_E\le N+1\le4.}
\tag{3}
$$

Across all smooth projective flop models over the same $Y$, the restrictions of the models to a neighborhood of the exceptional divisor have at most

$$
\boxed{3^N\le27}
\tag{4}
$$

possible marked configurations. Every flop which changes the divisor is supported over one of its original $N$ marked fibres. Its curve class lies in $V_E$, and there are at most $2N\le6$ such unoriented wall classes.

The full relative Picard rank and the total number of chambers need not be bounded by (3)–(4): outside nodes and their global numerical relations remain separate.

## From the actual program to a small discriminant

The movable-face theorem starts with the actual Calabi–Yau contraction, rather than an arbitrary rational cone. With one prime, the relative movable cone is the halfspace defined by nonnegative degree on its generic divisorial fibre. In particular $-E$ belongs to its interior. A relative $(-E)$ divisor MMP therefore ends on a smooth flop model with $-E_*$ nef.

Under the clean hypothesis, each negative ordinary flop blows up the surface at one point of a previously smooth ruling fibre. If the initial number of simple fibres was $N_0$ and $k$ attachments were absorbed, then

$$
N=N_0+k,\qquad E_*^3=8-N.
\tag{5}
$$

Nefness isolates the divisor from the outside curves. If $B$ is a curve contracted by $f$ and is not contained in $E_*$, effectivity and nefness give

$$
0\le E_*B\le0.
\tag{6}
$$

Since $E_*$ is an effective Cartier divisor, zero degree on the complete curve $B$ means that $B$ does not meet it. Thus outside contracted curves are disjoint from $E_*$.

The movable-face theorem chooses a rational class annihilating $V_E$ and uses relative flops of those disjoint outside curves to make it nef. Its contraction has relative curve space exactly $V_E$, and its exceptional locus consists of $E_*$ and those outside node curves whose classes lie in $V_E$. The [mixed conic and node smoothing theorem](conic-node-span-removal.md) and [prime-decrease theorem](conic-node-null-prime-decrease.md) then give an actual removal whenever $N\ge4$, with cost at most four. This proves (2).

This deduction produces the required face by the actual relative MMP. An initially exposed joint face of the divisor and all attachments is not assumed.

## The local support separates

The images of the outside node curves are disjoint from $C=f(E_*)$. Otherwise the fibre over a point of $C$ would be the disjoint union of a nonempty vertical fibre of $E_*$ and at least one outside curve. This would contradict connectedness of the fibres of the proper birational map to normal $Y$.

Choose disjoint neighborhoods of $C$ and of the outside node points. Over the first neighborhood, the entire exceptional locus is $E_*$, and $-E_*$ is relatively ample, since it has degree two on a smooth conic and degree one on each component of a line pair. The [reduced-centre blowup criterion](joint-attachment-conic-blowup.md#a-reduced-centre-blowup-criterion) applies on this neighborhood. In particular $C$ is smooth and the contraction is the blowup of its reduced centre. At its marked points the local equation is

$$
xy-tz^2=0.
\tag{7}
$$

Over each outside point the contraction is the ordinary node small resolution.

Every flop over $Y$ is an isomorphism away from its exceptional fibres. The local modifications over the neighborhood of $C$ and the outside node neighborhoods therefore have disjoint geometric supports. Global numerical conditions can restrict which combinations are projective, but cannot create new local configurations over $C$.

## Three configurations at a simple conic fibre

Write the two components of the $i$th marked fibre on $X_*$ as

$$
A_i+B_i=F,
\tag{8}
$$

where $F$ is the smooth ruling class. Both $A_i$ and $B_i$ are ordinary curves in the smooth threefold.

There are three marked smooth crepant models of the germ (7) retaining the generic divisorial resolution:

* the conic blowup, with both components in the surface;
* the ordinary flop of $A_i$, with its replacement external to the transformed smooth ruled surface;
* the ordinary flop of $B_i$, with the analogous external replacement.

The ordinary flop contracts the corresponding $(-1)$-curve on the surface, and the other component becomes a smooth ruling fibre. Consequently it cannot be flopped independently as a small contraction in that local model: its class moves across the surface. Returning to the conic model and flopping the other component gives the third configuration. There is no fourth one.

Equivalently, normalize a relative divisor by $D(F)=2$ and write

$$
v_i=A_i-F/2,\qquad u_i=D(v_i).
\tag{9}
$$

The three local ample regions are $u_i<-1$, $-1<u_i<1$, and $u_i>1$. This is the local component calculation underlying [the conic arrangement theorem](degree-five-conic-small-face-arrangement.md#every-relative-chamber-is-an-arrangement-region); it applies independently at each simple fibre and does not use a global degree-five assumption.

The local choices at distinct marked points have disjoint supports. Their product has exactly $3^N$ possibilities before imposing projectivity or numerical identifications. The actual projective models form a subset of that product, proving (4).

The only small walls which affect the divisor are those for $A_i$ and $B_i$. Their classes, up to sign under the fixed marking, lie in

$$
V_E=\operatorname{span}_{\mathbf Q}
\{F,A_1,\ldots,A_N\}.
\tag{10}
$$

This proves (3) and the bound of $2N$ on unoriented wall classes. If $N=0$, there is no divisor-changing small wall; the ruling direction itself still spans a one-dimensional divisorial curve space.

## Numerical range and the remaining direction

At each marked point, moving from the conic model to either external-curve model blows down one point of the surface. Therefore a model with $a$ such local external choices has

$$
(E')^3=8-N+a,\qquad 0\le a\le N.
\tag{11}
$$

The transformed divisor remains smooth and rational in these three local models, so adjunction gives $c_2(X')E'=12-2(E')^3$. Thus its cubic and Chern data also range over finitely many values:

$$
8-N\le(E')^3\le8,\qquad
-4\le c_2(X')E'\le2N-4.
\tag{12}
$$

Outside ordinary-node flops leave this surface geometry and these pairings unchanged, because their supports are disjoint from it.

The theorem supplies a bounded divisor-associated residual in the clean one-prime scope. It does not bound the number or rank of outside node classes, including those orthogonal to $E_*$ and the higher circuits among them. It also does not show that an arbitrary $(-E)$ program is clean: tangential intersections, repeated attachment fibres, nonnormal intermediate surfaces, and nonordinary outside fibres still require additional arguments. With several null primes, the movable support has several divisorial inequalities and the one-prime isolation argument does not apply without further work.

The remaining global task is therefore more precise than an unrestricted search for a joint face. In this scope the face is constructed and the divisor-changing possibilities are bounded; outside it one must control the irregular steps or the interaction of several divisors. No absolute Hodge bound is asserted.

None of the face production, mixed conic smoothing, or finite-pattern argument assumes a lower bound on $c_2(X)H$. They therefore remain available in the residual low-Chern frontier $J=(c_2(X)H-2H^3)/4\le-3$, whenever the stated one-prime, clean-wall and ordinary outside-fibre conditions hold. Preservation of the actual minimum uses the existing nonfibred-source transport above volume $48$; the one-prime conclusion itself does not use the high-Chern branch.
