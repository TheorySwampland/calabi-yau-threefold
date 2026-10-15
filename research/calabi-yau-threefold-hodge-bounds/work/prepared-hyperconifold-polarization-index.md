# An exact index-three prepared polarization repair

Research date: 2026-10-16. Status: new scoped deduction, pending independent mathematical review. This note uses the compact model already constructed in [prepared-repair-hodge-counterexample.md](prepared-repair-hodge-counterexample.md), without changing that construction. A global Weil divisor and a proper curve now detect an actual denominator in its numerical pullback.

Batch-thirty-four update: [the optimized compact class](compact-repair-movable-volume-two.md) gives an integral movable class of volume two in the same compact example. The exact index three for the specified class below remains valid; the new class uses a different global projection.

## Result

The projective small transition from the preceding construction,

\[
X\longrightarrow Y\rightsquigarrow Z,
\qquad
(h^{1,1},h^{2,1})(X)=(20,20),
\qquad
(h^{1,1},h^{2,1})(Z)=(18,21),
\tag{1}
\]

admits a specified ample Cartier polarization \(L\) on a smooth model birational to \(Z\) such that its prepared relative positivity repair has exact integralization index three. More precisely, for the forced central ample model \(Y^+\) and every smooth crepant repair

\[
g:X'\longrightarrow Y^+,
\qquad X'\dashrightarrow X,
\qquad P=g^*D_0,
\tag{2}
\]

one has

