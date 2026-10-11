# Rank obstruction for logarithmic localization

Research date: 2026-10-12. This note turns the localization sequence into a two-sided comparison between Calabi–Yau Hodge numbers and the twisted degree-two cohomology of the toric region. For the restricted component class treated in [subdivided-interface-bound.md](subdivided-interface-bound.md), the interface maps cannot cancel an unbounded twisted contribution while the original charge remains fixed. The result is a deduction from the established logarithmic localization and subdivision bounds. It does not establish geometric realizability of an abstract local system, or a polarization constraint on that local system.

## General rank formula

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration of threefolds, with smooth total space, reduced simple normal crossing central fibre \(X\), and strict projective Calabi–Yau smooth fibre \(X_t\). Write

\[
E=\left.\Omega^1_{\mathcal X/\Delta}(\log X)\right|_X,
\qquad F_p=\bigwedge^p E.
\]

Let \(Z\) be a union of components whose pairs with their full double-locus boundaries are smooth complete toric pairs. Let \(P\) be the union of the other components. Use one cell for every connected intersection stratum, and let \(K_Z\) and \(L\) be the toric dual complex and its rank-three complex local system from [toric-log-hodge-localization.md](toric-log-hodge-localization.md). For \(p=1,2\), put

\[
T_p=\dim H^2(K_Z,\bigwedge^{3-p}L),
\qquad u_p=h^0(P,F_p|_P),
\qquad v_p=h^1(P,F_p|_P).
\tag{1}
\]

The logarithmic Hodge comparison gives

\[
H^0(X,F_p)=0,\qquad
h^1(X,F_p)=h^{p,1}(X_t),
\tag{2}
\]

because the smooth strict Calabi–Yau fibre has \(h^{1,0}=h^{2,0}=0\). This uses the proper semistable comparison already specified in [toric-log-hodge-localization.md](toric-log-hodge-localization.md#logarithmic-comparison); it does not require a separate comparison theorem for an open stratum or for \(P\).

Set \(I=\mathcal I_{P/X}\). The restriction sequence and toric duality give

\[
\begin{aligned}
0\longrightarrow H^0(P,F_p|_P)
&\xrightarrow{\delta_0}
H^2(K_Z,\bigwedge^{3-p}L)^\vee
\longrightarrow H^1(X,F_p)\\
&\longrightarrow H^1(P,F_p|_P)
\xrightarrow{\delta_1}
H^1(K_Z,\bigwedge^{3-p}L)^\vee.
\end{aligned}
\tag{3}
\]

In particular, \(\delta_0\) is injective. If \(r_p=\operatorname{rank}\delta_1\), exactness gives the precise formula

\[
\boxed{
h^{p,1}(X_t)=T_p-u_p+v_p-r_p,
\qquad 0\le r_p\le v_p.
}
\tag{4}
\]

Equivalently, there is a short exact sequence

\[
0\longrightarrow
\frac{H^2(K_Z,\bigwedge^{3-p}L)^\vee}
{\delta_0H^0(P,F_p|_P)}
\longrightarrow H^1(X,F_p)
\longrightarrow\ker\delta_1\longrightarrow0.
\tag{5}
\]

Thus the general two-sided bound is

\[
\boxed{
T_p-u_p\le h^{p,1}(X_t)\le T_p+v_p-u_p.
}
\tag{6}
\]

The first interface map can remove exactly \(u_p\) dimensions from the toric contribution. The second map only affects the contribution from \(H^1(P,F_p|_P)\). Even if \(\delta_1\) has maximal rank, it does not remove further dimensions from the left-hand term of (5).

## Bound at fixed charge

Assume now the component and polarization hypotheses of [subdivided-interface-bound.md](subdivided-interface-bound.md#hypothesis). Namely, every original component is toric or is obtained from a smooth projective toric threefold by the specified disjoint boundary-curve blowups, and the original relative polarization restricts to a very ample integral divisor on every component. Let

\[
c=c_2(X_t)\cdot H_t.
\]

Perform the controlled degree-two base change and coherent semistable subdivision of that note. Use primes for its central fibre and toric local system. Let \(P'\) consist of the strict transforms of the original positive-charge components and the bad midpoint components. All other components belong to the toric union \(Z'\).

If \(s\) is the number of original positive components and \(B\) the number of bad original double surfaces, the charge calculation gives

\[
s\le\sum_i N_i\le c,\qquad B\le2c.
\tag{7}
\]

For both \(p=1,2\), [boundary-section-rank.md](boundary-section-rank.md) gives a sharper estimate than summing the section spaces of all positive components. Every positive component has at most two sections, and evaluation at a boundary corner is injective. Restriction across each connected positive interface is therefore injective, so a section on one connected positive piece is determined by its restriction to any one component. Furthermore, every connected piece contains at least two original positive vertices, because the positive modified graph contains the subdivision of the original bad-edge graph. Consequently, with \(r=b_0(P')\),

\[
\boxed{u'_p=h^0(P',F'_p|_{P'})\le2r\le s\le c.}
\tag{8}
\]

Define

\[
\begin{aligned}
M(c)&=4c+\binom{4c}{2}+\frac14\binom{4c}{3},\\
C_1(c)&=3c+3M(c),\\
C_2(c)&=\frac{c^2+9c}{2}+3M(c).
\end{aligned}
\tag{9}
\]

The established interface bound is

\[
v'_p=h^1(P',F'_p|_{P'})\le C_p(c).
\tag{10}
\]

