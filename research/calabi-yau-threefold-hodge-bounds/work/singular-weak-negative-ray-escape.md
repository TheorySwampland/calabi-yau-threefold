# Singular weak negative-ray escape

Batch-forty-two advance: the [weak-pencil reflection theorem](weak-pencil-reflection-escape.md) closes every lifted-pencil branch of the remaining smooth weak A₁ and 2A₁ rows. At most one anticanonical root flop is needed. A remaining transition-free row must lack all five numerical pencil vectors in its actual restriction image; root flops only permute that absence.

A singular normal rational weak del Pezzo divisor on a smooth projective Calabi–Yau threefold forces an actual extremal transition after finitely many ordinary flops. No surjectivity of the restriction map is needed. The contractions are selected from the actual threefold cone by their negative intersection with the divisor.

For the degree-five configuration, this closes every remaining row in which the upstairs surface is singular. Only the smooth weak \(A_1\) and \(2A_1\) configurations retain a restriction-defect problem.

These are new research deductions pending separate mathematical review.

## Result

Let \(X\) be a smooth projective Calabi–Yau threefold over \(\mathbb C\), with \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). Let \(E\subset X\) be an integral divisor satisfying:

1. \(E\) is a normal rational surface with Du Val singularities.
2. \(-K_E\) is nef and big.
3. \(E\) is singular.

Write \(t>0\) for the total rank of the exceptional ADE configuration on the minimal resolution of \(E\).

**Theorem.** After at most \(\rho(E)-1\) projective ordinary flops, a smooth projective flop model of \(X\) has a primitive contraction whose target admits a projective Calabi–Yau smoothing.

Every ordinary flop used in the proof blows down a \((-1)\)-curve in the smooth locus of the strict transform of \(E\). Hence the original Du Val singularities persist throughout the program.

If, in addition, a projective morphism \(f:X\to Y\) contracts \(E\) to a point, every contraction and flop can be chosen over \(Y\). No assumption on other exceptional components of \(f\), and no equality between ambient restriction rank and surface Picard rank, is needed.

In degree five,

\[
\rho(E)=5-t,
\qquad
\text{number of preliminary ordinary flops}\le4-t\le3.
\tag{1}
\]

The theorem supplies a smoothable target on the resulting model. It does not assert that a prescribed original point target \(Y\) is smoothable.

## An actual negative ray

Adjunction gives

\[
\mathcal O_E(E)\simeq\omega_E,
\qquad
E\cdot C=K_E\cdot C
\quad\text{for every curve }C\subset E.
\tag{2}
\]

Since \(-K_E\) is nef and big, it has positive degree on some curve. Thus \(E\) is not nef on \(X\). If \(f(E)\) is a point, it is not nef relative to \(f\), either.

Choose a sufficiently small rational \(\varepsilon>0\) such that \((X,\varepsilon E)\) is klt. The cone and contraction theorem, applied absolutely or over \(Y\), produces an \(E\)-negative extremal ray \(R\) and a projective contraction

\[
\phi:X\longrightarrow Z.
\tag{3}
\]

