# Pure quotient character and equivariant deformation

Date: 2026-10-14. Status: new deduction from the completed fixed-point theorem, pending separate independent review.

## Result

Let \(X\) be a smooth strict complex projective Calabi–Yau threefold and let \(G=\langle g\rangle\subset\operatorname{Aut}(X)\) be nontrivial, finite, and faithful on \(H^0(K_X)\). Suppose \(X/G\) is nonuniruled. Write \(\chi\) for the volume character, \(n=|G|\), \(\rho=h^{1,1}(X)\), \(h=h^{2,1}(X)\), and

\[
u=\dim H^1(X,T_X)^G,\qquad
p_{-1}=\dim H^{1,1}(X)_{\chi^{-1}}.
\]

Then

\[
\boxed{h=nu+\rho-np_{-1}-n\delta_n,}
\tag{1}
\]

where

| \(n\) | \(2\) | \(3\) | \(4\) | \(5\) | \(6\) | \(8\) | \(10\) | \(12\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| \(\delta_n\) | \(3\) | \(1\) | \(1\) | \(0\) | \(1\) | \(0\) | \(0\) | \(0\) |

In particular,

\[
h\le nu+\rho\le12u+\rho.
\tag{2}
\]

Thus \(\rho\le R\) and \(u\le U\) imply the explicit Hodge-sum bound \(h+\rho\le2R+12U\) within this class. Conversely, Hodge growth at bounded Picard rank forces growth of the actual equivariant tangent space.

The number \(u\) is the dimension of the local deformation space of the pair with its given finite action. The smooth Calabi–Yau deformation germ is unobstructed; since \(H^0(T_X)=0\), its universal property gives the action of \(G\) on this germ, and the fixed germ represents deformations with the action. A finite action on a smooth analytic germ is linearizable by averaging local coordinates, so that fixed germ is smooth of dimension \(u\). No identification of \(u\) with invariant \(H^{2,1}\) is made.

## Uniform tangent character

The [pure quotient theorem](pure-nonsymplectic-quotient-residual.md) already gives the possible orders, the eight necessary stabilizer baskets, and terminal tangent weights

\[
(\xi,\xi^a,\xi^{-a}),\qquad (a,r)=1
\]

at a point with stabilizer of order \(r\), where \(\xi\) is the local volume character. The primary fixed-point input is [Favale, Lemma 1.1 and Theorem 1.2](https://arxiv.org/pdf/1306.3555#page=3). We now use the full generator identity rather than only its average.

Put \(\zeta=\chi(g)\), and let \(N_n=\#\operatorname{Fix}(g)\). The holomorphic Lefschetz formula for \(\mathcal O_X\), after multiplying by \(1-\zeta\), is

\[
\sum_{x\in\operatorname{Fix}(g)}
\frac1{2-\zeta^{a_x}-\zeta^{-a_x}}
=2-\zeta-\zeta^{-1}.
\tag{3}
\]

The tangent pair only depends on \(a_x\) up to sign. For \(n=2,3,4,6\), there is one such unit class. For each remaining order there are two. Their positive real denominators and the known fixed-point counts are

| \(n\) | \(N_n\) | Smaller denominator | Larger denominator | Forced \(a_x\) up to sign |
| --- | ---: | --- | --- | ---: |
| \(5\) | \(5\) | \((5-\sqrt5)/2\) | \((5+\sqrt5)/2\) | \(2\) |
| \(8\) | \(2\) | \(2-\sqrt2\) | \(2+\sqrt2\) | \(3\) |
| \(10\) | \(1\) | \((3-\sqrt5)/2\) | \((3+\sqrt5)/2\) | \(3\) |
| \(12\) | \(1\) | \(2-\sqrt3\) | \(2+\sqrt3\) | \(5\) |

In every row, \(N_n\) divided by the larger denominator equals the right side of (3), namely the smaller denominator. Every summand is at least the reciprocal of the larger denominator. Equality therefore forces every fixed point to use that larger denominator.

Set

\[
\begin{array}{c|rrrrrrrr}
n&2&3&4&5&6&8&10&12\\\hline
a_n&1&1&1&2&1&3&3&5.
\end{array}
\tag{4}
\]

These choices are compatible with all proper stabilizers in the known baskets. The only proper stabilizer with more than one unit class up to sign is order five inside order ten; applying the order-five argument to that subgroup forces \(a=\pm2\), which is \(\pm3\) modulo five. All the other proper orders are two, three, or four and have a unique unit class up to sign.

Consequently, for every nonidentity \(g^k\), all its fixed points have the same unordered tangent eigenvalues

\[
\boxed{(\zeta^k,\zeta^{a_nk},\zeta^{-a_nk}).}
\tag{5}
\]

This determines the tangent characters, not merely the stabilizer orders. It is a necessary local classification and does not prove existence for each order.

## Full virtual character

Let \(P=H^{1,1}(X)\), \(Q=H^{2,1}(X)\), viewed as complex \(G\)-representations. For a nonidentity element, the equivariant holomorphic Euler characteristic of \(\Omega_X^1\) is

\[
L(g^k,\Omega_X^1)
=-\operatorname{tr}(g^k|P)+\operatorname{tr}(g^k|Q^\vee).
\]

Here \(H^{1,2}\) is the conjugate, hence dual, representation to \(H^{2,1}\). The vanishing of the other sheaf cohomology groups uses strictness.

At each fixed point, the numerator in the holomorphic Lefschetz formula is the cotangent trace. In the pullback convention it is \(\zeta^k+\zeta^{a_nk}+\zeta^{-a_nk}\), the same for every point by (5). Multiplying the already known formula for \(\mathcal O_X\) gives

\[
L(g^k,\Omega_X^1)
=(\zeta^k+\zeta^{a_nk}+\zeta^{-a_nk})(1-\zeta^{-k}).
\tag{6}
\]

Define the integral virtual character

\[
V_n=(\chi+\chi^{a_n}+\chi^{-a_n})(1-\chi^{-1}).
\]

The virtual representation \(Q^\vee-P-V_n\) has zero character on every nonidentity element. Every irreducible multiplicity of such a virtual representation is the same integer: its character inner product with any \(\chi^j\) is its value at the identity divided by \(n\). Therefore it is an integral multiple of the regular representation:

\[
\boxed{
Q^\vee=P+V_n+\frac{h-\rho}{n}\operatorname{Reg}_G.
}
\tag{7}
\]

In particular, \(n\mid(h-\rho)\). This is a full representation identity, stronger than the invariant Euler relation in the preceding note.

Contraction with the volume form identifies \(H^1(T_X)^G\) with \(Q_\chi\): the contraction map multiplies characters by \(\chi\). Thus \(u\) is the \(\chi^{-1}\)-multiplicity of \(Q^\vee\). The \(\chi^{-1}\)-coefficient of \(V_n\) is exactly \(\delta_n\) in the table. Taking this coefficient in (7) proves (1).

## Picard rank one

If \(\rho=1\), the ample ray is fixed, so \(P\) is trivial and \(p_{-1}=0\). Nonnegativity of every multiplicity in (7) gives the following additional necessary restrictions.

| \(n\) | \(h\) in terms of \(u\) | Minimum \(u\) | Minimum \(h\) |
| --- | --- | ---: | ---: |
| \(2\) | \(2u-5\) | \(5\) | \(5\) |
| \(3\) | \(3u-2\) | \(2\) | \(4\) |
| \(4\) | \(4u-3\) | \(2\) | \(5\) |
| \(5\) | \(5u+1\) | \(0\) | \(1\) |
| \(6\) | \(6u-5\) | \(2\) | \(7\) |
| \(8\) | \(8u+1\) | \(1\) | \(9\) |
| \(10\) | \(10u+1\) | \(1\) | \(11\) |
| \(12\) | \(12u+1\) | \(1\) | \(13\) |

For explicit verification, write \(c=(h-1)/n=u-\delta_n\). The multiplicity vector of \(Q^\vee\) is the coefficient vector of \(1+V_n\), with \(c\) added to every entry. Its least entry gives exactly the stated lower bound.

An equivariantly rigid rank-one pair in this class must therefore have order five and Hodge pair \((1,1)\); this is a necessary condition, not a construction. For orders eight, ten, and twelve, the full character identity rules out the formal invariant-cohomology value zero left by the earlier averaged table.

As a consistency example, the Fermat quintic with diagonal action of weights \((0,0,1,2,3)\) modulo five is smooth, has volume character of order five, and has exactly five fixed points on the fixed projective line. At those points the tangent weights are \((1,2,3)\), so its quotient is terminal and nonuniruled. Its Hodge pair \((1,101)\) gives \(u=20\) by the table. Independently, there are 27 invariant degree-five monomials; subtracting projective scaling and the six-dimensional projective centralizer gives \(27-1-6=20\).

## Remaining limit

The fixed-point equations do not bound \(u\). Adding one regular representation to \(Q\) raises \(h\) by \(n\) and \(u\) by one and preserves every nonidentity character identity. This remains formal representation data, not a geometric unbounded family.

The result concerns regular actions with faithful volume character. Resolving a symplectic kernel changes the source, and terminal regularization of a birational action need not be smooth, so (7) is not asserted for the original threefold in those broader settings. The preceding bounded uniruled-quotient and birational index theorems keep their existing scopes.

The new conclusion is an exact relation with actual equivariant deformation dimension and a bounded-rank reduction to that dimension. It supplies neither a uniform deformation-space bound nor an unrestricted Hodge bound.
