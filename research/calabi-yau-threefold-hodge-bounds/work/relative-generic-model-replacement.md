# Relative replacement of the generic model

Research date: 2026-10-16. Status: new scoped deduction, pending independent mathematical review. This note supplies a relative construction needed when a smoothing fiber has a bounded polarized birational representative. It replaces that generic fiber without changing the birational class of the irreducible central fiber. The construction does not itself produce bounded polarized representatives from an arbitrary birationally bounded collection.

## Result

Let $f:\mathcal V\to C$ be a projective Gorenstein smoothing over a smooth algebraic curve, with $0\in C$, irreducible Gorenstein terminal central fiber $Y$, and smooth projective Calabi–Yau general fiber $Z$. Assume $K_Y\simeq\mathcal O_Y$ and $K_Z\simeq\mathcal O_Z$. Shrinking around zero is allowed.

Suppose that, over the generic point $\eta$, a birational model $Z'_\eta$ has a very ample Cartier divisor $H'_\eta$. Assume the strict-transform divisor $D_\eta$ on $Z_\eta$ is big and movable and satisfies

\[
R(Z_\eta,D_\eta)\simeq R(Z'_\eta,H'_\eta).
\tag{1}
\]

These hypotheses hold if $Z_\eta\dashrightarrow Z'_\eta$ is an isomorphism in codimension one, in particular a finite sequence of Calabi–Yau flops. They also hold for a composition of such flops with a crepant birational morphism to a normal canonical Calabi–Yau model, taking the pullback of $H'_\eta$ before the flops.

After any finite curve base change needed to define this generic data, there is a normal projective flat family

\[
f':\mathcal V'\longrightarrow C
\tag{2}
\]

such that

* its generic fiber is $Z'_\eta$;
* its central fiber $Y'$ is irreducible, reduced, normal, Gorenstein canonical, and birational to $Y$;
* $K_{\mathcal V'/C}\sim0$ and $(\mathcal V',Y')$ is plt;
* the integral divisor $H'_\eta$ extends as an integral Weil divisor on $\mathcal V'$.

In particular every original small-resolution predecessor $X\to Y$ remains birational to $Y'$. Jiao's theorem can be applied to (2) using the polarization on its generic fiber; no ample or nef specialization to $Y'$ is needed. The volume $(H'_\eta)^3$ is unchanged. The construction supplies no uniform total-space Cartier index and does not require one.

If $Z'_\eta$ is $\mathbf Q$-factorial and the original generic map is small, one may stop at a small modification of $\mathcal V$. For a more general canonical target, taking the final ample model gives (2); that last morphism may contract horizontal divisors, but cannot contract the unique central divisor.

## Relative canonical divisor

After shrinking, every fiber of the original smoothing is Gorenstein, and $\omega_{\mathcal V/C}$ is invertible. Its restriction to each fiber is trivial. The fibers have $h^0(\omega)=1$, so cohomology and base change give a line bundle $f_*\omega_{\mathcal V/C}$ on the curve. The evaluation map

\[
f^*f_*\omega_{\mathcal V/C}\longrightarrow\omega_{\mathcal V/C}
\tag{3}
\]

is an isomorphism on every fiber, hence an isomorphism by Nakayama. Therefore $K_{\mathcal V/C}\sim0$ relative to $C$, integrally. Trivializing the base line bundle and choosing a local curve parameter, one can use a rational top form whose canonical divisor on $\mathcal V$ is zero.

The total space is normal: flatness with Gorenstein fibers makes it Cohen–Macaulay, and it is regular in codimension one. For the latter assertion, a codimension-one point either lies on a smooth generic fiber or is the generic point of the reduced normal central fiber, where the morphism is smooth. Inversion of adjunction applied to the terminal, hence klt, fiber gives

\[
(\mathcal V,Y)\text{ plt}.
\tag{4}
\]