This uses [Fujino, Theorem 1.1(1)–(4)](https://arxiv.org/pdf/0909.4445#page=2), with \(K_X+\varepsilon E=\varepsilon E\).

Every curve contracted by \(\phi\) lies in \(E\): an effective Cartier divisor has nonnegative degree on a curve not contained in its support. Therefore the exceptional locus is contained in \(E\).

The morphism is birational. A fibre-type contraction would have contracted curves through a general point of \(X\), including points outside \(E\), contradicting the preceding observation. Because \(R\) is a single extremal ray, \(\phi\) is primitive. If it is divisorial, its unique exceptional prime is \(E\).

This is the replacement for extending a chosen surface-nef divisor. The proof never prescribes a face of the surface cone and then assumes that face lifts. It starts with a contraction that exists on the threefold itself.

## The ordinary step

Suppose first that \(\phi\) is small. [Gross, Theorem 5.1](https://arxiv.org/pdf/alg-geom/9506022#page=38), recalling Namikawa's theorem, says that its target is smoothable unless it contracts exactly one ordinary \((-1,-1)\)-curve.

In the smoothable case the proof is complete. Otherwise write that curve as \(C\). Its intersection with \(E\) is negative.

We use the elementary first-jet observation from [the full-restriction argument](normal-weak-full-restriction-escape.md). Write

\[
E\cdot C=-a,\qquad a\in\mathbb Z_{>0}.
\]

The first normal derivative of a defining equation of \(E\) along \(C\) is a section of

\[
N_{C/X}^{\vee}\otimes\mathcal O_C(E)
\simeq\mathcal O_{\mathbb P^1}(1-a)^{\oplus2}.
\tag{4}
\]

It cannot vanish identically, because that would make the normal surface \(E\) singular along a curve. Consequently \(a=1\). The two coefficients in (4) are constants, not both zero. Therefore \(E\) is smooth along all of \(C\), and the normal sequence gives

\[
N_{C/E}\simeq\mathcal O_{\mathbb P^1}(-1).
\tag{5}
\]

Perform the projective ordinary flop of \(C\). The strict transform \(E^+\) is the smooth surface blowdown of \(C\), including when \(E\) has Du Val points elsewhere.

One can see this on the common blowup. Its exceptional quadric is

\[
Q\simeq\mathbb P^1_C\times\mathbb P^1.
\]

The constant nonzero first jet makes the intersection of the strict surface with \(Q\) a section \(\mathbb P^1_C\times\{u\}\). The opposite ruling contracts precisely this section. Thus the surface operation is the contraction of its \((-1)\)-curve to a smooth point.

In particular,

\[
\rho(E^+)=\rho(E)-1,\qquad
K_{E^+}^2=K_E^2+1,
\tag{6}
\]

and the entire ADE singularity configuration is unchanged.

The weak del Pezzo property also persists. For the surface blowdown \(\beta:E\to E^+\),

\[
\beta^*(-K_{E^+})=-K_E+C.
\tag{7}
\]

The right side has degree zero on \(C\). On every other curve its degree is nonnegative, since both \(-K_E\) and intersection with the distinct effective curve \(C\) are nonnegative. Its square is positive by (6).

The flop may leave exterior curves meeting \(E^+\). Their classes can be dependent on surface classes or on other exceptional curves. This is harmless: a curve outside \(E^+\) cannot have negative degree against the effective divisor \(E^+\), so it cannot enter the next \(E^+\)-negative ray.

Repeat the construction using the actual cone of the new threefold.

## Finite termination

At every stage before a transition:

* the threefold is smooth, projective and Calabi–Yau;
* the strict surface is a singular normal rational weak del Pezzo surface;
* its ADE rank remains \(t>0\);
* each ordinary step lowers its Picard rank by one.

The divisor therefore continues to have a negative curve, so the cone theorem continues to supply a negative extremal contraction. The process cannot end because the divisor becomes nef.

It also cannot contain more than \(\rho(E)-1\) ordinary steps: the Picard rank of a projective surface is positive. Thus either an earlier primitive small target is smoothable, or a primitive divisorial contraction is reached.

This argument needs no general termination theorem for an arbitrary directed flop sequence. Its decreasing integer is the Picard rank of the strict surface.

## The point endpoint

If the primitive divisorial contraction sends the strict surface \(E_s\) to a point, its exceptional divisor is still singular. It is consequently neither \(\mathbb P^2\) nor \(\mathbb F_1\).

[Gross, Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022#page=43) gives a smoothing of the target.

Here primitivity comes from the selected threefold extremal ray. It is not inferred from the numerical invariants of \(E_s\), and it does not require the ambient restriction map to be onto.

## The curve endpoint

Suppose that the primitive divisorial contraction sends \(E_s\) to a curve \(B\).

By [Gross, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9512002#page=5), the curve \(B\) is smooth and \(E_s\to B\) is a conic bundle. Since \(E_s\) is rational, \(B\simeq\mathbb P^1\).

Let \(T_s\to E_s\) be the minimal resolution, and put

\[
d_s=K_{E_s}^2.
\]

The resolution is crepant, and \(T_s\) is a smooth rational weak del Pezzo surface. The rational surface formula and the negative-definite exceptional root lattice give

\[
\rho(E_s)+t=\rho(T_s)=10-d_s.
\tag{8}
\]

Since \(E_s\) maps onto a curve, \(\rho(E_s)\ge2\). Hence

\[
d_s\le8-t\le7.
\tag{9}
\]

It remains to exclude \(d_s=7\). Equality would force

\[
t=1,\qquad \rho(E_s)=2.
\tag{10}
\]

The surface fibration would then have intrinsic relative Picard rank one. Such a surface fibration has no reducible fibre: if \(F=m_1C_1+m_2C_2\) is a connected two-component fibre, then \(F\cdot C_i=0\) and \(C_1\cdot C_2>0\), so \(C_i^2<0\). The two component classes cannot both be proportional to the full fibre, whose square is zero.

On the other hand, Gross's conic-bundle classification places every singular point of a normal exceptional surface either at the intersection of the two components of a reducible reduced fibre, or among the two \(A_1\) points on a doubled-line fibre. The first alternative was just excluded. The second has ADE rank at least two, contrary to (10).

Thus a singular curve endpoint must satisfy

\[
\boxed{E_s^3=d_s\le6.}
\tag{11}
\]

[Gross, Theorem 1.7](https://arxiv.org/pdf/alg-geom/9512002#page=13) now gives a smoothing of its primitive type-III target.

The intrinsic Picard-rank-one argument was used only after the numerical equality \(d_s=7\) forced it. No equality between the ambient relative Picard rank and \(\rho(E_s)\) was assumed.

## Projectivity of the transition

The ray contractions and ordinary flops above are projective. If they are carried out over the initial point target, they remain morphisms or flop models over that target.

Gross's smoothing theorems apply to the global Calabi–Yau contraction targets, rather than only to their local singularities. The projective smoothing can also be obtained by extending an ample line bundle: the contraction targets have rational singularities, so their \(H^2(\mathcal O)\) vanishes, and ampleness persists after restriction to a sufficiently small smoothing disk.

Consequently the output is an actual projective extremal transition from a smooth projective flop model of the original threefold.

## Degree-five consequence

Return to the single-prime degree-five configuration of [the full-restriction note](normal-weak-full-restriction-escape.md): an anticanonical small factor

\[
q:X\longrightarrow Z
\]

contracts independent ordinary curves, \(E=q^*\bar E\), and \(\bar E\) is a normal degree-five del Pezzo surface. Let:

* \(m\) be the ADE rank of \(\bar E\);
* \(k\) be the number of anticanonical nodes lying on \(\bar E\);
* \(N\) be the number of the old disjoint nodal fibres;
* \(r=\rho(X/Y)\) be the total restriction rank.

The accepted surface calculation gives

\[
t=m-k,\qquad \rho(E)=5-m+k.
\tag{12}
\]

When \(t>0\), the theorem applies for every possible value of \(r\). In particular, restriction defect no longer leaves an obstruction in any of the following cases:

\[
A_2,\quad A_3,\quad A_2+A_1,
\]

or in an \(A_1\) or \(2A_1\) case for which \(E\) remains singular.

If \(t=0\), \(E\) is smooth and the curves of \(q_E\) are disjoint \((-2)\)-curves. Thus the only nontrivial possibilities are \(A_1\) with \(k=1\), or \(2A_1\) with \(k=2\). Combining the previous full-restriction theorem with (12) leaves precisely:

| Anticanonical root type | Upstairs surface | Remaining strict-defect rank |
| --- | --- | --- |
| \(A_1\), \(k=1\) | smooth weak degree five | \(r=N+2,\ N+3,\ N+4\) |
| \(2A_1\), \(k=2\) | smooth weak degree five | \(r=N+3,\ N+4\) |

These rows are remaining necessary configurations, not existence assertions.

The separate smooth ample degree-five full-rank block remains unchanged. The theorem relies on a singularity that survives every allowed ordinary step; it does not apply when the upstairs surface is already smooth.

## Scope

The new result removes the restriction-map hypothesis from the singular-upstairs part of the preceding degree-five argument. Its absolute formulation is stronger: a singular normal rational weak del Pezzo prime itself forces an escape, even without an initial point contraction.

It does not settle the two smooth weak rows displayed above, produce a weak del Pezzo prime from an arbitrary Chern-selected divisor, eliminate the smooth ample full-rank block, or prove a uniform Hodge bound.
