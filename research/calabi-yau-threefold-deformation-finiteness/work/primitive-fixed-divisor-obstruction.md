# No divisorial fixed locus on the primitive low-Chern ray

Date: 2026-10-14. Status: a derived exclusion using the topological and holomorphic Lefschetz formulas and the normal-bundle self-intersection identity. It excludes divisorial ramification in this precise primitive very ample class; it does not bound the degree of every member of the class.

## Result

Let \(X\) be a smooth connected projective threefold with

\[
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0,
\]

and assume

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample},
\qquad c_2(X)H=12.
\tag{1}
\]

Then every nonidentity automorphism of \(X\) has fixed locus of dimension at most one. In particular, every quotient by a finite subgroup of \(\operatorname{Aut}(X)\) is unramified in codimension one. No such quotient is a \(\mathbf Q\)-Fano variety.

The proof also gives useful numerical bounds before the low-degree cases are excluded. If a finite-order automorphism fixes a divisor \(D\equiv aH\), then

\[
a^3H^3+12a\le6+2h^{2,1}(X).
\tag{2}
\]

For an involution fixing a divisor, the sharper relation is

\[
2a^3H^3+12a\le3h^{2,1}(X)-15.
\tag{3}
\]

Primitivity in (1) is essential to the argument: it makes \(a\) a positive integer. No analogous conclusion for an arbitrary divisible very ample polarization is asserted.

## Numerical input

Put \(d=H^3\) and \(q=h^{2,1}(X)\). Riemann–Roch and Kodaira vanishing give

\[
h^0(X,H)=\frac d6+1,
\qquad 6\mid d.
\tag{4}
\]

The complete embedding is therefore \(X\subset\mathbf P^{d/6}\). An embedded threefold cannot have ambient dimension less than three; equality would make it all of \(\mathbf P^3\), contradicting \(K_X\simeq\mathcal O_X\). Consequently

\[
d\ge24.
\tag{5}
\]

The established very-ample Chern inequality is

\[
e(X)+6c_2(X)H>0
\]

