# Quotient smoothing for a persistent primitive involution

Date: 2026-10-23. Status: a new local-to-global smoothing theorem and a reduction of the double-map volume problem to the birational primitive-volume problem when every fixed curve has genus at least two. The reduction covers the free branch directly and the nonfree branch outside an already bounded range. Independent review remains pending. Fixed components of genus zero or one remain outside this smoothing argument, and unrestricted deformation finiteness is unresolved.

Subsequent update: the [low-genus quotient theorem](general-low-genus-quotient-selection.md) smooths every quotient with only positive-genus fixed components, including elliptic ones. Each elliptic component adds one Picard class to the endpoint. The primitive ample quotient ray is intrinsic to its cubic and Chern data, so unpolarized finiteness of these endpoints would bound the source volume. Their additional Chern-zero classes are not nef. Rational components and endpoint selection remain separate problems.

## Setup and result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), and let \(H\) be a numerically primitive ample line bundle whose complete rational map has degree two. Work in the residual branch where the regular deck involution \(\sigma\) is symplectic and has no fixed divisor. Its fixed locus is a nonempty disjoint union of smooth curves

\[
F=\coprod_{i=1}^n C_i,\qquad
g_i=g(C_i),\qquad
\gamma=\sum_i(g_i-1).
\]

Put

\[
d=H^3,\quad c=c_2(X)H,\quad
s=h^0(X,H)=d/6+c/12,
\qquad f:X\longrightarrow Y=X/\langle\sigma\rangle.
\tag{1}
\]

The quotient \(Y\) has trivial canonical bundle, vanishing \(H^1(\mathcal O_Y)\) and \(H^2(\mathcal O_Y)\), Picard rank one, and transverse \(A_1\) singularities along the curves \(f(C_i)\simeq C_i\). These are local hypersurface singularities. This intrinsic quotient exists in both the free and nonfree cases; its construction does not require the projective image of \(|H|\) to be normal.

**Theorem.** Suppose

\[
g_i\ge2\qquad\text{for every }i.
\tag{2}
\]

Then \(Y\) has a projective smoothing \(\mathcal Y\to\Delta\) to a smooth strict Calabi–Yau threefold \(Y_t\), with

\[
H^2(Y,\mathbb Z)\xrightarrow{\sim}H^2(Y_t,\mathbb Z),
\qquad \rho(Y_t)=1.
\tag{3}
\]

If \(|H|\) is free, write \(H=f^*A\). The extension \(A_t\) is numerically primitive, ample and free, and its complete map is birational. Moreover

\[
A_t^3=d/2,\qquad
c_2(Y_t)A_t=d+c,\qquad
h^0(Y_t,A_t)=s.
\tag{4}
\]

Consequently, a universal bound \(B\) for the cube of a primitive ample polarization with birational complete map on a smooth rank-one Calabi–Yau threefold would give \(d\le2B\) for every free source satisfying (2).

For a nonfree source satisfying (2), there is a primitive ample polarization \(P_t\) on the smoothing with

\[
P_t^3\in\{d/2,4d\},
\qquad c_2(Y_t)P_t\ge d+c.
\tag{5}
\]

After removing the uniformly bounded branches in the existing primitive-map reduction, (5) forces the complete map of \(P_t\) to be birational when \(d\) is sufficiently large. The same hypothetical birational bound \(B\) would therefore give \(d\le2B\) outside that already bounded range.

These are volume implications through a quotient transition. They do not identify the deformation class of \(X\) with that of \(Y_t\).

## First-order globalization

Write

\[
\mathcal T^1_Y=\mathcal Ext^1_Y(\Omega^1_Y,\mathcal O_Y).
\]

**Lemma.** For the quotient in (1), with no genus restriction,

\[
\mathcal T^1_Y\simeq\bigoplus_i (i_i)_*K_{C_i}^{\otimes2},
\qquad
\operatorname{Ext}^1_Y(\Omega^1_Y,\mathcal O_Y)
\longrightarrow H^0(Y,\mathcal T^1_Y)
\quad\text{is surjective}.
\tag{6}
\]

Thus every collection of first-order transverse smoothing sections globalizes.

**Proof.** Along \(C_i\), the normal action on \(N_{C_i/X}\) is multiplication by \(-1\), and adjunction gives

