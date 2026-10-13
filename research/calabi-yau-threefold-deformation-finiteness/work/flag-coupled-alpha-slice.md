# An exact nonzero-character deformation slice

Date: 2026-10-14. Status: exact homogeneous projective family at the integrated fiber \(Z_1\), over a reduced base consisting of two parameter planes. Its completed local germ is constant. The character restriction makes the calculation exhaustive at every order within the stated normalized equivariant problem; no assertion is made about the unrestricted global deformation functor.

Later development (2026-10-14): the [mixed weight barrier](flag-coupled-mixed-weight-barrier.md) excludes smoothing at every order throughout the equivariant zero-plus-alpha sector, even when the completed germ is no longer constant. [Negative-character support and compatibility](flag-coupled-transverse-support.md) delimit extensions to other sectors; unrestricted mixed-character paths remain open.

## Result and scope

Continue from [the complete first-order local image](flag-coupled-local-deformation.md) and [the secondary calculation in the zero character](flag-coupled-secondary-local.md). Let

\[
\alpha=E-u=(-1,1,0,0,0)
\]

in the residual character lattice \((u,E,z_0,z_{18},p)\). At \(Z_1\), the homogeneous global tangent of character \(\alpha\) has dimension three. Choose the explicit quotient basis \(e_0,e_1,e_2\) below, and corresponding parameters \(\eta_0,\eta_1,\eta_2\), each with character \(-\alpha\).

There is an exact flat homogeneous family over

\[
\mathcal B=\operatorname{Spec}
\frac{\mathbf Q[\eta_0,\eta_1,\eta_2]}
{\eta_2(\eta_0+\eta_2)}.
\tag{1}
\]

Thus the parameter scheme is the reduced union of the planes \(\eta_2=0\) and \(\eta_0+\eta_2=0\). The tangent vector \(e_2\) alone does not lift through order two; \(e_2-e_0\) does, and belongs to the second plane.

After completing at the original parameter point and the specified projective germ, both branches of (1) retain the complete intersection

\[
\mathbf Q[[c,W,E,v,x]]/(cW,E(W+vx)).
\tag{2}
\]

The family therefore does not smooth this germ. Moreover, the equations below are exhaustive after first-order ambient normalization for equivariant homogeneous deformations whose base is topologically generated in character \(-\alpha\). This restricted all-order assertion uses the absence of higher-character quadratic slots and the zero doubled-character tangent, as proved below. Arbitrary mixed-character deformations are outside this conclusion. A deformation with first tangent of character \(\alpha\) but unrestricted higher-order characters is also outside the all-order conclusion.

## Equation

Use the original homogeneous names of the closed family at \(t=1\), with \((u,a,y,A,B,C,E,c)=(a_0,a_1,a_2,a_3,a_4,a_5,a_6,a_7)\) and \((v,b,x,d)=(b_0,b_1,b_2,b_{22})\). A table entry adds to the right-hand side of the equation with the indicated quadratic head. Every omitted entry is zero.

| Head | \(e_0\) | \(e_1\) | \(e_2\) |
| --- | --- | --- | --- |
| \(AC\) | \(C^2\) | \(0\) | \(0\) |
| \(AE\) | \(CE\) | \(0\) | \(0\) |
| \(cp\) | \(0\) | \(Eb\) | \(0\) |
| \(cd\) | \(0\) | \(Eq\) | \(-Eq\) |
| \(aq\) | \(0\) | \(Ed\) | \(Ev\) |
| \(ac\) | \(0\) | \(E(b-v)\) | \(0\) |
| \(uv\) | \(0\) | \(-Ev\) | \(0\) |
| \(uE\) | \(0\) | \(-E^2\) | \(0\) |
| \(uC\) | \(0\) | \(-CE\) | \(0\) |
| \(uB\) | \(0\) | \(-C^2\) | \(0\) |
| \(uA\) | \(0\) | \(C(v-b)\) | \(-bC/2\) |
| \(xd\) | \(0\) | \(0\) | \(bC\) |
| \(bd\) | \(0\) | \(0\) | \(-Ev\) |
| \(vx\) | \(0\) | \(0\) | \(-bC\) |

