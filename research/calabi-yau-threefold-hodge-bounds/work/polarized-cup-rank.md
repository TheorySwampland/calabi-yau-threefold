# Polarization and the rank of the toric cup product

Research date: 2026-10-12. This note gives a necessary signature condition on the full twisted cohomology of an actual toric complement. It then proves a fixed-charge bound when the ordinary twisted cup product vanishes, including a sufficient condition from deformation theory of orthogonal representations. The argument does not require a separating surface. It uses the established period structure, real lift, and multiplicative comparison in [toric-supported-real-lift.md](toric-supported-real-lift.md); no geometric realization of an arbitrary representation is asserted.

## Geometric setting

Use the projective semistable strict Calabi–Yau setting of [localization-rank-obstruction.md](localization-rank-obstruction.md). Let \(P\) be the union of positive components, \(Z\) the remaining toric union, and \(I=\mathcal I_{P/X}\). Write \(E=\Omega^1_{\mathcal X/\Delta}(\log X)|_X\). Suppose that the dual complex is a closed oriented PL three-manifold and that

\[
M=K\setminus\operatorname{int}N(K_P)
\]

is its compact toric complement, with nonempty boundary on every connected component. The real local system \(\mathscr L\) is the rank-three period system of the actual semistable geometry. Let

\[
V=H^1(M,\partial M;\mathscr L),\qquad
r:V\longrightarrow H^1(M;\mathscr L),\qquad
u=h^0(P,E|_P).
\tag{1}
\]

The real supported map of the cited note gives

\[
\eta:V\longrightarrow H^2(X_t,\mathbb R),\qquad
\dim\ker\eta=u.
\tag{2}
\]

Indeed, its complexification is the coherent localization map, whose kernel is the injective image of \(H^0(P,E|_P)\). Put \(T=\dim V\). By the same localization and duality,

\[
T=T_1=\dim H^2(M;\bigwedge^2\mathscr L).
\tag{3}
\]

Here and below the exterior-cube period system is trivial. In the present component class, each component has trivial logarithmic canonical bundle. A nonzero global logarithmic volume form exists by the proper semistable comparison and propagates nonvanishing across the connected central fibre. On the toric region its local character volume therefore has trivial determinant monodromy. Since the period monodromy is integral, this trivializes \(\bigwedge^3\mathscr L\) over \(\mathbb R\). Choose its scale on each connected component of \(M\) compatibly with the geometric trace described next.

## Polarized cellular form

Let \(\kappa\in H^2(X_t,\mathbb R)\) be a relative ample class. Its restriction to the toric region has a degree-one cellular part

\[
\kappa_M\in H^1(M;\mathscr L).
\tag{4}
\]

This class is obtained from the same normalization and period comparison as the supported map. More explicitly, coherent restriction sends \(\kappa\in H^1(X,E)\) to \(H^1(Z,E|_Z)=H^1(K_Z;\mathscr L_{\mathbb C})\), which identifies with \(H^1(M;\mathscr L_{\mathbb C})\). The toric nearby-cycle normalization has a weight-two row with coefficients \(\mathscr L\), and restriction of the pure weight-two class \(\kappa\) gives the same class in that row. These descriptions make (4) real. No choice of a complex splitting of an unrelated local system is involved. The ideal \(I\) is annihilated by the ideal of \(Z\), so multiplication on supported cohomology factors through this restriction to \(Z\).

The relative/absolute cellular product and the character exterior product define

\[
q_\kappa(a,b)=
\int_{[M,\partial M]}
a\smile r(b)\smile\kappa_M,
\qquad a,b\in V.
\tag{5}
\]

Both the cellular degree and the character degree of \(a\) and \(b\) are one. Interchanging them produces two minus signs, so (5) is symmetric. Under the multiplicative comparison,

\[
\boxed{
q_\kappa(a,b)=
\int_{X_t}\eta(a)\smile\eta(b)\smile\kappa.
}
\tag{6}
\]

For clarity, the trace normalization in (5) is geometric. The map from top supported logarithmic cohomology to global top cohomology is Serre dual to restriction of constants from \(X\) to \(Z\). It is nonzero on each connected toric region. Hence the nonzero volume scale on every component can, and here does, identify the cellular trace with the smooth-fibre trace. Vanishing statements below do not depend on this scale. For disconnected \(M\), (5) is the sum of these normalized component traces.