\[
3P\text{ Cartier},
\qquad
P,\ 2P\notin N^1(X')_{\mathbf Z}.
\tag{3}
\]

Here \(N^1(X')_{\mathbf Z}\) means the image of integral Cartier divisor classes in \(N^1(X')_{\mathbf Q}\). Thus (3) is numerical nonintegrality, not merely the appearance of fractional coefficients in one divisor expression. It persists after finite curve preparation and through the available choices of good nef model or smooth crepant resolution.

The transition has \(\gamma=h^{2,1}(Z)-h^{2,1}(X)=1\) and Picard loss \(\delta=2\). In particular the bound \(2P\) Cartier for Picard loss one cannot be replaced by the same bound for Hodge gain one. The result concerns this specified polarization. It does not show that a movable-volume minimizer has index three, that \(\mu_{\mathrm{mov}}\) increases, or that no different integral movable class has volume at most \(L^3\).

## The global divisor

Retain the two total spaces from the preceding note:

\[
\mathcal Y\dashrightarrow\mathcal Y^+\longrightarrow\Delta.
\tag{4}
\]

The first is smooth and has a three-node central fibre. The second is terminal and \(\mathbf Q\)-factorial, smooth except at its unique quotient point

\[
p\in\mathcal Y^+,
\qquad
(\mathcal Y^+,p)\simeq
\mathbf A^4/\tfrac13(1,2,1,2).
\tag{5}
\]

Its central fibre has an order-three hyperconifold at \(p\). The map in (4) is small and projective over a common birational model. Its smooth general fibres are related by threefold flops.

Let \(\mathcal B\) be the strict transform on \(\mathcal Y^+\) of the divisor \(z_5=0\) on the original invariant bicubic quotient family. This is an algebraic global integral Weil divisor: the zero locus of a semi-invariant coordinate is invariant and therefore descends, and strict transform preserves its integral multiplicities. In the toric notation of the preceding note it is the restriction of the divisor belonging to \(w_3=V_5\).

Near \(p\), use the quotient-cover coordinates \((x,y,u,v)\) of weights \((1,2,1,2)\), with \(v=z_5/z_3\). Then \(\mathcal B\) is represented by \(v=0\). Its local Cartier index is exactly three. Indeed, \(v^3\) is invariant and defines \(3\mathcal B\). A local equation for a smaller Cartier multiple would pull back to a unit times \(v^m\). The nonzero constant term of that unit cannot cancel the nontrivial character \(2m\bmod3\), so \(3\mid m\).

Every point of \(\mathcal Y^+\) other than \(p\) is smooth after shrinking the base. Hence

\[
3\mathcal B\text{ is Cartier on the whole family},
\qquad
\operatorname{ind}_{p}(\mathcal B)=3.
\tag{6}
\]

Its strict transform \(\mathcal B'\) on the smooth total space \(\mathcal Y\) is Cartier. Its restriction to each smooth general fibre of \(\mathcal Y^+\) is also Cartier. Thus this is an actual global class transported by the two compact families, not an assumed globalization of an analytic local character.

Write \(B_0=\mathcal B|_{Y^+}\) as a \(\mathbf Q\)-Cartier Weil divisor. Its coefficients are integral. It can be reducible near \(p\): setting \(v=0\) in the central quadratic equation produces two local components, each with multiplicity one. This does not affect either (6) or the curve calculation below.

## A proper curve detects the fraction

In the old triangulation, the wall \(012\) lies between the maximal cones \(0123\) and \(0125\). Its orbit closure is a compact toric curve

\[
C=V(\langle w_0,w_1,w_2\rangle)\simeq\mathbf P^1.
\tag{7}
\]

This curve is contained in the central hypersurface. One can see this from the old-chart base ideal in the preceding note. Equivalently, it is the proper transform of the quotient of the line

\[
z_1=z_2=z_4=0,
\qquad [z_0:z_1:z_2]=[1:0:0].
\tag{8}
\]

On this line only the two distinguished bicubic monomials \(z_0^3z_3^3\) and \(z_0^3z_5^3\) can be nonzero. Both coefficients vanish on the central fibre. Its second fixed endpoint was already resolved among the other eight points.

The wall relation is

\[
w_3+3w_5=w_0+2w_1+w_2.
\tag{9}
\]

The endpoint in the cone \(0123\) is \(p\); the other endpoint, in \(0125\), is smooth. The toric divisor belonging to \(w_3\) meets \(C\) only at \(p\). Near that point the curve on the quotient cover is the \(v\)-axis, and the coarse curve coordinate is \(v^3\). Therefore the defining section of \(3\mathcal B\), restricted to \(C\), has a simple zero at \(p\) and no other zero. It follows that

\[
\deg\mathcal O_C(3B_0)=1,
\qquad
B_0\cdot C=\frac13.
\tag{10}
\]

This is also the usual toric wall intersection obtained from (9): the wall has multiplicity one, the adjacent cone \(0123\) has multiplicity three, and the coefficient of \(w_3\) in the normalized relation is \(1/3\).

The compactness of \(C\) is essential. A local index-three divisor can have a rational pullback that is numerically trivial on an isolated resolution neighborhood. Equation (10), on a proper curve meeting the singular point and extending into the smooth locus, rules out that phenomenon here.

## Make the specified class ample

Choose a relatively ample Cartier divisor \(\mathcal A\) on \(\mathcal Y^+\). For a sufficiently large integer \(k\), the integral Weil divisor

\[
\mathcal D=\mathcal B+k\mathcal A
\tag{11}
\]

is relatively ample as a \(\mathbf Q\)-Cartier divisor. The tensor-power criterion proves this directly: \(3\mathcal D=3\mathcal B+3k\mathcal A\) is relatively ample Cartier for sufficiently large \(k\). Its local index at \(p\) remains exactly three.

Let \(D_0=\mathcal D|_{Y^+}\), and let \(L=\mathcal D_t\) on a named smooth general fibre of \(\mathcal Y^+\). Then \(L\) is ample and Cartier. The strict transform of \(\mathcal D\) on \(\mathcal Y\) is Cartier because that total space is smooth. Thus \(L\) is an allowed specified polarization on a smooth birational model of the smoothing in (1).

The relative divisor program has ample model \(\mathcal Y^+\). Any good nef model maps projectively and small birationally to this \(\mathbf Q\)-factorial ample model, so that morphism is an isomorphism. This is the uniqueness argument of the preceding note, applied to the ample \(\mathbf Q\)-Cartier divisor (11) by using its Cartier multiple. Hence the original small-transition presentation does not supply another good nef model for this specified class.

For any smooth crepant resolution \(g:X'\to Y^+\), let \(\widetilde C\) be the strict transform of \(C\). It maps to \(C\) with degree one. Projection formula gives

\[
P\cdot\widetilde C
=D_0\cdot C
=\frac13+k\,\deg\mathcal O_C(\mathcal A)
\in\frac13+\mathbf Z.
\tag{12}
\]

Every integral Cartier class on a smooth projective threefold has integer degree on an integral proper curve. Equation (12) proves that neither \(P\) nor \(2P\) is numerically integral. Conversely \(3D_0\) is Cartier by (6), so \(3P\) is Cartier. This proves the exact index assertion (3) on every smooth crepant repair, without a choice of exceptional-divisor basis.

The preserved numerical pair remains the one of the original Cartier polarization:

\[
P^3=L^3=d\in\mathbf Z_{>0},
\qquad
c_2(X')\cdot P=c_2(Y_t^+)\cdot L.
\tag{13}
\]

These follow from flat Euler polynomials of actual Cartier multiples and the crepant rational-singularity pullback, as in [rational-nef-smoothing-transport.md](rational-nef-smoothing-transport.md). The smallest positive integral multiple of this particular repaired class is \(3P\), with cube \(27d\). This is not a lower bound for \(\mu_{\mathrm{mov}}(X)\).

## Independence of the available choice

A finite ramification \(t=s^e\) changes the special total-space germ to

\[
\{xy-uv=s^e\}/\mu_3,
\qquad
\operatorname{wt}(x,y,u,v,s)=(1,2,1,2,0).
\tag{14}
\]

As established in the preceding note, the cover is smooth for \(e=1\) and factorial for \(e\ge2\), by the isolated four-dimensional hypersurface case of [SGA 2, Exposé XI, Corollaire 3.13](https://arxiv.org/abs/math/0511279). Its quotient remains \(\mathbf Q\)-factorial. The pullback of (11) stays relatively ample, so its good nef model is still the base-changed \(\mathcal Y^+\). Its central fibre, divisor, and proper curve are unchanged. Equation (12) therefore survives every such finite curve preparation.

Different extensions of the same generic divisor class do not provide an escape either. On a normal total space over a curve, after subtracting a principal divisor, their difference is vertical. Here the central fibre is irreducible; locally on the base it is principal. Such a difference changes no restricted numerical class. Flops of smooth crepant models identify the integral Cartier lattices by strict transform, and any repair which remains nef over this ample model still admits a morphism to \(Y^+\), where (12) applies.

There is a useful lattice formulation on this fixed family. Strict transform from \(\mathcal Y\) to \(\mathcal Y^+\), followed by the local class map at \(p\), gives a surjective homomorphism

\[
\varepsilon:\operatorname{Pic}(\mathcal Y)\longrightarrow\mathbf Z/3.
\tag{15}
\]

Surjectivity is supplied by \(\mathcal B'\). Its kernel is precisely the subgroup whose strict transforms are Cartier on \(\mathcal Y^+\), because that total space is smooth away from \(p\). Thus the kernel has index three. The local analytic Picard transport proved in [integral-picard-small-smoothing.md](integral-picard-small-smoothing.md) identifies the domain with the Picard group of a named smooth fibre; this assertion uses a small analytic disc, with no claim about monodromy over a larger algebraic base.

For a class whose strict transform is ample on \(\mathcal Y^+\), the exact numerical repair index is the order of its residue under (15). Indeed, if its residue is \(a\) times that of \(\mathcal B\), then its strict transform differs from \(a\mathcal B\) by a Cartier divisor on the whole total space. Its degree on \(C\) is therefore \(a/3\) modulo \(\mathbf Z\). Adding a sufficiently large ample Cartier class puts each of the three residue cosets in this ample chamber. Both nonzero cosets consequently give index three.

## Conditional higher-order mechanism

The same argument gives a precise conditional statement for an order-\(n\) cyclic hyperconifold. Its standard local smoothing has total space

\[
\mathbf A^4/\tfrac1n(1,k,-k,-1),
\qquad \gcd(k,n)=1,
\tag{16}
\]

with invariant nondegenerate quadratic equation as the smoothing parameter. Every nonidentity element has age two. The total space is terminal, Gorenstein, and \(\mathbf Q\)-factorial; its character class group has order \(n\). After a finite curve ramification, the factorial hypersurface cover argument used in (14) again applies.

Suppose the following additional **global** hypotheses are realized:

1. This germ occurs in a compact projective Calabi–Yau smoothing whose smooth crepant resolution and smoothing have Hodge gain one.
2. The family is related by a small birational map to a smoothing with smooth total space and a terminal central fibre admitting a projective small resolution.
3. A global integral Weil divisor \(\mathcal E\) realizes a generator of the local character class, is Cartier away from that point, and a proper central curve \(C_n\) satisfies

\[
\gcd\!\left(n,\deg\mathcal O_{C_n}(nE_0)\right)=1.
\tag{17}
\]

Then adding a sufficiently large relatively ample Cartier divisor to \(\mathcal E\) yields a specified generic ample Cartier class whose unique prepared repair has exact numerical index \(n\). Projection formula on the strict transform of \(C_n\) proves the lower bound; the Cartier multiple \(nE_0\) proves the upper bound. The compact model above verifies all these hypotheses for \(n=3\), with degree one in (17).

The local hyperconifold classification and its projective crepant resolutions are described in [Davies, *Classification and Properties of Hyperconifold Singularities and Transitions*, §3 and Theorems 4.3 and 4.7](https://arxiv.org/pdf/1309.6778). The Hodge gain one in its compact factorial transition theorem does not supply the second or third global hypothesis above. A local cyclic quotient, its toric diagram, or the existence of a local fourfold flop does not establish these compact realizations for arbitrary \(n\).

Consequently this note proves index three at Hodge gain one, not unbounded index at fixed Hodge gain. An obstruction to arbitrary-order compact realization, or a method of selecting a different integral movable class, is still needed for a Hodge-only transport theorem.
