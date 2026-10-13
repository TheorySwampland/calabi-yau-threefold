# Integral obstruction to a smooth Calabi–Yau extension

Date: 2026-10-12. Status: a necessary integral extension condition and a complete result for hypersurfaces in \(\mathbf P^3\). These restrict a construction route; they do not classify arbitrary canonical surfaces or arbitrary Calabi–Yau threefolds.

Update, 2026-10-14: [the new canonical surface family](primitive-canonical-surface.md) has primitive very ample canonical class and the target Chern difference, so the divisibility test below does not exclude it. [The ambient elementary-transform inequality](primitive-divisor-pencil.md) instead excludes a primitive Picard-one extension by its fiber pencil.

## Integral condition

Let \(X\) be a smooth complex projective threefold with \(K_X\simeq\mathcal O_X\), and let \(S\subset X\) be a smooth ample divisor. No Picard-number or simple-connectedness assumption is needed. Suppose the image of \(c_1(K_S)\) in \(H^2(S,\mathbf Z)/\mathrm{tors}\) is divisible by a positive integer \(m\). Then

\[
m^3\mid K_S^2,
\qquad
m\mid c_2(S)-K_S^2.
\]

More precisely, there is an ample line bundle \(A\) on \(X\) such that \([S]=m c_1(A)\) modulo torsion, and

\[
A^3=\frac{K_S^2}{m^3},
\qquad
c_2(X)\cdot A=\frac{c_2(S)-K_S^2}{m}.
\]

Here \(c_2(S)\) denotes the Chern number \(\int_S c_2(T_S)\). Riemann–Roch also imposes

\[
2\frac{K_S^2}{m^3}
+\frac{c_2(S)-K_S^2}{m}\equiv0\pmod {12}.
\]

**Proof.** Integral weak Lefschetz gives \(H_i(X,S;\mathbf Z)=0\) for \(i<3\). The universal coefficient theorem therefore makes \(H^3(X,S;\mathbf Z)\) torsion-free. The cohomology sequence gives an injection

\[
H^2(X,\mathbf Z)\hookrightarrow H^2(S,\mathbf Z)
\]

whose cokernel embeds in that torsion-free group. Thus the injection is saturated, and remains saturated on the free quotients; its torsion subgroups agree. By adjunction, \([S]|_S=c_1(K_S)\). Divisibility by \(m\) therefore lifts to \([S]=m\alpha\) in the free quotient of \(H^2(X,\mathbf Z)\).

An integral lift of \(\alpha\) has Hodge type \((1,1)\), since its rational class is \([S]/m\). The Lefschetz \((1,1)\) theorem supplies a line bundle \(A\) with this class. It is ample because its numerical class is the positive multiple \([S]/m\) of an ample class. The normal-bundle sequence and adjunction yield

\[
K_S^2=S^3,
\qquad
c_2(S)=c_2(X)\cdot S+S^3.
\]

Substitution proves both divisibilities and the two formulas. Finally, \(K_X\simeq\mathcal O_X\) and Serre duality in dimension three give \(\chi(\mathcal O_X)=0\), and Riemann–Roch gives \(\chi(A)=A^3/6+c_2(X)\cdot A/12\in\mathbf Z\). This proves the congruence.

In particular, the maximal divisibility of \(c_1(K_S)\) in its free integral lattice equals the maximal divisibility of \([S]\) in the free lattice of \(X\). A proposed extension must preserve this integral information, not just the two Chern numbers of \(S\).

