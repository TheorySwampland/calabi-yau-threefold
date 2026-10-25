# Independent nodal attachment obstruction

Date: 2026-10-25. Status: new relative-cone obstruction and uniform local geometric construction, pending separate mathematical review. Commutativity of all rank-two small corners does not imply the existence of a desired joint divisorial face. Even when that face exists, independent attachments can put a degree-five conic contraction in relative rank four. The null-prime cubic and Chern pairing do not bound this independence. The construction below is a family of algebraic local models, not a sequence of compact Calabi–Yau counterexamples.

The subsequent [joint attachment criterion](joint-attachment-conic-blowup.md) and [free conic smoothing theorem](free-conic-smoothing.md) give a positive compact result beyond degree five: an actual joint face for a degree-eight scroll with at least four ordinary transverse attachments on distinct fibres produces a smooth conic blowup and an eligible removal, regardless of the independence of those attachments. Three attachments suffice for a smooth degree-seven conic surface, and only two are needed if that degree-seven divisor already admits a primitive contraction. The numerical and nonproper constructions below do not obstruct these compact theorems.

## The two requirements for a joint model

Suppose a smooth projective Calabi–Yau threefold carries a primitive degree-eight ruled null prime $E$, with ruling class $F$, and ordinary external curves $C_1,C_2,C_3$ meeting $E$ transversely at one point each on distinct ruling fibres. Assume they are contracted by the carried full-ring morphism $f:X\to Y$.

To contract precisely $E$ and these three curves projectively over $Y$, one needs a rational $f$-nef divisor $D$ such that

$$
DF=DC_1=DC_2=DC_3=0,
\tag{1}
$$

