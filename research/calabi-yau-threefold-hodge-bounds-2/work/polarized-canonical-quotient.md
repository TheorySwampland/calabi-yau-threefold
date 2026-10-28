# Finite realization on the original polarized model

Date: 2026-10-28. Starting state: `876fc24`. Status: new finite realization preserving the original minimum polarization, with proof below and pending separate mathematical review. The inherited full-ring model and minimum-selector statements retain their recorded evidence status. No independent audit of them or of the supplied papers is asserted.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and $H$ an actual integral nef-big minimum movable-volume selector in the stated nonfibred smooth flop class. Retain the original jet-adjoint construction

$$
U=H^0(X,H\otimes I_Q^m)\subseteq A\subseteq H^0(X,H),
\qquad R=\mathbf C(a/a_0:a\in A)\subseteq F=\mathbf C(X).
\tag{1}
$$

Assume the image is three-dimensional, $F/R$ is Galois of degree $d$, and the source volume form descends to $R$. The latter hypothesis is supplied by the positive-geometric-genus canonical-image case in [the canonical-core argument](low-degree-canonical-core.md), as used in [the preceding field-descent note](canonical-field-descent.md#what-canonical-form-descent-supplies). In particular the result applies to the quadratic and Galois cubic cases in that sector. It does not apply to a non-Galois cubic extension merely because its degree is three.

Use the inherited actual full-ring contraction

$$
f:X\longrightarrow Y=\operatorname{Proj}R(X,H),
\qquad H\simeq f^*L,
\tag{2}
$$

where $L$ is the actual ample **Cartier** line bundle of the minimum-selector model. This Cartier assertion is an inherited hypothesis, not an inference from semiampleness alone. The inherited model theorem also gives that $f$ is crepant, $Y$ is Gorenstein canonical, and, since $h^0(H)\ge3$ here, every fiber of $f$ has dimension at most one.

**Theorem.** The deck group $G=\operatorname{Gal}(F/R)$ acts regularly on this original $Y$, and there is a diagram of actual projective morphisms

$$
X\xrightarrow{f}Y\xrightarrow{q}Z=Y/G,
\tag{3}
$$

with $q$ finite of degree $d$ and $\mathbf C(Z)=R$. Moreover:

* $q$ is quasi-étale, $Z$ is Gorenstein canonical, $K_Z\sim0$, and $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$.
* A source prime $E\subset X$ is contracted by $qf$ exactly when $H^2E=0$. Such a prime maps to a curve, never a point. All fibers of $qf$ have dimension at most one.
* There is an effective integral ample rational Cartier Weil divisor $B$ on $Z$ with

$$
\boxed{q^*B=\operatorname{div}_Y(a_0),\qquad
\mathcal O_Y(q^*B)\simeq L,\qquad dB\text{ Cartier},\qquad B^3=H^3/d.}
\tag{4}
$$

* The only obstruction to $B$ being Cartier is the stabilizer character on the fiber of $L$. Its support is contained in the image of the common base locus of $A$. In cyclic prime degree two or three, the local index is respectively either $1$ or $d$.

There are only finitely many possible deck subgroups and descended polarization classes for this fixed $(X,H)$, independently of the later choice of very general jet points. The full jet space in (1) descends exactly, as explained below. This finite uniformity is available for applying point-positivity arguments simultaneously to the possible quotient models.

**Scope without canonical-form descent.** The original-$H$ finite realization, the description of contracted source primes, finiteness of $\Gamma$ and of the quotient polarization options, the Weil divisor and index statements (4), and the exact jet descent (8) hold for every Galois extension in (1), without assuming that $\Omega_X$ descends. The divisor proof already retains the ramification indices $e_i$, so these conclusions allow divisorial branch. Canonical-form descent is used only for the additional assertions that $q$ is quasi-étale and that $Z$ is Gorenstein canonical with $K_Z\sim0$; the displayed $H^1$ and $H^2$ vanishing also holds without it. These form-independent conclusions are the finite-realization inputs to [the Galois jet-packing production theorem](canonical-image-finite-production.md).

## Provenance and the preserved polarization

The [minimum ample-model theorem](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-cdv-ample-model.md#result) records (2) with $L$ Cartier, crepancy, and the one-dimensional-fiber conclusion. In fact it proves that $Y$ is compound Du Val. Those results are adopted under their stated minimum-selector hypotheses.

The old [finite birational quotient regularization theorem](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md) already realizes an arbitrary finite birational group on a terminal model after replacing the polarization by an averaged very ample divisor and using directed flops. That existence theorem is not new here. The new feature is that the actual field (1) forces preservation of the **original** $H$, so no replacement polarization or directed program is needed. This retains the quotient volume $H^3/d$, identifies every source prime lost by the original contraction, and fixes the finite set of possible quotient polarizations before the jet points are chosen. The resulting $Y$ may have divisorial crepant contractions from $X$ and is not asserted terminal.

## The section ratios force divisor invariance

Every birational self-map of a smooth projective Calabi–Yau threefold is an isomorphism in codimension one, by the minimal-model fact used in the inherited regularization theorem. Thus every $g\in G$ permutes source prime divisors and has a functorial strict-transform pullback on divisors.

Put $D_a=\operatorname{div}_X(a)$ and $D_0=D_{a_0}$. Since $a/a_0\in R$, every $g\in G$ fixes this rational function. Therefore

$$
g^*D_a-D_a=g^*D_0-D_0=:\Delta_g
\quad\text{for all nonzero }a\in A.
\tag{5}
$$

Section atomicity implies that $A$ has no fixed prime divisor: it contains the at-least-two-dimensional space $U$, and a fixed prime would contradict the inherited bound $h^0(H-E)\le1$. The componentwise minimum of the effective divisors $D_a$ is consequently zero. The same is true after applying $g$, since $g$ permutes primes. Taking componentwise minima in (5) gives $\Delta_g=0$. Hence

$$
\boxed{g^*D_a=D_a\quad\text{for every }g\in G\text{ and }a\in A.}
\tag{6}
$$

In particular $H\simeq\mathcal O_X(D_0)$ is linearly invariant. This is stronger than numerical invariance.

Write the full graded section ring using the actual divisor $D_0$:

$$
R(X,H)_n=\{u\in F:\operatorname{div}(u)+nD_0\ge0\}\cup\{0\}.
$$

Equation (6) gives a genuine degree-preserving $G$-action on this entire ring. It induces a regular faithful action on $Y$, and $f\circ g=g_Y\circ f$ as rational maps. Faithfulness follows on the function field. The invariant-ring quotient gives the finite projective map $q$ in (3). This argument does not claim that the action lifts regularly to the original smooth $X$; that can fail across the $H$-trivial contractions. If $H$ is ample, however, $f$ is an isomorphism and the deck action is regular on $X$ at arbitrary Picard rank.

The chosen invariant divisor also supplies a linearization of $L$ for which $a_0$, and therefore every section in $A$, is literally invariant. No projective-character ambiguity is retained in this chosen linearization.

## The source divisor and canonical form

Since $L$ is ample, a source prime $E$ dominates a divisor on $Y$ exactly when $H^2E>0$. Otherwise it is $f$-exceptional. The inherited fiber bound excludes a point image for such an $E$, so its image is a curve. Finiteness of $q$ preserves these image dimensions. It also preserves the bound on fiber dimension, proving the source-prime assertions.

The finite normal cover $Y\to Z$ is the normalization of $Z$ in $F$. Every prime of $Y$ is represented by its strict transform on $X$. Thus this normalization introduces no prime exceptional over $X$. The only source primes omitted from $Y$ are exactly the $H$-null primes just described.

The descended source volume form is $G$-invariant. Crepancy gives a generator of the trivial canonical sheaf of $Y$. At the generic point of a prime divisor on $Y$, the variety is smooth. A nontrivial divisorial inertia element would act nontrivially on the normal line while fixing the divisor tangent directions, and hence could not preserve this canonical generator. Therefore $q$ is quasi-étale.

The invariant rational three-form on $Z$ has divisor zero, so $K_Z$ is Cartier and linearly trivial. The finite quasi-étale discrepancy formula gives that $Z$ is klt, because $Y$ is canonical and hence klt. Cartier $K_Z$ makes these discrepancies integral, so $Z$ is canonical. Finally, $Y$ has rational singularities and is birational to strict $X$, giving $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$. The invariant direct summand under the finite quotient gives the same vanishing on $Z$.

No compound Du Val or smooth-crepant-resolution assertion is made for $Z$. New crepant valuations of a quotient can arise over its smaller fixed strata even though the original $Y$ is compound Du Val.

## The descended Weil polarization and its index

Regard $A$ as a section subspace of $L$ on $Y$ and write $D_{0,Y}=\operatorname{div}_Y(a_0)$. The finite-model valuation argument of [the preceding descent note](canonical-field-descent.md#an-actual-finite-model-forces-divisor-descent) applies to the finite morphism $q$, whose source polarization is Cartier. Explicitly, if $P\subset Z$ is a prime and $E_i\subset Y$ lie over it with ramification indices $e_i$, the absence of a fixed prime gives

$$
0=\operatorname{mult}_{E_i}D_{0,Y}
+e_i\min_{a\in A}\operatorname{ord}_P(a/a_0).
$$

The common integer $-\min_a\operatorname{ord}_P(a/a_0)$ defines the coefficient of $P$ in an effective integral divisor $B$, and $q^*B=D_{0,Y}$. In the present quasi-étale case every $e_i=1$.

A rational local equation for the Cartier divisor $q^*B$ near a finite fiber has norm with divisor $dB$. Thus $dB$ is Cartier. Its pullback is $dL$, which is ample, so $dB$ is ample by finite descent. Projection gives $dB^3=L^3=H^3$, proving (4).

For a point $y\in Y$, let $G_y$ be its stabilizer and let

$$
\chi_y:G_y\longrightarrow\mathbf C^*
$$

be its action on the fiber $L_y$ in the linearization fixed above. The finite-group line-bundle descent criterion says that $B$ is Cartier near $q(y)$ exactly when $\chi_y$ is trivial. One direction follows by pulling back a local generator. For the other, a compatible nonzero fiber vector can be extended on the finite semilocal preimage and averaged over $G$; after shrinking it gives a nonvanishing invariant section, hence a downstairs trivialization. Applying this to tensor powers shows that the local Cartier index equals the order of $\chi_y$.

If some $a\in A$ is nonzero at $y$, its invariance forces $\chi_y$ to be trivial. Consequently

$$
\boxed{\operatorname{NonCartier}(B)
\subseteq q\bigl(\operatorname{Bs}_Y A\bigr)
\subseteq q\bigl(\operatorname{Bs}_Y U\bigr).}
\tag{7}
$$

Atomicity removes fixed prime divisors, but it does not remove these smaller common base strata. Thus (7) alone does not prove that $B$ is Cartier. In particular, when $d=2$ or $3$ and $G$ is cyclic, the nontrivial possible local character gives precisely index $d$.

## A fixed finite group before choosing the jets

For the fixed polarized model $(Y,L)$, the group

$$
\Gamma=\operatorname{Aut}(Y,L)
$$

is finite. To see this, choose a sufficiently high very ample power of $L$. Its polarized automorphism group is a linear algebraic subgroup of the projective linear stabilizer of the embedded $Y$. A positive-dimensional connected linear group contains a nontrivially acting additive or multiplicative one-parameter subgroup, whose rational orbits would make $Y$ uniruled. But $Y$ is birational to the smooth variety $X$ with a nonzero canonical form, so it is not uniruled. The polarized group therefore has dimension zero and is finite.

Every possible deck group produced by (1) is a subgroup of this single $\Gamma$. In addition, for a fixed subgroup $G$, the linearisations of $L$, when they exist, form a torsor under the finite character group $\operatorname{Hom}(G,\mathbf C^*)$. Hence only finitely many classes of descended sheaves $\mathcal O_Z(B)$ can occur. Changing the invariant section within one linearization only changes $B$ by a principal divisor.

Thus the possible quotient fields, quotient varieties, and descended polarization classes form a fixed finite collection before the points $Q$ are chosen. Any very-general point condition on this collection can be imposed simultaneously by pulling back its exceptional sets. There is no dependence gap from first choosing points and subsequently discovering their deck group.

## Exact descent of the full jet space

Choose the marked points in the isomorphism locus of $f$, with images in the smooth free-action locus of $\Gamma$, and with pairwise disjoint $\Gamma$-orbits. These are permissible open conditions on the very-general tuple. For the actual subgroup $G$, put $p_i=qf(q_i)$. The points $p_i$ are distinct and smooth, $B$ is Cartier near them, and $qf$ is étale near every $q_i$.

Every element of $U$ is invariant in the fixed linearization because $U\subseteq A$. Vanishing of order at least $m$ at $q_i$ is therefore equivalent to vanishing of that order at $p_i$ for the descended section. Conversely, a downstairs section with these jets pulls back to a global $H$-section vanishing at all $q_i$, and hence belongs to the **full** space $U$. Consequently

$$
\boxed{U=q^*H^0\left(Z,\mathcal O_Z(B)\otimes I_{\{p_1,\ldots,p_N\}}^m\right),}
\tag{8}
$$

where pullback includes the identification through $f$, and $\mathcal O_Z(B)$ is understood as a rank-one reflexive sheaf. The ideal modifies it only at the indicated Cartier smooth points. The downstairs series has no fixed prime, since its pullback would give one in $U$. Its pullback vanishes to order at least $m$ along every marked free $G$-orbit, not only at the initially selected representatives.

The marked jets thus descend without a Cartier-index loss at their support, even when $B$ is not Cartier elsewhere. They do not, by themselves, trivialize the stabilizer characters at the residual common base locus (7). Packing or positivity inequalities using (8) are a separate next step, rather than part of the finite-realization proof here.

## What has and has not descended

The quadratic and Galois cubic positive-geometric-genus cases now have an actual finite $K$-trivial model preserving the original polarization at arbitrary Picard rank. The source map to that quotient is a morphism, with all contracted source primes precisely identified. The field extension has not been replaced by a different quotient or a chosen projection.

The conclusion is not a regular action on every smooth model, a Cartier polarization on every quotient, or existence of a projective smooth crepant resolution of $Z$. If such a resolution exists and $B$ is Cartier, its pullback has integral nef-big volume $H^3/d$ on the new field. If the local index is $d$, the universally available Cartier divisor $dB$ instead has volume $d^2H^3$. No integral-volume decrease or Hodge bound follows solely from that index-qualified statement. The useful additional production datum is the finite simultaneous choice and exact descended jet space (8).
