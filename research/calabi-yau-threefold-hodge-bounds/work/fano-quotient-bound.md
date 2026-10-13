# Hodge bound from a Fano quotient

Date: 2026-10-14. Status: new deduction from the three-dimensional log-index theorem, BAB, and topological triviality of algebraic families, pending independent review.

## Result

Let $X$ be a smooth connected complex projective threefold with
\[
K_X\simeq\mathcal O_X,\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]
Suppose a finite group $G$ acts faithfully on $X$ and the quotient $Y=X/G$ is a $\mathbf Q$-Fano variety: $-K_Y$ is $\mathbf Q$-Cartier and ample.

**Theorem.** The Hodge sums of all such $X$ are uniformly bounded, with no bound on $|G|$, polarization, or Picard number as input. The subclass with finite fundamental group is algebraically bounded. Within that subclass both $|G|$ and $|\pi_1(X)|$ are uniformly bounded.

The conclusion holds, in particular, if $G$ has nonempty divisorial ramification and
\[
\dim N^1(X)_{\mathbf R}^G=1.
\tag{1}
\]
Consequently all Picard-rank-one strict Calabi–Yau threefolds possessing a nonidentity automorphism with a fixed divisor have bounded Hodge numbers. The same Hodge bound applies to their smooth-deformation and smooth-Calabi–Yau-birational saturation.

No assertion is made that an arbitrary rank-one threefold admits such an automorphism. Nor does a nontrivial action on the holomorphic volume form alone imply the Fano-quotient hypothesis: an action with only isolated fixed points can have a terminal quotient with torsion canonical class.

## The quotient pair

Write $f:X\to Y$ for the finite quotient. If $B_i$ are the divisorial branch components and $e_i\ge2$ their generic ramification indices, put
\[
B=\sum_i\left(1-\frac1{e_i}\right)B_i.
\tag{2}
\]
The finite ramification formula gives
\[
K_X=f^*(K_Y+B).
\tag{3}
\]
The divisor $K_Y+B$ is $\mathbf Q$-Cartier and $\mathbf Q$-linearly trivial. One can see the latter either by taking the norm of a trivializing multiple in (3), or by descending a suitable tensor power of the holomorphic volume form.

The pair $(Y,B)$ is klt. Explicitly, for a divisorial valuation $E$ over $Y$, extend it to a valuation $F$ over $X$ of ramification index $e(F/E)$. On normalized resolutions, the finite ramification formula gives
\[
a(F,X,0)=e(F/E)\,a(E,Y,B),
\tag{4}
\]
where $a$ denotes log discrepancy. The left side is positive since $X$ is smooth. Thus all log discrepancies downstairs are positive. Finite quotients of a smooth variety also have $\mathbf Q$-Cartier canonical divisor; locally this is the usual quotient canonical sheaf, whose suitable group-order tensor power is invertible. These facts do not require that $G$ preserve the volume form.