Applying (6) to the modified family proves the following theorem.

**Theorem.** Under the preceding restricted component and original-polarization hypotheses, put

\[
T'_1=\dim H^2(K_{Z'},\bigwedge^2L'),\qquad
T'_2=\dim H^2(K_{Z'},L').
\]

Then

\[
\boxed{
\begin{aligned}
T'_1-c&\le h^{1,1}(X_t)\le T'_1+C_1(c),\\
T'_2-c&\le h^{2,1}(X_t)\le T'_2+C_2(c).
\end{aligned}}
\tag{11}
\]

More precisely, the losses and gains are those of (4), with \(\operatorname{rank}\delta'_0=u'_p\le2b_0(P')\le c\) and \(\operatorname{rank}\delta'_1\le v'_p\le C_p(c)\). The lower bound can therefore be strengthened to \(T'_p-2b_0(P')\); if \(P'\) is connected, its possible loss is at most two. The possible loss from the toric group is linear in \(c\); the displayed upper error is polynomial in \(c\), rather than a claim of a linear two-sided error.

No assumption that the whole dual complex is a three-manifold is required for (11). The proof also does not require an integral or real structure on \(L'\). The original polarization supplies the original charge estimates; its pullback need not be ample on the modified central components, and the proof never reapplies the charge estimate using that pullback.

## Consequence for the remaining problem

Within this restricted class, uniform boundedness of \(h^{1,1}\) at fixed \(c\) is equivalent to uniform boundedness of \(T'_1\). Uniform boundedness of \(h^{2,1}\) is likewise equivalent to uniform boundedness of \(T'_2\). The same statement holds when \(c\) ranges over a bounded set.

Indeed, one implication follows from the upper bound in (11), and the other follows from \(T'_p\le h^{p,1}(X_t)+c\). Consequently, geometric control of the actual twisted groups remains necessary. An unbounded family of such groups arising from actual degenerations cannot be rendered harmless by taking larger ranks for the localization boundary maps.

Conversely, a family of abstract dual complexes and local systems with unbounded \(T'_p\) is still insufficient to disprove a Hodge bound. The complexes and local systems must come from degenerations satisfying the component, projectivity, smoothing, and polarization hypotheses. Formula (11) gives the implication after those realizability conditions are met.

## Adjoint restriction

The same conclusion has a dual formulation that uses only coherent Serre duality. Let

\[
a_p:H^1(X,F_p\otimes I)\longrightarrow H^1(X,F_p).
\]

The natural dual of this map is restriction

\[
a_p^\vee:H^2(X,F_{3-p})\longrightarrow
H^2(Z,F_{3-p}|_Z).
\tag{12}
\]

To see this, use \(F_p^\vee\otimes\omega_X=F_{3-p}\), together with the duality \(H^1(X,F_p\otimes I)^\vee=H^2(Z,F_{3-p}|_Z)\) and the naturality of the trace pairing. Thus

\[
\operatorname{rank}a_p^\vee=T_p-u_p,
\qquad
\dim\operatorname{coker}a_p^\vee=u_p.
\tag{13}
\]

After controlled subdivision, restriction in (12) has cokernel of dimension at most \(2b_0(P')\le c\). This gives a precise bounded-corank statement for the actual geometric map, without requiring a topological interpretation of its source or a real structure on its image for this calculation.

## Polarization scope

A stronger argument combines a geometric real structure on a supported subspace with the Hodge index form on \(H^2(X_t,\mathbb R)\). The coherent calculation above does not by itself supply that real structure or the compatibility of a relative cellular cup product with the polarized smooth-fibre pairing. Those additional comparisons are proved separately in [toric-supported-real-lift.md](toric-supported-real-lift.md). In particular, a complex-linear supported subspace cannot simply be treated as a real totally isotropic subspace without the geometric real identification.

[polarized-cup-rank.md](polarized-cup-rank.md) gives a further necessary condition when the dual complex is a closed oriented PL three-manifold and the actual period system is defined on its compact toric complement \(M\). On \(V=H^1(M,\partial M;L_{\mathbb R})\), the cup operator \(D_\kappa(b)=r(b)\smile\kappa_M\) has the same kernel as the pulled-back polarized form \(q_\kappa\). Its nullity lies between \(u_1\) and \(u_1+1\), and \(\dim\ker D_\kappa+n_+(q_\kappa)\le u_1+1\). Vanishing ordinary twisted cup product therefore gives \(T_1\le u_1+1\); the note supplies a sufficient condition from second-order deformations of orthogonal representations. [reducible-holonomy-cup.md](reducible-holonomy-cup.md) adds bounds for real split characters and sign quotients, together with a scalar-form signature test for an invariant plane.

These restrictions still allow a large negative index and a large negative-definite part of the polarized cup form. No general bound for that contribution is established, so the unrestricted control of the actual twisted groups remains the gap.

The two-sided theorem (11) is independent of that additional argument. It identifies precisely what the localization maps can accomplish before using further restrictions from polarization or geometric realizability.
