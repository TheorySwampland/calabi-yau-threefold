# Generic period and semismall component genus

Date: 2026-10-23. Status: new deduction from full Calabi–Yau deformation theory and the Hodge-compatible semismall decomposition, pending separate mathematical review. A very general smooth representative has no nonzero rational third-cohomology class of Hodge types $(2,1)$ and $(1,2)$ alone. Consequently every component cover of a semismall ample-model contraction is rational. In the actual high-volume minimum-selector branch, the smooth Hodge sum differs from the target intersection-Hodge sum by exactly the number of exceptional primes, at most five. The total ramification degree of the component covers is at most four. The target intersection cohomology and unramified special-fibre complexity remain unbounded by this argument.

## Result

Let $X_0$ be a smooth strict projective Calabi–Yau threefold. One can choose a very general smooth deformation $X^\circ$ such that

$$
\boxed{
H^3(X^\circ,\mathbf Q)\cap
\bigl(H^{2,1}(X^\circ)\oplus H^{1,2}(X^\circ)\bigr)=0.
}
\tag{1}
$$

The intersection in (1) is taken inside $H^3(X^\circ,\mathbf C)$. Property (1) persists on every smooth projective flop model of $X^\circ$. It is stronger than merely excluding a specified positive-genus ruled divisor; its proof uses all directions of the full Kuranishi family.

Choose a fresh actual minimum integral movable-volume selector after this deformation and make it nef by smooth flops. Denote the resulting smooth source by $X$. In the high-volume nonfibred branch of [minimum-selector-exceptional-curve-rank.md](minimum-selector-exceptional-curve-rank.md), write

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad
V=H^3\ge730,\qquad 0\le c_2(X)H\le2V+24,
\tag{2}
$$

where $A$ is the actual ample Cartier line bundle of the full-ring model. Let $e$ be the number of exceptional prime divisors, and let $N$ be the total geometric transverse ADE rank. Then

$$
\boxed{
h^{2,1}(X)=ih^{2,1}(Y),\qquad
h^{1,1}(X)=ih^{1,1}(Y)+e,\qquad 0\le e\le N\le5.
}
\tag{3}
$$

Every smooth component-cover curve $C_E$ associated with an exceptional prime $E$ is $\mathbf P^1$, and every singular-centre normalization $\Gamma_i^\nu$ is $\mathbf P^1$. If

$$
p_E:C_E\longrightarrow\Gamma_i^\nu
\tag{4}
$$

is the finite map attached to $E$, of degree $d_E$, then

$$
\boxed{
\sum_E\deg\operatorname{Ram}(p_E)
=2\sum_E(d_E-1)=2(N-e)\le4.
}
\tag{5}
$$

Thus there are at most four points on the disjoint union of the centre normalizations at which the component permutation cover has nontrivial local monodromy. These are branch values of the completed covers, rather than all special points of the contraction.

Smooth deformation and smooth flops preserve the Hodge numbers of $X_0$. Equation (3) therefore transfers an absolute target intersection-Hodge bound to the original smooth Hodge sum with an additive loss of at most five. It does not provide that target bound.

## A period hyperplane cannot contain a full deformation chart

Use a small simply connected full Kuranishi chart

$$
\pi:\mathcal X\longrightarrow B
\tag{6}
$$

