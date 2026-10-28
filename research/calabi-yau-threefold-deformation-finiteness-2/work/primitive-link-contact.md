# Primitive link, contact obstruction and filling

Author: Lacia. Date: 2026-10-28. Status: a sourced contact obstruction and a conditional symplectic compactification theorem, with complete arguments below; independent review pending. No unrestricted primitive-degree bound is claimed.

## Result

Let \(X\) be a simply connected smooth strict projective Calabi–Yau threefold, and retain its actual primitive ample generator

\[
\operatorname{Pic}(X)=\mathbf Z[H],\qquad
d=H^3,\qquad T=\operatorname{Tor}H_2(X,\mathbf Z).
\]

Write

\[
C=\operatorname{Spec}\bigoplus_{m\geq0}H^0(X,mH),
\qquad (L,\xi)=\text{the cooriented contact link of its vertex}.
\]

**Theorem A.** The contact manifold \((L,\xi)\) is not coorientation-preservingly contactomorphic to the link of a normal isolated canonical complex algebraic singularity. It is not contactomorphic in this sense to the link of a normal isolated klt complex algebraic singularity either.

**Theorem B.** Suppose \((L,\xi)\) admits a Weinstein filling \(F\). Then it has a closed symplectic compactification \((M^8,\Omega)\) containing the actual \(X\) as a symplectic divisor, with its original complex normal line bundle \(H\), such that

\[
\begin{gathered}
H^2(M,\mathbf Z)=\mathbf Z\,c_1(TM),\qquad
c_1(TM)=\operatorname{PD}_M[X],\\
[\Omega]=c_1(TM)_{\mathbf R},\qquad
\int_Mc_1(TM)^4=d.
\end{gathered}
\tag{1}
\]

The normalization in (1) uses a Kähler form representing \(c_1(H)\). Thus the resulting symplectic manifold is monotone with primitive first Chern class. It is not asserted to be a projective Fano fourfold.

