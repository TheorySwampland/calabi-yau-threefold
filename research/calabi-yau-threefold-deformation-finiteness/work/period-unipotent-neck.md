# An unbounded integral period needs a unipotent neck

Date: 2026-10-12. Status: a derived necessary degeneration condition, using the collar estimate of Engel–Tayou. It does not produce a global variation for the prescribed representations or bound their integer parameter.

Continuation, 2026-10-14: [period-braid-congruence.md](period-braid-congruence.md), using the component compactness and energy conservation of [period-component-energy.md](period-component-energy.md), proves that only finitely many parameters \(n\) in the explicit family \(\rho_n\) can have polarized Hodge realizations. Its trace congruence handles arbitrary parameter-dependent braid images, closing that family's unbounded-parameter gap without classifying the shrinking necks. The general isotropic finiteness question discussed below remains open.

## Result

Consider polarized integral variations of weight three and Hodge numbers \((1,1,1,1)\) on curves of fixed topological type \((g,s)\), with \(2g-2+s>0\). Assume that the underlying rational local systems are absolutely irreducible. Equip each punctured curve with its complete finite-area hyperbolic metric.

**Theorem.** Fix \(\epsilon>0\). Among such variations for which every essential nonperipheral simple closed geodesic of length less than \(\epsilon\) has finite-order monodromy, only finitely many integral local systems occur, up to integral conjugacy and the mapping class group.

The peripheral monodromies may have nontrivial unipotent parts. The assumption only concerns the short curves that can become new nodes of the base.

Apply this to the representations \(\rho_n\) of [period-conifold-factorization.md](period-conifold-factorization.md). If variations realizing an unbounded sequence of their parameters exist, their bases contain essential simple geodesics \(\gamma_n\) such that, after passage to a subsequence,

\[
\ell(\gamma_n)\longrightarrow0,
\qquad \rho_n(\gamma_n)^{120}
\text{ is nonidentity unipotent}.
\tag{1}
\]

Thus base degeneration by itself is not the only necessary escape: at least one shrinking interior neck must retain an infinite-order unipotent part. The result does not identify that neck with the particular forbidden rank-two node found earlier.

## The relative finiteness question