The exact family changes the tails by

\[
\eta_0e_0+\eta_1e_1+\eta_2e_2
-\eta_1^2\{ac\mapsto E^2\}
-\eta_0\eta_1\{uA\mapsto CE\},
\tag{3}
\]

and retains every other equation. Formula (3), together with (1), specifies the entire projective family, including all exterior coordinates. Its coefficients are polynomial and have no parameter denominators.

## The quadratic obstruction

The exact homogeneous solve in character \(\alpha\) gives 231 quadratic unknowns, a 13-dimensional global Hom space, and a 10-dimensional ambient derivation image. The three table columns have respectively 2, 11, and 6 nonzero monomial terms and form a quotient basis.

At character \(2\alpha\) there are 22 quadratic unknowns, but

\[
\operatorname{Hom}(I,R)_0^{2\alpha}=0.
\tag{4}
\]

There is therefore no freedom to change a second-order companion in this character once it exists. Projecting the six quadratic residuals of a general first-order vector modulo the full doubled-character companion matrix gives exactly one independent compatibility equation:

\[
\boxed{\eta_0\eta_2+\eta_2^2=0.}
\tag{5}
\]

This is a global flatness obstruction, not a local smoothing class. The first-order local image is still zero for all three directions.

For transparency, the pure \(e_1\) residual has 18 entries and is removed by \(ac\mapsto-E^2\). The mixed \(e_0e_1\) residual also has 18 entries and is removed by \(uA\mapsto-CE\). The pure \(e_2\) residual has eight entries and has no solution. Its obstruction is equal to the mixed \(e_0e_2\) obstruction, which produces (5). The direction \(e_2-e_0\) has no quadratic residual at all. These calculations give (3) modulo the cube of the parameter ideal.

## Why the calculation stops at the cubic check

The crucial finite bound is a property of this actual global grading. The \(E\)-coordinate of the residual character is one on exactly the variables \(B,C,E\), and zero on every other homogeneous coordinate.

A quadratic correction of character \(n\alpha\) increases this coordinate by \(n\). A quadratic monomial has \(E\)-coordinate at most two, while every quadratic head has nonnegative \(E\)-coordinate. Therefore no quadratic correction of character \(n\alpha\) exists for \(n\ge3\). The numbers of possible quadratic slots for \(n=1,2,3,\ldots\) are

\[
231,\ 22,\ 0,\ 0,\ldots.
\tag{6}
\]

Every shared-head critical pair has ordinary degree three. During reduction of (3), a term with total parameter degree \(n\) has monomial character increased by \(n\alpha\). Since a cubic monomial has \(E\)-coordinate at most three, such a term necessarily has

\[
n\le3.
\tag{7}
\]

Thus there are no fourth-order or higher critical-pair terms to check. This bound is an exact grading argument, not an expectation inferred from several successful truncations.

The cubic residual was evaluated on

\[
(1,0,0),\quad(0,1,0),\quad(1,1,0),\quad(1,-1,0)
\tag{8}
\]

in the first plane, and on

\[
(-1,0,1),\quad(0,1,0),\quad(-1,1,1),\quad(-1,-1,1)
\tag{9}
\]

in the second plane. Every residual is zero. Four such evaluations determine a homogeneous cubic in two variables: the two coordinate axes kill the pure terms, and the two sums with signs kill the mixed terms. The common \((0,1,0)\) test is shared, so seven evaluations suffice.

Consequently every full critical-pair remainder vanishes on both parameter planes. Their ideals intersect in the principal ideal \((\eta_2(\eta_0+\eta_2))\), so all remainders vanish over the whole coefficient ring of (1), including the intersection of the planes. This proves the exact flatness of (3).

To connect the reduction argument with a global monomial order, start from the weight order of the integrated central fiber. Subtract a sufficiently large multiple of the \(E\)-coordinate from each variable weight; this leaves the old homogeneous comparisons unchanged and makes every new positive-\(\alpha\) tail smaller than its head. Adding the same sufficiently large constant to all variable weights makes them positive without changing any quadratic comparison. Hence the same quadratic heads form a monic Gröbner basis over (1). Their standard monomials are a free basis over the parameter ring, so the projective family is flat with its original Hilbert function.

