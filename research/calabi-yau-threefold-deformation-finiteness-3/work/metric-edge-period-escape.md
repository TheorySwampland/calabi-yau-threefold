# Edge period escape without fourth homology

Date: 2026-11-01. Status: a complete Ricci-flat model and a topological transport deduction, awaiting independent review. No failure of local exactness in an actual compact CY limit is constructed.

## Result

Vanishing of fourth homology on a complete bubble does not force its second homology to survive in a regular annular core of its asymptotic cone. This failure already occurs in the explicit uniformly noncollapsed Ricci-flat Kähler sequence

\[
B_\varepsilon=\operatorname{EH}_\varepsilon\times\mathbf C
\longrightarrow
(\mathbf C^2/\{\pm1\})\times\mathbf C.
\tag{1}
\]

Every \(B_\varepsilon\) has \(b_2=1\), \(H_4=H_c^2=0\), and a semismall crepant contraction to an affine threefold. Its topological end has a nonzero second-homology class. Yet every fixed compact regular annular core of the limit has zero second-homology image in \(B_\varepsilon\). The missing class is carried toward the singular axis, without producing any compact four-class.

Its Kähler period is explicitly \(A\varepsilon^2\), so it does vanish in the limit. The limiting Kähler form is exact. Thus the example excludes an implication from annular homology loss to an excluded fourth-homology bubble; it does not disprove the local primitive hypothesis needed by [the approximate-polarization selector](metric-approximate-polarization-selector.md).

## What compact-support vanishing transports

Let \(B\) be a smooth algebraic threefold proper over an affine variety, with

\[
H_4(B,\mathbf R)=0.
\tag{2}
\]

The [semismall affine-bubble theorem](metric-bubble-cohomology.md) supplies (2) in its stated rank-one source sector. There is a compact smooth truncation \(K\subset B\), with boundary \(L\), such that \(K\hookrightarrow B\) is a homotopy equivalence and \(B\setminus\operatorname{int}K\) is topologically an infinite collar of \(L\).

To obtain such a truncation, embed the affine target in \(\mathbf C^N\) and pull back its squared Euclidean norm. This is a proper smooth semialgebraic function on \(B\). Its set of critical values is semialgebraic and has measure zero by Sard's theorem, hence is finite. Above the largest critical value, the normalized gradient flow gives a product of regular levels. All flow segments between finite levels stay in compact bands. A sufficiently large sublevel set therefore gives the stated \(K\).

This constructs a smooth topological end; it does not identify \(L\) with a tangent-cone link or provide a conical comparison for the metric.

**Lemma 1.** For such a truncation,

\[
H^2(K,\mathbf R)\longrightarrow H^2(L,\mathbf R)
\quad\text{is injective},
\qquad
H_2(L,\mathbf R)\longrightarrow H_2(K,\mathbf R)
\quad\text{is surjective}.
\tag{3}
\]

**Proof.** Poincaré–Lefschetz duality gives

\[
H^2(K,L;\mathbf R)\simeq H_4(K,\mathbf R)=0,
\qquad
H_2(K,L;\mathbf R)\simeq H^4(K,\mathbf R)=0.
\]

The second vanishing also uses the universal coefficient theorem over \(\mathbf R\). Apply the cohomology and homology sequences of the pair \((K,L)\). ∎

Thus every ordinary degree-two class of the bubble is detected at its end, and every compact two-cycle is homologous to a cycle on a sufficiently far-out level. The map in (3) runs from the end into the filling. It moves an interior class **outward**; it does not supply a representative of a fixed outer class at every smaller scale.

No mass bound follows from this argument. The truncation is defined by an algebraic exhaustion rather than a controlled metric radius, and the homological replacement can have arbitrary geometric complexity. In particular, \(H_c^2(B)=0\), which is equivalent to (2) by duality, is fully compatible with nonzero ordinary \(H^2(B)\) and nonzero Kähler periods.

## The complete edge model

Let

\[
E=\operatorname{Tot}\bigl(\mathcal O_{\mathbf P^1}(-2)\bigr),
\qquad C_0\simeq\mathbf P^1
\]

