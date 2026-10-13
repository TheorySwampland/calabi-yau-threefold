# Normal-extension degree on a rational genus-one pencil

## Result

Suppose that a smooth projective rational genus-one surface admits an everywhere immersive map to a smooth Calabi–Yau threefold. The normal-extension classes of its ordinary smooth embedded fibers are values of one global section of a line bundle of degree two on the pencil base, or degree one when the relatively minimal surface has Halphen index greater than one. Thus either every such fiber has split normal sequence, or at most two, respectively one, base parameters have split normal sequence.

This strengthens the fiberwise obstruction in [Genus-one pencil on a rational Kupka separatrix](kupka-genus-one-pencil.md), but its immersion hypothesis is stronger than the conclusion currently available for the normalization resolution of a strong separatrix. A map immersive only off a vertical boundary does not automatically give the asserted global section. The degree bound also does not turn one split Kupka fiber into splitting of nearby fibers.

The derivation is complete under the hypotheses stated here and remains pending independent review. No transverse unobstructedness or Hodge bound follows.

## Setting

Work over \(\mathbf C\). Let \(T\) be a smooth projective rational surface, and let

\[
f:T\longrightarrow B=\mathbf P^1
\tag{1}
\]

be a morphism with connected fibers whose general fiber is a smooth genus-one curve. Let \(X\) be a smooth threefold with a chosen trivialization of \(K_X\), and let \(g:T\to X\) have injective differential at every point. Here “immersive” refers to this differential condition; global self-intersection of its image is allowed. Require that the particular fibers considered below map as embedded curves in \(X\).

An ordinary smooth fiber means a scheme-theoretic fiber \(F_t=f^{-1}(t)\) that is a smooth reduced genus-one curve. In particular, the reduced support of a multiple fiber is not an ordinary smooth fiber.