The [rank-one geometry note](rank-one-geometry.md#actual-surface-family-excluded-by-the-obstruction) constructs smooth ample-canonical surfaces with unbounded \(K_S^2=8m^2\), \(c_2(S)-K_S^2=12\), and canonical class divisible by \(m\geq15\). Each surface satisfies the indicated numerical surface identities, but none can be such an ample divisor: either divisibility above gives a contradiction.

## Hypersurface classification

Let \(S\subset\mathbf P^3\) be any smooth hypersurface of positive degree \(d\). Then the following are equivalent:

* \(S\) occurs as a smooth ample divisor in a smooth projective threefold with trivial canonical bundle.
* \(S\) occurs as a smooth ample divisor in a strict Calabi–Yau threefold satisfying the input vanishings.
* \(d\in\{5,6,8\}\).

**Necessity.** Write \(h=c_1(\mathcal O_S(1))\). Adjunction in \(\mathbf P^3\) gives \(K_S=(d-4)h\), so ampleness requires \(d>4\). Take \(m=d-4\) in the integral condition. Since

\[
K_S^2=d(d-4)^2,
\]

one obtains \(d-4\mid d\), equivalently \(d-4\mid4\). This gives precisely \(d=5,6,8\).

**Existence.** Let \(f_d(x_0,x_1,x_2,x_3)=0\) define the given smooth surface. The following constructions work for every such \(f_d\):

| \(d\) | Smooth threefold \(X\) | Divisor \(S\) | Ample class \(A\) | \(A^3\) | \(c_2(X)\cdot A\) |
| --- | --- | --- | --- | --- | --- |
| 5 | \(f_5(x)+y^5=0\subset\mathbf P^4\) | \(y=0\), class \(A\) | \(\mathcal O_X(1)\) | 5 | 50 |
| 6 | Cyclic triple cover of \(\mathbf P^3\), equation \(y^3=-f_6\), with \(y\) of weight 2 | Reduced divisor \(y=0\), class \(2A\) | Pullback of \(\mathcal O_{\mathbf P^3}(1)\) | 3 | 42 |
| 8 | Double cover of \(\mathbf P^3\), equation \(y^2=-f_8\), with \(y\) of weight 4 | Reduced divisor \(y=0\), class \(4A\) | Pullback of \(\mathcal O_{\mathbf P^3}(1)\) | 2 | 44 |

The quintic is smooth by its gradient. The covers are smooth because the branch surface is smooth, and they are finite projective covers, so \(A\) is ample. For a cyclic cover of order \(q\) built from a line bundle \(L\), the canonical bundle is the pullback of \(K_{\mathbf P^3}+(q-1)L\). This is trivial for \((q,L)=(3,\mathcal O(2))\) and \((2,\mathcal O(4))\). The pushforwards of the structure sheaves are respectively

\[
\mathcal O\oplus\mathcal O(-2)\oplus\mathcal O(-4),
\qquad
\mathcal O\oplus\mathcal O(-4).
\]

The vanishing of intermediate cohomology of line bundles on \(\mathbf P^3\) gives \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\), and \(H^0(\mathcal O_X)=\mathbf C\) gives connectedness. The quintic has the same vanishings from its hypersurface sequence. In each construction the displayed divisor is isomorphic to the original \(S\) and ample. This proves sufficiency.

## Bounded extension class

For **any** smooth strict Calabi–Yau extension of one of these surfaces, the integral argument produces an ample line bundle with

\[
A^3=\frac{d}{d-4}\in\{5,3,2\}.
\]

This assertion does not assume that the extension is one of the displayed examples. The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) therefore proves boundedness, and hence finite smooth deformation types, for the entire class of strict Calabi–Yau threefolds containing a smooth \(\mathbf P^3\) hypersurface as an ample divisor.

The subsequent [complete-intersection extension argument](complete-intersection-extension.md) generalizes this result: every strict CY threefold containing any smooth ordinary projective complete-intersection surface as an ample divisor admits an ample class of cube at most \(16\), with equality attained. The decisive additional input is a section-ring quotient identity and its root-of-unity poles, beyond the numerical divisibility condition alone.

## Source boundary

[Wahl, *Hyperplane sections of Calabi–Yau varieties*, introduction and §5](https://arxiv.org/html/math/0104172), studies extensions while allowing isolated canonical singularities in the extending variety. His hypersurface result includes the interval \(5\leq d\leq8\) for surfaces in \(\mathbf P^3\). That broader statement includes \(d=7\); it does not provide a smooth extension in that degree. The integral obstruction above specifically uses smoothness of the threefold and proves that a smooth septic surface cannot be an ample divisor on a smooth \(K\)-trivial threefold. A resolution of a singular extension is not automatically an ample-divisor extension and does not evade this distinction.

This exact example shows why a singular extension or a surface with suitable numerical invariants cannot be substituted for the smooth threefold required by the input. It does not bound arbitrary primitive canonical surfaces, and the general research goal remains unresolved.
