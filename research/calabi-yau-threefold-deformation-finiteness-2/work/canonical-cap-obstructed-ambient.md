# Global realization of an obstruction on a Fano section cone

Author: Lacia. Date: 2026-10-28. Status: an explicit globalization theorem and an obstruction-transfer criterion; new deductions await independent review. No obstructed ambient fourfold satisfying all the requested cap hypotheses has been constructed.

## Result

The search has not produced an actual canonical Gorenstein Fano fourfold with finite singular locus, \(b_3=0\), a smooth ample anticanonical strict Calabi–Yau boundary, and obstructed ambient deformation functor. This is a result of the present search, not a claim that such a witness is absent from the literature or cannot exist.

There is, however, no additional globalization gap for a specified class of local candidates. Let \(V\) be a smooth projective Fano threefold with a very ample line bundle \(L\) such that

\[
-K_V=rL,\qquad r\ge1,
\qquad R=\bigoplus_{m\ge0}H^0(V,mL)
\text{ is generated in degree one}.
\tag{G1}
\]

The full ring \(R\) is normal. Put

\[
C=\operatorname{Spec}R,\qquad
W=\operatorname{Proj}(R[z]),\qquad \deg z=1.
\tag{G2}
\]

**Globalization theorem.** Every graded Artin deformation of \(R\) whose base parameters have nonnegative weights gives an actual projective deformation of \(W\). Its restriction to the vertex chart is the original affine deformation. If the original germ deformation fails to lift across some small Artin extension in the **ordinary** deformation functor, then the projective deformation fails to lift too.

In particular, every homogeneous cotangent tangent class

\[
v\in T^1_R(-m),\qquad m\ge0,
\tag{G3}
\]

is globally realized. If one such class has a nonzero ordinary primary obstruction, or if a higher graded deformation of these weights has an ordinary nonlift, then \(W\) is an actual witness to obstructed ambient deformation with all the required cap geometry.

The missing input is therefore a nonzero **actual obstruction value** for such a Fano section cone. A nonzero \(T^2\) space, or an obstruction only to preserving a grading, is not that input.

## The projective cone has the required cap geometry

The intermediate line-bundle cohomology of \(V\) vanishes:

\[
H^1(V,mL)=H^2(V,mL)=0
\qquad(m\in\mathbf Z).
\tag{G4}
\]

For \(m>-r\), write \(mL=K_V+(m+r)L\) and apply Kodaira vanishing. For \(m\le-r\), use Serre duality and the corresponding nonnegative twist; the zero-twist groups vanish because \(V\) is Fano.

Thus \(R\) is Cohen–Macaulay, and its graded canonical module is

\[
\omega_R\simeq R(-r).
\]

Adjoining the degree-one variable gives

\[
\omega_{R[z]}\simeq (R[z])(-r-1),
\qquad
-K_W=(r+1)H,
\qquad H=\mathcal O_W(1).
\tag{G5}
\]

Consequently \(W\) is a projective Gorenstein Fano fourfold. The punctured affine cone is the \(\mathbf G_m\)-bundle of \(L^{-1}\) over smooth \(V\), so its only possible singularity is the vertex. The same is true of \(W\).

For the standard ruled resolution \(f:\widetilde W\to W\), the exceptional divisor \(E\) is \(V\), with normal bundle \(L^{-1}\), and

\[
K_{\widetilde W}=f^*K_W+(r-1)E.
\tag{G6}
\]

For example, use the quotient convention
\(\widetilde W=\mathbf P_V(\mathcal O_V\oplus L)\), with tautological class \(\xi=f^*H\) and \(E=\xi-\pi^*L\). The projective-bundle canonical formula gives (G6). Hence the vertex is canonical; it is crepant when \(r=1\). If the cone is smooth, there is no local obstruction to seek.

The bundle \(H\) is very ample. Choose a general member

\[
X\in |(r+1)H|
\tag{G7}
\]

whose coefficient of \(z^{r+1}\) is nonzero. It avoids the vertex and is smooth by Bertini. Adjunction gives \(K_X\simeq\mathcal O_X\). The divisor sequence

\[
0\longrightarrow\omega_W\longrightarrow\mathcal O_W
\longrightarrow\mathcal O_X\longrightarrow0
\]

and Fano vanishing, together with Serre duality on the Gorenstein fourfold, give

\[
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0,
\qquad H^0(X,\mathcal O_X)=\mathbf C.
\tag{G8}
\]

Thus \(X\) is an actual smooth strict projective Calabi–Yau threefold, ample and anticanonical in \(W\).

Finally, contracting \(E\) topologically identifies \(W\) with \(\widetilde W/E\). The projective-bundle decomposition and restriction to the section \(E\) give

\[
H^3(W,\mathbf Q)
\simeq H^3(\widetilde W,E;\mathbf Q)
\simeq H^1(V,\mathbf Q)(-1)=0.
\tag{G9}
\]