Poincaré–Lefschetz duality is a perfect pairing

\[
H^1(M,\partial M;\mathscr L)
\times H^2(M;\bigwedge^2\mathscr L)
\longrightarrow\mathbb R.
\tag{7}
\]

Define the cup operator

\[
D_\kappa:V\longrightarrow H^2(M;\bigwedge^2\mathscr L),
\qquad D_\kappa(b)=r(b)\smile\kappa_M.
\tag{8}
\]

Equations (5) and (7) give the exact identity

\[
\ker q_\kappa=\ker D_\kappa.
\tag{9}
\]

In particular, an element mapping to zero in ordinary cohomology belongs to the radical, but the radical can be larger. The kernel of the relative-to-absolute map must not be substituted for \(\ker D_\kappa\) without a further argument.

## Signature obstruction

**Theorem.** Let \(n_+(q_\kappa)\) and \(n_-(q_\kappa)\) be the positive and negative indices of (5). Actual geometric data satisfy

\[
\boxed{
n_+(q_\kappa)\le1,\qquad
u\le\dim\ker D_\kappa\le u+1,\qquad
\dim\ker D_\kappa+n_+(q_\kappa)\le u+1.
}
\tag{10}
\]

Consequently,

\[
\boxed{
\operatorname{rank}D_\kappa\ge T-u-1,
\qquad n_-(q_\kappa)\ge T-u-1.
}
\tag{11}
\]

If \(q_\kappa\) has a positive vector, then its radical is exactly \(\ker\eta\), of dimension \(u\).

To prove the theorem, put \(W=\eta(V)\). The smooth-fibre Hodge index form \(Q_\kappa\) has signature \((1,b_2-1)\). Its restriction to a real subspace has positive index at most one and radical dimension at most one. If that restriction has a positive vector, the orthogonal complement of that vector is negative definite, so its radical is zero. Pulling back to \(V\) adds precisely the \(u\)-dimensional kernel in (2). This proves (10), and subtracting nullity and positive index from \(T\) proves (11).

These are necessary conditions on the actual polarized cup operator. They do not bound \(T\) by themselves: a negative-definite form can have arbitrarily large rank. In particular, a bound on the number of boundary components or on the dimension of the relative-to-absolute kernel does not settle the general twisted-cohomology problem.

## Vanishing ordinary cup product

The ordinary product relevant here is the symmetric map

\[
\mu_{\mathrm{abs}}:
\operatorname{Sym}^2H^1(M;\mathscr L)
\longrightarrow H^2(M;\bigwedge^2\mathscr L).
\tag{12}
\]

**Corollary.** If \(\mu_{\mathrm{abs}}=0\), then

\[
\boxed{T_1\le u_1+1.}
\tag{13}
\]

The weaker assumption \(r(V)\smile\kappa_M=0\) is sufficient. Indeed, it makes \(D_\kappa=0\); then (10) gives (13). This uses vanishing of the polarized form, and does not require the full relative product \(V\otimes V\to H^2(M,\partial M;\bigwedge^2\mathscr L)\) to vanish.

For the controlled subdivision and charge \(c\) in [subdivided-interface-bound.md](subdivided-interface-bound.md), set

\[
\begin{aligned}
\mathcal M(c)&=4c+\binom{4c}{2}+\frac14\binom{4c}{3},\\
C_1(c)&=3c+3\mathcal M(c),\\
C_2(c)&=\frac{c^2+9c}{2}+3\mathcal M(c).
\end{aligned}
\tag{14}
\]

