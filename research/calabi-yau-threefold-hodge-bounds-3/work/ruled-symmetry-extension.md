# Ruled symmetry and its ambient extension

Date: 2026-11-01. Seventh-batch deduction. Status: new result, pending separate mathematical review. The original elliptic ruled canonical surface has an intrinsic polarized involution with rational quotient. Its extension to the ambient source must satisfy an actual first Ueda-class equation and all subsequent compatibility conditions. The global quotient, corrected Cartier trace, nefness criterion, Hodge comparison, and contraction are recorded in [primitive-trace-geometry.md](primitive-trace-geometry.md).

## The intrinsic polarized involution

Let $C$ be a smooth elliptic witness with marked point $p$, and retain

$$
L_C=\mathcal O_C(p),\qquad
N_{C/X}=P\oplus P^{-1},\qquad P^2\not\simeq\mathcal O_C.
$$

On the original blowup put

$$
E=\mathbf P(N_{C/X}^*),\qquad
J_E=\mathcal O_E(1)\otimes p_C^*L_C.
$$

This is the polarized ruled surface recovered by the complete canonical-support ring in [low-canonical-adjoint-descent.md](low-canonical-adjoint-descent.md).

Use $p$ as origin and let $\iota:C\to C$ be inversion. Then

$$
\iota^*P\simeq P^{-1},\qquad
\iota^*L_C\simeq L_C.
$$

Choose compatible rigidifications at $p$. Swapping the two summands gives an involutive bundle isomorphism over $\iota$. After a reciprocal rescaling, its action on the normal coordinates can be written

$$
S_\lambda(x,y)=(\lambda y,\lambda^{-1}x),
\qquad \lambda\in\mathbf C^*.
\tag{1}
$$

It induces an involution $\tau_\lambda$ of $E$ preserving $J_E$. The two choices $\lambda$ and $-\lambda$ induce the same projective action but different linearized normal actions.