In particular $\mathcal V$ is klt. These assertions survive finite base change: the central fiber remains $Y$ over the complex residue field, and the same flat Gorenstein and inversion-of-adjunction argument applies anew. The relevant inversion-of-adjunction statement is [BCHM, Corollary 1.4.5](https://arxiv.org/pdf/math/0610203#page=11).

## Small factorialization and movable extension

Take a projective small $\mathbf Q$-factorialization

\[
q:\mathcal V_0\longrightarrow\mathcal V.
\tag{5}
\]

Its existence follows from [BCHM, Corollary 1.4.3, with the specified set of extracted divisors empty](https://arxiv.org/pdf/math/0610203#page=10). It is crepant. Its generic restriction is an isomorphism because a projective small birational morphism onto the smooth, and hence $\mathbf Q$-factorial, generic fiber is an isomorphism. The pullback of the central fiber is its strict transform $Y_0$: there is no exceptional divisor in (5). Thus $Y_0$ is Cartier, irreducible, and has multiplicity one.

Choose a general effective member of $H'_\eta$, take its transform on $Z_\eta$, and close it in $\mathcal V_0$. Denote the resulting effective integral Weil divisor by $D$. It has no central component. It is $\mathbf Q$-Cartier by factorialization, so choose a positive integer $m$ with $mD$ Cartier.

The divisor $D$ is movable over the curve. Both parts of this claim matter:

* A horizontal prime cannot be a fixed component: generic movability supplies a generic section avoiding it, and clearing powers of a curve parameter extends that section near zero. This can add central vanishing but cannot create a horizontal fixed component.
* The only vertical prime after shrinking is $Y_0$. The canonical section of the effective divisor $mD$ does not vanish along $Y_0$, so $Y_0$ is not a fixed component.

After choosing a sufficiently divisible multiple for generic movability, these two observations exclude every fixed prime divisor. In particular the assertion does not follow from a single section alone. Moreover $D$ is big over the curve because its generic restriction is big.

The section-ring identity (1) is immediate for small generic maps: normality identifies sections by their orders along the same prime divisors. For a crepant birational morphism followed or preceded by flops, pullback preserves the ample section ring by the projection formula and connected fibers, and the same small-map argument handles the flops.

## Terminating divisor MMP

Choose a sufficiently small positive rational $\epsilon$ so that

\[
(\mathcal V_0,\epsilon D)\text{ is klt},
\qquad
(\mathcal V_0,Y_0+\epsilon D)\text{ is plt}.
\tag{6}
\]

This is possible on a fixed log resolution, since (4) holds and $D$ does not contain $Y_0$. Run the $(K_{\mathcal V_0}+\epsilon D)$-MMP over $C$ with scaling of an effective sufficiently ample rational divisor. The boundary $\epsilon D$ is relatively big and

\[
K_{\mathcal V_0}+\epsilon D\sim_{\mathbf Q,C}\epsilon D
\tag{7}
\]

is relatively big. [BCHM, Corollary 1.4.2](https://arxiv.org/pdf/math/0610203#page=10) gives termination of this MMP with scaling. This is a big-boundary application; no assertion about arbitrary fourfold flip termination is needed.

Every step is small. Indeed, if a $D$-negative divisorial contraction had exceptional divisor $E$, its contracted curves would cover $E$. An effective representative of a multiple of $D$ which did not contain $E$ would have nonnegative degree on a general such curve, contradicting negativity. Thus $E$ would be a fixed component of the relative system, contrary to movability. Small modifications identify the prime divisors and their section rings, so divisorial movability persists and the argument applies at every later step. The same fact is explicitly recorded in [Liu–Xie, *Relative Nakayama–Zariski decomposition and minimal models of generalized pairs*, Lemma 2.9](https://arxiv.org/pdf/2207.09576#page=8).

Write $\mathcal V_m$ for the final good minimal model, and $D_m,Y_m$ for the transformed divisors. The map from $\mathcal V_0$ to $\mathcal V_m$ is small. In particular, the canonical divisor defined by the chosen top form is still zero, and the divisor of the base parameter is still exactly $Y_m$, with coefficient one.

These observations give more than numerical crepancy. On a common resolution, the pullbacks of the canonical divisors agree, as do the pullbacks of $Y_0$ and $Y_m$, since both are the divisor of the same parameter. Therefore the pairs $(\mathcal V_0,Y_0)$ and $(\mathcal V_m,Y_m)$ are crepant birational, and

\[
(\mathcal V_m,Y_m)\text{ is plt},\qquad
K_{\mathcal V_m/C}\sim0.
\tag{8}
\]

The divisor $D_m$ is nef and big over $C$. Relative basepoint-freeness makes a sufficiently divisible multiple semiample: apply the theorem to a Cartier multiple of $D_m$ on the klt pair $(\mathcal V_m,\epsilon D_m)$, for which the requisite difference is a positive multiple of the nef and big divisor $D_m$.

## Generic ample model

Form the relative ample model

\[
g:\mathcal V_m\longrightarrow
\mathcal V'=\operatorname{Proj}_C R(\mathcal V_m/C,D_m).
\tag{9}
\]

Finite generation is also supplied by [BCHM, Theorem 1.2](https://arxiv.org/pdf/math/0610203#page=5). The morphism is birational because the divisor is relatively big. On the generic fiber, (1) gives

\[
\mathcal V'_\eta
=\operatorname{Proj}R(Z_\eta,D_\eta)
=\operatorname{Proj}R(Z'_\eta,H'_\eta)
\simeq Z'_\eta.
\tag{10}
\]

When the generic birational map is small and $Z'_\eta$ is $\mathbf Q$-factorial, the generic morphism $\mathcal V_{m,\eta}\to Z'_\eta$ is small and therefore an isomorphism. In that case the minimal model already has the required generic fiber, and (9) is optional. Including (9) also covers a polarized canonical target which is not $\mathbf Q$-factorial or is reached by a crepant divisorial contraction.

Crucially, (9) cannot contract $Y_m$. The normal integral target $\mathcal V'$ dominates the smooth curve and is projective over it. Thus it is flat over the curve, and its central fiber has a codimension-one component. Every such component has a strict-transform divisor in $\mathcal V_m$, and the only vertical divisor there is $Y_m$. If $Y_m$ were contracted, no such component could exist. Hence $g$ is birational on $Y_m$, and the central fiber of $\mathcal V'$ has exactly one prime component, with multiplicity one.

The target of (9) is klt, being the log canonical model of the klt big pair used above. Its canonical divisor defined by the same rational top form is zero: every prime divisor on the target has a strict transform on $\mathcal V_m$. Hence its canonical divisor is Cartier and it is Gorenstein. Also

\[
g^*Y'=Y_m,\qquad
K_{\mathcal V_m}=g^*K_{\mathcal V'},
\tag{11}
\]

because the only potential vertical exceptional divisor was excluded. It follows that $(\mathcal V',Y')$ is crepant to the plt pair in (8), and is itself plt.

## Scheme structure of the central fiber

The preceding argument keeps track of the scheme fiber, not only its cycle. Normal integral $\mathcal V'$ is flat over the smooth curve: its local rings are torsion-free over the corresponding discrete valuation ring. Its fiber is the Cartier divisor cut out by the curve parameter. The klt total space is Cohen–Macaulay, so this Cartier fiber is Cohen–Macaulay and has no embedded components. Its unique generic multiplicity is one, so it is reduced.

Normality of the coefficient-one divisor of a plt pair gives normality of $Y'$. Adjunction gives klt singularities on $Y'$ and

\[
\omega_{Y'}\simeq
\bigl(\omega_{\mathcal V'/C}\otimes\mathcal O_{\mathcal V'}(Y')\bigr)|_{Y'}
\simeq\mathcal O_{Y'}.
\tag{12}
\]

Here both the total canonical divisor and the fiber divisor are Cartier. Thus $Y'$ is Gorenstein and klt. Its discrepancies are integers, so it is canonical. Terminality of $Y'$ is not needed and is not asserted.

The restriction of the birational maps to the generic point of the central divisor shows $Y'\dashrightarrow Y$ is birational. Therefore an original small resolution $X\to Y$ is birational to $Y'$ as claimed.

Push the original integral divisor $D$ to $\mathcal V'$. Its generic restriction is the chosen divisor $H'_\eta$, so it is the divisor required by Jiao's theorem. The integers used to make $D$ Cartier or semiample affect the construction of (9), but do not replace this generic divisor by an unbounded multiple. The original generic polarization volume is retained.

## From one smooth fiber to the generic fiber

Here is a sufficient bridge when the bounded representative is initially given on only one smooth fiber. Suppose $s\ne0$, $Z_s$ is a smooth fiber of the original smoothing, and $Z'_s$ is a smooth projective Calabi–Yau threefold birational to it, with a very ample divisor $H'_s$. Suppose a finite chain of smooth projective Calabi–Yau flops realizes this birational map.

The full-Kuranishi flop transport recorded in [birational-deformation-transport.md](birational-deformation-transport.md) extends this finite chain over a neighborhood of $s$. The target line bundle extends because $H^2(Z'_s,\mathcal O)=0$, and remains very ample after shrinking. Its cube, Chern pairing, and Hilbert polynomial are constant in the resulting smooth family.

To obtain generic algebraic data, parametrize the target embeddings with this fixed Hilbert polynomial and the birational graphs in the product of the original family with that projective space. After flat stratification of the graphs and restriction to the stratum of small birational maps, this is a finite-type algebraic parameter space. The extended analytic flop family gives a component whose image contains an analytic open subset of the algebraic base curve. Its algebraic closure therefore dominates the curve.

A closed point of its generic fiber has residue field finite over the function field of the curve. Normalizing the curve in this extension produces the generic small birational map

\[
Z_\eta\dashrightarrow Z'_\eta
\tag{13}
\]

and its very ample divisor with

\[
(H'_\eta)^3=(H'_s)^3.
\tag{14}
\]

The relative construction above now applies. In particular, a finite list of polarization volumes on the chosen smooth representatives remains a finite list after passage to the generic point.

This bridge uses the stated smooth flop deformation theorem. It does not assert the same extension for an arbitrary singular birational representative without a corresponding deformation theorem. Nor does it identify birational varieties with the same smooth deformation class.

## Scope for backward iteration

The construction separates two inputs. The relative MMP transfers an already available bounded polarized generic birational model to a new central fiber birational to the old one. The smooth-fiber bridge supplies that generic model when a bounded polarized smooth representative is known at one smooth fiber and a finite flop chain is available.

The separate step from an arbitrary birationally bounded collection, represented by possibly nonminimal varieties, to bounded polarized Calabi–Yau representatives is not proved here. Neither is a uniform statement about an entire deformation class inferred merely from one local construction. Subject to supplying those additional inputs where needed, the present lemma removes the central ampleness-transport obstruction: Jiao is applied to the new generic polarized model, while all original predecessors remain birational to its canonical central fiber.