The established estimates are \(v_p\le C_p(c)\) and \(u_p\le2b_0(P')\le c\). Therefore (13) and the exact localization formula imply

\[
\boxed{
T_1\le2b_0(P')+1\le c+1,
\qquad h^{1,1}(X_t)\le C_1(c)+1.
}
\tag{15}
\]

If additionally \(\bigwedge^2\mathscr L\simeq\mathscr L\), then \(T_2=T_1\), and

\[
\boxed{
h^{2,1}(X_t)
\le C_2(c)+u_1-u_2+1
\le C_2(c)+c+1.
}
\tag{16}
\]

The sharper bound \(C_2(c)+1\) would require further control of \(u_1-u_2\); it is not claimed here.

## Orthogonal deformation criterion

Suppose that \(M\) is connected and its period representation

\[
\rho:\pi_1(M)\longrightarrow\mathrm{SO}(q)
\]

preserves a nondegenerate real quadratic form on its three-dimensional fibre. There is an equivariant isomorphism from that fibre to \(\mathfrak{so}(q)\), obtained from the volume cross product. It identifies the exterior product \(\bigwedge^2\mathscr L\to\mathscr L\) with the adjoint Lie bracket, up to a fixed nonzero scalar.

**Proposition.** If every first-order deformation of \(\rho\) as a representation into \(\mathrm{SO}(q_\mathbb C)\) extends to order two, then (12) vanishes. In particular, this holds if \(\rho\) is a smooth point of the representation scheme

\[
\operatorname{Hom}\bigl(\pi_1(M),\mathrm{SO}(q_\mathbb C)\bigr).
\tag{17}
\]

Thus an actual toric complement satisfying this condition obeys both (15) and (16). The same conclusion holds componentwise for disconnected \(M\).

Here is the obstruction calculation. For a group cocycle \(z\), a deformation modulo \(t^3\) has the form

\[
\rho_t(g)=\exp\bigl(tz(g)+t^2w(g)\bigr)\rho(g).
\]

The degree-two multiplication equation is

\[
\delta w(g,h)=-\frac12
\bigl[z(g),\operatorname{Ad}\rho(g)z(h)\bigr].
\tag{18}
\]

Consequently every bracket square in \(H^2(\pi_1(M);\operatorname{ad}\rho)\) vanishes under the hypothesis. Polarization gives vanishing of the bilinear bracket cup product. The isomorphism \(H^1(\pi_1(M);\mathscr L)\simeq H^1(M;\mathscr L)\) and the natural degree-two comparison carry this vanishing to (12); asphericity is unnecessary. Formula (18) and the tangent-cone interpretation are the general group calculation of [Goldman–Millson, §4.4](https://www.numdam.org/item/10.1007/BF02699127.pdf). Smoothness of the scheme implies the required infinitesimal lifting property. No compact Kähler hypothesis on \(M\), and no quadraticity theorem for its representation germ, is used.

The word “scheme” matters. Smoothness of a reduced character variety alone need not supply all the lifts in (18), since nilpotent scheme directions and passage to conjugacy classes can lose obstruction information.

## Scope

The ordinary cup-product criterion is a new sufficient condition for bounding the entire twisted contribution, including complements with no useful separating-surface decomposition. It does not assert that all actual period representations are orthogonal or unobstructed.

A nonidentity rank-one unipotent transvection in dimension three cannot preserve a nondegenerate symmetric form: its Jordan partition is \((2,1)\), whereas the nonidentity unipotent type in \(\mathrm{SO}_3\) is \((3)\). Thus the orthogonal criterion is not automatically applicable to every standard rank-one affine edge shear. It can apply to other meridian types or other global period representations only when its stated hypotheses are verified.

For a positive-definite integral invariant form the image is finite; a unipotent element in that image is the identity. This is another reason to distinguish the indefinite orthogonal case from a generic integral affine representation. No finite-image or orthogonality conclusion is inferred from the Calabi–Yau polarization: that polarization lives on global degree-two cohomology, whereas \(q\) in (17) is an additional invariant form on the rank-three local system.

The remaining unrestricted case requires control of the rank and negative index of (5), or another source of many classes on which it vanishes. A large negative-definite part is consistent with Hodge index and is not excluded by this note. Reducible period representations give further concrete tests in [reducible-holonomy-cup.md](reducible-holonomy-cup.md).

[toric-supported-chern-annihilator.md](toric-supported-chern-annihilator.md) adds the actual geometric condition \(c_2(X_t)\cdot\eta(V)=0\), and [monodromy-weight-plateau.md](monodromy-weight-plateau.md) identifies the remaining contribution with a matched-divisor quotient. Neither bounds its negative rank. [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md) realizes arbitrarily large negative-definite cup forms on actual three-manifold pairs with fixed finite integral monodromy; its prescribed ordinary class is not known to come from a global ample polarization, and nondegeneracy would require \(u=0\) in any geometric realization.
