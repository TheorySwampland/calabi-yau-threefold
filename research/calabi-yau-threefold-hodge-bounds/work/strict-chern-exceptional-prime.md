# Strict Chern selection and the degree-five obstruction

Batch-forty advance: [normal singular degree five at full total restriction](normal-weak-full-restriction-escape.md) also escapes; the anticanonical A4 row is automatically full rank. Together with nonnormal escape, the relative-nef single-prime residual is the smooth full-rank block and the lower-ADE-rank strict-defect rows. Global production of this configuration from Chern selection remains open.

Batch-thirty-nine advance: [the connected one-defect escape](connected-conductor-one-defect-escape.md) closes the last nonnormal degree-five case r=N+3. Together with the preceding conductor analysis, every nonnormal anticanonical degree-five model in the relative-nef single-prime/independent-node configuration escapes. Normal weak degree five, the distinct smooth maximal-rank block and global production of that configuration remain open.

Batch-thirty-eight advance: [the nonnormal degree-five analysis](degree-five-conductor-flop-escape.md) constructs actual projective escape for the two-branch conductor type and for the connected type at full total restriction rank. Exactly two anticanonical nodes occur; no escape leaves the connected type with a one-dimensional restriction defect. Normal weak degree five and global production of the relative-nef geometry remain open.

Batch-thirty-seven advance: [the anticanonical-filtration theorem](low-degree-anticanonical-filtration-escape.md) gives an actual projective transition for a unique point prime with −E relatively nef, cube one through four and only disjoint ordinary nodes elsewhere, without normality or primitivity. It also records a contained (−3)-curve mechanism showing that unit flop intersection does not guarantee a normal surface transform. Global reachability and weak or nonnormal degree five remain open.

Batch-thirty-five refinement: in the smooth degree-five plus disjoint-node scope, [the rank-defect escape theorem](degree-five-pencil-small-escape.md) now supplies an actual transition whenever W is not full. The remaining selected-prime case includes the maximal-rank surface block and the unresolved bridge from a numerical prime to a smooth del Pezzo surface.

Date: 2026-10-16. Status: new strengthening with proof, followed by a specialization of an existing compact example; not independently reviewed. The unrestricted Hodge bound and the existence of a global escape remain unresolved.

The [Chern selection argument](chern-movable-escape.md) can be strengthened from a nonnegative exceptional Chern pairing to a strictly positive one. Thus a neutral elliptic scroll cannot itself be the exceptional prime selected at a positive maximum. When the contraction has one exceptional prime mapping to a point, the directed ordinary flops satisfy an additional integer rigidity: every intersection is one, and the final cube lies between one and five. A compact Weierstrass example attains the upper endpoint while its Picard-one target remains globally nonsmoothable. Its contraction has relative Picard number five, so this does not conflict with primitive contraction theorems.

Batch-thirty-four update: [the degree-five pencil criterion](degree-five-global-pencil-obstruction.md) resolves the global smoothing test in the smooth del Pezzo plus disjoint-node scope. A blocked conic pencil gives an actual birational factor; compactness has not yet excluded it.

## Setting

Let \(X_i\) be marked smooth projective Calabi–Yau threefolds related by flops, with their divisor spaces identified by strict transform. On the big movable cone put

\[
\mathcal V(T)=\operatorname{vol}(T),\qquad
\mathcal C(T)=c_2(X_i)T_i
\quad\text{when }T_i\text{ is nef},\qquad
R(T)=\frac{\mathcal C(T)}{\mathcal V(T)^{1/3}}.
\tag{1}
\]

The previous note proves that \(\mathcal C\) is well defined, continuous and concave when the relevant flops are ordinary. Its supporting linear forms give

\[
\mathcal C(T)\leq c_2(X_i)T_i.
\tag{2}
\]

For clarity, the strict selection result below only needs the function (1) on the chambers involved and a positive local maximum. It does not need every nonzero movable class to be big. That stronger compactness hypothesis is one sufficient way to obtain a global maximum and hence a local one. The preceding selection theorem then gives a big nef rational class \(D=f^*A\), where \(A\) is ample on a birational target \(Y\) with \(\rho(Y)=1\).