and whose zero curves introduce no additional exceptional component. Equivalently, the minimal exposed face containing these classes must have precisely the required geometric support. Once such a rational face exists, relative semiampleness supplies its projective contraction by the [relative Fano-type argument](primitive-cdv-null-prime-finite-residual.md#why-only-finitely-many-chambers-occur-over-the-fixed-target). Merely identifying locally floppable curves does not supply (1).

There is a second independent requirement. Flopping the three external curves blows up the surface at their three attachment points, lowering its degree to five. The vertical conic components have classes

$$
A_i=-C_i,\qquad B_i=F+C_i,\qquad A_i+B_i=F.
\tag{2}
$$

Thus their ambient span is exactly $\langle F,C_1,C_2,C_3\rangle$. If these four classes are independent, the joint contraction has relative rank four. In the smooth conic-blowup scope, this is the maximal-rank case excluded from smoothing by [the tangent-rank theorem](nonprimitive-conic-tangent-rank.md). It does not enter the controlled degree-five relative-rank-two or relative-rank-three branch.

Consequently three attachments are insufficient on their own. A degree-five application needs both a suitable exposed face and a dependence among the attachment classes modulo the ruling direction.

## Pairwise faces need not form a common face

The following elementary cone shows that pairwise commutativity cannot replace the first requirement. In a four-dimensional rational vector space take a basis $F,C_1,C_2,C_3$, put

$$
Q=-F+C_1+C_2+C_3,
\qquad
K=\operatorname{cone}(F,C_1,C_2,C_3,Q).
\tag{3}
$$

The cone is pointed: the functional with value one on each basis vector is positive on all five generators. Every pair $C_i,C_j$ spans an exposed face. Set its two values to zero, set the value on $F$ to one and on the remaining $C_k$ to two; the value on $Q$ is one. Every pair $F,C_i$ also spans an exposed face, by setting its values to zero and the other two component values to one.

Nevertheless a nonnegative functional vanishing on all three $C_i$ must vanish on $F$ and $Q$, since

$$
C_1+C_2+C_3=F+Q.
\tag{4}
$$

Hence the three nodal directions cannot be contracted together by a small face, and a face containing the ruling and all three includes the extra direction $Q$. The intersection labels $EF=-2$, $EC_i=1$ give $EQ=5$, so this cone is not excluded by the sign condition for curves outside the effective divisor.

This is a convex obstruction, not a claimed Calabi–Yau realization. It identifies the missing geometric inference: a theorem must rule out such additional directions before passing from pairwise faces to a prescribed common projective contraction.

## Independent attachment data have no cubic bound

Now consider a joint relative configuration with $F,C_1,\ldots,C_N$ independent and relative cone their positive orthant. Suppose $E$ is a degree-eight scroll, the $C_i$ are disjoint ordinary external curves meeting it once on distinct fibres, and

$$
EF=-2,\qquad EC_i=1.
\tag{5}
$$

Each nodal wall is a single ordinary node, every rank-two nodal face consists of two independent directions, and the corresponding ordinary flops commute. No subset of the nodal curve classes has a relation. After flopping all $N$ curves, (2) holds for every index; the conic vertical rank is $N+1$.

The ordinary flop formulas give

$$
E_N^3=8-N,\qquad c_2(X_N)E_N=-4+2N,
\qquad 2E_N^3+c_2(X_N)E_N=12.
\tag{6}
$$

Thus the rational-surface adjunction identity remains exact for arbitrarily many attachments. For a carried divisor $H$ with $HC_i=0$, the same flop formulas preserve $H^3$, $c_2H$, $H^2E$ and $HE^2$. These identities yield no upper bound on $N$.

The finite chamber condition also supplies no uniform bound here. The component coordinates $v_i=-C_i-F/2$ are independent, so the [conic arrangement construction](degree-five-conic-small-face-arrangement.md#every-relative-chamber-is-an-arrangement-region) gives the product arrangement

$$
u(v_i)=\pm1\quad(1\le i\le N),
\tag{7}
$$

with $3^N$ marked relative chambers. Each individual target has finitely many chambers, while their number grows with the independent attachment rank.

## A uniform algebraic local realization

The independence above is realizable by projective relative morphisms, rather than being only formal intersection data. Fix $C=\mathbf P^1$, an integer $N\ge1$, line bundles $M$ and $B$ with $\deg M=N-4$, and a section

$$
s\in H^0(C,M\otimes K_C^{-2})
$$

with $N$ distinct zeros. In the total space of

$$
V=B\oplus(M\otimes B^{-1})\oplus K_C,
$$

with fibre coordinates $x,y,z$, define

$$
Y_N=\{xy=s z^2\}.
\tag{8}
$$

The equation takes values in $M$. Since $\det V=M\otimes K_C$, adjunction gives $K_{Y_N}\simeq\mathcal O_{Y_N}$. Blowing up the zero section $C$ gives a smooth threefold $X_N^0$ with exceptional conic surface $E_N^0$, smooth because the zeros of $s$ are simple. It has exactly $N$ simple reducible fibres and $(E_N^0)^3=8-N$.

The equation is homogeneous of degree two in the fibre variables. Hence this blowup is the total space of the tautological line bundle $\mathcal O_{E_N^0}(-1)$, which is $K_{E_N^0}$ by crepant adjunction. Pullback identifies its Picard group with that of $E_N^0$. Every rational functional on the surface's vertical curve space is therefore available from an ambient divisor, and the relative rank is $N+1$.

Choose one component $A_i$ in each reducible fibre. They are disjoint $(-1,-1)$-curves. The functional with degree zero on all $A_i$ and degree two on $F$ is relatively nef and positive on all their mates. Relative base point freeness gives their simultaneous projective small contraction, and their ordinary flop is projective over $Y_N$.

On the resulting model the surface is a smooth degree-eight scroll and the $N$ replacement curves are external, transverse attachments on distinct ruling fibres. Their classes together with $F$ are independent. The relative cone is the orthant generated by them, so each selected subcollection is an actual projective relative face. The product chamber description and the cubic calculation above therefore occur in this uniform algebraic local family.

These threefolds are not proper over a point. The compact Calabi–Yau global smoothing criterion is not being applied to them, and their local node smoothings are not claimed to be obstructed. Their role is narrower: local crepant geometry, relative projectivity, finite chamber structure, commutativity and null-prime intersection identities alone allow unbounded independent attachments. A bound in the compact minimum-selector setting must use a further global condition.

## Exact remaining gap

The [rank-two small-removal theorem](rank-two-small-null-prime-budget.md) detects noncommuting small corners. It does not control higher-rank circuits, faces containing a divisorial ruling, or the independence rank in (5). The construction here shows why extending that theorem to a universal attachment bound requires more than finite relative chambers and the cubic/Chern identities.

For the degree-five route, the unresolved implication is precise: produce an exposed joint face with the conic-blowup geometry and at least one relation among the three attachment directions modulo $F$, or prove that an alternative controlled transition must occur before an independent configuration persists. Neither implication follows from pairwise commutation. No compact counterexample or failure of the overall reduction program is asserted.

For at least four attachments to the scroll, [the joint attachment theorem](joint-attachment-conic-blowup.md) removes the rank restriction and proves the blowup geometry from the actual face and transverse incidence assumptions. In that range the remaining requirement is the appropriate global joint face; the compact free-section argument supplies smoothability and null-prime decrease once that face is available.

The [one-prime movable-face theorem](one-prime-movable-face-production.md) now supplies that face under explicit smooth-transverse program and ordinary outside-fibre conditions. Its additional input is the support of the actual relative movable fan: with one prime this is the halfspace $DF\ge0$. A $(-E)$ program and a second divisor annihilating the final conic fibre span give the required global contraction. This conclusion does not follow from the single abstract nef cone used in the example above.
