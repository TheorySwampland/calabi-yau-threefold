# Primitive additive suspension: holonomy control at infinity

Date: 2026-10-14. Batch 29 exploration. This is a new author argument, not an independent review. It uses [the noncollapse and period-form note](primitive-additive-suspension-noncollapse.md) and [the curvature-decay note](primitive-additive-suspension-curvature-decay.md). The retained no-line argument is not repeated.

## Result

Suppose the additive suspension \(Z_t\), \(t\neq0\), carries a complete Ricci-flat Kähler metric of quartic volume growth and finite total \(L^2\) curvature. Then all equivariant blowdowns of its universal cover have limiting deck groups consisting precisely of translations of the Euclidean vertex plane. In particular, the metric satisfies the strong holonomy control condition of Chen–Li.

Together with the established \(|\mathrm{Rm}|=O(r^{-10/3})\), this places the metric in Chen–Li's TALE class: outside a compact set it admits a torus fibration over an ALE end, and the fibers approach one fixed flat torus. Here the fibers have dimension two and the base has dimension four. The subsequent [parallel-form note](primitive-additive-suspension-parallel-form.md) uses this end geometry and the compact elliptic slices to force a global parallel form and a line. Combined with the retained no-line theorem, the assembled new proof excludes the proposed quartic-growth, finite-energy complete Ricci-flat Kähler metric; it awaits independent review.

## Model and fixed elliptic family

Use

\[
Y_m=\{xy=z^m-1\},\qquad
Z_t=(Y_m\times\mathbb C_w)/\Lambda,
\qquad
\gamma_\lambda=(\phi_{t\overline\lambda},w+\lambda),
\]

with \(m\geq2\) and \(t\neq0\). The locally nilpotent field is

\[
V=x^{m-1}(x\partial_z+mz^{m-1}\partial_y).
\]

Fix a root \(\zeta^m=1\). The fixed line \(x=0,z=\zeta\) gives a closed divisor

\[
D_\zeta\simeq\mathbb C_y\times E,\qquad E=\mathbb C/\Lambda,
\]

and a proper family of embedded elliptic curves \(E_y\). The curves are homologous, so their Kähler areas all equal a fixed \(A>0\). Their complex modulus is fixed as well.

## Global parallel volume form

The residue holomorphic symplectic form on \(Y_m\) is \(\Omega_Y=dx\wedge dz/x\) where \(x\neq0\), extending across \(x=0\). One has \(\iota_V\Omega_Y=-x^{m-1}dx\), hence \(\mathcal L_V\Omega_Y=0\). Therefore \(\Omega_Y\wedge dw\) descends to a nowhere-zero holomorphic section of \(K_{Z_t}\).

Ricci-flatness makes the induced Chern connection on the canonical line unitary flat. Restrict it to any \(E_y\). Its holomorphic line bundle is trivial, and its nowhere-zero holomorphic section has constant norm: the logarithm of its norm is harmonic on the compact elliptic curve. The section is consequently parallel. Thus the canonical holonomy character is trivial on \(\pi_1(E_y)\). Since \(\pi_1(E_y)\to\pi_1(Z_t)=\Lambda\) is an isomorphism, the character is trivial globally. There exists a global parallel holomorphic volume form \(\Omega\).

Deck transformations of the universal cover preserve both the parallel complex structure and \(\Omega\). These structures pass, after normalizing the volume form for the metric rescaling and taking subsequences, to the regular part of every blowdown.

## Uniform diameter

