# Boundedness from an ample fourfold extension

## Result

Let \(X\) be a smooth connected projective threefold with

\[
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]

Suppose that \(X\) is an ample effective Cartier divisor on a normal projective fourfold \(Z\). Write

\[
H=\mathcal O_Z(X)|_X.
\]

Then \(Z\) is Gorenstein, \(K_Z\sim-X\), and exactly one of the following occurs:

* \(Z\) has canonical singularities and is a Gorenstein Fano fourfold.
* \(Z\) is the generalized projective cone obtained by contracting the negative section of \(\mathbf P_X(\mathcal O_X\oplus H)\).

Consequently there is an absolute constant \(V_4\), depending only on dimension four, such that every extension in the first case satisfies

\[
\boxed{H^3=(-K_Z)^4\le V_4.}
\tag{1}
\]

The smooth threefolds admitting such a nonconical ample extension belong to finitely many smooth deformation types. Their Hodge numbers are uniformly bounded. This conclusion requires no Picard-rank assumption, no primitivity assumption on \(H\), and no projective-normality assumption on its complete linear series.

This is a consequence of the section-ring argument below, Ishii's cone theorem with modern relative finite generation, and Birkar's boundedness theorem. It concerns actual ample extensions. A nonzero infinitesimal extension class alone does not supply its hypothesis.

The singular threefolds in [quadratic-smoothing-obstruction.md](quadratic-smoothing-obstruction.md) and [gorenstein-hilbert-obstruction.md](gorenstein-hilbert-obstruction.md) fall outside the smoothness hypothesis on $X$: the first has two log-canonical noncanonical, locally factorial points, and the second is a non-log-canonical Koszul cone. Their unbounded Hilbert coefficient $\Gamma$ is not a Chern pairing on a smooth Calabi–Yau threefold, and their existence does not contradict this extension theorem.

## Vanishing on the ambient fourfold

Put \(A=\mathcal O_Z(X)\), an ample line bundle. A normal variety is understood here to be integral. Take a projective resolution

\[
f:Y\longrightarrow Z.
\]

Normality gives \(f_*\mathcal O_Y=\mathcal O_Z\). The low-degree Leray sequence and the projection formula give an injection

\[
H^1(Z,A^{-m})\hookrightarrow H^1(Y,f^*A^{-m})
\qquad(m>0).
\]

Because \(f^*A\) is nef and big, Serre duality and Kawamata–Viehweg vanishing yield

\[
H^1(Y,f^*A^{-m})
\simeq H^3(Y,K_Y\otimes f^*A^m)^*=0.
\]

Thus

\[
H^1(Z,A^k)=0\qquad(k<0).
\tag{2}
\]

Kodaira vanishing and Serre duality on \(X\), including the two stated vanishings at twist zero, give

\[
H^1(X,H^k)=H^2(X,H^k)=0
\qquad(k\in\mathbf Z).
\tag{3}
\]

For every integer \(k\), the divisor sequence is

\[
0\longrightarrow A^{k-1}\xrightarrow{\cdot t}A^k
\longrightarrow H^k\longrightarrow0,
\tag{4}
\]

where \(t\) cuts out \(X\). Since the last sheaf in (4) has zero \(H^1\), its cohomology gives a surjection

\[
H^1(Z,A^{k-1})\twoheadrightarrow H^1(Z,A^k).
\]

Starting from (2) and increasing \(k\) proves

\[
\boxed{H^1(Z,A^k)=0\quad\text{for all }k\in\mathbf Z.}
\tag{5}
\]

This argument does not assume that the singularities of \(Z\) are rational or Cohen–Macaulay.

## Section ring and canonical class

Use the full section rings

\[
R_Z=\bigoplus_{k\ge0}H^0(Z,A^k),
\qquad R_X=\bigoplus_{k\ge0}H^0(X,H^k).
\]

They are finitely generated because the line bundles are ample. They need not be generated in degree one. Equations (4)–(5) imply the graded isomorphism

\[
\boxed{R_Z/(t)\simeq R_X,\qquad \deg t=1.}
\tag{6}
\]

The full section ring \(R_X\) is normal and Cohen–Macaulay: its intermediate local cohomology is computed by (3), while the degree-zero and degree-one local-cohomology defects vanish for a full section ring. Its graded canonical module is

\[
\omega_{R_X}
=\bigoplus_{k\in\mathbf Z}H^0(X,K_X\otimes H^k)
\simeq R_X.
\]

