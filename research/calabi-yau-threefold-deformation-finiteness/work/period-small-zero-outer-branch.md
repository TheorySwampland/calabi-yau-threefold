# Small zero-outer branches beside the MUM cluster

Date: 2026-10-16. Batch 35. This classifies the two-conifold branches and the relevant three-conifold energy profiles outside the original MUM's maximal finite-edge cluster. In the remaining single-positive-branch configuration, a three-conifold zero-outer branch has total middle degree exactly \(1/2\) or \(1\). The latter is a terminal Markov triple. The statements apply to arbitrary transported markings of the full ten-puncture family; they do not assume the zero parabolic cohomology of the earlier fixed six-puncture restriction.

## Degree and orientation

Let \(\mathcal B\) be a stable branch containing \(l\) original positive primitive conifolds, with one outgoing node, and suppose every component of \(\mathcal B\) has zero outer Higgs arrow. Set

\[
B_{\mathcal B}=\sum_{v\in\mathcal B}b_v,
\qquad b_v=\operatorname{pardeg}E_v^{2,1}.
\]

Because the outer arrow vanishes, \(b_v\) is the nonnegative middle-arrow energy. The stable-tree identity and the middle-arrow inequality give

\[
\sum_{v\in\mathcal B}\kappa_v=l-1,
\qquad
\Delta_{\mathcal B}:=\sum_{v\in\mathcal B}(\kappa_v-2b_v)
=l-1-2B_{\mathcal B}\ge0.
\tag{1}
\]