## Strict selection

**Proposition.** Suppose \(D=f^*A\) is a positive local maximum of \(R\), with \(f:X_0\to Y\) birational and \(A\) ample. Suppose \(f\) has exceptional prime divisors. Then on a smooth flop model \(X_j\to Y\) there is an exceptional prime \(E_j\) such that

\[
\boxed{c_2(X_j)E_j>0.}
\tag{3}
\]

The pairing is an even integer, so it is at least two. No assertion that \(E_j\) is primitive-exceptional is part of this proposition.

**Proof.** Pull back a sufficiently positive twist of the ideal of the union of the divisorial centers. Its fixed divisor is

\[
G=\sum a_kE_k,\qquad a_k>0,
\]

and subtracting that fixed part shows that \(D-tG\) is big and movable for small positive \(t\). The construction and positivity of all coefficients are given in the preceding note. Choose a nef chamber containing this segment near \(D\). On its model \(X_j\to Y\), both

\[
D_j\quad\text{and}\quad A_t=D_j-tG_j
\]

are big and nef, and \(D_j^2G_j=0\), since the exceptional divisors have images of dimension at most one. In particular,

\[
D_j^2A_t=D_j^3.
\]

The Khovanskii–Teissier inequality and its equality characterization give

\[
D_j^3=D_j^2A_t
\geq(D_j^3)^{2/3}(A_t^3)^{1/3},
\]

with equality only when \(A_t\) and \(D_j\) are proportional. They are not: proportionality together with \(D_j^2G_j=0\) would make \(G_j\) numerically zero, whereas it is a nonzero effective divisor. Consequently

\[
\boxed{A_t^3<D_j^3.}
\tag{4}
\]