be the minimal resolution of \(\mathbf C^2/\{\pm1\}\), with its Eguchi–Hanson metric \(g_E\) and Kähler form \(\omega_E\). These are complete and Ricci-flat, and the metric is asymptotic to the flat quotient at order four. The explicit metric, its scaling parameter, and its expansion are recorded in [Brendle–Kapouleas, *Gluing Eguchi–Hanson metrics and a question of Page*, §2](https://arxiv.org/pdf/1405.0056v3#page=4). The line-bundle realization and the metric on the zero section are also given in [Lye, *A detailed look at the Calabi–Eguchi–Hanson spaces*, Theorems 1 and 3](https://arxiv.org/pdf/2201.07295v2#page=3).

On the fixed complex threefold \(B=E\times\mathbf C\), set

\[
g_\varepsilon=\varepsilon^2g_E+g_{\mathbf C},
\qquad
\omega_\varepsilon=\varepsilon^2\omega_E+\omega_{\mathbf C}.
\tag{4}
\]

The product is complete Ricci-flat Kähler. The blowdown in the first factor, followed by cone dilation by \(\varepsilon\), gives the convergence in (1); outside the singular axis it is smooth Kähler convergence under these identifications. This follows directly from the ALE expansion and the fact that the exceptional sphere has diameter \(O(\varepsilon)\).

The sequence is uniformly noncollapsed in real dimension six. Each product has asymptotic volume ratio \(1/2\), because its asymptotic cone is the flat quotient of \(\mathbf R^6\) by the order-two action on its first four coordinates. Bishop–Gromov comparison therefore gives, for every centre and every radius,

\[
\operatorname{Vol}_{g_\varepsilon}B(x,r)
\ge\tfrac12\omega_6r^6.
\tag{5}
\]

Here \(\omega_6\) is the Euclidean unit-ball volume. The obstruction below is therefore not caused by local metric collapse.

Topologically,

\[
B\simeq\mathbf P^1,
\qquad
B=\operatorname{Tot}\bigl(\mathcal O(-2)\oplus\mathcal O\bigr)
\longrightarrow\mathbf P^1.
\tag{6}
\]

Consequently

\[
H_2(B,\mathbf Z)\simeq\mathbf Z,
\qquad H_4(B,\mathbf R)=H_c^2(B,\mathbf R)=0.
\tag{7}
\]

The product blowdown

\[
B\longrightarrow(\mathbf C^2/\{\pm1\})\times\mathbf C
\tag{8}
\]

is proper, crepant, and semismall. Its positive-dimensional fibers are \(C_0\times\{z\}\), over the complex one-dimensional singular axis. Its exceptional divisor \(C_0\times\mathbf C\) is noncompact. Thus (8) satisfies the relevant affine-bubble topology while containing no compact four-class.

## A nonzero end class disappears from the regular annulus

Choose a Hermitian metric on \(\mathcal O(-2)\), the ordinary metric on the trivial summand in (6), and let \(L_R\) be the radius-\(R\) sphere bundle of their direct sum. It is a smooth compact boundary and an oriented \(S^3\)-bundle over \(\mathbf P^1\). Its homology spectral sequence gives

\[
H_2(L_R,\mathbf Z)\simeq\mathbf Z,
\tag{9}
\]

and inclusion in \(B\) identifies this with \(H_2(B,\mathbf Z)\). One explicit generator is

\[
C_R=C_0\times\{R\}\subset L_R,
\tag{10}
\]

where the first vector-bundle component is zero and \(R\) is a positive real point of the second, trivial component. Hence a nonzero two-class survives on every topological end level.

Now write the limit cone as

\[
C=(\mathbf C^2/\{\pm1\})\times\mathbf C,
\qquad S=\{0\}\times\mathbf C.
\]

Its regular part is

\[
U=C\setminus S
=\bigl((\mathbf C^2\setminus\{0\})/\{\pm1\}\bigr)\times\mathbf C.
\tag{11}
\]

For any \(0<a<b\), the regular cone annulus is radially a product of \((a,b)\) and the regular link. Parameterizing the latter by the direction of the nonzero \(\mathbf C^2\) coordinate and the \(\mathbf C\) coordinate gives

\[
\{r=1\}\cap U
\simeq\mathbf{RP}^3\times D^2,
\tag{12}
\]

where \(D^2\) is the open unit disk. Indeed, for \(z\in D^2\), the norm of the first coordinate is \(\sqrt{1-|z|^2}\), and its direction belongs to \(S^3/\{\pm1\}\). Therefore

\[
H_2\bigl(\{a<r<b\}\cap U,\mathbf Z\bigr)=0.
\tag{13}
\]

**Proposition 2.** Every compact regular annular core, transported to \(B_\varepsilon\) by the blowdown identifications, has zero image on ordinary second homology. This holds for every \(\varepsilon>0\).

**Proof.** The product blowdown identifies

\[
B\setminus(C_0\times\mathbf C)\simeq U.
\tag{14}
\]

Any integral two-cycle in a compact core of the regular annulus bounds an integral three-chain in that annulus by (13). The chain has compact support. Pull it back by (14), with the first-factor cone dilation appropriate to \(\varepsilon\). This is a bounding chain for the transported two-cycle in \(B_\varepsilon\). ∎

In particular, a representative of a nonzero class in (7) cannot be supported entirely away from \(C_0\times\mathbf C\). For cycles lying in a bounded annular region of the convergence, the missing topology therefore meets a region mapping to the singular axis. No compact four-cycle is produced by this loss of a regular carrier.

The smooth end boundary \(L_R\) and the regular part of the metric tangent link are different spaces: the former has (9), while the latter has (13). Semismallness and \(H_c^2=0\) do not identify their second homology. This is an explicit obstruction to replacing actual annular topology by the topology of the regular tangent cone.

## The period has the shrinking scale

Put

\[
A=\int_{C_0}\omega_E>0.
\]

For every fixed or varying \(z\in\mathbf C\), the holomorphic sphere \(C_0\times\{z\}\) represents the generator in (7), and

\[
\int_{C_0\times\{z\}}\omega_\varepsilon
=\operatorname{Area}_{g_\varepsilon}(C_0\times\{z\})
=A\varepsilon^2.
\tag{15}
\]

For fixed \(\varepsilon\), these cycles can move arbitrarily far out the end while retaining the same positive area and period. Thus the outward transport in Lemma 1 does not kill the Kähler class of the complete bubble.

For \(\varepsilon\to0\), all these periods tend to zero at the explicit quadratic rate. Taking \(z\) with \(a<|z|<b\) places the spheres in a fixed metric annulus for all sufficiently small \(\varepsilon\), while they converge to a point of the singular axis. They exhibit topology that is invisible to every fixed regular annular core, with vanishing rather than persistent limiting period.

The flat limiting Kähler form is exact on \(U\). The ordinary Euclidean Liouville one-form is invariant under the quotient action and descends to a primitive there; it is locally square-integrable. Thus (1) satisfies the local primitive conclusion at issue. The model supplies no nonzero local period of the limiting Kähler form.

The separate [radial bolt-residue calculation](metric-radial-bolt-residue.md) studies the Poisson weight and flow on this model. The present note uses only its elementary topology and scale, without reproducing those analytic formulas. The [heat-homotopy criterion](metric-heat-primitive.md) addresses a different possible production mechanism for weak primitives.

## Consequence for the inverse-system route

The example has fixed \(b_2=1\), uniformly noncollapsed Ricci-flat geometry, a semismall affine contraction, and \(H_4=H_c^2=0\), yet its second homology is not captured by any fixed regular annular core of the singular-link cone. These conditions therefore do not force such a carrier or turn its failure into an excluded compact four-class.

What remains necessary for a general period argument is quantitative control of the classes that approach the singular directions, or a genuine transport mechanism identifying cycles across shrinking neighborhoods. Equation (15) provides that control for this explicit model. The abstract pair sequence (3) and the finite number \(b_2\) do not supply it for an arbitrary Ricci-flat sequence.

This is an actual complete noncompact Ricci-flat sequence. Its occurrence as a shrinking region of a compact Picard-one strict CY sequence is not asserted. It does not invalidate the retained smooth-link contraction-flow theorem, whose whole-annulus smooth control fails precisely along the axis in this model, and it does not settle general local primitive production or deformation finiteness.

The independent [compact example with sixteen homologous shrinking curves](metric-homologous-vanishing-curve.md) shows why a global second-Betti-number budget cannot simply count such local carriers individually. Neither example decides whether a single genuine noncollapsed Ricci-flat limit can contain infinitely many distinct compact regular two-cycles accumulating at one singular point, with positive periods tending to zero. Such a configuration would obstruct a primitive on every neighborhood, even though each individual period becomes small as its cycle approaches the point.

The known six-dimensional curvature budget does not itself charge a fixed positive amount for each scale: on a fixed bounded metric piece, \(\int|\mathrm{Rm}|^2\) scales by the square of the length factor. A collection of proposed pieces at scales \(r_j\) could therefore have summable costs \(\sum_jr_j^2\). This scaling observation constructs no Ricci-flat gluing and proves no such accumulation exists. Excluding that configuration requires additional geometric control of the local classes or their transport; the two topological vanishing groups used here do not provide it.