\[
\det N_{C_i/X}\simeq K_{C_i}.
\]

The quadratic quotient has local equation \(uv-w^2=0\). Its deformation parameter transforms as the determinant-square line of the normal bundle. Equivalently, the determinant quadratic form on \(\operatorname{Sym}^2N_{C_i/X}\) takes values in \((\det N_{C_i/X})^2\). This identifies the first sheaf in (6), including its twisting.

Next,

\[
T_Y\simeq(f_*T_X)^\sigma,\qquad
T_Y^\vee\simeq\Omega_Y^{[1]}\simeq(f_*\Omega_X^1)^\sigma.
\tag{7}
\]

These identifications hold off the singular curve and extend by reflexivity. The sheaves in (7) are maximal Cohen–Macaulay. Locally they are invariant direct summands of free modules over the smooth double cover; a system of parameters of the invariant ring is a regular sequence on those modules.

Finite pushforward and exactness of taking invariants give

\[
H^2(Y,T_Y)\simeq H^2(X,T_X)^\sigma\simeq\mathbb C,
\qquad
H^1(Y,\Omega_Y^{[1]})\simeq H^{1,1}(X)^\sigma\simeq\mathbb C.
\tag{8}
\]

Here contraction with the invariant volume form identifies \(T_X\) with \(\Omega_X^2\), and \(\rho(X)=h^{1,1}(X)=1\).

Because \(Y\) is Gorenstein and \(T_Y\) is maximal Cohen–Macaulay, Serre duality identifies the dual of the edge map

\[
H^2(Y,T_Y)\longrightarrow
\operatorname{Ext}^2_Y(\Omega_Y^1,\mathcal O_Y)
\tag{9}
\]

with

\[
H^1(Y,\Omega_Y^1)\longrightarrow H^1(Y,\Omega_Y^{[1]}).
\tag{10}
\]

One can see the naturality directly by dualizing \(T_Y\to R\mathcal Hom(\Omega_Y^1,\mathcal O_Y)\): the resulting map is the natural map from differentials to their reflexive hull. The local complete-intersection property makes \(\Omega_Y^1\) perfect, while maximal Cohen–Macaulayness removes the higher local Ext of \(T_Y\).

Choose any ample Cartier line bundle on \(Y\). Its first Chern class belongs to the source of (10) and maps nontrivially to its one-dimensional target, as may be checked by pullback to \(X\). Hence (10) is surjective and (9) is injective. In the local-to-global Ext sequence

\[
\operatorname{Ext}^1_Y(\Omega_Y^1,\mathcal O_Y)
\longrightarrow H^0(\mathcal T^1_Y)
\xrightarrow{d_2}H^2(T_Y)
\longrightarrow\operatorname{Ext}^2_Y(\Omega_Y^1,\mathcal O_Y),
\]

this forces \(d_2=0\), proving (6). \(\square\)

The argument uses an ample Cartier class on the intrinsic quotient, so it also applies when the original \(H\) does not descend.

## Integration to a smoothing

Let \(\widehat Y\) be the formal completion along the singular curve. Under (2), Serre duality on each \(C_i\) gives

\[
H^1(C_i,K_{C_i}^{\otimes2})=0.
\]

The sheaves \(\mathcal Ext^q(\Omega_Y^1,\mathcal O_{\widehat Y})\) vanish for \(q\ge2\), since \(Y\) is locally a hypersurface, and the degree-one sheaf is precisely \(\mathcal T^1_Y\). Coherent cohomology on this formal completion vanishes in degrees at least two. Indeed, every infinitesimal neighborhood is supported on a projective curve, and the finite-dimensional cohomology systems satisfy the Mittag–Leffler condition. The local-to-global Ext spectral sequence therefore gives

\[
T^2_{\mathrm{loc}}
:=
\operatorname{Ext}^2_Y(\Omega_Y^1,\mathcal O_{\widehat Y})
=0.
\tag{11}
\]