The [top-character propagation theorem](period-zero-outer-tree-propagation.md#top-characters-on-an-arbitrary-rooted-subtree) makes the top character one at every original puncture, internal node, and outgoing boundary of this all-zero-outer branch. Its outer real plane is therefore trivial on every component. All nontrivial limiting peripheral monodromy acts on the middle symplectic plane.

The [constant MUM-cluster theorem](period-mum-finite-cluster-constant.md) makes the cluster's total defect equal to its positive integer \(c=\sum\kappa_v\). The [global defect](period-global-carrier-budget.md#a-global-defect-of-two) is two, so \(c=1\) or \(2\). Every branch in this note consequently satisfies

\[
\Delta_{\mathcal B}\le2-c\le1.
\tag{2}
\]

For a product \(P\) of the branch's original conifold monodromies, the branch sees the boundary \(P^{-1}\); the MUM-cluster side sees \(P\). We use \(\tau_v=I+N_v\), \(N_v=vv^{\mathsf T}J\), and polarization \(S=-J\). A positive rank-one logarithm has primitive form \(S(x,N_vx)=\omega(v,x)^2\ge0\).

## Two conifolds

Write \(P=\tau_u\tau_v\) and \(m=\omega(u,v)\in\mathbb Z\). Its characteristic polynomial is

\[
\chi_P(X)=(X-1)^2\bigl(X^2-(2-m^2)X+1\bigr).
\tag{3}
\]

Unit-modulus node spectrum forces \(m=0,\pm1,\pm2\). A two-conifold branch is a single three-point component. Its complete necessary profile is

| Pairing | Exact boundary product \(P\) | Pure middle degree \(B_{\mathcal B}\) | Defect \(\Delta_{\mathcal B}\) |
| --- | --- | ---: | ---: |
| \(m=0\) | Positive square-zero unipotent, rank one or two | \(0\) | \(1\) |
| \(|m|=1\) | Finite of order six | \(1/6\) | \(2/3\) |
| \(|m|=2\) | Eigenvalues \(1,1,-1,-1\), with a negative rank-one square | \(1/2\) | \(0\) |

For \(m=0\), the transvections commute and their semisimplification is trivial. Their product is

\[
P=I+N_u+N_v.
\]

The two nonzero positive forms cannot cancel. Its displacement has rank one when the vectors are parallel, and rank two otherwise. Primitivity makes parallel vectors equal up to sign. The pure polarized limit is constant, so its degree is zero.

For \(m\ne0\), the two vectors span a nondegenerate plane. The exact representation is irreducible on this plane and trivial on its orthogonal complement. Its nonconstant rank-two factor survives in the pure limit. The finite order-six branch boundary has middle Hodge weight \(1/6\), in the [positive period-action convention](period-actual-finite-cluster.md#phase-convention). Since \(0<b\le1/2\), its degree is \(1/6\). For \(|m|=2\), putting \(z=u+(m/2)v\) gives

\[
P^2=I-2N_z,
\qquad P^{-2}=I+2N_z.
\tag{4}
\]

The branch boundary is thus a positive middle cusp after a double cover. Its middle weight is \(1/2\), so \(0<b\le1/2\) forces \(b=1/2\).

The finite row cannot be a branch directly outside the maximal MUM finite-edge cluster: its attachment edge would belong to that cluster. Both other rows have genuinely infinite-order exact attachment monodromy, including the commuting row whose pure limit is trivial. In particular,

\[
\boxed{c=2\text{ and an exterior }C^2\text{ branch}
\quad\Longrightarrow\quad |m|=2,\ B_{\mathcal B}=1/2.}
\tag{5}
\]

## An unsplit three-conifold branch

Suppose first that the branch is one four-point component. Write

\[
P=\tau_u\tau_v\tau_w,
\qquad p=\omega(u,v),\quad q=\omega(v,w),\quad r=\omega(u,w),
\]

\[
D=p^2+q^2+r^2+pqr.
\tag{6}
\]

The general product formula is

\[
\chi_P(X)=(X-1)^2\bigl(X^2-(2-D)X+1\bigr).
\tag{7}
\]

If all pairings vanish, the group is unipotent and its semisimplification is trivial. Otherwise the span is either a symplectic plane or a coisotropic three-plane. In the latter case its radical line is fixed, and its semisimplification is two trivial lines plus the irreducible symplectic quotient. Thus in both cases a nonconstant pure limit has a single rank-two middle factor.

These assertions remain valid for varying integral transported tuples. In a real symplectic normalization, bounded positive transvection matrices give bounded vanishing vectors, since \(N_vJ^{-1}=vv^{\mathsf T}\). The traces of products of two peripheral generators converge; their values \(4-p^2,4-q^2,4-r^2\) are integers, so the pairings stabilize up to finitely many signs. A nonzero stabilized pairing anchors a nondegenerate limiting plane. The limiting vanishing vectors lie in the middle plane, because the outer factor is trivial, and retain the same pairings. They therefore identify the signed irreducible rank-two quotient with the pure middle system. This retains the quotient's primitive signs as well as its character; it is stronger than comparing only the outgoing characteristic polynomial.

Integral unit spectrum gives \(D\in\{0,1,2,3,4\}\). The [integral triple calculation](period-three-positive-node-sign.md#integral-small-trace) excludes \(D=3\); for \(D=1,2\), the branch's middle weights are respectively \(1/6,1/4\). The inverse boundary and the change from outer to middle Hodge sign cancel: the middle weight of \(P^{-1}\) equals the outer weight of \(P\) in that calculation. Since the other three weights are zero and \(0<b\le1\), these cases have

\[
b=1/6\quad\text{or}\quad b=1/4.
\tag{8}
\]

Their defects are \(5/3\) and \(3/2\), so (2) excludes both. The remaining nonconstant possibilities are therefore

\[
\boxed{(D,b,\Delta_{\mathcal B})=(0,1,0)
\quad\text{or}\quad(4,1/2,1).}
\tag{9}
\]

For \(D=0\), the middle boundary is unipotent and \(b\) is a positive integer at most one. For \(D=4\), its two eigenvalues are \(-1\), making \(b\) a positive half-integer at most one. This proves the degree assertions without an existence assumption for either variation.

## The half-degree triple

For an unsplit polarized triple with \(D=4\), the complete allowed integral pairing list is

| Absolute pairing multiset | Product sign | Middle boundary in branch orientation |
| --- | --- | --- |
| \(\{0,0,2\}\) | \(pqr=0\) | A positive cusp after squaring |
| \(\{1,1,1\}\) | \(pqr=1\) | A positive cusp after squaring |
| \(\{1,1,2\}\) | \(pqr=-2\) | A positive cusp after squaring |
| \(\{2,2,2\}\) | \(pqr=-8\) | \(-I\) |

Here all \(|p|,|q|,|r|\le2\). Substitution in (6) gives the displayed finite list. The first row requires a three-dimensional span: the vector pairing trivially with both independent remaining vectors is the radical vector, and disappears on the middle quotient.

For completeness, the noncompact part of \(D=4\) cannot supply an unsplit polarized branch. The triple discriminant is \((p^2-4)(q^2-4)\), cyclically, so any pairing exceeding two forces every absolute pairing to be at least two. The [square primitive-form calculation](period-three-positive-node-sign.md#the-negative-eigenvalue) then makes the logarithm of \(P^2\) positive on the \(-1\) middle primary plane. Equivalently, on the quotient its quadratic form evaluates at the projected \(u\) as \(2(q^2-4)\), and one can choose an index with value strictly positive. The inverse boundary has the negative middle-cusp sign. Its irreducible middle character retains that logarithm, contradicting polarization.

In the compact list, the same formula gives the negative sign for \(P^2\) on the middle plane, except for the last row where it is zero. The branch inverse therefore has the stated positive sign. If the span is two-dimensional, the last row gives \(P=-I\) on that plane and identity on its complement: the exact attachment has order two and joins the MUM finite cluster, so is unavailable as an exterior branch. With a three-dimensional span, put

\[
z=q u-r v+p w\ne0.
\]

In the last row the exact product instead satisfies \(P^2=I+N_z/2\). It has infinite order even though its middle quotient boundary is \(-I\). This distinction is essential for the maximal-cluster definition.

The compact list concerns an unsplit triple. It is not imposed on three conifold vectors transported across a further infinite-order internal collar.

## A split three-conifold branch

A stable four-ended tree has at most two components. Thus a split \(C^3\) branch consists of a terminal two-conifold leaf and a three-point root carrying the remaining conifold and the outgoing boundary. Let their middle degrees be \(b_L,b_R\). The pair classification gives three cases.

* For pair pairing zero, \(b_L=0\) and \(b_R\le1/2\), hence \(B_{\mathcal B}\le1/2\).
* For absolute pair pairing one, \(b_L=1/6\). The exact finite edge compares the endpoint flags, so the root middle weight there is \(5/6\). The middle arrow \(M\to M^{-1}K_{\log}\) has local fractional vanishing at least \(1/3\): on an orbifold chart its coefficient transforms by the character of weight \(-2(5/6)\equiv1/3\). Consequently \(1-2b_R\ge1/3\), so \(b_R\le1/3\) and again \(B_{\mathcal B}\le1/2\).
* For absolute pair pairing two, \(b_L=1/2\). The root sees the opposite sign in (4). Its top character is one, so the \(-1\) primary plane is its middle plane; polarization forces that negative logarithm to disappear, leaving \(-I\) on the middle plane. The root's retained original conifold is either identity or a positive transvection. If nonidentity, the three-point relation makes the outgoing middle monodromy minus its inverse, with negative logarithm after squaring, which is impossible. The conifold therefore becomes identity, the root group is finite cyclic, and \(b_R=0\).

Thus every split triple satisfies

\[
B_{\mathcal B}\le1/2,
\qquad\Delta_{\mathcal B}\ge1.
\tag{10}
\]

Combining with (2), an allowed split exterior triple must have

\[
\boxed{c=1,\quad B_{\mathcal B}=1/2,\quad
\Delta_{\mathcal B}=1.}
\tag{11}
\]

The three pair rows then require respectively

\[
(b_L,b_R)=(0,1/2),\quad(1/6,1/3),\quad(1/2,0).
\tag{12}
\]

In every row the exact outgoing characteristic polynomial is \((X-1)^2(X+1)^2\). For the first row this follows from \(b_R=1/2\), since its other two middle weights are zero. For the second, \(b_R\equiv5/6+\eta_{\mathrm{out}}\pmod{\mathbb Z}\) forces \(\eta_{\mathrm{out}}=1/2\). For the third the root relation directly gives middle matrix \(-I\). The exterior attachment must still have actual infinite order; a finite semisimplified outgoing matrix does not contradict that requirement.

These are necessary profiles. No simultaneous plumbing realization of the component variations is asserted.

## The zero-defect triple

If \(\Delta_{\mathcal B}=0\), (10) excludes splitting, and (9) gives \(b=1\). The middle arrow on the four-point component has degree-zero divisor, hence is an isomorphism. Every original conifold survives in the middle system: identity monodromy would force a zero residue and hence a zero of this logarithmic arrow. Its middle node is likewise a nontrivial positive unipotent.

The pairings consequently obey the nonzero Markov relation

\[
\boxed{p^2+q^2+r^2+pqr=0,
\qquad |p|,|q|,|r|\ge3.}
\tag{13}
\]

The lower bound is elementary. A zero entry forces all three to vanish; an entry of absolute value one gives a positive-definite quadratic form equal to \(-1\); an entry of absolute value two gives a square equal to \(-4\). Each is impossible for a nonconstant middle system.

There are two possible exact boundary types, according to the span of the three original vectors.

| Span | Exact product \(P\), seen from the MUM cluster | Branch middle boundary |
| --- | --- | --- |
| Symplectic plane | Nonidentity negative rank-one unipotent | Positive rank-one unipotent |
| Coisotropic three-plane | Positive regular MUM, with \((P-I)^3=N_z\) | Positive rank-one unipotent after semisimplification |

In the second row \(z=q u-r v+p w\ne0\). Both claims follow from the [triple polynomial identity](period-three-positive-node-sign.md#product-formula). In dimension two, the signed rank-one calculation is \(S(u,Pu)=-q^2<0\). In dimension three, the product has rank-three displacement and its cubic is exactly \(N_z\), giving the positive MUM sign. Its radical quotient still has the negative rank-one product, so the inverse middle boundary is positive.

No further internal marking permits a stable pair cut. The new geometric triple still has the same nonconstant rank-two quotient and unipotent total product, so its integral pairings again satisfy (13). Every pair product has reciprocal trace \(2-m^2\le-7\), incompatible with a quasi-unipotent node. This proves the terminal assertion without a bounded-braid assumption.

In particular,

\[
\boxed{c=2\text{ and an exterior }C^3\text{ branch}
\quad\Longrightarrow\quad
\text{an unsplit terminal Markov triple with }B_{\mathcal B}=1.}
\tag{14}
\]

## Consequence for the single positive branch

The preceding proof gives the complete small-branch energy alternatives needed by the [global single-carrier reduction](period-single-carrier-global-reduction.md):

| Exterior zero-outer branch | Total middle degree | Total defect | Additional requirement |
| --- | ---: | ---: | --- |
| \(C^2\), commuting | \(0\) | \(1\) | Only \(c=1\) |
| \(C^2\), absolute pairing two | \(1/2\) | \(0\) | Allowed for \(c=1,2\) |
| \(C^3\), half-degree | \(1/2\) | \(1\) | Only \(c=1\); outgoing \((X-1)^2(X+1)^2\) |
| \(C^3\), Markov | \(1\) | \(0\) | Terminal, unsplit |

For \(c=1\), a commuting \(C^2\) or half-degree \(C^3\) consumes the remaining global defect one. Every component in the positive branch must then have middle arrow an isomorphism. For \(c=2\), all exterior defects vanish; every \(C^2\) is the absolute-pairing-two leaf and every \(C^3\) is the terminal Markov leaf.

The sole additional small outside branch allowed by the marking count is a zero-outer \(C^4\) beside a positive \(C^5\), with \(c=1\). Formula (1) gives only

\[
1\le B_{C^4}\le3/2.
\tag{15}
\]

No classification of that four-conifold branch is claimed here. The note also does not rule out the two exact Markov boundary types in (14), compare Hodge frames across their infinite-order attachments, or bound the original parameter.