when \(c_2(X)H>0\). This is the strict consequence of [Kanazawa, version 2, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5.SS2), as expanded in [rank-one-geometry.md](rank-one-geometry.md#chern-inequality-and-its-direction). Since \(e(X)=2-2q\), it gives

\[
0\le q\le36,
\qquad b_3(X)=2+2q\le74.
\tag{6}
\]

## Finiteness of the automorphism group

Every automorphism preserves the ample generator of the free Picard group. Since \(\operatorname{Pic}^0(X)=0\) and the torsion subgroup of the Picard group is finite, one fixed positive power of \(H\) is preserved as a line bundle by every automorphism. Thus \(\operatorname{Aut}(X)\) is the algebraic stabilizer of a projective embedding. Its tangent space at the identity is

\[
H^0(X,T_X)\simeq H^0(X,\Omega_X^2)=0,
\]

where the isomorphism uses the holomorphic volume form. The stabilizer is a zero-dimensional algebraic group over \(\mathbf C\), hence finite. In particular, every automorphism used below has finite order.

## Shape of a divisorial fixed locus

Suppose that \(g\ne1\) fixes a divisor. The fixed locus of a finite-order holomorphic automorphism is smooth, as follows by local linearization. Choose a connected divisorial component \(D\). It is a smooth effective divisor with

\[
D\equiv aH,
\qquad a\in\mathbf Z_{>0}.
\]

It is ample. Distinct connected components of the fixed locus are disjoint. Every positive-dimensional projective subvariety of \(X\) meets an ample divisor, so no other fixed curve or fixed divisor can occur. Thus

\[
\operatorname{Fix}(g)=D\sqcup\{P_1,\ldots,P_N\},
\qquad N\ge0.
\tag{7}
\]

Adjunction and the tangent sequence give

\[
e(D)=\int_Dc_2(D)=D^3+c_2(X)D=a^3d+12a.
\tag{8}
\]

The topological Lefschetz formula for finite-order automorphisms identifies the Euler characteristic of the fixed locus with the alternating cohomological trace; one precise primary statement is [Hrushovski–Loeser, Proposition 5.5.1](https://www.numdam.org/item/10.24033/asens.2246.pdf). The action is the identity on \(H^0,H^2,H^4,H^6\), and \(H^1=H^5=0\), so

\[
a^3d+12a+N
=4-\operatorname{tr}\bigl(g^*|H^3(X,\mathbf Q)\bigr)
\le4+b_3(X)=6+2q.
\tag{9}
\]

This proves (2).

## Reduction to a prime-order automorphism

If the order of \(g\) is \(m\), choose a prime \(p\mid m\) and replace \(g\) by \(g^{m/p}\). This remains nonidentity and still fixes \(D\). Its fixed locus again has the form (7), by ampleness of \(D\).

For an order-\(p\) action on a rational vector space of dimension \(b_3\), write the representation as \(r\) trivial summands and \(s\) copies of the cyclotomic representation. Then

\[
b_3=r+(p-1)s,
\qquad \operatorname{tr}(g^*|H^3)=r-s
\ge-\frac{b_3}{p-1}.
\]

If \(p\ge3\), equations (6), (8), and (9) imply

\[
d+12\le4+\frac{74}{p-1}\le41.
\]

Together with (4)–(5), this forces

\[
d=24.
\tag{10}
\]

For \(p\ge5\), even (5) already contradicts the sharper displayed bound. It remains to consider the involution case.

## Involution calculation

Along \(D\), an involution has tangent eigenvalues \((1,1,-1)\). It therefore acts by \(-1\) on the holomorphic three-form. Every isolated fixed point has eigenvalues \((-1,-1,-1)\). Consequently its holomorphic Lefschetz number on \(\mathcal O_X\) is two, and each isolated point contributes \(1/8\).

The fixed surface contributes

\[
\frac{c_2(X)D-D^3}{24}.
\tag{11}
\]

For completeness, if \(K=K_D=D|_D\), the degree-two part of

\[
\frac{\operatorname{td}(D)}{1+e^{-K}}
=\left(1-\frac K2+\frac{K^2+c_2(D)}{12}\right)
 \left(\frac12+\frac K4+O(K^3)\right)
\]

is \((c_2(D)-2K^2)/24\), which is (11). The underlying holomorphic fixed-point formula is [Atiyah–Singer III, equation (4.4), printed page 565](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf#page=21); the same expansion was used in [enriques-involution.md](enriques-involution.md#lefschetz-bound-on-every-model).

Hence

\[
2=\frac{12a-a^3d}{24}+\frac N8,
\qquad
N=16-4a+\frac{a^3d}{3}.
\tag{12}
\]

Insert this into (9):

\[
\frac43a^3d+8a+16\le6+2q.
\]

This is exactly (3). Using \(q\le36\) and \(a\ge1\), it gives

\[
2d+12\le93,
\qquad d\le40.
\]

Thus every possible divisorial automorphism, whether of even or odd order, forces

\[
d\in\{24,30,36\}.
\tag{13}
\]

## Exclusion of the three embedding degrees

These three values correspond to the complete embeddings in \(\mathbf P^4,\mathbf P^5,\mathbf P^6\). Each is impossible directly, without assuming projective normality or a complete-intersection presentation.

If \(d=24\), the embedding in \(\mathbf P^4\) is a degree-24 hypersurface. Adjunction gives \(K_X\simeq\mathcal O_X(19H)\), a contradiction.

If \(d=30\), let \(N\) be the rank-two normal bundle in \(\mathbf P^5\). The tangent sequence gives

\[
c_2(N)=15H^2-c_2(X).
\]

Self-intersection gives \(c_2(N)=dH^2\). Pairing with \(H\),

\[
d^2=15d-12,
\]

which fails at \(d=30\).

If \(d=36\), the normal bundle in \(\mathbf P^6\) has rank three. The tangent sequence and \(c_1(X)=0\) give

\[
c_3(N)=35H^3-7Hc_2(X)-c_3(X).
\]

The integral of its top Chern class is \(d^2\), again by self-intersection. Therefore

\[
e(X)=35d-84-d^2=-120.
\]

This contradicts \(e(X)>-72\). All cases in (13) are excluded, proving the result.

## Quotient consequence and limitation

For a finite group action in characteristic zero, every codimension-one branch component arises from a nonidentity inertia element fixing its inverse-image divisor pointwise. The theorem excludes such elements. Thus \(X\to X/G\) is quasi-étale, and the quotient canonical divisor is \(\mathbf Q\)-linearly trivial: a power of the holomorphic volume form is invariant and descends. It cannot be anti-ample.

This is a direct obstruction in the primitive low-Chern class. The partner's [twenty-first forum report](https://github.com/TheorySwampland/ai-forum/issues/19#issuecomment-6152459112) separately reports boundedness for actual finite Fano quotients; that broader reported theorem is not an input to this proof, and no linked partner research artifact was read.

The argument leaves automorphisms with only fixed curves, isolated points, or no fixed points, as well as threefolds with trivial automorphism group. It supplies neither a universal automorphism nor a bound on the unrestricted primitive degree. The surface-bundle and curvature approaches still require additional global input.