More explicitly, restriction \(H^k(\widetilde W)\to H^k(E)\) is surjective, with kernel the tautological summand \(H^{k-2}(V)(-1)\). The pair sequence gives (G9). Thus the topology required for the formal boundary criterion is automatic in this cone construction.

## The graded Artin input

Let \(B\) be a finite-dimensional local \(\mathbf C\)-algebra, with residue field \(\mathbf C\), equipped with a nonnegative grading

\[
B=\bigoplus_{a\ge0}B_a.
\tag{G10}
\]

Its residue map is graded. Degree-zero nilpotent parameters are allowed. This is a grading on the actual algebra: if a polynomial presentation is used, its defining ideal must be weighted homogeneous.

Let \(\mathscr R\) be a finitely generated graded \(B\)-algebra, flat over \(B\), with specified graded special fiber

\[
\mathscr R\otimes_B\mathbf C\simeq R.
\tag{G11}
\]

The weights on the original generators of \(R\) remain positive. A parameter of weight \(m\) corresponds to a cotangent tangent weight \(-m\). This accounts for the sign in (G3).

There is an intrinsic ring homomorphism

\[
\rho:B\longrightarrow B[z],
\qquad b_a\longmapsto b_a z^a
\quad(b_a\in B_a).
\tag{G12}
\]

On the target, the coefficient copy of \(B\) is placed in degree zero and \(z\) has degree one. Multiplication respects degrees, so (G12) is well-defined. Weighted homogeneity of the relations is essential; arbitrary substitutions into an ungraded Artin presentation would not define this map.

Define the homogenized algebra

\[
\boxed{\mathscr S
=\mathscr R\otimes_{B,\rho} B[z].}
\tag{G13}
\]

This is an ordinary graded algebra over the degree-zero copy of \(B\). The projective family is

\[
\mathscr W_B=\operatorname{Proj}_B\mathscr S.
\tag{G14}
\]

## Flatness and recovery of the vertex chart

Flatness in (G13) is direct. The algebra \(\mathscr R\) is \(B\)-flat, so base change makes \(\mathscr S\) flat over \(B[z]\), and hence over its coefficient algebra \(B\). The special fiber is

\[
\mathscr S\otimes_B\mathbf C\simeq R[z].
\tag{G15}
\]

Each homogeneous piece of \(\mathscr S\) is a direct summand as a \(B\)-module and is finite. It is therefore finite flat, hence finite free over the Artin local base. The relative Proj in (G14) is projective and flat, with special fiber \(W\).

One can also see the degreewise ranks explicitly. Choose a homogeneous \(\mathbf C\)-basis of \(R\) and lift it homogeneously to \(\mathscr R\). The resulting map from the direct sum of the correspondingly shifted copies of \(B\) is surjective by nilpotence of \(\mathfrak m_B\). Flatness makes its kernel zero modulo \(\mathfrak m_B\), so nilpotence kills the kernel as well. Thus \(\mathscr R\) is graded-free, even though its total \(B\)-rank is infinite. After (G13), its degree-\(d\) piece has the finite rank of \(R[z]_d\).

On the affine vertex chart, dehomogenization gives

\[
\boxed{
\left(\mathscr S[z^{-1}]\right)_0
\simeq\mathscr R
}
\tag{G16}
\]

as ordinary \(B\)-algebras. The isomorphism sets \(z=1\). Its inverse sends an element of homogeneous degree \(d\) to that element multiplied by \(z^{-d}\); relation (G12) makes this \(B\)-linear.

Hence \(D_+(z)\subset\mathscr W_B\) is exactly \(\operatorname{Spec}\mathscr R\). This realizes the original affine deformation inside an actual projective deformation, not merely at the level of tangent-space dimensions.

## Ordinary obstruction transfers to the ambient