The same argument explains the scope of exhaustiveness. Over an equivariant complete local base generated in character \(-\alpha\), a normalized quadratic tail can only have parameter degrees one and two. Ambient linear changes remove the ten first-order derivation directions, leaving the three displayed coefficients. Equation (4) makes the second-order companion unique, and (5) is its necessary compatibility condition. Formula (3) supplies that companion and all remaining equations. The cubic check proves that no further relation appears. This is an exhaustive normalized slice for this character-restricted deformation problem; it does not remove parameters of other characters from the full global problem.

## Exact local trivialization

Set \(b=1\),

\[
\ell=1-v,\qquad W=A-x+y/2.
\]

The family retains

\[
cW=pE=yE=0.
\tag{10}
\]

Its gamma equation and short-path equation become

\[
vx=pT/2-A+x-\eta_2C,
\qquad
WE=(\ell+\eta_0E)C.
\tag{11}
\]

The second equation follows from the deformed \(AE\) equation and \(yE=0\). Both \(\ell+\eta_0E\) and \(\ell+(\eta_0+\eta_2)E\) are units in the formal neighborhood of the specified point. Define

\[
W'=W\frac{\ell+(\eta_0+\eta_2)E}{\ell+\eta_0E}.
\tag{12}
\]

Multiplying the gamma equation by \(E\), then using (10) and eliminating \(C\) by (11), gives

\[
cW'=0,\qquad E(W'+vx)=0.
\tag{13}
\]

The transformation from \(W\) to \(W'\) is invertible. Thus \((c,W',E,v,x)\) lift the five central formal coordinates. The fixed-equation argument from [the secondary note](flag-coupled-secondary-local.md) now applies: the constant complete intersection defined by (13) surjects onto the completed local family, both sides are flat over the parameter base, and their central fibers agree. The kernel vanishes by the \(\operatorname{Tor}\) sequence and Nakayama's lemma. This proves equality with the constant complete intersection over the completed ring of (1).

In particular, the branches of the parameter scheme describe different globally compatible continuations while retaining the same five local components. The quadratic obstruction in (5) restricts global compatibility; it does not select a local smoothing branch.

## Mixed comparison

Some new mixed directions with the zero-character space were also tested before the finite-grading mechanism was identified. Label its two 32-term representatives \(v_2,v_3\), as in [the secondary note](flag-coupled-secondary-local.md), and put \(h=e_2-e_0\). The mixed second-order companions, in addition to the pure companions, are:

| Pair | New mixed correction |
| --- | --- |
| \(e_0,v_2\), \(e_0,v_3\) | \(0\) |
| \(e_1,v_2\) | \(ac\mapsto2Ev\) |
| \(e_1,v_3\) | \(Aq\mapsto Ed,\ cA\mapsto E(b-v),\ yq\mapsto-2Ed,\ cy\mapsto-2E(b-v)\) |
| \(h,v_2\) | \(uA\mapsto bC\) |
| \(h,v_3\) | \(Aq\mapsto Ev,\ yq\mapsto-2Ev\) |

These pair lifts retain (10) and the unit modification of (11), so their local secondary classes vanish. They are only the displayed mixed tests; they do not classify the complete mixed-character quadratic cone. The exact all-order assertion above concerns the pure \(\alpha\)-slice.

## Certificate

The retained [certificate](flag-coupled-alpha-slice-calculation.py) contains the three first-order representatives, reconstructs the complete \(t=1\) equations from the closed-family source, obtains (5) by an exact augmented row reduction, checks (4) and the grading bounds, and performs the seven exhaustive branch evaluations. It also checks the global equations used in the local trivialization.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-alpha-slice-calculation.py
```

The successful exploration computed these character systems, the obstruction projection, and all seven cubic evaluations. The portable file retains those computations for independent reproduction. The old 343-character calculation, the ten zero-character quadratic tests, the known one-parameter all-order path, and the earlier Macaulay2 certificate were not rerun.