Thus \(R_X\) is Gorenstein with \(a\)-invariant zero. The element \(t\) is a nonzerodivisor on \(R_Z\). The Gorenstein lifting property for a regular element, together with graded adjunction,

\[
\omega_{R_X}\simeq
(\omega_{R_Z}/t\omega_{R_Z})(1),
\]

shows that \(R_Z\) is Gorenstein with

\[
\omega_{R_Z}\simeq R_Z(-1).
\]

Sheafifying on \(Z=\operatorname{Proj}R_Z\) gives

\[
\boxed{\omega_Z\simeq A^{-1},\qquad K_Z\sim-X.}
\tag{7}
\]

In particular \(-K_Z\) is an ample Cartier divisor. Both Cohen–Macaulayness and the Cartier canonical class have been obtained from the actual ample section, rather than added as ambient assumptions.

For completeness, \(Z\) is regular along \(X\). At a point of \(X\), a local equation \(t\) is regular and its quotient is the regular local ring of the smooth threefold \(X\). Lifting its three parameters and adjoining \(t\) shows that the four-dimensional local ring of \(Z\) has embedding dimension at most four, hence is regular. The closed singular locus is therefore disjoint from \(X\). An ample divisor meets every positive-dimensional projective subvariety, so

\[
\dim\operatorname{Sing}(Z)\le0.
\tag{8}
\]

## Cone alternative