Suppose \(B'\twoheadrightarrow B\) is a small extension of local Artin algebras and the germ at the vertex of \(\operatorname{Spec}\mathscr R\) has no lift to \(B'\) in its ordinary deformation functor. The extension \(B'\) need not carry a grading.

If \(\mathscr W_B\) admitted a flat projective lift \(\mathscr W_{B'}\), the open subset \(D_+(z)\) would persist as an open subset of that lift: nilpotent thickenings do not change the underlying topological space. Its lift is affine, since a nilpotent thickening of an affine scheme is affine. Restricting \(\mathscr W_{B'}\) to this open and then to the vertex germ would lift the prescribed deformation (G16), a contradiction.

This argument does not assume that \(z\), the chosen polarization, the projective-cone presentation, or a \(\mathbf G_m\)-action survives in the hypothetical lift. The contradiction uses the ordinary local nonlift. Therefore

\[
\boxed{
\text{ordinary local nonlift of (G11)}
\Longrightarrow
\operatorname{Def}(W)\text{ is obstructed}.
}
\tag{G17}
\]

Combining (G5)–(G9) with the frozen [ambient reduction](canonical-cap-higher-lifting.md#the-ambient-reduction) then gives

\[
\operatorname{Def}(W,X)\longrightarrow\operatorname{Def}(X,N)
\quad\text{is not formally smooth},
\qquad N=(-K_W)|_X.
\tag{G18}
\]

The forgetful map from the pair to its ambient deformation functor is formally smooth because \(H^1(X,N)=0\), exactly as in that retained reduction.

Equation (G18) would refute universal formal boundary lifting. It would not, by itself, show that the actual boundary image fails to contain a neighborhood; openness is weaker than formal smoothness.

## A concrete first-order certificate would suffice

For a homogeneous class \(v\in T^1_R(-m)\), \(m\ge0\), its standard first-order representative is a graded flat deformation over

\[
B=\mathbf C[\epsilon]/(\epsilon^2),
\qquad \deg\epsilon=m.
\]

If a homogeneous relation \(f\) has degree \(d\), the perturbed term has the form

\[
f+\epsilon g,\qquad \deg g=d-m.
\]

The construction (G13) replaces it by

\[
\boxed{f+\eta z^m g}
\tag{G19}
\]

over the ordinary degree-zero parameter \(\eta\). It homogenizes the entire flat deformation algebra, including its syzygies, rather than just a list of equations.

It is therefore enough to exhibit an actual smooth Fano pair \((V,L)\) satisfying (G1), a class \(v\), and a nonzero primary obstruction

\[
\operatorname{ob}_2(v)\in T^2_R(-2m)
\tag{G20}
\]

which forbids an ordinary lift to \(\mathbf C[\epsilon]/(\epsilon^3)\). The homogenized first-order deformation of \(W\) then has no second-order lift by (G17).

A nonzero value on a mixed tuple of nonpositive tangent weights works as well: use the graded first-order base with several parameters, quotient by the square of its maximal ideal, and apply (G13). For a higher-order obstruction, retain its actual graded Artin family and an ordinary nonlift across a small extension.

The distinction is between a vector space and its obstruction map. Neither

\[
T^2_R(-2m)\ne0
\quad\text{nor}\quad
T^1_R(-m)\ne0
\]

proves (G20). A computation that only fails to lift equivariantly must also justify why an ordinary, possibly nonequivariant lift cannot exist.

## The weight restriction inherited from the Fano calculation

The newly frozen [Fano obstruction-weight theorem](finite-cover-mixed-deformation.md#the-fano-obstruction-weights) proves, for the full smooth Fano threefold section cone in (G1),

\[
T^2_R(k)=0\qquad(k\ge0).
\tag{G21}
\]

It also proves that if all negative \(T^1_R\) weights vanish, the complete local semiuniversal base is smooth. That conclusion includes arbitrary mixed-weight deformations, not only graded ones.

Thus a cone witness of the present type must contain genuinely negative tangent directions. Conical deformation parameters alone cannot produce the desired obstruction. The general \(V_{22}\) cone treated in that note has even \(T^2_R=0\) in all weights and cannot be a witness.

The homogenization theorem supplies the missing projective realization for actual obstruction values involving the eligible nonpositive tangent weights. It does not assert that such a value occurs on a particular Fano cone.

## What the primary examples do and do not supply

Two source checks narrow the search without giving a witness.

* [Altmann, *Toric Q-Gorenstein Singularities*, Corollary (2.8)(1), p. 10](https://arxiv.org/pdf/alg-geom/9403003#page=10), makes every isolated Gorenstein toric singularity of dimension at least four rigid. The frozen local-unobstructedness criterion therefore excludes isolated toric fourfold caps from this obstruction search.
* [Petracci, *On deformation spaces of toric singularities and on singularities of K-moduli of Fano varieties*, Theorem C and its proof in Section 5.1](https://arxiv.org/pdf/2105.01174v2#page=22), obtains higher-dimensional examples from three-dimensional ones by taking products with projective space. In dimension four, an isolated singular point of the threefold becomes a singular curve. Those examples do not satisfy the finite-singular-locus hypothesis here.

These are scope exclusions, not a classification of all obstructed canonical Fano fourfolds. Singularity of a coarse moduli quotient would also not establish obstruction of the ambient deformation functor.

The frozen [17-dimensional defect cone](canonical-cap-nonlci-defect.md#the-exact-local-weight-calculation) remains exactly at its recorded scope. Its nonzero relative obstruction space and its existing open boundary production are not converted into a nonzero value of (G20).

## The exact remaining input

The cone route now has a complete projective realization statement. To obtain the requested actual counterexample, it suffices to produce:

* An actual smooth subcanonical Fano threefold satisfying (G1).
* A graded flat deformation (G11) over an Artin base of nonnegative parameter weights.
* A small extension across which the induced vertex germ has no ordinary lift.

The theorem constructs the required canonical Gorenstein Fano fourfold and its smooth strict anticanonical boundary from these data, and proves the global obstruction. No separate global-to-local tangent-surjectivity theorem is needed for that chosen deformation.

The last item has not been supplied by the present search. No witness to obstructed ambient deformation, no counterexample to formal boundary lifting, and no counterexample to actual open boundary production is claimed.