The surface quotient $E/\tau_\lambda$ is rational. Indeed it maps to $C/\iota\simeq\mathbf P^1$, and its generic fibre is a form of $\mathbf P^1$: after the quadratic base extension to $\mathbf C(C)$ it becomes the original ruling. This form splits because the Brauer group of $\mathbf C(\mathbf P^1)$ vanishes by [Tsen's theorem, Stacks Project, Tag 03RF](https://stacks.math.columbia.edu/tag/03RF). Thus

$$
\mathbf C(E)^{\tau_\lambda}\simeq\mathbf C(u,v).
\tag{2}
$$

Equation (2) is an intrinsic quadratic subfield of the surface function field. It is not a quadratic subfield of $\mathbf C(X)$ or of the adjoint target's function field.

## The first normal obstruction to extending inversion

Now specialize to the cubic-torsion sector

$$
\operatorname{ord}(P)=3.
$$

Use the actual first splitting and Ueda class from [elliptic-obstruction-geometry.md](elliptic-obstruction-geometry.md). In compatible normal coordinates,

$$
x_i=x_j+a_{ij}y_j^2+O(I_C^3),\qquad
y_i=y_j+b_{ij}x_j^2+O(I_C^3),
$$

and the two shear classes are

$$
u_1=(a,b)\in H^1(C,\mathcal O_C)^{\oplus2}.
\tag{3}
$$

These are the actual ambient classes identified there by fourth-order point residues, not arbitrary coefficients inferred from the intrinsic ruled surface.

**Proposition.** Suppose an involution of the formal ambient neighborhood of $C$ induces $\iota$ on $C$ and the normal linearization (1). Then

$$
\boxed{a=-\lambda^3b,\qquad b=-\lambda^{-3}a.}
\tag{4}
$$

In particular, if exactly one of $a,b$ is nonzero, no such base-inversion involution extends even through quadratic normal order.

**Proof.** Let

$$
V_1=y^2\frac{\partial}{\partial x},
\qquad
V_2=x^2\frac{\partial}{\partial y}.
$$

The normal linear action satisfies

$$
(S_\lambda)_*V_1=\lambda^{-3}V_2,\qquad
(S_\lambda)_*V_2=\lambda^3V_1.
$$

Inversion acts by $-1$ on $H^1(C,\mathcal O_C)$. Hence the induced action on (3) is

$$
(a,b)\longmapsto
(-\lambda^3b,-\lambda^{-3}a).
$$

An ambient lift must preserve the extension class. Quadratic terms in the proposed lift can change representatives by a coboundary, but cannot change that cohomological requirement. This proves (4). $\square$

If both classes are nonzero, one can choose $\lambda$ with $\lambda^3=-a/b$. This removes this particular necessary obstruction only. Tangential and line-bundle extension data, subsequent neighborhood classes, and algebraization remain to be controlled. Any higher lift must retain the same normal linearization; at each stage the actual next extension class must be invariant under the already chosen lower-order lift.

The one-sided exclusion concerns involutions covering inversion on $C$. It does not exclude vertical sign involutions, other automorphisms of the ruled surface, or finite correspondences. Nor is it asserted that a one-sided nonzero class occurs on a particular projective source.

The infinitesimal action in (1) is compatible with the CY volume form: the derivative of inversion on $C$ is $-1$, while $\det S_\lambda=-1$. Their product is $+1$. Thus first-order volume preservation does not by itself supply the missing extension.

## The primitive Picard-one extension gate

If the smooth source has Picard number one, a birational self-map of its minimal CY model is regular: the strict transform of an ample divisor is again ample, and their complete section rings identify the two projective models. An extension preserving $H$ therefore belongs to the actual group $\operatorname{Aut}(X,H)$, not merely to the much larger automorphism group of the ruled residue field.

This group is finite. Its tangent space is $H^0(X,T_X)$, which the holomorphic volume form identifies with $H^0(X,\Omega_X^2)=0$; the polarized automorphism group is an algebraic group of finite type. Consequently the intrinsic family (1) is not an ambient family of symmetries. An extension must preserve the complete polarized section ring and satisfy (4) and every higher compatibility condition.

Picard number one alone does not replace the line-bundle invariance hypothesis: the allowed source class can have torsion in its Picard group. Under $\operatorname{Pic}(X)=\mathbf Z H$, invariance of the ample primitive generator is automatic. Otherwise $\tau^*H\simeq H$ remains a separate requirement.

## The local character of a polarized extension

Suppose an actual polarized ambient involution exists with the restriction and normal action specified above. Its three-form character is $+1$, as computed after (4). At a fixed point on $C$, the derivative therefore has eigenvalues $(-1,+1,-1)$, and the quotient has transverse type

$$
\frac12(1,1,0).
$$

The unique section of $\mathcal O_C(p)$ determines the relevant fibre signs. For the linearization making that section invariant, its nonzero values at the other three fixed points force character $+1$ there. At its simple zero $p$, inversion changes a local parameter's sign, forcing fibre character $-1$. The opposite linearization reverses all four signs. Thus some fixed point always has nontrivial stabilizer character.

At such a point the descended rank-one reflexive class has exact local Cartier index two. Equivalently, direct Cartier descent of $H$ would give an even degree on the double cover $C\to C/\tau\simeq\mathbf P^1$, contradicting $HC=1$. This local obstruction is addressed by the exceptional character correction in [primitive-trace-geometry.md](primitive-trace-geometry.md#the-exceptional-character-correction), rather than by treating a non-Cartier half-class as an integral polarization.

The same note contains the actual resolved CY quotient, the corrected integral divisor, its direct nef alternatives, and the Hodge comparison. The eighth-batch [movable quotient repair](quotient-movable-repair.md) removes initial nefness as an existence gate for a new semiample trace, using the actual fixed divisor and smooth CY flops. All versions remain conditional on the ambient extension whose first and higher normal gates are isolated here. The distinct ruling and canonical-root obstructions are recorded in [canonical-ruling-extension.md](canonical-ruling-extension.md), and [root-collapse-equivariance.md](root-collapse-equivariance.md) excludes extending the special root-collapse sign through a fibrewise integral smoothing.