[Gross, *Deforming Calabi–Yau Threefolds*, corrected 2025 version, Theorem 2.2 and Remark 2.17](https://arxiv.org/pdf/alg-geom/9506022v2#page=15) show that (11) makes the deformation functor of \(Y\) unobstructed. The use of the formal neighborhood is important: the singular set is not isolated. Thus every first-order direction in (6) integrates to an actual analytic deformation.

For each \(C_i\), choose a section of \(K_{C_i}^2\) with only simple zeros. This is possible because \(g_i\ge2\) and \(K_{C_i}^2\) is basepoint free. Away from its zeros, the resulting local family has the usual transverse \(A_1\) smoothing. Near a simple zero, the holomorphic Morse lemma with parameters and a change of curve coordinate give the exact analytic model

\[
x^2+y^2+z^2=t\,w.
\tag{12}
\]

Every fiber with \(t\ne0\) is smooth in this model. Compactness and openness of smoothness handle the complement of the singular curve, so a sufficiently small nonzero fiber is smooth everywhere.

An ample Cartier line bundle extends because \(H^2(Y,\mathcal O_Y)=0\), and remains ample after shrinking; hence the smoothing is projective. Its dualizing line bundle remains trivial, and semicontinuity gives \(H^1(\mathcal O_{Y_t})=H^2(\mathcal O_{Y_t})=0\). Thus its general fiber is a smooth strict Calabi–Yau threefold.

The first-order assertion (6) holds for arbitrary \(g_i\), but this integration proof specifically uses \(H^1(K_{C_i}^2)=0\). For an elliptic component this group has dimension one. For a rational component, \(K_{C_i}^2\simeq\mathcal O_{\mathbb P^1}(-4)\), which has no nonzero global smoothing section and has three-dimensional \(H^1\). Neither case is silently included in (11).

## Integral specialization and primitivity

Let \(Z_i\subset C_i\) be the \(4g_i-4\) simple zeros chosen above, and set \(j_i:U_i=C_i\setminus Z_i\hookrightarrow C_i\). The only nonzero vanishing-cycle sheaf is in degree two:

\[
\phi_\pi\mathbb Z_{\mathcal Y}
\simeq \bigoplus_i (j_i)_!L_i[-2],
\tag{13}
\]

where \(L_i\) is a rank-one integral local system with monodromy \(-1\) around every point of \(Z_i\). This is the rational-coefficient calculation of [Kerr–Laza, *Hodge theory of degenerations (III)*, Proposition 5.3](https://arxiv.org/pdf/2306.15635#page=24), with the same local proof over \(\mathbb Z\). Away from \(Z_i\), the transverse Milnor fiber retracts onto \(S^2\). At a point of \(Z_i\), (12) makes a nearby fiber a graph over a star-shaped domain in \(\mathbb C^3\), so its local Milnor fiber is contractible. The square-root change of variable gives the stated sign monodromy.

Every \(Z_i\) is nonempty. Hence

\[
\mathbb H^1(Y,\phi_\pi\mathbb Z_{\mathcal Y})
=\mathbb H^2(Y,\phi_\pi\mathbb Z_{\mathcal Y})=0.
\]

The specialization sequence proves the integral isomorphism (3). Rationally \(H^2(Y)\simeq H^2(X)^\sigma\), so both sides have rank one.

The exponential sequence identifies \(\operatorname{Pic}(Y)\) with \(H^2(Y,\mathbb Z)\), since its two relevant structure-sheaf groups vanish. The same holds on \(Y_t\). Thus the extension of a line bundle preserves its divisibility modulo torsion. In the free case, a nontrivial divisibility of \(A\) would pull back to a nontrivial numerical divisibility of \(H=f^*A\), contradicting primitivity. Therefore \(A_t\) is primitive.

For completeness, over \(\mathbb Q\),

\[
H_c^0(U_i,L_i)=H_c^2(U_i,L_i)=0,
\qquad \dim H_c^1(U_i,L_i)=6g_i-6.
\]

The quotient \(Y\) is a rational homology manifold, with transverse link \(\mathbb{RP}^3\), and \(b_4(Y)=b_2(Y)=1\). The degree-four specialization map is an isomorphism: it is a surjection between one-dimensional spaces, and the square of an ample class specializes nontrivially. It follows that

\[
h^{1,1}(Y_t)=1,\qquad
h^{2,1}(Y_t)=\dim H^{2,1}(X)^\sigma+3\gamma.
\tag{14}
\]

If the deck involution is cohomologically trivial, the [previous local deformation calculation](general-double-map-integral-selection.md#persistent-involution-and-the-nonfree-case) gives \(\gamma=h^{2,1}(X)-1\), so

\[
h^{2,1}(Y_t)=4h^{2,1}(X)-3.
\tag{15}
\]

Integrally, \(H_c^2(U_i,L_i)\simeq\mathbb Z/2\), so (13) may have torsion hypercohomology in degree four. No assertion that all integral cohomology specializes is being made. In particular \(j_!L_i\) must not be replaced by \(Rj_*L_i\) in the integral argument.

## Transfer of the free polarization

Suppose now that \(|H|\) is free. The descended \(A\) is ample and free, and its complete map \(Y\to V\) is finite birational. The extension \(A_t\) stays free: higher cohomology vanishes and the central evaluation map is surjective. Its complete map remains birational after shrinking. To see the last point without assuming that \(V\) is normal, choose a central image point whose scheme-theoretic inverse image is a single reduced point. The relative map is finite, and upper semicontinuity of fiber length gives generic degree at most one nearby.

The invariant Hilbert polynomial in the [quotient calculation](general-quasietale-complete-map.md#algebra-on-the-crepant-resolution) gives (4). In particular, the same section count and the previous bounded deficit remain visible on the smooth birational quotient:

\[
r=s-4,\quad k=10-c/4,\qquad
A_t^3=3r+k+2.
\tag{16}
\]

Thus the residual free range \(c\le24\) transfers to a specific part of the birational primitive problem, with degree linear in codimension and the same bounded \(k\). This is stronger than observing only that the volume has been halved. A universal birational primitive bound would immediately give \(d\le2B\), with no iteration of quotient transitions.

## Transfer of the nonfree polarization

Assume instead that \(|H|\) is nonfree. Linearize \(H\) so that \(\sigma\) acts by \(+1\) on its complete section space. Its fiber character on each \(C_i\) is a sign \(\varepsilon_i\). Squaring removes every stabilizer character, so \(2H\) descends to an ample Cartier line bundle \(A_2\) on \(Y\).

Choose a primitive ample generator \(P_0\) of the free numerical Picard lattice of \(Y\), and write

\[
A_2\equiv mP_0.
\]

Since \(f^*A_2=2H\) and \(f^*P_0\) is an integral ample class on \(X\), numerical primitivity of \(H\) gives

\[
m\in\{1,2\}.
\tag{17}
\]

Extend \(P_0\) to \(P_t\). The integral specialization theorem makes it numerically primitive, and ampleness is open. Degree-two pullback gives

\[
A_{2,t}^3=4d,\qquad P_t^3=4d/m^3.
\tag{18}
\]

Set \(e_i=H C_i\) and \(T=\sum_i e_i\). The fixed-curve formula for a symplectic involution gives

\[
s=\frac14\sum_i\varepsilon_i e_i,
\qquad T\ge4s.
\tag{19}
\]

The unsigned trace in every even degree is

\[
\chi(\sigma,\mathcal O_X(2qH))=qT/2.
\]

Taking invariants and applying Riemann–Roch therefore gives

\[
\chi(Y,qA_2)
=\frac{2d}{3}q^3+
\left(\frac c{12}+\frac T4\right)q.
\tag{20}
\]

The same polynomial holds on the smoothing. Comparing its linear term with smooth Calabi–Yau Riemann–Roch yields

\[
c_2(Y_t)A_{2,t}=c+3T,
\qquad
c_2(Y_t)P_t=\frac{c+3T}{m}
\ge d+c.
\tag{21}
\]

This proves (5). It does not assert openness of birationality for a nonfree central rational map.

Let \(B_{\mathrm{old}}\) be a uniform primitive-cube bound for the lower-dimensional, degree-at-least-three and ramified branches already removed by the unit's primitive-map reductions. If

\[
d>2B_{\mathrm{old}}\quad\text{and}\quad d>40,
\tag{22}
\]

then \(P_t^3>B_{\mathrm{old}}\), while \(c_2(Y_t)P_t>40\). Thus the primitive complete map of \(P_t\) is generically finite and cannot belong to any of the bounded branches. It also cannot be a residual quasi-étale double map, for which the established free or signed nonfree calculation requires \(c_2P_t\le40\). Its degree is consequently one.

If the birational primitive bound \(B\) were known, the nonfree all-genus-at-least-two sources would satisfy

\[
d\le\max\{2B_{\mathrm{old}},40,2B\}.
\tag{23}
\]

The constants in (22) only invoke earlier bounded branches; no new claim about their explicit numerical size is needed.

## Torsion-sensitive fixed-component restriction

There is an independent restriction on the remaining cohomologically trivial involutions. Put \(h=h^{2,1}(X)\), and let

\[
\alpha=\dim_{\mathbb F_2}\operatorname{Tor}H^2(X,\mathbb Z)[2],
\qquad
\beta=\dim_{\mathbb F_2}\operatorname{Tor}H^3(X,\mathbb Z)[2].
\]

Universal coefficients and torsion linking duality give

\[
b_{\mathrm{tot}}(X;\mathbb F_2)=2h+6+4(\alpha+\beta).
\]

The equality \(\gamma=h-1\) gives

\[
b_{\mathrm{tot}}(F;\mathbb F_2)=2h-2+4n.
\]

Smith's inequality consequently implies

\[
\boxed{n\le2+\alpha+\beta.}
\tag{24}
\]

One may also subtract half the sum of the ranks of \(1+\sigma^*\) on mod-two cohomology from the right side. This follows by localizing the Borel spectral sequence: each size-two Jordan block disappears after localization. The applicable general equivariant machinery is reviewed in [Boissière–Nieper-Wißkirchen–Sarti, §2–3](https://sarti.pages.math.cnrs.fr/home/BNWS_SmithIHS_final.pdf#page=6). Simple connectedness removes Picard torsion, but does not remove the Brauer contribution \(\beta\).

In the free case, if every \(e_i=HC_i\) is even, then (24) improves to \(n\le1+\alpha+\beta\). Indeed, equality in Smith's inequality would make every ordinary mod-two cohomology class lift equivariantly. Choose \(\eta\in H^4(X,\mathbb F_2)\) with \(\int_XH\eta=1\). Global generation makes the equivariant fiber weight of \(H\) zero along every fixed curve. The equivariant normal Euler class is \(u^4\), because both complex normal directions have sign character and \(c_1(N_{C_i/X})=c_1(K_{C_i})\) is even. Localization would then express \(1\) as a linear combination of the residues \(e_i\bmod2\), a contradiction. In particular, with no two-primary cohomological torsion and \(n=2\), both degrees are odd; their residues modulo four are \(1\) and \(3\), since \(\sum_i e_i=4s\).

These component restrictions do not bound \(d\): the genus parameter cancels from Smith's inequality, and no bound for the relevant torsion has been established here.

## Remaining low-genus obstruction

The new reduction identifies a narrower independent double-map problem. If every fixed curve has genus at least two, both the free and nonfree source-volume problems transfer to the smooth rank-one birational primitive problem as above. No cohomologically trivial automorphism is being declared impossible. For the double-quintic source, the known data \(d=10\), \(c=40\), \(h^{2,1}=26\), and one fixed curve of genus \(26\) give quotient-smoothing data

\[
A_t^3=5,\qquad c_2(Y_t)A_t=50,\qquad h^{2,1}(Y_t)=101.
\]

These are the data of the ordinary quintic smoothing of its quintic-symmetroid quotient; the equality \(4\cdot26-3=101\) illustrates the general transition formula.

What remains outside this reduction is the presence of at least one rational or elliptic fixed component. For rational components, (6) has no transverse smoothing section. For elliptic components, the proof of (11) fails and the vanishing-cycle argument need not preserve rank-one \(H^2\), because there are no zeros of a nonzero \(K_C^2\) section. Other smoothing theorems may apply, but their volume and Picard consequences require a separate argument.

If every fixed component is rational, persistence forces \(-n=\gamma=h-1\), hence \(n=1\) and \(h^{2,1}(X)=0\). In the free case that unique rational curve has \(HC=4s\). If every fixed component is elliptic, persistence forces \(h^{2,1}(X)=1\). These observations do not eliminate mixed fixed loci containing components of larger genus, nor do they bound the remaining primitive cubic.