All coefficients of $B$ belong to the fixed standard set
\[
\Phi_{\mathrm{st}}=\{1-1/e:e\in\mathbf Z_{\ge1}\}.
\]
[Yanning Xu, *Some Results about the Index Conjecture for log Calabi–Yau Pairs*, Theorem 1.13 and Conjecture 1.1](https://arxiv.org/pdf/1905.00297#page=3) give a positive integer $I$, depending only on dimension three and this coefficient set, such that
\[
I(K_Y+B)\sim0.
\tag{5}
\]
The theorem is stated for hyperstandard coefficients $\Phi(\{1\})$, which are precisely the coefficients needed here. Equivalently, one can first use global ACC to reduce the occurring coefficients to a finite set. This is the three-dimensional log-index theorem, not an assumption of Hodge boundedness.

There are two consequences of (5):
\[
e_i\mid I,\qquad
a(E,Y,B)\in I^{-1}\mathbf Z_{>0}.
\tag{6}
\]
The first follows by examining the coefficient of $B_i$ in the integral Cartier divisor $I(K_Y+B)$. The second follows by pulling that Cartier divisor to a resolution and comparing it with the integral canonical divisor. Hence $(Y,B)$ is $I^{-1}$-lc. As $B$ is effective, $Y$ itself is also $I^{-1}$-lc.

The integer $I$ is not asserted to bound the group order. A possibly large subgroup preserving the volume form is not detected by that character. The covering-degree argument below is necessary.

## A bounded family of labeled quotient pairs

Since $Y$ is $I^{-1}$-lc and Fano of fixed dimension, [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1](https://arxiv.org/pdf/1609.05543#page=1) bounds the varieties $Y$. Thus one can choose very ample Cartier divisors $H_Y$ with bounded embedding dimension, degree, and Hilbert polynomial, after a finite stratification of a finite-type parameter space.

The mixed degree
\[
(-K_Y)H_Y^2
\tag{7}
\]
is uniformly bounded in these embeddings. For example, it is four times the coefficient of $n^2$ in the Hilbert polynomial of $\mathcal O_Y(nH_Y)$. Normality ensures that the complete intersection of two sufficiently general hyperplanes avoids the singular locus; ordinary curve adjunction gives the same coefficient formula without needing a smooth threefold.

Since $B\sim_{\mathbf Q}-K_Y$ and every nonzero coefficient in (2) is at least $1/2$,
\[
\deg_{H_Y}B_{\mathrm{red}}
\le 2BH_Y^2
=2(-K_Y)H_Y^2.
\tag{8}
\]
Reduced subvarieties of fixed projective space with bounded degree form a bounded embedded family; see [Shuddhodan–Varshavsky, Appendix A, Theorem A.2.1](https://content.algebraicgeometry.nl/2022-6/2022-6-020.pdf). Applying this to the branch support and using the finite list $e_i\mid I$ shows that the pairs are log bounded with their ramification labels.

More concretely, for each possible index $e$ group together the components $B_i$ having $e_i=e$. There are finitely many such labeled reduced divisors. A finite union of projective incidence families parameterizes $Y$ and all of these divisors together. After stratification, this is a family of embedded schemes with exactly the required fibers; no boundedness of the original group action is used to construct it.

## The orbifold group recovers the full covering degree

First assume that $X$ is simply connected. Let
\[
Z=\operatorname{Sing}Y\ \cup\ \operatorname{Sing}(B_{\mathrm{red}}),
\qquad Y^\circ=Y\setminus Z.
\tag{9}
\]
If the branch support is empty, omit its singular locus. Here $B_{\mathrm{red}}$ is a reduced hypersurface on the smooth locus of $Y$, so $Z$ has complex codimension at least two in $Y$. Its singular locus includes intersections of distinct branch components. Thus $Y^\circ$ is smooth and the components of $B^\circ=B_{\mathrm{red}}\cap Y^\circ$ are disjoint smooth divisors.

Put
\[
X^\circ=f^{-1}(Y^\circ),\qquad
U=Y^\circ\setminus B^\circ,\qquad V=f^{-1}(U).
\]
The complement of $X^\circ$ has complex codimension at least two in the smooth $X$. General position for paths and null-homotopies therefore gives
\[
\pi_1(X^\circ)=\pi_1(X)=1.
\tag{10}
\]
Over $U$ the quotient is an unramified connected Galois cover, so
\[
1\longrightarrow\pi_1(V)\longrightarrow\pi_1(U)
\longrightarrow G\longrightarrow1.
\tag{11}
\]

Let $\mu_i$ be a small meridian about a generic smooth point of $B_i^\circ$, based in $U$. Its conjugacy class is determined up to inversion and change of base path. A meridian about a component of $f^{-1}(B_i^\circ)$ maps to a conjugate of $\mu_i^{e_i}$.

By van Kampen, filling these ramification divisors in $V$ produces $X^\circ$, and the kernel of $\pi_1(V)\to\pi_1(X^\circ)$ is normally generated by their meridians. Equation (10) says that this is all of $\pi_1(V)$. Combining this statement with (11) proves
\[
\boxed{
G\simeq
\pi_1(U)\big/
\left\langle\!\left\langle
\mu_i^{e_i}\ \text{for all branch components}
\right\rangle\!\right\rangle.
}
\tag{12}
\]
This is the full group $G$, including the kernel of its volume character. Stabilizers above codimension-two strata have not been discarded: removing those strata retains their local fundamental groups inside $\pi_1(U)$. No extra assumption of cyclicity or purely nonsymplectic action is needed.

The topological type of the labeled pair in (9), including its deleted closed subsets and the meridian power relations, takes only finitely many values. To justify this precisely, first stratify the finite-type algebraic family so that the fiber singular loci in (9) are the fibers of fixed algebraic subsets. Relative Jacobian ideals and flattening give such a finite stratification. Apply [Parusiński–Păunescu, *Arc-wise analytic stratification, Whitney fibering conjecture and Zariski equisingularity*, Theorem 9.3](https://math.univ-cotedazur.fr/~parus/publis/WhitneyFibrationArx3e.pdf) to the finite family of embedded closed subsets consisting of $Y$, its singular locus, the branch support, its singular locus, and the support with each index label.

That theorem gives local topological triviality preserving all these subsets on finitely many algebraic strata of the parameter space. Each stratum has finitely many connected components; within a connected component the fiber pairs are homeomorphic by composing local trivializations along a path. These homeomorphisms carry the meridian about a labeled component to a conjugate of a meridian or its inverse. Either choice preserves the normal subgroup generated by its $e$th power. Hence the groups on the right side of (12) have finitely many isomorphism types.

Some of the groups arising from parameter values outside the present quotient class may be infinite. Ignore them. The groups actually equal to $G$ are finite, so the maximum of their orders in this finite list is a finite number $M$:
\[
\boxed{|G|\le M\quad\text{when }X\text{ is simply connected}.}
\tag{13}
\]
No algorithm for computing $M$ is claimed. Finiteness of a list of group presentations alone would not bound arbitrary finite quotients of those groups; (12) is an isomorphism, which is the decisive additional point.

## Finite fundamental group

Suppose now that $\pi_1(X)$ is finite. Its universal cover $\widetilde X\to X$ is finite étale, smooth, projective and simply connected. It is again strict Calabi–Yau, as in [the finite-cover reduction](geometric-reduction.md#finite-fundamental-group).

Every automorphism of $X$ lifts to its universal cover. The lifts of elements of $G$ form a finite group $\widetilde G$ fitting into
\[
1\longrightarrow\pi_1(X)\longrightarrow\widetilde G
\longrightarrow G\longrightarrow1,
\qquad
\widetilde X/\widetilde G=Y.
\tag{14}
\]
The lifts are holomorphic automorphisms; projectivity makes them algebraic. The branch pair of the composite map is the same as (2), since the first cover is étale. Applying (13) to $\widetilde X\to Y$ gives
\[
|\pi_1(X)|\,|G|=|\widetilde G|\le M.
\tag{15}
\]

Let $D$ bound $H_Y^3$ in the quotient family. The ample Cartier divisor
\[
L=f^*H_Y
\]
on the original $X$ satisfies
\[
L^3=|G|H_Y^3\le MD.
\tag{16}
\]
The uniform very-ampleness statement used in [the integral-polarization argument](integral-small-transition.md) makes $8L$ very ample. Applying the established elementary bound $h^{1,1}+h^{2,1}\le38H^3$ to $H=8L$ yields
\[
\boxed{h^{1,1}(X)+h^{2,1}(X)\le19456MD.}
\tag{17}
\]
The same bounded very ample degree places the original smooth threefolds in a bounded embedded family, after bounding their ambient dimension by the hyperplane-section Castelnuovo inequality. Thus this is algebraic boundedness of the finite-fundamental-group subclass, not only a bound for its quotients or its universal covers.

If $\pi_1(X)$ is infinite, [the type K/A reduction](geometric-reduction.md) already gives Hodge sum at most $22$. Combining it with (17) proves the theorem with the noneffective constant
\[
B_{\mathrm{quot}}=\max\{22,19456MD\}.
\tag{18}
\]

## Picard-rank-one application

For a finite quotient,
\[
N^1(Y)_{\mathbf R}\simeq N^1(X)_{\mathbf R}^G.
\tag{19}
\]
Pullback is injective by the projection formula. Conversely, averaging a divisor over the finite group and applying finite-group descent after taking a sufficiently divisible tensor power gives every invariant numerical class.

Under (1), the quotient therefore has Picard rank one. If divisorial ramification is nonempty, $B$ is a nonzero effective $\mathbf Q$-Cartier divisor and $B\sim_{\mathbf Q}-K_Y$. Its intersection with the square of an ample class is positive. In a one-dimensional divisor space this makes $-K_Y$ a positive multiple of the ample ray, hence ample. The theorem applies.

In particular, let $\rho(X)=1$ and suppose a nonidentity automorphism has a nonempty fixed divisor. Every automorphism of a strict rank-one Calabi–Yau has finite order: its action preserves an ample numerical ray, a positive power preserves an ample line bundle, and the corresponding polarized automorphism group is finite because
\[
H^0(X,T_X)\simeq H^0(X,\Omega_X^2)=0.
\]
The finite cyclic subgroup generated by the automorphism has nonempty divisorial ramification and invariant Picard rank one. This proves the rank-one assertion.

Thus any rank-one sequence whose Hodge sums tend to infinity must eventually avoid every smooth deformation class having such a nonidentity fixed-divisor symmetry. This is a new exclusion of a geometric subclass; it does not produce a symmetry on an arbitrary threefold.

## Scope

The Fano condition is imposed on the actual finite quotient. A rational map to a Fano variety, a generically finite map which is not a group quotient, or a quotient merely birational to a Fano variety does not satisfy the proof.

Nontrivial action on the volume form is also insufficient. At an isolated fixed point an involution may act as $(-1,-1,-1)$; the quotient singularity $\frac12(1,1,1)$ is terminal. If there is no divisorial branch, the quotient canonical class can be torsion instead of antiample. Such quotients remain outside this theorem.

The boundedness conclusion rests on actual bounded quotient pairs and the equality (12). Log boundedness only modulo flops, without additional control of the covers through those changes, is not substituted for it. The unrestricted Calabi–Yau Hodge-bound proposition remains unresolved.