Theorem A concerns the link of another isolated singularity. It does **not** prohibit a smooth Milnor fiber from filling \((L,\xi)\). The [degree-42 Grassmannian realization](primitive-link-realization.md#the-actual-smoothing) gives an actual smoothable non-lci primitive cone with a Stein filling; in that case the cap in Theorem B closes to an actual projective Fano fourfold. No corresponding algebraic cap is supplied for an arbitrary \(X\).

## Integral topology retained

The [integral link calculation](primitive-link-realization.md#integral-topology-of-the-link) establishes

\[
\pi_1(L)=0,\qquad \pi_2(L)=T,
\qquad
\left|\operatorname{Tor}H^4(L,\mathbf Z)\right|=d|T|^2.
\tag{2}
\]

In particular, simple connectivity of \(X\) and primitive Picard rank one do not imply 2-connectivity of \(L\). The finite group \(T\) is retained throughout this note.

Here are the further low-degree facts needed for the filling argument. The link is the unit circle bundle of \(H^{-1}\). Its Euler class is \(-H\) with the usual complex line-bundle convention; changing that sign does not change the following groups. The Gysin sequence gives

\[
H^0(X,\mathbf Z)\xrightarrow{\smile H}H^2(X,\mathbf Z)
\longrightarrow H^2(L,\mathbf Z)
\longrightarrow H^1(X,\mathbf Z).
\]

The first arrow is an isomorphism and the last group is zero. Hence

\[
H^1(L,\mathbf Z)=H^2(L,\mathbf Z)=0.
\tag{3}
\]

This does not say that \(H_2(L,\mathbf Z)\) vanishes: Hurewicz instead gives \(H_2(L,\mathbf Z)=T\).

Put \(T^\vee=\operatorname{Hom}(T,\mathbf Q/\mathbf Z)\). Cup product with \(H\) embeds \(H^2(X,\mathbf Z)\) into \(H^4(X,\mathbf Z)\), because \(H^3=d>0\). The adjacent Gysin segment therefore gives

\[
H^3(L,\mathbf Z)\simeq H^3(X,\mathbf Z)
\simeq\mathbf Z^{b_3(X)}\oplus T^\vee.
\tag{4}
\]

For clarity, the degree-four finite extension from the companion note is

\[
\begin{gathered}
G=(\mathbf Z\oplus T)/\langle(d,\tau)\rangle,
\quad \tau\in T,\quad |G|=d|T|,\\
0\longrightarrow G\longrightarrow\operatorname{Tor}H^4(L,\mathbf Z)
\longrightarrow T^\vee\longrightarrow0.
\end{gathered}
\tag{5}
\]

No splitting of this finite extension is assumed. Equations (2) and (4) recover the primitive degree from the integral topology of the actual link:

\[
\boxed{
d=\frac{|\operatorname{Tor}H^4(L,\mathbf Z)|}
{|\operatorname{Tor}H^3(L,\mathbf Z)|^2}.
}
\tag{6}
\]

The order of the zero group is interpreted as one. In particular, a finite list of topological link types would bound \(d\), but (6) does not produce such a list.

The contact distribution is the complex horizontal bundle \(\pi^*T_X\). Thus \(c_1(\xi)=0\), and the tangent bundle \(TL\simeq\xi\oplus\mathbf R\) is spin. These statements do not remove the torsion in (2)–(5).

## Contact obstruction to a klt replacement

The [primitive cone extraction](primitive-link-singularity.md#the-cone-extraction) gives an isolated normal Gorenstein singularity and its resolution

\[
q:\operatorname{Tot}(H^{-1})\longrightarrow C,
\qquad E\simeq X,
\]

with

\[
K_{\operatorname{Tot}(H^{-1})}=q^*K_C-E.
\tag{7}
\]

The pair consisting of the smooth total space and \(E\) is log canonical. Consequently the cone has minimal discrepancy \(-1\): this is the coefficient convention used by McLean, so the corresponding log discrepancy is zero. In particular, it is not canonical.

[McLean, *Reeb orbits and the minimal discrepancy of an isolated singularity*, arXiv:1404.1857v2, Theorem 1.1 and Corollary 1.5](https://arxiv.org/pdf/1404.1857v2#page=3), shows that canonicality is preserved when normal isolated singularities have the same cooriented contact link and that link has vanishing rational first cohomology. In the theorem's dynamical formulation, nonnegative minimal discrepancy gives a nonnegative highest minimal index, while negative minimal discrepancy gives a negative highest minimal index. The hypotheses hold here by (2) and \(c_1(\xi)=0\). Thus no canonical singularity can have the same cooriented contact link. This proves the first part of Theorem A.

For the klt assertion, let \((B,b)\) be such an isolated klt singularity with link contactomorphic to \(L\). Its punctured sufficiently small representative is simply connected, because it retracts onto \(L\). Its canonical divisor is \(\mathbf Q\)-Cartier, so the canonical line bundle on that punctured representative is torsion. A torsion line bundle there determines a finite cyclic étale cover; simple connectivity makes this cover trivial. Equivalently, the Kummer sequence and \(H^1(B\setminus\{b\},\mu_r)=0\) show that the canonical line bundle itself is trivial.

Normal reflexive extension across \(b\) now makes \(K_B\) Cartier. Its discrepancies are integral. Since klt requires them to be strictly greater than \(-1\), they are nonnegative; hence \(B\) is canonical. The first part excludes it. This proves Theorem A.

The proof compares singular germs through their contact boundaries. A smooth filling of a singularity link is not the small link neighborhood of a smooth point, and McLean's theorem does not identify those two situations. The actual Stein filling in the degree-42 example therefore causes no contradiction. Nor does Theorem A prohibit a closed positive symplectic compactification as in Theorem B.

## The filling already supplied by the cone

Choose a Ricci-flat Kähler form \(\omega\) on \(X\) with \([\omega]=c_1(H)\). Normalize a connection form \(\alpha\) on the unit circle bundle of \(H^{-1}\) so that

\[
\int_{S^1}\alpha=1,\qquad d\alpha=\pi^*\omega.
\tag{8}
\]

Circle and curvature conventions are chosen together; (8) is the prequantization convention with Euler class \(-H\).

The negative line-bundle disk \(W_-=D(H^{-1})\) carries the symplectic form

\[
\Omega_- =\pi^*\omega+d(r^2\alpha)
=(1+r^2)\pi^*\omega+2r\,dr\wedge\alpha.
\tag{9}
\]

The expression extends smoothly across the zero section. Away from that section it is \(d((1+r^2)\alpha)\), and its Liouville vector field points outward at a disk boundary. This is an actual strong symplectic filling of \((L,\xi)\) for every base under consideration.

It is not exact: its restriction to the closed zero section has

\[
\int_X\Omega_-^3=\int_X\omega^3=d>0.
\]

It is also not a Weinstein domain, since it retracts onto \(X\), and therefore \(H_6(W_-,\mathbf Z)=\mathbf Z\). A Weinstein domain of real dimension eight has the homotopy type of a finite CW complex of dimension at most four. This handle-index bound, and the implication from Stein to Weinstein, are recalled in [Cieliebak–Eliashberg, *Flexible Weinstein manifolds*, §§1.1–1.2](https://arxiv.org/pdf/1305.1635#page=3).

Thus the cone supplies strong fillability without supplying the extra filling in Theorem B. Existence of a different Weinstein or Stein filling is an additional geometric condition.

## Weinstein filling and positive cap

**Proof of Theorem B.** Let \(F\) be a compact Weinstein filling of \((L,\xi)\). Its CW dimension is at most four, so integral Poincaré–Lefschetz duality gives

\[
H^i(F,L;\mathbf Z)\simeq H_{8-i}(F;\mathbf Z)=0
\qquad(i=2,3).
\tag{10}
\]

The pair sequence and (3) therefore imply

\[
H^2(F,\mathbf Z)\simeq H^2(L,\mathbf Z)=0.
\tag{11}
\]

In particular, \(c_1(TF)=0\) integrally. No assumption that \(T=0\), and no assumption that \(F\) is 2-connected, entered this argument.

Use the positive line bundle \(H\) for the cap. Let \(\theta\) be its circle connection, with

\[
d\theta=-\pi^*\omega,
\]

and let \(P=D_{r_0}(H)\), where \(0<r_0<1\). On this disk bundle define

\[
\begin{aligned}
\Omega_P
&=\pi^*\omega+d(r^2\theta)\\
&=(1-r^2)\pi^*\omega+2r\,dr\wedge\theta.
\end{aligned}
\tag{12}
\]

The horizontal and vertical terms are positive for the complex structure of \(H\), so (12) is symplectic, with the complex orientation and with restriction \(\omega\) on the zero section. On the punctured disk bundle,

\[
\Omega_P=d\lambda_P,\qquad
\lambda_P=(r^2-1)\theta,
\qquad
Z_P=\frac{r^2-1}{2r}\partial_r.
\tag{13}
\]

The field \(Z_P\) points inward at \(r=r_0\). Thus this is a concave cap. Fiberwise Hermitian duality identifies its boundary circle bundle with that of \(H^{-1}\) and sends \(\theta\) to \(-\alpha\). Under this identification,

\[
\lambda_P|_{\partial P}=(1-r_0^2)\alpha.
\tag{14}
\]

This fixes the contact coorientation and the sign of the normal line bundle: the cap's zero section is the original complex \(X\), and its complex normal bundle is \(+H\).

Rescale the exact filling form by a positive constant and add a collar in its symplectization so that the boundary primitive becomes (14). Explicitly, if the boundary contact form is \(f\alpha\), first make it smaller than (14) pointwise and then take the corresponding graph in the positive symplectization. This changes neither the filling's topology nor the vanishing of its absolute symplectic class. The convex filling and concave cap now glue along their matching symplectic collars to a closed symplectic manifold

\[
M=F\cup_LP.
\tag{15}
\]

Compatible almost complex structures can be matched along the collars. On the cap their homotopy class agrees with the complex structure of the positive line bundle, so

\[
c_1(TP)=\pi^*(c_1(TX)+c_1(H))=\pi^*H.
\tag{16}
\]

Since \(H^1(L,\mathbf Z)=H^2(L,\mathbf Z)=0\), the integral Mayer–Vietoris restriction is an isomorphism

\[
H^2(M,\mathbf Z)
\xrightarrow{\ \sim\ }
H^2(F,\mathbf Z)\oplus H^2(P,\mathbf Z)
\simeq0\oplus\mathbf Z[H].
\tag{17}
\]

The restriction of \(c_1(TM)\) is \((0,H)\) by (11) and (16). The Poincaré dual of the zero section \(X\subset M\) has exactly the same restrictions: zero on \(F\), and the Euler class \(+H\) of its normal bundle on \(P\). Injectivity in (17) proves

\[
c_1(TM)=\operatorname{PD}_M[X]
\]

integrally, with positive sign and with multiplicity one. It is primitive because its image in (17) is the primitive generator \(H\).

The symplectic class likewise restricts to \((0,[\omega])=(0,H_{\mathbf R})\), because the filling is exact and the cap retracts to its zero section. The real version of (17) gives \([\Omega]=c_1(TM)_{\mathbf R}\). Finally,

\[
\int_Mc_1(TM)^4
=\int_X\bigl(c_1(TM)|_X\bigr)^3
=\int_XH^3=d.
\tag{18}
\]

This proves (1). Torsion in degree-two homology is also retained: excision and the duality \(H_k(F,L;\mathbf Z)\simeq H^{8-k}(F;\mathbf Z)\) give vanishing for \(k=2,3\), so inclusion of the cap induces

\[
H_2(X,\mathbf Z)\simeq H_2(P,\mathbf Z)
\xrightarrow{\ \sim\ }H_2(M,\mathbf Z).
\tag{19}
\]

Thus \(\operatorname{Tor}H_2(M,\mathbf Z)=T\); the primitive cohomology generator in (17) did not discard it. ∎

## Metric normalization and the remaining bound

The Ricci-flat metric on the actual \((X,H)\) produces a regular null-Sasakian structure on \(L\). In the usual Sasakian normalization its Ricci tensor is

\[
\operatorname{Ric}_{g_L}=-2g_L+8\eta\otimes\eta.
\tag{20}
\]

This follows from the transverse Ricci-flat condition; see [Boyer–Galicki–Simanca, *Canonical Sasakian metrics*, Corollary 5.3](https://math.unm.edu/~cboyer/papers/csas.pdf#page=23). In particular, this is not a positive Einstein metric to which a positive-Ricci volume bound can be applied. With the separate period-one connection normalization (8), its contact volume satisfies the exact identity

\[
\int_L\alpha\wedge(d\alpha)^3
=\int_X\omega^3=d.
\tag{21}
\]

Neither (20) nor (21) supplies a uniform diameter, contact volume or torsion bound. The standard null-Sasakian construction preserves the unknown primitive degree rather than replacing it by a normalized algebraic polarization.

Theorem B identifies a concrete additional production problem. A Weinstein filling produces a symplectic manifold with positive first Chern class represented by its symplectic form and with the given Calabi–Yau divisor. It does not make the almost complex structure on that closed manifold integrable. Even when a Weinstein domain is presented as a Stein domain, its complex structure is not thereby required to match the prescribed complex cap along the contact identification.

If the resulting compactification were supplied with a compatible Kähler complex structure extending that cap, then \(-K_M\) would be ample, and \(M\) would be a smooth projective Fano fourfold with \((-K_M)^4=d\). Boundedness of such Fano varieties would then bound \(d\); for example, apply [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, arXiv:1609.05543v2](https://arxiv.org/abs/1609.05543) in dimension four. That algebraic compactification is an extra conclusion, not a consequence proved by Weinstein gluing.

The degree-42 construction realizes this favorable outcome for an actual primitive cone and demonstrates that the contact obstruction does not forbid smoothing. For the unrestricted class, neither existence of a Weinstein filling nor algebraicity of the resulting cap is established. No infinite sequence of actual primitive links is constructed, and no abstract spin seven-manifold is substituted for a holomorphic Calabi–Yau base.