[Ishii, *Quasi-Gorenstein Fano 3-folds with isolated non-rational loci*, Proposition on pp. 335–336](https://www.numdam.org/item/CM_1991__77_3_335_0.pdf), is stated in arbitrary dimension. It says that a normal variety with ample Cartier anticanonical divisor and finite nonempty nonrational locus is a generalized projective cone, provided the relative canonical algebra of a resolution is finitely generated. The cone base has trivial canonical class and rational singularities.

The finite-generation condition is now available in the required generality. For a projective resolution \(f:Y\to Z\), the divisor \(K_Y\) is big over \(Z\), since \(f\) is birational. Applying [Birkar–Cascini–Hacon–McKernan, Theorem 1.2(3)](https://arxiv.org/pdf/math/0610203) to \((Y,0)\) over \(Z\) gives finite generation of

\[
\bigoplus_{m\ge0}f_*\mathcal O_Y(mK_Y).
\]

This uses relative finite generation, and does not assume termination of every fourfold MMP. The resulting all-dimensional form is also stated as Theorem 4.5 in [DeVleming, *Moduli of surfaces in \(\mathbf P^3\)*](https://arxiv.org/pdf/1903.09230).

If \(Z\) has a nonrational singularity, its nonrational locus is finite by (8), so Ishii applies. In the cone construction, every anticanonical divisor avoiding the vertex projects isomorphically to the base. Our \(X\) avoids the singular vertex by smoothness of \(Z\) along \(X\), and its normal bundle is \(H\). The cone is therefore the contraction of the negative section of

\[
\mathbf P_X(\mathcal O_X\oplus H).
\]

If the nonrational locus is empty, \(Z\) has rational Gorenstein singularities. These are canonical, so (7) makes \(Z\) a canonical Gorenstein Fano fourfold. This proves the dichotomy.

When the original extension is given in ordinary projective space by a complete hyperplane linear series, the generalized cone in this statement is an ordinary projective cone with that polarization. In particular it is excluded by the usual nonconical-extension condition.

## Uniform bound

A canonical variety with Cartier canonical class is \(1\)-lc. [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1](https://arxiv.org/pdf/1609.05543), bounds \(\epsilon\)-lc Fano varieties in fixed dimension. Applying it with dimension four and \(\epsilon=1\) gives a uniform upper bound \(V_4\) for the anticanonical volume. Equation (7) then gives

\[
H^3=X^4=(-K_Z)^4\le V_4.
\]

There is a direct way to pass from this degree bound to bounded smooth threefolds. By [Gallego–Purnaprajna, Part 2, Corollary 1.10](https://arxiv.org/pdf/alg-geom/9703036), \(8H\) is very ample and normally generated. Its degree is

\[
(8H)^3\le512V_4.
\]

A nondegenerate threefold of degree \(D\) in \(\mathbf P^N\) satisfies \(N\le D+2\). Hence these embeddings have bounded dimension and degree, so they lie in finitely many finite-type Hilbert families. Taking their smooth loci gives finitely many smooth deformation types, and uniform Hodge bounds follow.

One can also record an explicit Chern bound in terms of \(V_4\). Let \(d=H^3\), \(c=c_2(X)\cdot H\), and choose a smooth \(S\in|8H|\). Adjunction, Riemann–Roch, and the divisor sequence give

\[
K_S^2=512d,
\qquad p_g(S)=\frac{512d}{6}+\frac{8c}{12}-1.
\]

The surface Noether inequality \(K_S^2\ge2p_g(S)-4\) implies

\[
c\le256d+\frac92.
\]

Since \(c\) is an integer,

\[
\boxed{c_2(X)\cdot H\le256V_4+4.}
\tag{9}
\]

If \(H\) itself is very ample, the same argument with \(S\in|H|\) improves this to

\[
c\le4d+36\le4V_4+36.
\tag{10}
\]

The constant \(V_4\) is left as the universal Fano-volume bound; no numerical value or sharpness is claimed.

## Nef and big boundary

The stronger result in [nef-big-fourfold-extension.md](nef-big-fourfold-extension.md) now removes ampleness of the restriction $H$ as well. Its ample model has a canonical Gorenstein Calabi–Yau section $W$, with $X\to W$ crepant; the ambient model is still a cone or a canonical Gorenstein Fano fourfold. In the nonconical alternative, bounded nef volume and effective base-point-freeness give bounded Hodge numbers. The argument below remains the simpler special case where $H$ is ample.

There is an extension of the argument, but also an explicit obstruction to weakening its hypothesis carelessly. Suppose that \(X\) is only nef and big on a normal projective fourfold \(Z\), while \(H=\mathcal O_Z(X)|_X\) is ample. The proof of (5) still works: its negative-twist step uses only nefness and bigness, and its other step uses (3).

For sufficiently large \(m\), \(mH\) is globally generated. Every section on \(X\) lifts by (5), so \(|mX|\) has no base point on \(X\). Away from \(X\), the section \(t^m\) is nonzero. Thus \(|mX|\) is globally generated everywhere, proving semiampleness directly.

The associated birational contraction with connected fibers

\[
f:Z\longrightarrow Z'
\]

is an isomorphism near \(X\). Indeed, a contracted curve has \(X\)-degree zero. It cannot lie in \(X\), where the restriction is ample, and it cannot meet the effective Cartier divisor \(X\) without being contained in it. Hence every positive-dimensional fiber is disjoint from \(X\); normality and the birational form of Zariski's main theorem finish the assertion. The image \(X'\simeq X\) is an ample Cartier divisor on \(Z'\), and \(f^*X'=X\). The theorem applies to \((Z',X')\).

Consequently this nef-and-big version gives boundedness when the **ample model \(Z'\)** is not a cone. Merely asking that the original \(Z\) be smooth and not a cone would impose no restriction at all, as the following construction shows.

For any smooth polarized Calabi–Yau threefold \((X,H)\), take, in the quotient convention,

\[
Z=\mathbf P_X(\mathcal O_X\oplus H),
\qquad \xi=\mathcal O_Z(1).
\]

The quotient onto \(H\) gives a section \(X_+\) of class \(\xi\), with normal bundle \(H\). The quotient onto \(\mathcal O_X\) gives a disjoint section \(X_-\) of class \(\xi-\pi^*H\). One has

\[
\xi\text{ nef},\qquad
\xi^4=H^3>0,\qquad
\xi|_{X_-}\simeq\mathcal O_{X_-}.
\]

Thus \(X_+\) is nef and big with ample normal bundle on a smooth fourfold. Its ample model contracts \(X_-\) and is exactly the cone over \((X,H)\). Moreover,

\[
K_Z=-2\xi+\pi^*H,
\qquad K_Z+X_+=-X_-.
\]

This construction works for every \((X,H)\). It explains why the cone alternative cannot be discarded by first resolving the ambient fourfold, or by replacing ampleness with nefness and bigness.

## Remaining gap

This result settles the Hodge-boundedness question for smooth strict CY threefolds that admit a nonconical normal ample fourfold extension. It goes beyond a degree-to-Chern ratio bound: both quantities are absolutely bounded within this class.

It does not establish that an arbitrary rank-one Calabi–Yau threefold, or any representative of its deformation class, has such an extension. For example, first-order classes in \(H^1(X,T_X\otimes H^{-1})\) may be obstructed; weighted deformations of a cone need not produce a normal fourfold in which \(X\) is an ample Cartier divisor. Neither step is supplied by a numerical Hilbert-series calculation.

Thus an unbounded-Hodge construction must eventually leave this entire extension class. Finding a mechanism that supplies such an extension on arbitrary rank-one threefolds would complete that branch, but remains an additional geometric assertion.
