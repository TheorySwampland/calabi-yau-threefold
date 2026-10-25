# Removal from a movable connected pair

Date: 2026-10-25. Status: new global exposure deduction, pending separate mathematical review. A connected pair of fibre components gives an actual smoothable rank-two small contraction after projective flops when its numerical annihilator meets the movable interior. This applies to two repeated attachments to a degree-eight ruling fibre when their classes are independent modulo the ruling. The resulting transition removes a null-prime direction and loses at most one in the Hodge sum.

## Result

Let $f:X\to Y$ be the carried crepant projective birational morphism from a smooth strict projective Calabi–Yau threefold, with fibres of dimension at most one. Use the finite relative chamber framework of the [primitive residual theorem](primitive-cdv-null-prime-finite-residual.md#why-only-finitely-many-chambers-occur-over-the-fixed-target). Let $a,b\in N_1(X/Y)_{\mathbf Q}$ be linearly independent. Suppose that, over one completed local fibre, three distinct hyperplanes of the local chamber arrangement have global normal classes

$$
a,\qquad b,\qquad a+b.
\tag{1}
$$

Put $U=\langle a,b\rangle$. Assume that

$$
U^\perp\cap\operatorname{Mov}(X/Y)^\circ
\tag{2}
$$

contains a nonempty relatively open set positive on every geometric generic component of every exceptional prime. Then there is a smooth projective flop model $X_D$ over $Y$ and an actual projective small contraction

$$
X_D\xrightarrow{q}Z\longrightarrow Y,
\qquad
N_1(X_D/Z)_{\mathbf Q}=U,
\qquad \rho(X_D/Z)=2,
\tag{3}
$$

whose transverse chamber arrangement contains at least three distinct lines. In particular its two extremal flops do not form a commuting square. The [rank-two small-transition theorem](rank-two-small-null-prime-budget.md) therefore supplies an actual projective smoothing $Z\rightsquigarrow T$.

If some carried null prime $E$ has nonzero degree on $U$, a sufficiently general smooth fibre satisfies

$$
\boxed{
\Delta h^{1,1}=-2,\qquad
\Delta h^{2,1}\ge1,\qquad
\Delta S\ge-1,\qquad
e_T\le e_X-1.
}
\tag{4}
$$

Here $S=h^{1,1}+h^{2,1}$. The existing small-transition transport preserves the carried Hilbert polynomial and, in the established nonfibred minimum-selector scope above volume forty-eight, the actual minimum. No zero-label saturation hypothesis is needed for this positive result.

## A connected pair supplies the third hyperplane

One geometric way to verify (1) is the following. Let $A,B$ be two intersecting irreducible components of a fibre of $f$. Suppose that, on the completed local model, they can be contracted together by a small contraction retaining all other fibre components. Write $a=[A]$, $b=[B]$ for their global classes.

The local small target has an isolated cDV point with these two exceptional components. The restricted ADE-root description in [Nabijou–Wemyss, §§2.1–2.3 and Theorem 4.4](https://arxiv.org/pdf/2109.13289#page=7) gives the three roots in (1): in the full ADE diagram, the path between the two retained vertices has only deleted vertices in its interior, and the sum of the simple roots along that path restricts to $a+b$. The same path argument is recorded in [the nonordinary-fibre theorem](nonordinary-small-face-orthogonality.md#root-along-a-dynkin-path).

These are hyperplanes of the local arrangement for $f$ as well. The small contraction factors the local map to $Y$, and its flops are flops over $Y$. Its chamber germ is therefore the corresponding transverse germ of the arrangement for $f$.

In the one-prime setting used below, this local small factor is available directly. The complete local divisor space has independent degrees on the individual fibre components. Give $A,B$ degree zero and every other component positive degree. This defines a nef local class. If the geometric generic divisorial fibre has a component outside $A\cup B$, it has strictly positive degree. Relative base point freeness contracts exactly $A\cup B$, and the contraction is small. The independent local degrees and the contraction framework are included in [Wemyss, §2.2, Setup 2.9 and §3](https://eprints.gla.ac.uk/144613/7/144613.pdf).

This argument is local only at this stage. The global construction below supplies the projective model and contraction from a globally defined rational divisor; local contractibility by itself is not being used as a global face assertion.

## Transport through the divisor program

Choose a rational $D$ in the open set (2), avoiding the annihilator of every extremal-ray class on every smooth projective flop model unless that class lies in $U$. This is possible: there are finitely many such classes, and a hyperplane contains all of $U^\perp$ exactly when its normal belongs to $U$.

Run the global $D$-directed program over $Y$. It consists of projective flops and ends at a smooth model $X_D$ on which $D$ is nef and semiample. Let $q$ be its contraction. The generic choice of $D$ gives

$$
N_1(X_D/Z)_{\mathbf R}\subseteq U.
\tag{5}
$$

Positivity on every generic divisorial fibre prevents $q$ from contracting a prime divisor. Thus $q$ is small.

It remains to prove equality in (5) and retain the third wall. Use the divisor-marked germ transport from [movable multicurve exposure](movable-orthogonal-multicurve-wall.md#the-divisor-marking-under-a-flop). Across an actual flop at a local component indexed by $i$, the local divisor coordinates change by

$$
\theta_i^+=-\theta_i,
\qquad
\theta_j^+=\theta_j+b_j\theta_i\quad(j\ne i).
\tag{6}
$$

The determinant comparison there proves that this is the actual strict-transform marking of divisor classes, including exceptional-divisor coordinates. Near the fixed point $D$, the mutated coordinate is nonzero, since the program only flops $D$-negative curves. The local non-generic loci are consequently identified as germs. Each is a finite union of hyperplanes, so the individual hyperplane germs through $D$ are transported bijectively by an invertible linear map. A global step involving several local components is factored into local $D$-negative flops for this calculation, exactly as in that theorem.

Track the three hyperplanes in (1). Under the actual global divisor marking, their restrictions continue to be the three distinct hyperplanes

$$
a^\perp,\qquad b^\perp,\qquad(a+b)^\perp
\tag{7}
$$

through $D$. Distinctness follows from the independence of $a,b$. In particular they cannot coalesce under the transport.

On the final model, the local coordinates of $D$ are nonnegative. Every hyperplane of the arrangement through $D$ has its normal supported on the zero coordinates: the positive orthant is a chamber, so a hyperplane normal has coefficients of one sign; vanishing at a nonnegative point forces all coefficients at positive coordinates to vanish. Thus the normals in (7) belong to the span of the curves contracted by $q$.

Their span is $U$, which gives the reverse inclusion to (5). This proves (3). Moreover, in a neighborhood of this nef face, the positive coordinates remain positive and the transverse arrangement is precisely the arrangement of the small contraction of the zero components. Therefore the three distinct global hyperplanes in (7) give three distinct lines in its rank-two transverse divisor space.

## Why the face really smooths

The last conclusion is stronger than counting two components. Two independent ordinary nodes would give a commuting square and need not smooth. Here the third line rules out that square.

Indeed, [the rank-two theorem](rank-two-small-null-prime-budget.md#the-failed-corner-is-a-commuting-square) proves that a nonsmoothable rank-two small target splits into two independent rank-one blocks over disjoint sets of points. The corresponding relative flop fan has exactly the product of two one-dimensional fans. Its transverse non-generic locus has two lines. This contradicts (7).

Consequently $Z$ has an actual projective smoothing. The same theorem supplies the Hodge estimate and the specialization estimate (4). Extra exceptional curves or extra singular points of $Z$ are permitted: they do not alter the rank-two obstruction argument, and the estimate does not require identifying an exact two-curve target.

The argument also explains why later exposing flops need not preserve the original marked surface. They preserve the divisor marking, the two-dimensional curve space $U$, and its nonzero null-prime pairing. Those are the data used by the small-transition count theorem.

## Two attachments to one degree-eight fibre

Suppose now that $E$ is the only exceptional prime of $f$, and that on a smooth projective flop model it is a smooth rational ruled surface of cube eight with ruling class $F$. Let $C_1,C_2$ be disjoint ordinary curves outside $E$ meeting two distinct points of the same ruling fibre transversely. Assume their two successive projective ordinary flops are available; this is the situation at the corresponding two steps of an actual negative-surface program.

After these flops the strict transform is

$$
E'=\operatorname{Bl}_{p_1,p_2}E,
\qquad (E')^3=6.
\tag{8}
$$

Let $A$ be the strict transform of the marked fibre and let $L_1,L_2$ be the exceptional curves of the two surface blowups. Their surface incidence and ambient classes are

$$
A^2=-2,\quad L_1^2=L_2^2=-1,\quad
A L_1=A L_2=1,\quad L_1L_2=0,
\tag{9}
$$

$$
[A]=F+[C_1]+[C_2],\qquad
[L_i]=-[C_i],\qquad
F=[A]+[L_1]+[L_2].
\tag{10}
$$

Adjunction gives

$$
E'A=0,\qquad E'L_1=E'L_2=-1,\qquad E'F=-2.
\tag{11}
$$

Assume the precise numerical independence condition

$$
\dim\langle F,[C_1],[C_2]\rangle=3.
\tag{12}
$$

Take $a=[A]$, $b=[L_1]$ and $U=\langle a,b\rangle$. Then $a,b$ are independent and $F\notin U$. Since $E'$ is the only exceptional prime, the [movable halfspace formula](one-prime-movable-face-production.md#the-movable-cone-only-sees-generic-divisorial-fibres) is

$$
\operatorname{Mov}(X'/Y)^\circ=\{D:DF>0\}.
\tag{13}
$$

There is a rational $D$ annihilating $U$ with $DF>0$, so (2) holds. The connected pair $A,L_1$ gives the local triple (1): it can be contracted locally while retaining $L_2$, and the latter has positive degree on the generic ruling in the local supporting class. Additional fibre components are assigned positive degrees for this local verification.

Finally, $E'L_1=-1$ makes the null-prime pairing on $U$ nonzero. The theorem therefore gives an actual transition satisfying (4). In the one-prime setting the general smooth fibre has no carried null prime at all.

This establishes a controlled removal for the repeated-fibre configuration under (12). It requires neither a pre-existing global face for $A,L_1$ nor a reduced-centre conic-blowup model for the degree-six surface. The internal $(-2)$-curve is used to find the small transition directly.

## Dependence and scope

If $[C_1]=[C_2]$, the two original external curves lie on a common numerical line independent of $F$. Its annihilator meets (13). [Movable multicurve exposure](movable-orthogonal-multicurve-wall.md) then gives a primitive small contraction with at least two components; its nonzero $E$-pairing gives a Hodge-nondecreasing removal. Thus this proportional case is also eligible.

There remains a distinct intermediate possibility:

$$
\dim\langle F,[C_1],[C_2]\rangle=2,
\qquad [C_1]\ne[C_2].
\tag{14}
$$

Here the span of either connected pair $A,L_i$ contains $F$, and its annihilator cannot meet (13). The proof does not supply a small contraction in this case. Independence of $[C_1]$ and $[C_2]$ alone is therefore insufficient; the relevant independence is modulo the ruling direction.

With several exceptional primes, the general theorem remains valid with its explicit movable-interior condition (2), but $F\notin U$ alone no longer verifies that condition. Nor does the application assert that arbitrary local attachment curves admit the two stated global flops. It starts at an actual repeated-attachment segment of a projective program and supplies the next actual transition.
