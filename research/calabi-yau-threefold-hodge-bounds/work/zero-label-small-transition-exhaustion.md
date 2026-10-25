# Exhaustion of a small transition with zero divisor label

Date: 2026-10-25. Status: a well-founded reduction using the accepted primitive small-smoothing theorem, pending separate mathematical review. A Hodge-nondecreasing primitive small transition can be exhausted even when it removes no null prime: its Picard number drops by one. Combining this reduction with movable multicurve exposure excludes the one-prime degree-seven node attachment without transporting its surface through the exposing flops.

## The permitted reduction

Start with a smooth strict projective Calabi–Yau threefold \(X\), a carried nef-big Cartier divisor \(H\), and its full-ring morphism \(f:X\to Y\), with fibres of dimension at most one. In the actual-minimum application assume the established nonfibred-source hypotheses and

$$
H^3=\mu_{\mathrm{mov}}(X)=V>48.
\tag{1}
$$

Allow smooth projective flops over the current carried full-ring model and the following operation: contract a primitive small extremal ray whose target is not a single ordinary double point, then take a sufficiently general projective smoothing of that target.

The accepted [primitive small-transition theorem](small-transition-null-prime-decrease.md#a-primitive-small-contraction-gives-a-new-eligible-step) supplies the smoothing and gives

$$
\Delta h^{1,1}=-1,\qquad
\Delta S\ge0,\qquad
e_{\mathrm{new}}\le e_{\mathrm{old}},
\qquad S=h^{1,1}+h^{2,1}.
\tag{2}
$$

The last inequality is the rank-zero case of the same small-transition count theorem. Thus the operation is available even when every contracted curve has intersection zero with every carried null prime. It preserves the carried Hilbert polynomial and, under (1), the actual minimum. The exceptional-curve intersection matrix need not have positive rank.

## A finite saturated choice

Consider all smooth models reachable by a finite sequence of the preceding operations and allowed flops. This set is nonempty. Choose a member \(X_{\mathrm{sat}}\) with the least possible \(h^{1,1}\); this is possible because \(h^{1,1}\) is a positive integer.

If any smooth projective flop model of \(X_{\mathrm{sat}}\) over its carried full-ring model had a primitive small contraction other than the single-ODP case, applying (2) would give another reachable model with smaller \(h^{1,1}\). Therefore

$$
\boxed{\text{Every primitive small contraction on every such flop model is a single ODP.}}
\tag{3}
$$

By definition of reachability, the chosen member is reached by a finite path. Every smoothing on that path lowers \(h^{1,1}\) by one, while flops leave it unchanged. The number of these smoothing operations is at most \(h^{1,1}(X)-1\). This bound need not be uniform over the original class: none of the operations loses Hodge sum. In particular

$$
S(X)\le S(X_{\mathrm{sat}}),\qquad
e(X_{\mathrm{sat}})\le e(X).
\tag{4}
$$

This strengthens the weaker residual statement that a nonordinary small ray must be orthogonal to every null prime. After saturation, no such primitive ray remains, including an orthogonal one.

If a later positive-cost removal decreases the null-prime count, this saturation may be performed again. Each stage is finite. If the positive-cost removals each lose at most four and decrease \(e\), their combined loss remains at most \(4e(X)\); the interspersed operations (2) add no loss. A uniform bound on the number of zero-label operations is unnecessary.

## Exclusion of a repeated movable numerical line

Work on any smooth projective flop model of the saturated variety in the finite relative chamber framework. Suppose there are two distinct fibre components with numerical classes on the same positive line \(\mathbf R\alpha\). If

$$
\alpha^\perp\cap\operatorname{Mov}(X/Y)^\circ
\tag{5}
$$

contains a relatively open set positive on the generic contracted curves of every exceptional prime, then [movable multicurve exposure](movable-orthogonal-multicurve-wall.md) gives an actual projective primitive small contraction on a further flop model with at least two exceptional components.

Its target is not a single ODP, contradicting (3). Thus the saturated model has no such repeated numerical line. This is a consequence of the proved exposure theorem, rather than an assertion that arbitrary pairs of local curves define a global face.

## The one-prime degree-seven node attachment

Suppose a saturated flop model has only one carried null prime \(E\), and \(E\) has the primitive smooth rational degree-seven conic geometry. Let \(A+B=F\) be its reducible fibre. Assume an ordinary external curve \(C\) meets the node of that fibre transversely to \(E\), as in [the attachment calculation](degree-seven-node-attachment-neutral-repair.md).

After flopping \(C\), the transformed surface has two distinct disjoint fibre components satisfying

$$
[A']=[B']=\alpha=F/2+[C],\qquad
E'\alpha=0,\qquad E'F=-2.
\tag{6}
$$

In particular \(F\) and \(\alpha\) are independent. Since \(E'\) is the sole exceptional prime, the relative movable interior is characterized by \(D F>0\). Thus

$$
\alpha^\perp\cap\{D:D F>0\}
\tag{7}
$$

is nonempty and supplies (5). The multicurve theorem contradicts saturation.

Consequently this node attachment cannot occur on the saturated one-prime model. No assumption that \(\alpha\) was already extremal on the immediate post-flop model is needed. Nor is it necessary to preserve the marked degree-six surface through the later exposing flops: the first actual primitive small smoothing alone contradicts the minimal choice of \(h^{1,1}\).

Where the image centre is smooth, the [ordinary-flop Stein calculation](ordinary-flop-centre-conductor-cost.md) supplies the intersection-one condition for an external ordinary curve. The attachment argument still uses the specified primitive degree-seven geometry and node placement.

## Remaining restriction

The reduction does not exclude every single ordinary curve or every nonprimitive nodal circuit. A circuit with independent numerical lines can have only single-ODP primitive faces, so (3) does not itself smooth that circuit or bound its Hodge loss.

It also does not settle repeated attachments to a degree-eight ruling fibre, attachment at a smooth point of an already reducible fibre, nonnormal-centre behaviour, or normal-conic category closure after an internal flop. In the multiple-prime situation, the movable-interior condition (5) remains substantive. The new conclusion is the unconditional use of zero-label primitive nondecreasing operations, and the resulting removal of the one-prime degree-seven node-attachment hypothesis after saturation.