This equality criterion holds for big nef boundary classes; see [Boucksom–Favre–Jonsson, Theorem D](https://arxiv.org/pdf/math/0608260#page=3).

If \(c_2(X_j)G_j\leq0\), then

\[
c_2(X_j)A_t
=\mathcal C(D)-t\,c_2(X_j)G_j
\geq\mathcal C(D)>0.
\]

Equation (4) would give \(R(A_t)>R(D)\), contradicting local maximality. Hence \(c_2(X_j)G_j>0\), and a positive-weight component has positive Chern pairing. Finally, Riemann–Roch applied to the Cartier divisor \(E_j\), using the exact sequence for \(\mathcal O_{E_j}\), gives

\[
c_2(X_j)E_j=12\chi(\mathcal O_{E_j})-2E_j^3\in2\mathbb Z.
\tag{5}
\]

This calculation does not require the exceptional prime to be normal. ∎

The gain over the derivative argument is exactly the case \(c_2G=0\): the first derivative of the volume vanishes, but its strict finite decrease still raises \(R\). Thus it is enough to assume that all exceptional primes on all relevant models have \(c_2E\leq0\) to exclude the divisorial alternative. Strict negativity is unnecessary.

A smooth \(\mathbf P^1\)-bundle over an elliptic curve has \(\chi(\mathcal O_E)=E^3=c_2E=0\). Such a neutral prime cannot be the prime in (3). This conclusion does not say that every neutral prime can be removed by a deformation that preserves all other contractions. Nor does it infer an inequality for every primitive-exceptional divisor merely from Gross's definition of a primitive Calabi–Yau. It removes the zero-pairing endpoint of this particular selection argument.

## Directed point contraction

Assume now that \(f_0:X_0\to Y\) has exactly one exceptional prime \(E_0\), that its image is a point, and that

\[
\chi(\mathcal O_{E_0})=1,\qquad E_0^3=d\geq7.
\tag{6}
\]

The class \(D=f_0^*A\) is again a positive local maximum of \(R\). Run a sequence over \(Y\) making \(D-\varepsilon E_0\) nef, equivalently a \((-E)\)-directed sequence. Suppose every step is an ordinary flop of one curve \(C_j\). This applies under the stronger obstruction hypothesis that every projective small contraction on every relevant model consists of independent ordinary nodes. Put

\[
k_j=E_jC_j>0.
\]

The integers \(k_j\) are the actual intersections, with no primitivity assumption on the curve classes. The ordinary flop formula is

\[
E_{j+1}^3=E_j^3-k_j^3,\qquad
c_2(X_{j+1})E_{j+1}=c_2(X_j)E_j+2k_j.
\tag{7}
\]

See [Wilson, equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008#page=4). Write \(X_\ast,E_\ast\) for the final model and prime.

**Proposition.** Every \(k_j=1\). If \(n\) is the number of flopped curves, then

\[
\boxed{1\leq E_\ast^3=d-n\leq5,\qquad d-5\leq n\leq d-1.}
\tag{8}
\]

In particular, an initial plane of cube nine requires between four and eight such flops.

**Proof.** Strict selection, applied to the single prime, gives \(c_2(X_\ast)E_\ast>0\). Because \(E_\ast\) still maps to a point,

\[
D^2E_\ast=DE_\ast^2=0.
\]

Hence for small positive \(t\), on the final model,

\[
(D-tE_\ast)^3=D^3-t^3E_\ast^3.
\]

The strict inequality (4) forces \(E_\ast^3>0\). Combining (5) and (7) yields

\[
\chi(\mathcal O_{E_\ast})
=1-\sum_j\frac{k_j^3-k_j}{6}\leq1.
\tag{9}
\]

On the other hand,

\[
12\chi(\mathcal O_{E_\ast})
=c_2(X_\ast)E_\ast+2E_\ast^3>0,
\]

so the integer \(\chi(\mathcal O_{E_\ast})\) is at least one. Equality holds in (9). Each summand is a nonnegative integer and vanishes only at \(k_j=1\). Thus all intersections are one, \(\chi(\mathcal O_{E_\ast})=1\), and

\[
c_2(X_\ast)E_\ast=12-2E_\ast^3>0.
\]

Together with positivity and integrality of the cube, this gives (8). ∎

The condition that the prime maps to a point is essential to this proof: if its image is a curve, \(DE^2\) need not vanish. Without the point condition, (6), (7), and strict selection still give

\[
\sum_j k_j\geq d-5,\qquad E_\ast^3\leq5,
\tag{10}
\]

but they do not give a positive final cube or force \(k_j=1\).

The conclusion \(k_j=1\) is numerical. Without further geometry it does not by itself show that every transform of the prime is smooth or normal, or that its final contraction is primitive.

## Compact endpoint

There is an actual compact example realizing \(E_\ast^3=5\), \(c_2E_\ast=2\), and four directed flops from a primitive-exceptional plane, while the common target has no global smoothing.

Take

\[
S=\operatorname{Bl}_{p_1,\ldots,p_4}\mathbf P^2,
\qquad L=-K_S,\qquad L^2=5,
\]

with the points in general position. Let \(\pi:X\to S\) be a general smooth Weierstrass Calabi–Yau, and let \(E\cong S\) be its zero section. The standard generic model has

\[
\rho(X)=6,\qquad
N^1(X)_{\mathbb R}=\mathbb R[E]\oplus\pi^*N^1(S)_{\mathbb R}.
\tag{11}
\]

For the Picard number, [Andreas, §6.2, equations (6.10)–(6.11) and the \(k=4\) table row](https://arxiv.org/pdf/hep-th/9808159#page=60) give \((h^{1,1},h^{2,1})=(6,156)\). The section and the five independent pullbacks then form the basis in (11). Smoothness and irreducibility of the fibres for a generic Weierstrass model over a del Pezzo surface are also explained in [Buchbinder–Lin–Ovrut, §2.3](https://arxiv.org/pdf/1806.04669#page=7).

Set

\[
D=E+\pi^*L.
\tag{12}
\]

Adjunction and intersection with the section give

\[
D|_E=0,\qquad E^3=5,\qquad D^3=5,
\]

\[
E^2\pi^*B=-LB,\qquad
E\pi^*B\pi^*B'=BB'.
\tag{13}
\]

The class \(D\) is nef. It vanishes on curves in \(E\); it is positive on every other horizontal curve because \(L\) is ample and \(E\) is effective; and it is positive on each vertical curve because the fibres are irreducible and the section meets a fibre once. Semiampleness therefore gives a birational contraction

\[
f:X\longrightarrow Y
\]

whose entire exceptional locus is \(E\), mapping to a point. The restriction map on divisor spaces is

\[
aE+\pi^*B\longmapsto aK_S+B,
\]

and its kernel is precisely \(\mathbb R D\). Consequently

\[
\boxed{\rho(Y)=1,\qquad \rho(X/Y)=5.}
\tag{14}
\]

In particular, **this contraction is not primitive**, even though it contracts only one prime divisor. The five-dimensional space of contracted curve classes must not be confused with the number of exceptional primes. Equation (5) gives \(c_2(X)E=2\).

[Gross, Example 4.1](https://arxiv.org/pdf/alg-geom/9506022#page=31) applies to a general smooth Weierstrass model over any smooth del Pezzo surface of degree at least five. It proves that the target of the section contraction is globally nonsmoothable: the section gives a surjective restriction \(H^1(\Omega_X^1)\to H^1(\Omega_E^1)\); the degree assumption identifies the required higher-direct-image space with the latter; and \(\operatorname{Def}(X)\to\operatorname{Def}(Y)\) is surjective while the section persists. In degree five, the isolated analytic germ is nevertheless smoothable, as described in Gross's §5.5. Thus local smoothing directions fail to extend to the compact threefold. These are statements about different deformation problems.

## Four ordinary flops

Let \(C_1,\ldots,C_4\subset E\) be the four disjoint exceptional curves of \(S\to\mathbf P^2\). Each has

\[
N_{C_i/E}=\mathcal O_{\mathbf P^1}(-1),\qquad
N_{E/X}|_{C_i}=K_E|_{C_i}=\mathcal O_{\mathbf P^1}(-1).
\]

The normal sequence splits because \(H^1(\mathcal O_{\mathbf P^1})=0\), so \(N_{C_i/X}=\mathcal O(-1)^{\oplus2}\). Their numerical classes are independent: intersect with the pullbacks of the four exceptional divisor classes on \(S\). If \(H\) is the pullback of a line from \(\mathbf P^2\), the big nef divisor

\[
D+\pi^*H
\]

vanishes exactly on these four curves. They therefore admit a simultaneous projective ordinary flop, or any ordering of the four individual flops.

Flop them out of the section and call the result \(X_0\to Y\). The transformed section is \(E_0\cong\mathbf P^2\). The four new curves lie outside \(E_0\), meet it transversely at four distinct points, and have \(E_0C_i^+=1\). The complete exceptional fibre over the same \(Y\) is now

\[
E_0\cup C_1^+\cup\cdots\cup C_4^+.
\]

Its relative cone is generated by a line in \(E_0\) and the four new curves. These five classes span the five-dimensional relative curve space, so they are independent and form the extremal rays. In particular, the line ray gives a primitive divisorial contraction of \(E_0\), factoring \(X_0\to Y\). The full map \(X_0\to Y\) still has relative rank five and is not primitive.

The inverse sequence is \((-E)\)-directed. Every step has intersection one, and it returns to the degree-five section:

\[
E^3:\quad9\longrightarrow8\longrightarrow7\longrightarrow6\longrightarrow5,
\]

\[
c_2E:\quad-6\longrightarrow-4\longrightarrow-2\longrightarrow0\longrightarrow2.
\tag{15}
\]

Thus the lower bound of four steps for \(d=9\) in (8), and the final upper bound five, are both attained. Gross's globally nonsmoothable \(Y\) is unchanged throughout. This specifically prevents the inference that reaching a positive-Chern prime of cube at most five automatically supplies a smoothing of the target.

## Local maximum

The same example also realizes a strict local maximum of the Chern ratio. This explains why local maximization cannot replace the compactness or global reachability input.

For \(B\in N^1(S)\), one has

\[
c_2(X)\pi^*B=12LB.
\tag{16}
\]

For an ample integral \(B\), this follows by restricting the Weierstrass fibration to a general curve in \(|B|\): its discriminant has degree \(12LB\), giving that Euler number, while the vertical divisor has cube zero. Linearity extends it to every \(B\). In particular \(c_2(X)D=2+12\cdot5=62\).

Normalize a movable class \(T\) near \(D\) by \(D^2T=5\), and write

\[
T=D+v,\qquad v=aE+\pi^*B.
\]

Then \(LB=D^2v=0\), and its restriction to the section is

\[
Q=T|_E=B-aL\in\overline{\operatorname{Eff}}(S).
\tag{17}
\]

Indeed, a movable linear system has a member not containing \(E\), so its restriction is effective; passage to the closure gives (17). On this normalized slice the map \(v\mapsto Q\) is an isomorphism: the kernel of restriction is \(\mathbb R D\), which meets \(D^2v=0\) trivially. Since \(L\) is ample, there is a constant \(c>0\) such that \(LQ\geq c\lVert v\rVert\) for the allowed nonzero directions. Equations (2), (16), and (17) give

\[
\mathcal C(T)\leq c_2(X)T
=62+2a
=62-\frac25LQ
\leq62-\frac{2c}{5}\lVert v\rVert.
\tag{18}
\]

The upper-support inequality needed here also holds if a small flop is not ordinary: along a \(T\)-directed flop, Wilson's general formula changes its Chern pairing by \(2(T\eta)\sum_{r>0}r n_r\leq0\), with \(n_r\geq0\). Thus passing to a nef model cannot increase the initial pairing used in (18).

Differentiability of volume, [Boucksom–Favre–Jonsson, Theorem A](https://arxiv.org/pdf/math/0608260#page=2), gives

\[
\mathcal V(D+v)=5+3D^2v+o(\lVert v\rVert)
=5+o(\lVert v\rVert).
\]

The strict linear loss in (18) dominates this remainder. Therefore \(R(T)<R(D)\) for every sufficiently close nonproportional movable \(T\): \(D\) is a strict local maximum.

There is nevertheless a visible path to the elliptic fibration. For \(0\leq t<1\),

\[
D-tE=(1-t)D+t\pi^*L
\]

is nef and big, and

\[
R(D-tE)=\frac{62-2t}{[5(1-t^3)]^{1/3}}.
\tag{19}
\]

Its derivative has the sign of \(62t^2-2\). It initially decreases, reaches a minimum at \(t=1/\sqrt{31}\), and then increases without bound as \(t\to1\). At the endpoint \(\pi^*L\) has volume zero and induces the elliptic fibration.

The example is consequently fibered and fails the hypothesis that every nonzero movable class is big. It is not a counterexample to a global theorem restricted to the nonfibered case, and it does not satisfy any asserted obstruction on every birational target. It supplies a realized obstruction to the proposed endpoint implication, even at a strict local Chern maximum.

## Remaining question

The selected divisorial prime can now be required to have \(c_2E\geq2\); neutral zero-pairing primes are insufficient. For one point-exceptional prime with initial \(\chi(\mathcal O_E)=1\), the endpoint has cube \(1,\ldots,5\), the same holomorphic Euler characteristic, and a directed path consisting entirely of intersection-one flops. The degree-five example shows why one must still control relative Picard rank and the global deformation map. Neither the positive Chern pairing, the low cube, the ordinary directed path, nor strict local maximality alone supplies that control.

The unresolved global step is to use the absence of a fibration, or the stronger compact movable-cone hypothesis, to prevent this kind of nonprimitive deformation obstruction or to force an escape on another target. The present result narrows that step but does not prove it.