The curvature-decay note gives globally bounded sectional curvature. The noncollapse note gives a positive uniform lower volume bound at one fixed radius. The local injectivity estimate of [Cheeger–Gromov–Taylor, Theorem 4.7](https://doi.org/10.4310/jdg/1214436699) therefore gives a positive global injectivity-radius bound.

Choose a fixed sufficiently small radius \(s>0\). Since each \(E_y\) is holomorphic, it is minimal. The Riemannian minimal-surface monotonicity estimate gives a uniform \(a>0\) such that

\[
\operatorname{Area}(E_y\cap B(q,s/2))\geq a s^2
\quad(q\in E_y).
\]

For reference, the curvature-and-injectivity version of this estimate is stated in [Gromov's geometric problem notes](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/101-problemsOct1-2017.pdf). It also follows directly from the first variation formula and Hessian comparison in normal balls.

A maximal collection of points of \(E_y\) with pairwise ambient distance at least \(s\) has at most \(A/(as^2)\) members, since the corresponding \(s/2\)-balls are disjoint. Their \(s\)-balls cover \(E_y\). Connectedness bounds the ambient diameter by a constant \(D\) independent of \(y\).

## Uniform generator loop

Write \(w=u\lambda_1+v\lambda_2\), \(u,v\in\mathbb R/\mathbb Z\), for a fixed lattice basis. The induced metric on each curve is conformal to the fixed flat metric of \(E\). Cauchy–Schwarz and the constant area show that some horizontal coordinate circle has length bounded by a uniform \(L_1\), and some vertical coordinate circle has length bounded by a uniform \(L_2\). Choose their intersection as a basepoint \(q_y\). Both circles are then loops based at \(q_y\) representing the same fixed two generators of \(\Lambda\).

More explicitly, if the induced metric is \(e^{2f_y}|dw|^2\), then

\[
\int_0^1\!\operatorname{Length}(v=\mathrm{constant})^2\,dv
\leq C_1\int_{[0,1]^2}e^{2f_y}\,du\,dv
=C_2 A,
\]

and the vertical estimate is identical. Put \(L=\max(L_1,L_2)\). For every lattice element \(\gamma\), the displacement of every lift of this selected basepoint obeys

\[
d(\widetilde q_y,\gamma\widetilde q_y)
\leq L\,|\gamma|_1.
\]

There is no conjugation ambiguity in the generator identification because \(\Lambda\) is abelian.

The function \(y\mapsto d(p,E_y)\) is continuous and proper. Its image is connected and unbounded, and hence contains every sufficiently large radius. Combining this fact with the diameter bound, for every large \(R\) and every fixed \(K>0\) one can choose one of the preceding points with

\[
d(p,q_y)=KR+O(D).
\]

Thus the uniformly short based generators are available at arbitrarily prescribed large distance scales.

## Special-unitary cone action

The curvature-decay note gives, for every equivariant blowdown,

\[
C=\mathbb R^2\times(\mathbb R^4/G),
\qquad Ho=\mathbb R^2\times\{0\},
\]

with \(G\neq1\) finite and free on \(S^3\). Parallel vector fields on the regular part correspond to vectors fixed by \(G\); because \(G\) acts freely on \(S^3\), this space is exactly the vertex plane. The limiting parallel complex structure preserves it. Thus the plane is a complex line, and its orthogonal complement is complex two-dimensional. Preservation of the limiting parallel volume form puts \(G\subset SU(2)\) on the transverse factor.

The limiting group \(H\) is abelian. Its induced action on the vertex plane is transitive. Any element of an abelian transitive Euclidean isometry group has constant displacement: commutation transports its displacement at one point to every point. A Euclidean isometry of constant displacement is a translation. Consequently every \(h\in H\) has the form

\[
h(a,u)=(a+b_h,A_hu).
\]

Here \(A_h\) is a holomorphic, holomorphic-symplectic cone isometry of \(\mathbb C^2/G\). It lifts to an element of \(N_{SU(2)}(G)\), modulo \(G\).

Every nonidentity such transverse isometry acts without a fixed point on the unit link. Indeed, if a lift \(A\in SU(2)\) fixes the class of \(u\neq0\), then \(Au=gu\) for some \(g\in G\). The element \(g^{-1}A\in SU(2)\) fixes a nonzero vector, so it is the identity. Thus the quotient isometry was already the identity. By compactness of the link, for nonidentity \(A_h\) there is \(c_h>0\) with

\[
d_{\mathbb R^4/G}(u,A_hu)\geq c_h|u|
\quad\text{for all }u.
\]

## Elimination of transverse rotation

Fix an equivariant blowdown sequence \(R_i\to\infty\) and an arbitrary element \(h\in H\), represented by deck transformations \(\gamma_i\). Their displacement at \(\widetilde p\) is \(O(R_i)\). The retained orbit lower bound \(\ell(\gamma)\geq c_0|\gamma|_1\) therefore gives

\[
|\gamma_i|_1\leq C_h R_i
\]

for one fixed \(C_h\).

For any fixed large \(K\), choose a selected elliptic point \(q_i\) at distance \(KR_i+O(D)\) with both generator loops of length at most \(L\). Lift a minimizing segment from \(p\) to \(q_i\). Its endpoint \(\widetilde q_i\) has distance \(KR_i+O(D)\) from the deck orbit. After a subsequence it converges in the rescaled space to \(q_\infty\), whose transverse distance from the vertex plane equals \(K\).

The loop bound gives

\[
R_i^{-1}d(\widetilde q_i,\gamma_i\widetilde q_i)
\leq LC_h.
\]

Equivariant convergence therefore gives \(d(q_\infty,hq_\infty)\leq LC_h\). If \(A_h\neq1\), the preceding special-unitary displacement estimate gives instead \(d(q_\infty,hq_\infty)\geq c_hK\). Taking the fixed number \(K>LC_h/c_h\) is a contradiction.

Hence \(A_h=1\) for every \(h\in H\). This eliminates both compact isotropy and any coupling between vertex-plane translations and transverse rotations. Since the orbit is the entire vertex plane, the full effective limiting action is the translation group of that plane.

## Strong holonomy control

Choose one fixed sufficiently small \(\kappa\in(0,1/2)\). It can be chosen uniformly so that regular cone points at transverse distance one have smooth normal neighborhoods of radius \(4\kappa\). Indeed, volume convergence fixes \(|G|\) through the positive asymptotic volume ratio \(\operatorname{AVR}(\widetilde M)=1/|G|\), and the free spherical quotient of that bounded order has a uniform positive injectivity radius on its unit link.

If strong holonomy control failed, there would be points \(q_i\) with \(R_i=d(p,q_i)\to\infty\), geodesic loops of length less than \(\kappa R_i\) based at \(q_i\), and a fixed positive lower bound for their rotational holonomy angles. Use minimizing lifts \(\widetilde q_i\) from \(p\). The lifted loops are geodesic segments joining \(\widetilde q_i\) to \(\gamma_i\widetilde q_i\), and

\[
d(\widetilde p,\gamma_i\widetilde p)\leq(2+\kappa)R_i.
\]

Take an equivariant blowdown. The marked limit point has transverse distance one from the vertex plane. The whole lifted segment stays in a smooth region away from that plane. The limiting deck transformation is a pure translation by the previous section, so the limiting segment is straight and its parallel transport, followed by the inverse differential of the deck transformation, is the identity.

Smooth Einstein convergence on these regular neighborhoods gives convergence of the Levi-Civita connections. Converging isometries between such neighborhoods converge smoothly as well, since they preserve the connection and are determined by their values and orthogonal differentials. Thus the actual loop holonomies converge to the identity, contradicting their assumed positive rotational angles. The same argument includes a contractible loop: sufficiently small limiting normal neighborhoods leave no additional local loop holonomy.

Equivalently, there is a function \(\varepsilon(R)\to0\) bounding the rotational holonomy angle of every geodesic loop of length below \(\kappa r\) based at distance \(r\geq R\). This is exactly Chen–Li's condition (SHC).

## TALE end

[Chen–Li, *On the geometry of asymptotically flat manifolds*, Theorem 1.2](https://arxiv.org/pdf/1908.07248), requires (AF) and (SHC). Their (AF) condition is \(|\mathrm{Rm}|\leq K(r)/r^2\) with positive nonincreasing \(K\) and \(\int_1^\infty K(s)\,ds/s<\infty\); (SHC) is the loop-holonomy condition just proved. Take \(K(r)=Cr^{-4/3}\) outside a compact set, extending it monotonically over the remaining interval. Both hypotheses hold.

The theorem yields a torus fibration over an ALE end, whose fibers converge to a fixed flat torus, with compatible local torus actions and structure group contained in a torus extended by a finite subgroup of \(GL(m,\mathbb Z)\). The quotient blowdown is now \(C/H=\mathbb R^4/G\), so the ALE base has dimension four and the torus fiber dimension is two.

## Forward conclusion

This note removes the holonomy gap in applying Chen–Li. Their theorem supplies end geometry; the final global step is proved in the [parallel-form note](primitive-additive-suspension-parallel-form.md). There the bounded holomorphic period form converges to a vertical constant form, end homology turns its period pairing into an exact calibrated area identity, and the maximum principle forces parallelity. Its real part produces a line on the universal cover, contradicting the retained no-line theorem. Thus the nontrivial additive suspension admits no complete Ricci-flat Kähler metric with quartic volume growth and finite total \(L^2\) curvature, subject to independent review of the new combined author proof.
