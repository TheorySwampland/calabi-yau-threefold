# Nodal saturation using rank-two small transitions

Date: 2026-10-25. Status: a well-founded reduction using the established small-transition formula and relative cDV wall exposure, pending separate mathematical review. Allowing rank-two smoothings with zero null-prime label removes every nonordinary small target. The price is controlled by a weighted Hodge potential, rather than requiring the Hodge sum to increase at each individual step.

## The permitted potential

Let \(X\) be a smooth strict projective Calabi–Yau threefold with its carried nef-big Cartier divisor \(H\) and semismall full-ring morphism. Retain the established minimum-transport hypotheses when the carried divisor is an actual minimum of volume greater than forty-eight.

Put

$$
S=h^{1,1}+h^{2,1},\qquad
\Phi=h^{1,1}+5h^{2,1}=5S-4h^{1,1}.
\tag{1}
$$

Permit projective flops over the current carried model and the following actual projective smoothings.

* A primitive small contraction other than a single ordinary double point: \(\Delta h^{1,1}=-1\) and \(\Delta S\ge0\).
* A smoothable small contraction of relative rank two: \(\Delta h^{1,1}=-2\) and \(\Delta S\ge-1\).

These are the [primitive small theorem](small-transition-null-prime-decrease.md#a-primitive-small-contraction-gives-a-new-eligible-step) and [rank-two estimate](rank-two-small-null-prime-budget.md). No nonzero null-prime label is required to perform the smoothing. The label is needed for strict prime-count decrease, not for these existence and Hodge statements.

Both operations strictly lower \(h^{1,1}\) and satisfy

$$
\Delta\Phi=5\Delta S-4\Delta h^{1,1}
\ge
\begin{cases}
4,&\text{primitive},\\
3,&\text{rank two}.
\end{cases}
\tag{2}
$$

The carried Hilbert polynomial and actual minimum are transported as in the accepted small-transition theorem. The null-prime count does not increase, including when its intersection matrix has rank zero.

## A saturated model exists

Among models reachable by a finite sequence of these operations and allowed flops, choose \(X_{\mathrm{sat}}\) with minimal \(h^{1,1}\). Existence follows from positivity and integrality of that Hodge number. Reachability is defined using finite paths, so this is an actual finite reduction. The number of smoothing operations is at most \(h^{1,1}(X)-1\).

On every smooth projective flop model over the carried target of \(X_{\mathrm{sat}}\),

* every primitive small contraction is a single ODP; and
* every rank-two small contraction is nonsmoothable.

Otherwise one more permitted operation would lower \(h^{1,1}\). By the rank-two criterion, the latter statement implies that every such transverse flop fan is a commuting square.

The Hodge-sum loss along this finite reduction need not be zero. What is preserved is

$$
S(X)\le\Phi(X)\le\Phi(X_{\mathrm{sat}})
\le5S(X_{\mathrm{sat}}).
\tag{3}
$$

Thus a uniform endpoint Hodge bound still controls the starting variety without any uniform bound on the number of these operations. This is the same potential as in [the conic transition inequality](conic-transition-weighted-hodge-potential.md). It must not be described as Hodge-sum-nondecreasing saturation.

## Every small target is nodal

Let \(p:X'\to Z\) be any projective small contraction over the carried model from any allowed flop model of \(X_{\mathrm{sat}}\). Then

$$
\boxed{Z\text{ has only ordinary double points.}}
\tag{4}
$$

The target is terminal Gorenstein and hence has isolated cDV singularities. The global wall-exposure construction in [the nonordinary-fibre theorem](nonordinary-small-face-orthogonality.md#global-visibility-of-a-local-wall) applies over \(Z\): the relative movable cone of a small contraction is the entire relative divisor space, and the global projective fan is the restriction of the product of the local cDV fans.

Suppose \(z\in Z\) is nonordinary.

If its exceptional fibre has one component, the corresponding local relative divisor space has rank one. A generic global divisor on that component's annihilator exposes a primitive small contraction on a projective flop model. Its local divisor value at \(z\) is zero, so the entire local fibre is contracted to the same nonordinary target germ. This contradicts primitive saturation. Other isolated points can change under the exposing flops; that does not change the marked zero-parameter quotient at \(z\).

If the fibre has at least two components, choose two retained vertices joined by a Dynkin path with no retained interior vertex. The path gives the three local restricted roots

$$
a,\qquad b,\qquad a+b.
\tag{5}
$$

If their global classes \(a,b\) are proportional, their common global wall has local rank at least two. Its actual primitive contraction therefore has at least two exceptional components and is not a single ODP, again contradicting saturation.

If the global classes are independent, the global relative arrangement exposes a rank-two small face with the three distinct transverse lines

$$
a^\perp,\qquad b^\perp,\qquad(a+b)^\perp.
\tag{6}
$$

Its fan is noncommuting, so the accepted rank-two criterion makes its target smoothable. This contradicts rank-two saturation.

These are exactly the exposure and Dynkin-path arguments of the cited nonordinary-fibre theorem, now used without a divisor-label condition. All cases are excluded, proving (4). The proof concerns an existing small target \(Z\); it does not assume that an arbitrary divisorial local configuration has a globally exposed small face.

## Application to a negative-surface endpoint

Suppose on such a saturated flop model \(E\) is the sole carried exceptional prime, \(-E\) is relatively nef, and \(E\) has negative degree on its generic ruling. Relative base point freeness gives a contraction

$$
p_E:X'\longrightarrow W
\tag{7}
$$

defined by \(-E\). It is small: the only possible exceptional prime over the carried target is \(E\), while \(-E\) has strictly positive degree on its generic ruling. Any divisor contracted by \(p_E\) would also be contracted by the carried morphism.

Therefore (4) applies to \(W\). Every exceptional fibre of (7) is an ordinary small-resolution fibre, even if the total relative rank is large. This supplies nodality of the partial target; it does not bound the number or numerical rank of its nodes.

With several carried primes, the same conclusion holds whenever the chosen nef endpoint divisor has strictly positive degree on every generic exceptional fibre, so that its contraction is small. If it also contracts another prime, (4) cannot be applied to that morphism.

The argument does not prove generation of a relative anticanonical algebra, a reduced-centre blowup description, standardness of a vertical conductor, or a smoothing of the divisorial target. Those remain model-production inputs. It removes the separate nonordinary-small-target obstruction once the stated saturation and smallness conditions hold.