Write \(p:T\to S\) for contraction of the vertical \((-1)\)-curves to the relatively minimal genus-one surface, \(f_S:S\to B\) for its fibration, and \(F\) for a fiber divisor on either surface as appropriate. For a rational relatively minimal genus-one surface, there is a Halphen index \(r\ge1\). If \(r=1\), then \(-K_S\sim F\); if \(r>1\), its unique multiple fiber is \(rC_0\), with \(-K_S\sim C_0\). These are the standard Halphen identities in [Cantat–Dolgachev, Proposition 2.2 and its proof](https://arxiv.org/pdf/1106.0930).

## Global extension class

The differential and Calabi–Yau adjunction give an exact sequence of vector bundles

\[
0\longrightarrow T_T
\longrightarrow g^*T_X
\longrightarrow K_T
\longrightarrow0.
\tag{2}
\]

Indeed, the quotient is locally free of rank one by the immersion hypothesis, and its determinant is \((\det T_T)^{-1}\simeq K_T\). Its extension class is

\[
\eta\in H^1(T,T_T\otimes K_T^{-1}).
\tag{3}
\]

Apply the map induced by \(df:T_T\to f^*T_B\), followed by the Leray edge map and the projection formula. This produces

\[
\begin{aligned}
\eta&\longmapsto
H^1(T,f^*T_B\otimes K_T^{-1})\\
&\longrightarrow
H^0\bigl(B,T_B\otimes R^1f_*K_T^{-1}\bigr).
\end{aligned}
\tag{4}
\]

There may be torsion in \(R^1f_*K_T^{-1}\) on a nonminimal surface. Put

\[
\mathcal Q=
R^1f_*K_T^{-1}/\operatorname{torsion}.
\tag{5}
\]

The generic fiber has trivial canonical restriction and one-dimensional \(H^1\), so \(\mathcal Q\) is a line bundle on \(B\). Composing (4) with the quotient gives a global section

\[
s_\eta\in H^0(B,T_B\otimes\mathcal Q).
\tag{6}
\]

Over the open set of ordinary smooth fibers, cohomology and base change identifies \(\mathcal Q_t\) with \(H^1(F_t,K_T^{-1}|_{F_t})\); there is no torsion there. Restricting (2) and pushing out by \(df|_{F_t}\) yields

\[
0\longrightarrow N_{F_t/T}
\longrightarrow N_{F_t/X}
\longrightarrow K_T|_{F_t}
\longrightarrow0.
\tag{7}
\]

The two end terms are trivial: \(N_{F_t/T}\simeq T_{B,t}\otimes\mathcal O_{F_t}\), and adjunction gives \(K_T|_{F_t}\simeq\mathcal O_{F_t}\). Naturality of restriction and the Leray edge map identifies the extension class of (7) with \(s_\eta(t)\). Trivializations change its scalar representative but not its vanishing. Therefore

\[
(7)\text{ splits}\quad\Longleftrightarrow\quad s_\eta(t)=0.
\tag{8}
\]

## Degree calculation

First assume \(T=S\) and \(r=1\). Then \(K_T^{-1}\simeq f^*\mathcal O_B(1)\) and \(R^1f_*\mathcal O_T\simeq\mathcal O_B(-1)\). For completeness, the latter is a line bundle: relative duality and the canonical identity identify its dual with \(f_*\omega_{T/B}\simeq\mathcal O_B(1)\), and constancy of fiber \(h^1(\mathcal O)\) excludes torsion. Projection gives

\[
R^1f_*K_T^{-1}\simeq\mathcal O_B,
\qquad
s_\eta\in H^0(B,\mathcal O_B(2)).
\tag{9}
\]

The same degree survives vertical blowups, although the full direct-image sheaf need not remain a line bundle. Write

\[
K_T=p^*K_S+E,
\tag{10}
\]

where \(E\) is the effective exceptional canonical discrepancy. Relative duality for the flat Gorenstein morphism \(f\) gives

\[
\mathcal Q^\vee
\simeq (R^1f_*K_T^{-1})^\vee
\simeq f_*\mathcal O_T(2K_T+2F).
\tag{11}
\]

The first equality removes torsion before dualization. Since \(p_*\mathcal O_T(2E)=\mathcal O_S\), the projection formula gives

\[
f_*\mathcal O_T(2K_T+2F)
\simeq
(f_S)_*\mathcal O_S(2K_S+2F).
\tag{12}
\]

To see the pushforward identity directly, a rational function with poles allowed only on an exceptional divisor is regular away from finitely many points on the smooth surface \(S\), hence extends across those points.

For \(r=1\), the right side of (12) is \(\mathcal O_B\), proving \(\mathcal Q\simeq\mathcal O_B\) and again the degree-two assertion.

For \(r>1\), use \(K_S\sim-C_0\) and \(F\sim rC_0\). For every integer \(a\ge0\),

\[
(f_S)_*\mathcal O_S(aC_0)
\simeq
\mathcal O_B\!\left(\left\lfloor\frac ar\right\rfloor\right).
\tag{13}
\]

Indeed, the restriction of a section to the generic fiber is a scalar, so a local section is a rational function from the base. A base pole of order \(j\) at the multiple-fiber parameter pulls back with order \(jr\) along \(C_0\), and is allowed exactly when \(jr\le a\). There are no allowed poles at other parameters.

Taking \(a=2r-2\) in (13), equations (11)–(12) give

\[
\mathcal Q^\vee\simeq\mathcal O_B(1),
\qquad
\mathcal Q\simeq\mathcal O_B(-1),
\qquad
s_\eta\in H^0(B,\mathcal O_B(1)).
\tag{14}
\]

Consequently, for ordinary smooth fibers embedded by \(g\):

* If \(r=1\), either every normal sequence (7) splits, or splitting occurs at at most two distinct parameters. Three split fibers force splitting at every ordinary smooth embedded fiber.
* If \(r>1\), either every such sequence splits, or splitting occurs at at most one parameter. Two split ordinary smooth fibers force splitting at every ordinary smooth embedded fiber.

These bounds count only parameters where the fiber is ordinary smooth and embedded; zeros at other parameters can consume some or all of the degree.

## Torsion and multiple-fiber caution

Discarding torsion in (5) is necessary. For example, let \(S\) have index \(r>1\) and smooth reduced multiple fiber \(C_0\), and blow up a point \(a\in C_0\). Then \(-K_T=p^*C_0-E\), and the ideal sequence at \(a\) gives

\[
0\longrightarrow\mathcal O_S(C_0)\otimes I_a
\longrightarrow\mathcal O_S(C_0)
\longrightarrow\mathbf C_a
\longrightarrow0.
\tag{15}
\]

The map \((f_S)_*\mathcal O_S(C_0)\to\mathbf C_{f_S(a)}\) is zero: near the multiple fiber, its generator is the canonical section vanishing on \(C_0\). Since \(p_*\mathcal O_T(-E)=I_a\) and \(R^1p_*\mathcal O_T(-E)=0\), the long exact sequence injects a skyscraper sheaf into \(R^1f_*K_T^{-1}\). Thus relative duality determines its torsion-free quotient, not the original sheaf. The affected fiber on \(T\) is not an ordinary smooth fiber, so (8) and the preceding count are unaffected.

Likewise, a split normal eigenline decomposition at the reduced Kupka curve \(C_0\) in a multiple fiber does not assert \(s_\eta(f(C_0))=0\). The Leray fiber concerns the scheme-theoretic fiber \(rC_0\); restriction to its reduced support is a different operation. Moreover, \(N_{C_0/T}\) is nontrivial torsion of order \(r\), so its normal sequence is not the ordinary-fiber sequence (7). No zero is charged to the degree-one section solely from the split Kupka normal bundle.

When the Kupka curve is an ordinary smooth fiber, its strong/weak normal eigenline splitting does imply a zero via (8), provided the global immersion hypothesis holds. One zero of a quadratic section does not force the section to vanish. A returning branch yielding a second ordinary smooth fiber would supply a second zero; a third distinct ordinary smooth split fiber would be needed to force identically zero by this argument alone.

## Sharpness at the vector-bundle level

The global cohomological construction itself does not force the degree-two section to vanish. Let \(f:T\to\mathbf P^1\) be a rational elliptic surface whose singular fibers are irreducible nodal curves, and let \(Z\) be its finite critical locus. Such a surface is obtained from a general cubic pencil. Locally at a node, the morphism is \(xy\), so the image of \(df\) is the ideal \((x,y)\). Globally,

\[
0\longrightarrow\mathcal O_T(-F)
\longrightarrow T_T
\longrightarrow I_Z\otimes\mathcal O_T(2F)
\longrightarrow0.
\tag{16}
\]

The kernel is the stated line bundle by the determinant calculation away from the finite set \(Z\), and extends over \(Z\). Twist by \(\mathcal O_T(F)=K_T^{-1}\). Since \(H^2(T,\mathcal O_T)=0\), the resulting cohomology map

\[
H^1(T,T_T(F))
\longrightarrow H^1(T,I_Z\otimes\mathcal O_T(3F))
\tag{17}
\]

is surjective. The ideal sequence and \(H^1(Z,\mathcal O_Z)=0\) give a further surjection to \(H^1(T,\mathcal O_T(3F))\). Leray and \(R^1f_*\mathcal O_T\simeq\mathcal O_B(-1)\) identify the latter with

\[
H^1(T,\mathcal O_T(3F))
\simeq H^0(B,\mathcal O_B(2)),
\tag{18}
\]

because \(H^1(B,\mathcal O_B(3))=0\). This is exactly the map (4). Hence every quadratic section occurs from an abstract extension

\[
0\longrightarrow T_T\longrightarrow V\longrightarrow K_T\longrightarrow0,
\qquad \det V\simeq\mathcal O_T.
\tag{19}
\]

Thus the degree bound is sharp for determinant-trivial vector-bundle extensions of this form. This calculation does not realize \(V\) as the restriction of the tangent bundle of a Calabi–Yau threefold; it does not claim an ambient embedding, formal integrability, or compatibility with an actual foliation.

## Remaining geometric gap

For the existing strong-separatrix construction, \(T\) is a resolution of the normalization of an invariant divisor \(A\). The line bundle

\[
g^*\mathcal O_X(A)\simeq\mathcal O_T(K_T+\Gamma)
\tag{20}
\]

contains the conductor and resolution contribution \(\Gamma\). It is not the normal bundle of an immersive map \(T\to X\): the latter is \(K_T\), as in (2). A normalization map can have distinct immersive branches while its pulled-back divisor bundle contains a conductor term, so this distinction persists even without a differential-rank defect.

If \(dg\) loses rank on the vertical boundary, (2) need not be an exact sequence of vector bundles on all of \(T\). Over the good open set one can still form the fiberwise extension section, but extending it to \(B\) may introduce poles at the omitted boundary parameters. The current conductor and nef-restriction statements do not bound those pole orders. Consequently the degree-two or degree-one zero budget has not yet been established for an arbitrary strong-separatrix normalization resolution.

Even under global immersion and identically zero \(s_\eta\), higher transverse deformation obstructions remain. The [symplectic suspension construction](kupka-symplectic-suspension.md) already shows why normal splitting alone is insufficient. The next geometric input must either control differential degeneration and its boundary pole, or impose enough global holonomy or deformation structure to force both normal splitting and actual transverse deformations.