of $X_0$. The chart is smooth, and its fibres remain strict and projective after shrinking. In particular, $H^2(\mathcal O_{X_0})=0$ removes the obstruction to extending an ample line bundle, and ampleness persists locally. The locally complete chart and this extension of a polarization are the same standard inputs used in [generic-root-free-representative.md](generic-root-free-representative.md#a-locally-complete-deformation-chart). In particular, the Kodaira–Spencer map identifies

$$
T_bB\simeq H^1(X_b,T_{X_b}).
\tag{7}
$$

Trivialize the rational local system $R^3\pi_*\mathbf Q$ and choose a nowhere-zero holomorphic local section $\Omega_b$ of the Hodge line $H^{3,0}(X_b)$. Write $Q$ for the flat nondegenerate alternating cup-product pairing. For a nonzero flat rational class $w$, consider the holomorphic function

$$
F_w(b)=Q(w,\Omega_b).
\tag{8}
$$

This function is not identically zero. Indeed, if it vanished on the whole chart, both $\Omega_b$ and every first derivative of $\Omega_b$ would pair trivially with $w$. Infinitesimal variation of the Hodge line identifies the derivative modulo $H^{3,0}$ with

$$
H^1(T_{X_b})\longrightarrow H^1(\Omega^2_{X_b})=H^{2,1}(X_b),
\qquad \xi\longmapsto\xi\mathbin{\lrcorner}\Omega_b.
\tag{9}
$$

Contraction with the nowhere-vanishing three-form is an isomorphism of bundles $T_{X_b}\simeq\Omega^2_{X_b}$, so (7) and (9) are surjective. Hence $w$ would pair trivially with

$$
F^2H^3(X_b,\mathbf C)
=H^{3,0}(X_b)\oplus H^{2,1}(X_b).
\tag{10}
$$

Because $w$ is rational, it is real. Complex conjugation then shows that it also pairs trivially with $\overline{F^2}$. The two spaces in question sum to all of $H^3(X_b,\mathbf C)$. Nondegeneracy of $Q$ would imply $w=0$, a contradiction. The argument also covers a zero-dimensional Kuranishi base: in that case $H^{2,1}=0$ and $H^{3,0}\oplus H^{0,3}=H^3$.

Therefore each zero locus

$$
Z_w=\{b\in B:F_w(b)=0\}
\tag{11}
$$

is a proper closed analytic subset. There are only countably many nonzero rational classes. Outside $\bigcup_{w\ne0}Z_w$, no nonzero rational class pairs trivially with $\Omega_b$. Baire's theorem gives a dense nonempty complement, and this choice can be combined with any other countable collection of proper analytic exceptions used in the reduction.

A class of types $(2,1)$ and $(1,2)$ pairs trivially with a $(3,0)$ class by Hodge type. This proves (1). In particular, no nonzero rational sub-Hodge structure of $H^3(X^\circ)$ can have only those two Hodge types.

This is a generic-source statement. A fixed special source can have nonzero rational classes of these types, including the contribution of positive-genus exceptional component covers. Nor does the proof assert that the complement of all $Z_w$ is analytic open or that the countable family of period hyperplanes is locally finite.

## Passage to a nef selector does not lose the property

A smooth projective threefold flop has a diagram

$$
X\xrightarrow{g}Z\xleftarrow{g^+}X^+
\tag{12}
$$

in which both contractions are small. Their positive-dimensional fibres are curves over finitely many points. The strict inequality $2\dim g^{-1}(z)=2<3$ at those points makes these maps small also in the decomposition-theorem sense. The same Hodge-compatible decomposition theorem used below therefore gives

$$
H^3(X,\mathbf Q)\simeq IH^3(Z,\mathbf Q)
\simeq H^3(X^+,\mathbf Q)
\tag{13}
$$

as rational pure Hodge structures. Thus (1), which is stated purely in terms of that structure, persists through every finite sequence of smooth flops. Equality of Hodge numbers alone would not suffice for this step; (13) gives the required rational Hodge isomorphism.

The reduction chooses the generic smooth source first, then a fresh minimum movable selector, then its nef representative. It does not require a previously selected contraction or polarization to survive the deformation. If this procedure enters the already bounded fibred or low-volume branch, that branch applies separately; (2) describes the remaining high-volume case.

## Semismallness removes the entire curve-genus term

The [semismall transfer note](minimum-selector-semismall-hodge-transfer.md#from-the-local-system-to-the-component-cover) proves, as rational pure Hodge structures,

$$
H^k(X,\mathbf Q)\simeq IH^k(Y,\mathbf Q)
\oplus\bigoplus_EH^{k-2}(C_E,\mathbf Q)(-1).
\tag{14}
$$

The indexing is by exceptional prime divisors. The curve $C_E$ is the smooth completion of the connected component cover associated with the monodromy orbit of the geometric exceptional curves in $E$. Normalization separates these curves even when $E$ is nonnormal. In particular, the curve in (14) is not automatically the normalization of the image centre.

The Hodge compatibility of (14) is part of [de Cataldo–Migliorini, *The Hodge theory of algebraic maps*, Theorem 2.2.1 and Theorem 2.2.3(a)](https://www.numdam.org/item/10.1016/j.ansens.2005.07.001.pdf#page=10). Equivalently, the semismall projectors have the algebraic-correspondence realization of [de Cataldo–Migliorini, *The Chow motive of semismall resolutions*, Theorem 2.4.1](https://arxiv.org/pdf/math/0204067#page=7). This compatibility is essential: a mere equality of Betti numbers would not justify the following step.

Set $k=3$ in (14). Every nonzero summand $H^1(C_E,\mathbf Q)(-1)$ would give a nonzero rational sub-Hodge structure of types $(2,1)$ and $(1,2)$ in $H^3(X)$. Property (1) excludes it. Thus

$$
H^1(C_E,\mathbf Q)=0,
\qquad g(C_E)=0
\quad\text{for every exceptional prime }E.
\tag{15}
$$

This argument bypasses questions about simultaneous deformation of normalization maps and about whether an individual prime can be exposed as a primitive type-III contraction. It also distinguishes the present semismall setting from a type-II elliptic-cone extraction: an irregular resolution of such a surface need not inject its first cohomology into the ambient third cohomology, and its contraction has a two-dimensional fibre.

Since every $C_E$ is smooth, connected, and projective, (15) gives $C_E\simeq\mathbf P^1$. Taking $k=2,3$ in (14), and using $e\le5$ from the curve-rank bound, proves (3). The finite map (4) then forces $\Gamma_i^\nu\simeq\mathbf P^1$ by Riemann–Hurwitz.

## The component-monodromy ramification budget

The degree $d_E$ in (4) is the size of the corresponding monodromy orbit in the generic transverse Dynkin diagram. Hence

$$
\sum_Ed_E=N,
\qquad \#\{E\}=e.
\tag{16}
$$

Both curves in (4) are rational. In characteristic zero, Riemann–Hurwitz gives

$$
\deg\operatorname{Ram}(p_E)=2d_E-2.
\tag{17}
$$

It remains to bound the total number of nodes lost when passing from diagrams to monodromy orbits. The only connected ADE diagrams of rank at most five are $A_1,\ldots,A_5,D_4,D_5$. Their automorphism groups give the following elementary bounds.

| Diagram | Nontrivial orbit operation | Maximum $N_i-e_i$ |
| --- | --- | --- |
| $A_n$, $1\le n\le5$ | Reversal of the chain | $\lfloor n/2\rfloor$ |
| $D_4$ | Permutation of the three outer nodes | $2$ |
| $D_5$ | Interchange of its two terminal fork nodes | $1$ |

In every row the loss is at most $\lfloor N_i/2\rfloor$. Since $N\le5$,

$$
N-e\le\sum_i\left\lfloor\frac{N_i}{2}\right\rfloor
\le\left\lfloor\frac N2\right\rfloor\le2.
\tag{18}
$$

Summing (17) proves (5). Every branch value contributes a positive integer to the total ramification degree of at least one component cover, so the number of distinct branch values on the disjoint union of centre normalizations is at most four.

For example of the general mechanism, not a Calabi–Yau construction, an orbit of two adjacent nodes in a folded $A_2$ or $A_4$ diagram has a connected double component cover. Equation (15) makes that cover a degree-two map $\mathbf P^1\to\mathbf P^1$, so it has exactly two branch values. A nonnormal exceptional prime with this orbit cannot retain an unbounded-genus component cover on the selected generic source. The table and (18) apply simultaneously to all fourteen allowed ADE multisets, rather than only this orbit type.

## Remaining issue

The new generic selection removes every exceptional component-cover genus contribution and bounds the ramification of component permutation monodromy. It does not bound the number of unramified degenerations of a fibre, the complexity of a special fibre with trivial local component permutation, the number of singular points of an image curve, or isolated small exceptional curves. Point strata still have no separate semismall summand, but their geometry can be contained in $IH^*(Y)$ itself.

Thus the high-volume target after generic selection is the intersection-Hodge sum of the actual full-ring model, with an additive smooth-source correction of at most five. Neither an absolute bound for that target sum nor an unbounded-Hodge sequence has been obtained.
