# Primitive rank-one cones with no klt deformation

Date: 2026-10-22. Status: new deduction from an existing smooth free quotient, an explicit cohomology calculation and the cited cone-deformation theorem; independent review remains pending. The example satisfies the original strict CY-threefold hypotheses. It obstructs a proposed universal smoothing bridge, not the deformation-finiteness conjecture.

## Result

There is a smooth strict projective Calabi–Yau threefold \(Y\) with

\[
\rho(Y)=1,\qquad
\pi_1(Y)\simeq\mathbf Z/8\mathbf Z\times\mathbf Z/4\mathbf Z,
\qquad (h^{1,1},h^{2,1})=(1,3),
\tag{1}
\]

and at least 22 distinct primitive ample line bundles \(H_\chi\), differing only by torsion, such that

\[
H_\chi^3=32,\qquad c_2(Y)H_\chi=8,
\qquad h^0(Y,H_\chi)=6,
\tag{2}
\]

and the full section-ring cone

\[
C_\chi=\operatorname{Spec}\bigoplus_{n\ge0}H^0(Y,H_\chi^n)
\]

has **only conical deformations**. Its isolated Gorenstein log canonical vertex cannot deform to klt. Consequently its projective cone cannot have a deformation with klt nearby fibers.

The polarization is primitive on \(Y\), not a chosen high power of a smaller integral polarization there. Normal generation is neither assumed nor true. This gives an actual counterexample to the proposed bridge “every primitive rank-one CY cone admits a deformation to a klt Gorenstein Fano fourfold,” suggested as a possible route in [the primitive-volume note](general-primitive-volume.md#what-a-smoothing-would-supply).

The argument does not establish that all 32 torsion twists have this property. It therefore leaves open a weaker bridge allowing a favorable torsion twist on each threefold. It also does not address the torsion-free Picard version of that bridge.

## Smooth covering example

Let \(Z\subset\mathbf P^7\) be the smooth complete intersection of four quadrics with the free action

\[
G=\langle\bar S,\bar U\rangle\simeq\mathbf Z/8\mathbf Z\times\mathbf Z/4\mathbf Z
\tag{3}
\]

constructed in [Strominger–Witten, *New Manifolds for Superstring Compactification*, §II, equation (2.2), printed pp. 343–345](https://www.ias.edu/sites/default/files/sns/%5B72%5DCommMathPhys101-1985.pdf#page=3). Here \(S\) cyclically permutes eight coordinates, \(T\) multiplies the \(j\)-th coordinate by \(\zeta_8^j\), and \(U=T^2\). The group is the order-32 subgroup, not the order-64 group whose invariant four-quadric intersection is singular. Smoothness and freeness for the order-32 family are also recorded by [Hua, *Classification of free actions on complete intersections of four quadrics*, §5, Table 1, entry \((32,3)\), and Remark 5.3](https://arxiv.org/pdf/0707.4339#page=9).

Put \(Y=Z/G\), with étale quotient map \(p:Z\to Y\). Integral Lefschetz gives

\[
\pi_1(Z)=1,\qquad \operatorname{Pic}(Z)=\mathbf Z[A],
\qquad A=\mathcal O_Z(1).
\]

The quotient is smooth and projective, with \(\pi_1(Y)=G\) and Picard number one. Its two strict structure-sheaf vanishings follow by taking invariants. The group also preserves the holomorphic volume form: for every nonidentity \(g\in G\), the holomorphic Lefschetz formula and freeness give

\[
0=\sum_i(-1)^i\operatorname{Tr}(g\mid H^i(Z,\mathcal O_Z))
=1-\operatorname{Tr}(g\mid H^3(Z,\mathcal O_Z)).
\]

Thus the one-dimensional volume-form representation is trivial, and \(K_Y\simeq\mathcal O_Y\). No extra simple-connectedness assumption is imposed on the original class.

## Exact primitive descent

The linear lifts satisfy

\[
SU=\zeta_8^{-2}US,
\qquad S^8=U^4=I.
\tag{4}
\]

The scalar commutator has order four. Therefore \(A^a\) can be \(G\)-linearized only if \(4\mid a\): the commutator on its fibers is the \(a\)-th power of that scalar, and changing lifts by scalar factors does not change the commutator. Conversely the natural action on \(A^4\) has trivial commutator and satisfies the order-eight and order-four relations, so it supplies a \(G\)-linearization. Hence

\[
\operatorname{im}\bigl[p^*:\operatorname{Pic}(Y)\to\operatorname{Pic}(Z)\bigr]
=4\mathbf Z[A].
\tag{5}
\]

Let \(H\) be the descent of \(A^4\) for this natural linearization. Equation (5) makes \(H\) primitive in \(\operatorname{Pic}(Y)/\mathrm{torsion}\). It is ample because its finite pullback is ample. The kernel of pullback is the character group

\[
\operatorname{Pic}(Y)_{\mathrm{tors}}
\simeq\widehat G=\operatorname{Hom}(G,\mathbf C^*).
\tag{6}
\]

Indeed, a line bundle with trivial pullback is the descent of the trivial bundle with a character linearization; conversely these characters give distinct descents. Since \(\operatorname{Pic}(Z)\) is torsion-free, this accounts for all Picard torsion. Thus the descents of \(A^4\) are exactly the 32 primitive ample bundles

\[
H_\chi=H\otimes T_\chi\qquad(\chi\in\widehat G).
\tag{7}
\]

For the four-quadric intersection,

\[
A^3=16,\qquad
c(T_Z)=\frac{(1+A)^8}{(1+2A)^4},\qquad
c_2(Z)=4A^2,\qquad \chi_{\mathrm{top}}(Z)=-128.
\]

Dividing étale intersection numbers by 32 gives

\[
H_\chi^3=\frac{(4A)^3}{32}=32,
\qquad
c_2(Y)H_\chi=\frac{c_2(Z)\,4A}{32}=8.
\tag{8}
\]

Also \(\chi_{\mathrm{top}}(Y)=-4\), so \(h^{2,1}(Y)=3\). Riemann–Roch and Kodaira vanishing give \(h^0(Y,H_\chi)=32/6+8/12=6\).

These bundles cannot be normally generated: \(h^0(Y,2H_\chi)=44\), while \(\dim\operatorname{Sym}^2H^0(Y,H_\chi)=21\). This is why the full-section-ring scope of the deformation theorem below is necessary.

## Tangent cohomology upstairs

**Lemma.** For every smooth four-quadric intersection \(Z\subset\mathbf P^7\),

\[
H^1(Z,T_Z(a))=0\quad(a<-2\text{ or }a>4),
\qquad h^1(Z,T_Z(4))=10.
\tag{9}
\]

**Proof.** Write \(P=\mathbf P^7\). The complete intersection is arithmetically Cohen–Macaulay, so

\[
H^1(Z,\mathcal O_Z(a))=H^2(Z,\mathcal O_Z(a))=0
\qquad(a\in\mathbf Z).
\tag{10}
\]

The restricted Euler sequence gives \(H^1(Z,T_P|_Z(a))=0\). The tangent-normal sequence

\[
0\to T_Z(a)\to T_P|_Z(a)\to\mathcal O_Z(a+2)^4\to0
\]

therefore proves the vanishing for \(a<-2\).

For the other end, use \(T_Z\simeq\Omega_Z^2\) and the second exterior-power resolution of the conormal sequence:

\[
0\to\mathcal O_Z(a-4)^{10}
\to\bigl(\Omega_P^1|_Z(a-2)\bigr)^4
\to\Omega_P^2|_Z(a)
\to\Omega_Z^2(a)\to0.
\tag{11}
\]

For \(a\ge4\), the middle-left term has zero second and third cohomology by restricted Euler and Kodaira vanishing: its Euler sequence involves \(\mathcal O_Z(a-3)\) and \(\mathcal O_Z(a-2)\), both with positive twist.

The middle-right term has zero first and second cohomology. To spell out the first-cohomology point, the second exterior Euler sequence identifies

\[
H^1(Z,\Omega_P^2|_Z(a))
\simeq\operatorname{Tor}^{\mathbf C[x_0,\ldots,x_7]}_1(R_Z,\mathbf C)_a,
\]

where \(R_Z\) is the homogeneous coordinate ring. Its defining ideal is generated by the four quadrics, so this Tor space vanishes for \(a\ge3\). The second-cohomology vanishing follows from the same sequence and the surjectivity of multiplication \(H^0(\mathcal O_Z(a-1))^8\to H^0(\mathcal O_Z(a))\).

Splitting (11) into two short exact sequences now gives

\[
H^1(Z,T_Z(a))
\simeq H^3(Z,\mathcal O_Z(a-4))^{10}
\qquad(a\ge4).
\tag{12}
\]

For \(a=4\), the right side has dimension ten. For \(a>4\), Kodaira vanishing makes it zero. This proves (9). \(\square\)

All maps in (11) are equivariant for the group of linear lifts. In particular, (12) identifies the top representation with the second symmetric power of the four-dimensional equation representation, tensored with \(H^3(\mathcal O_Z)\), after the specified linearization of \(A^4\). Only its dimension is needed for the counting argument.

## Torsion removes the last nonzero weight

For a polarized smooth variety \((Y,L)\), [Coughlan–Sano, *Smoothing cones over K3 surfaces*, §3.3 and §5](https://epiga.episciences.org/5053/pdf#page=5), treats the cone of the **full** section ring of an arbitrary ample line bundle. The strict CY vanishings identify its graded tangent space as

\[
T^1_{C(Y,L)}(k)\simeq H^1(Y,T_Y\otimes L^k).
\tag{13}
\]

Indeed the intervening Atiyah extension \(0\to\mathcal O_Y\to E_L\to T_Y\to0\) has \(H^1(Y,L^k)=H^2(Y,L^k)=0\) for all integers \(k\). Thus (13) does not require an ordinary projective embedding by \(L\).

Étale descent and (7) give

\[
T^1_{C_\chi}(k)
\simeq
\left(H^1(Z,T_Z(4k))\otimes\chi^k\right)^G.
\tag{14}
\]

The choice of inverse character convention is immaterial below. For \(k\ne0\), (9) leaves only \(k=1\) as a possible nonzero weight. Put

\[
W=H^1(Z,T_Z(4)),\qquad \dim W=10.
\]

Since \(G\) is abelian, \(W\) is a direct sum of characters and at most ten distinct characters occur. Among the 32 characters \(\chi\), at least 22 therefore satisfy \((W\otimes\chi)^G=0\). For every such choice,

\[
\boxed{\quad T^1_{C_\chi}(k)=0\quad\text{for every }k\ne0.\quad}
\tag{15}
\]

The zero-weight tangent space is \(H^1(Y,T_Y)\), of dimension three. It deforms the underlying polarized quotient; it does not remove the cone vertex.

## Persistence of the non-klt vertex

[Coughlan–Sano, Proposition 5.2(ii)](https://epiga.episciences.org/5053/pdf#page=7), states that under (15) the morphism from weighted embedded deformations of the polarized base to deformations of its affine full-section-ring cone is formally smooth: the cone has only conical deformations. Its hypotheses are precisely projective smoothness, ampleness, and the graded vanishing (15); they do not require normal generation.

Nearby deformations of the smooth polarized base remain strict CY threefolds. The structure-sheaf vanishings and triviality of the canonical bundle persist locally in a smooth projective family. Their cones therefore still have a zero section with discrepancy \(-1\) on the negative-line-bundle resolution, as in [the cone calculation](general-primitive-volume.md#cone-construction). Thus each conical deformation retains a log discrepancy-zero vertex and is not klt.

It follows that the vertex germ of \(C_\chi\) has no deformation to klt singularities, and in particular no smoothing. A deformation of its projective cone to a klt fourfold would induce such a local deformation at the vertex, so is also impossible. This conclusion is stronger than obstructing a smooth Fano filling: allowing canonical Gorenstein singularities on the proposed nearby Fano does not evade it.

## Consequence and scope

The cones have the fixed primitive volume 32 and finite local divisor class group

\[
\operatorname{Cl}(\mathcal O_{C_\chi,v})
\simeq\operatorname{Pic}(Y)/\mathbf Z[H_\chi]
\simeq\mathbf Z/8\mathbf Z\times\mathbf Z/4\mathbf Z.
\]

This is not an unbounded construction: all these polarizations occur on one quotient deformation family. The result does not refute deformation finiteness and does not provide its missing volume bound. It does refute the uniform primitive-cone smoothing mechanism previously left open as a possible route to BAB. Primitivity downstairs does not prevent the pullback from landing beyond all negative deformation weights upstairs; torsion can then remove the remaining positive weight.

Two narrower possibilities remain separate: a klt deformation after choosing a different torsion twist on each threefold, and a theorem confined to torsion-free Picard groups. Neither is settled by the at-least-22 counting argument. Any replacement for the original smoothing bridge must also explain how it treats these actual primitive rank-one examples.