There is a precise existing conjectural context for this problem. Deligne asked whether the integral local systems underlying polarized variations on curves of fixed topological type have finitely many mapping-class orbits as the complex structure varies. Engel–Tayou prove the corresponding relative finiteness and algebraicity statements when the rational algebraic monodromy group is anisotropic. Their paper explicitly leaves the isotropic case for future work. [Engel–Tayou, *On the non-abelian Hodge locus I*, introduction, Definition 1.1 and Theorem 1.2](https://arxiv.org/html/2305.00943v2#S1).

That theorem does not apply to our candidates. Their connected algebraic monodromy group is the split group \(\operatorname{Sp}_{4,\mathbb Q}\), and they contain regular unipotents and transvections. Passing to a finite-index subgroup cannot make this connected algebraic monodromy anisotropic.

The candidate sequence also remains infinite after allowing changes of marking. An orientation-preserving homeomorphism permutes peripheral conjugacy classes and takes each primitive peripheral generator to a conjugate of a primitive peripheral generator. There is a unique peripheral class with regular-unipotent Jordan type. Consequently

\[
\mu(T)=\gcd\{\text{entries of }(T-I)^3\}
\tag{2}
\]

at that class is invariant under the mapping class group and integral conjugacy. It equals \(4n^2\) for \(\rho_n\). Even if orientation reversal were allowed, inversion would preserve (2), since \((T^{-1}-I)^3=-(T-I)^3\) for a four-dimensional regular unipotent.

Therefore realizing infinitely many \(\rho_n\) by polarized integral variations would give a negative answer to this instance of Deligne's relative finiteness question. This is a conditional consequence, not an assertion that such realizations exist. The real Higgs variations in [period-higgs-realization.md](period-higgs-realization.md) do not supply the required integral representations.

The proof below extracts a useful unconditional part of Engel–Tayou's method in this isotropic setting.

## A short curve has quasi-unipotent monodromy

Choose invariant metrics on the weight-three period domain \(\mathbb D\) and its symmetric-space quotient \(S\). The lifted period map is length-decreasing up to a constant depending only on this fixed Hodge type. Its projection to \(S\) is harmonic. The precise inputs used by Engel–Tayou are Griffiths' length estimate and Lu's harmonicity theorem. [Engel–Tayou, §3, proof of Proposition 3.16](https://arxiv.org/html/2305.00943v2#S3).

There is a constant \(\epsilon_0>0\), depending only on the rank and Hodge type, such that

\[
\ell(\gamma)<\epsilon_0
\quad\Longrightarrow\quad
\rho(\gamma)\text{ is quasi-unipotent}.
\tag{3}
\]

Indeed, an integral matrix of rank four which is not quasi-unipotent has some eigenvalue, or a Galois conjugate of it, whose absolute value is uniformly separated from one. Translation length on \(S\) is bounded below by the logarithm of that absolute value. Period-map length contraction therefore gives a uniform positive lower bound for \(\ell(\gamma)\). This is [Engel–Tayou, Lemma 3.13 and Theorem 3.14](https://arxiv.org/html/2305.00943v2#S3); those statements do not require anisotropic monodromy.

For a quasi-unipotent integral \(4\times4\) matrix, the order of each eigenvalue belongs to

\[
\{1,2,3,4,5,6,8,10,12\},
\]

because its cyclotomic polynomial has degree at most four. Hence its \(120\)-th power is unipotent. If the original matrix has finite order, that order divides \(120\). If it has infinite order, this unipotent power is nonidentity.

## A finite-order neck has bounded period diameter

The analytic input is [Engel–Tayou, Proposition 3.12](https://arxiv.org/html/2305.00943v2#S3): a length-contracting harmonic map from a hyperbolic collar of bounded perimeter into a simply connected nonpositively curved manifold has image of bounded diameter. The bound is independent of the transverse length of the collar.

Let \(A\) be a collar whose core monodromy has finite order \(e\). Pass to the connected cyclic cover \(A'\to A\) of degree \(e\). The local system has trivial monodromy on \(A'\), so its period map lifts to \(\mathbb D\). The cover is again a hyperbolic collar with the lifted metric; its boundary perimeter is multiplied by \(e\le120\).

Project to \(S\) and apply Proposition 3.12, rescaling its metric by the uniform contraction constant if necessary. This bounds the image diameter on \(S\). The map \(\mathbb D\to S\) has compact homogeneous fibers of uniformly bounded diameter; horizontal lifting of paths bounds distances upstairs as well. Thus the lifted image in \(\mathbb D\) has bounded diameter.

In particular, a transverse crossing of \(A\) contributes bounded displacement to the lifted period map, however thin the collar is. This includes any fixed relative winding of the crossing: lift it to \(A'\), whose whole image has bounded diameter.

This argument needs only finite monodromy at the particular neck. It does not need a compact arithmetic quotient or anisotropy of the full monodromy group.

## Bounded trace from a pants decomposition

Shrink the threshold \(\epsilon\) if necessary. This preserves the theorem's hypothesis. A Bers pants decomposition can be chosen to include every essential geodesic shorter than this threshold, and all its cuffs have length bounded above in terms of \((g,s)\).

Truncate both short cuffs and the original cusps at boundary circles of a fixed positive perimeter. The resulting truncated pants range over a compact set of geometries, including zero cuff lengths. Paths in each fixed relative homotopy class between the distinguished boundary points therefore have bounded length. This is the construction of [Engel–Tayou, Proposition 3.8, Definition 3.9 and Proposition 3.11](https://arxiv.org/html/2305.00943v2#S3). Their proof explicitly allows cusp limits. Original punctures cause no new collar-crossing term: the reference generators turn around their truncated boundary circles.

Up to the mapping class group, there are finitely many topological pants decompositions and finitely many charts for their twist coordinates. In each chart choose reference generators of the fundamental group and a finite set of words whose traces generate the character algebra. Each reference word is represented by a fixed concatenation of:

* bounded paths in truncated pants;
* bounded winding paths along boundary circles;
* crossings of collars whose core length is at least \(\epsilon\), with bounded transverse length;
* crossings of shorter collars.

The first three kinds have bounded period displacement by length contraction. The last kind has bounded displacement by the preceding finite-order collar argument. Summing over the fixed word therefore gives

\[
d_{\mathbb D}(x,\rho(w)x)\le C_w,
\tag{4}
\]

uniformly over all curves and variations satisfying the hypothesis. The constants may depend on \(\epsilon\), which is fixed in the theorem.

Conjugating \(x\) to a fixed point of \(\mathbb D\), the matrices with displacement bounded by (4) lie in a compact subset of the real group: the isotropy group is compact. Their traces are bounded. Each trace is an integer, so the finite list of trace coordinates has only finitely many values. Semisimplicity then gives finitely many complex conjugacy classes of representations. This is the trace-coordinate argument in [Engel–Tayou, Proposition 3.2, Lemma 3.4 and Theorem 3.17](https://arxiv.org/html/2305.00943v2#S3), with finite-order collars replacing their anisotropic reduction.

The argument applies to punctured curves directly. It does not fill in a puncture with nontrivial unipotent peripheral monodromy.

## Integral lattice

We retain the integral conclusion because the invariant (2) depends on the lattice. Bounded complex characters alone would not justify that conclusion for arbitrary reducible representations.

Take one of the finitely many absolutely irreducible complex representation classes which has a rational realization. Any two rational realizations in this class are rationally conjugate: their intertwining equations are rational linear equations, and an invertible complex solution implies an invertible rational solution by density in that rational solution space.

Fix a rational realization preserving a lattice \(L_0\), and put

\[
R=\mathbb Z[\rho(\pi_1)]\subseteq\operatorname{End}_{\mathbb Z}(L_0).
\]

Absolute irreducibility makes \(R\) a full-rank order in the rational matrix algebra. Hence there is an integer \(M>0\) with

\[
M\operatorname{End}_{\mathbb Z}(L_0)\subseteq R.
\]

For any other invariant rational lattice \(L\), apply a rational homothety so that \(L\subseteq L_0\) and the gcd of all its coordinates is one. Matrix units give \(\operatorname{End}_{\mathbb Z}(L_0)L=L_0\), whence

\[
ML_0\subseteq L\subseteq L_0.
\tag{5}
\]

There are finitely many intermediate lattices. Rational homothety does not change the matrix representation after choosing corresponding lattice bases. Thus each rational class has finitely many integral conjugacy classes. This is the order argument already used in [period-integrality.md](period-integrality.md#a-regular-unipotent-element-controls-the-lattice), now applied after the collar trace bound. It completes the theorem.

## Consequence for the dense candidate

The representations \(\rho_n\) are absolutely irreducible and occupy distinct integral mapping-class orbits by (2). For every fixed \(\epsilon>0\), the theorem therefore bounds the set of parameters which can have a Hodge realization with finite-order monodromy on all essential geodesics of length less than \(\epsilon\).

For any sequence of realizable parameters tending to infinity, the infimum of the lengths of essential simple geodesics with infinite-order monodromy consequently tends to zero. Choose one such geodesic with length tending to zero. Equation (3) and the exponent calculation give (1).

Combine this with [period-higgs-kernel.md](period-higgs-kernel.md): every such realization must have

\[
a\in\{1,2,3,4\},\qquad
\deg\operatorname{div}(\beta)=10-2a,\qquad
\mathcal E=4a+1\le17,
\]

and an infinite-order unipotent part on a shrinking essential neck. These restrictions hold simultaneously.

The particular separating loop with monodromy

\[
U_n=A_nB_n^{-1}
=I+2n(E_{14}+E_{23})
\]

has an indefinite primitive monodromy form, which excludes it as a polarized CY-type limiting node in the explicit proposed plumbing. [The nodal calculation](period-higgs-realization.md#a-nodal-partition-and-its-hodge-obstruction) remains valid. The theorem here does not force the shrinking geodesic to have that conjugacy class. Nor does a sequence of variations on varying bases by itself supply an admissible variation over a punctured parameter disk. Those are separate missing steps.

The new target is therefore specific: control every possible essential unipotent neck for the candidate representations, or obtain an isotropic relative-finiteness theorem for this Hodge type. Neither has been proved here, and no Calabi–Yau realization or unrestricted deformation-finiteness conclusion follows.
