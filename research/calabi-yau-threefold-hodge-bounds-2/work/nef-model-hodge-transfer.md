# The small ample model of a low-Chern minimum selector

Date: 2026-10-28. Status: new deduction from section atomicity, line-bundle descent, and the orbifold second-Chern comparison; the complete argument below awaits separate mathematical review. It removes divisorial corrections from the ample model in the high-volume residual class. It does not extend Kanazawa's Euler inequality to that singular model or prove an absolute Hodge bound.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be an integral nef-big divisor satisfying

$$
h^0(X,H-E)\le1
\quad\text{for every nonzero effective integral divisor }E.
\tag{1}
$$

Put $V=H^3$, $c=c_2(X)H$, and $r=h^0(X,H)=(2V+c)/12$, and suppose $r\ge3$. Let

$$
f:X\longrightarrow Y
\tag{2}
$$

be the birational ample contraction defined by the full section ring of $H$.

**Theorem.** The line bundle $H$ descends to an ample Cartier divisor $A$ on the canonical Gorenstein threefold $Y$, with $H=f^*A$. No prime divisor of $X$ is contracted to a point. If a prime divisor is contracted to a curve, then

$$
\boxed{7c\ge2V-24.}
\tag{3}
$$

Consequently, if $7c<2V-24$, the morphism $f$ is small, $Y$ has only isolated terminal Gorenstein singularities, and there are isomorphisms of pure Hodge structures

$$
\boxed{H^k(X,\mathbf Q)\simeq IH^k(Y,\mathbf Q)
\quad\text{for every }k.}
\tag{4}
$$

There is no exceptional-divisor count or genus correction in (4).

For the actual minimum selector in the nonfibred class, the inherited [Chern feedback](normal-selector-feedback.md#result) gives, outside its Hodge-sum-at-most-$42$ alternative,

$$
c<48V^{3/4}-36
\qquad(V\ge27^4).
\tag{5}
$$

Combining (3) and (5) shows that every divisorial ample contraction in this residual class has

$$
\boxed{V<168^4.}
\tag{6}
$$

Thus every remaining selector with $V\ge168^4$ has the exact small-model Hodge comparison (4), at arbitrary Picard number. The bounded-volume sector retains the inherited boundedness consequence. The small-model sector is not bounded by this note.

## Input

The full [entry](../ENTRY.md) was reread for this continuation beyond commit `7c2b350`. The actual minimum supplies (1), and the earlier positivity and Chern-feedback results retain their recorded evidence status.

For line-bundle descent, [Greb–Kebekus–Peternell–Taji, *Nonabelian Hodge theory for klt spaces and descent theorems for vector bundles*, Theorem 1.2](https://www.cambridge.org/core/journals/compositio-mathematica/article/nonabelian-hodge-theory-for-klt-spaces-and-descent-theorems-for-vector-bundles/0689BF6E56A1FC97A0113D4BC321EACB) says that a locally free sheaf numerically flat over a projective birational morphism to a klt space descends as a locally free sheaf. Only the rank-one case is used.

For orbifold positivity, [Iwai–Jinnouchi et al., *Semipositivity of the orbifold second Chern class in Fujiki's class*, arXiv:2607.18699v1, Theorem 1.1](https://arxiv.org/html/2607.18699v1#S1) gives

$$
\widehat c_2(Y)A\ge0
\tag{7}
$$

for the projective canonical $K$-trivial $Y$. This is the $\widehat c_1=0$ specialization of its stated orbifold Miyaoka inequality. The local second-Chern correction used below is derived by a general surface section, not inferred from an Euler inequality on a singular threefold.

The Hodge assertion (4) is the small-map case of the Hodge-compatible decomposition theorem; see [de Cataldo–Migliorini, *Hodge-theoretic aspects of the Decomposition Theorem*, §2.8 and §3.4](https://arxiv.org/abs/0710.2708).

## Descent and the section restriction

The basepoint-free theorem makes $H$ semiample. Its full ample contraction is birational and has connected fibres. As a contraction of the smooth $K$-trivial minimal model, $Y$ is canonical and Gorenstein with $K_Y\simeq\mathcal O_Y$, and $f$ is crepant. One can identify its dualizing sheaf using $f_*\omega_X=\omega_Y$ and rational singularities.

The class $H$ is numerically trivial on every contracted curve. Hence both $H$ and $H^{-1}$ are $f$-nef, so the descent theorem gives a line bundle $A$ with $H=f^*A$. A sufficiently divisible multiple of $A$ is the ample embedding bundle defining $Y$, and therefore $A$ is ample. Connectedness gives

$$
H^0(Y,A)=H^0(X,H).
\tag{8}
$$

Suppose first that a prime divisor $E$ maps to a point. Then $H|_E\simeq\mathcal O_E$, and $h^0(E,H|_E)=1$. The restriction sequence gives

$$
h^0(X,H-E)\ge r-1\ge2,
$$

contradicting (1). This excludes every such divisor without any smoothness or normality assumption on $E$.

Suppose next that $E$ maps to an integral curve $C\subset Y$. A section of $A$ vanishing on $C$ pulls back to a section vanishing along $E$. Thus

$$
\dim\ker\bigl[H^0(Y,A)\to H^0(C,A|_C)\bigr]\le1.
\tag{9}
$$

Write $d_C=A\cdot C>0$. Normalization of the integral curve gives

$$
h^0(C,A|_C)\le h^0(\widetilde C,\nu^*A)\le d_C+1.
$$

Here the last bound follows by imposing $d_C+1$ successive point conditions on a line bundle of degree $d_C$ on the smooth curve. Equations (8)–(9) imply

$$
\boxed{d_C\ge r-2.}
\tag{10}
$$

This uses the image curve itself. It does not replace a finite cover arising from an exceptional component's Stein factorization by that curve.

## The exact second-Chern correction

Let $C_\alpha$ be the one-dimensional components of $\operatorname{Sing}Y$. At a general point of $C_\alpha$, a transverse surface section has an ADE singularity $\mathbf C^2/G_\alpha$, where $G_\alpha\subset\operatorname{SL}_2(\mathbf C)$ is nontrivial. Let $n_\alpha$ be the number of exceptional curves in its minimal resolution, and put

$$
\lambda_\alpha=n_\alpha+1-\frac1{|G_\alpha|}.
\tag{11}
$$

The resolution fibre is a tree of $n_\alpha$ rational curves, with Euler characteristic $n_\alpha+1$. Its orbifold replacement has Euler contribution $1/|G_\alpha|$. In particular,

$$
\lambda_\alpha\ge\frac32.
\tag{12}
$$

The precise global comparison is

$$
\boxed{
c_2(X)H=\widehat c_2(Y)A+
\sum_\alpha\lambda_\alpha(A\cdot C_\alpha).
}
\tag{13}
$$

To prove it, choose a sufficiently divisible $q$ and a general surface $T\in|qA|$. It avoids the finite subset where the transverse singularity type changes and all isolated singular points. Its pullback $S=f^{-1}(T)\in|qH|$ is smooth by Bertini. The induced map $S\to T$ is the crepant minimal resolution of the resulting ADE surface singularities. There are $q(A\cdot C_\alpha)$ points of type $G_\alpha$.

Adjunction on $X$ gives

$$
e(S)=q c+q^3V.
\tag{14}
$$

On the orbifold surface $T$, the tangent-normal exact sequence and $K_Y=0$ give

$$
e_{\rm orb}(T)=q\widehat c_2(Y)A+q^3V.
\tag{15}
$$

Subtracting (15) from (14), and replacing each singular point by its ADE resolution tree, gives $q$ times (13). Isolated threefold singularities do not meet this general section. Monodromy may permute exceptional curves over $C_\alpha$, but does not change the transverse number $n_\alpha$ or this calculation.

A curve which is the image of an exceptional divisor is contained in $\operatorname{Sing}Y$: a crepant morphism to a smooth locus cannot have an exceptional divisor there. It is therefore one of the $C_\alpha$. Combining (7), (10), (12), and (13) gives

$$
c\ge\frac32d_C\ge\frac32(r-2)
=\frac{2V+c}{8}-3.
$$

Rearrangement proves (3). In fact (13) also bounds the total degree of the singular curve locus:

$$
\sum_\alpha A\cdot C_\alpha\le\frac{2c}{3}.
\tag{16}
$$

## The high-volume consequence

If a contracted divisor existed in the residual class of (5), (3) would imply

$$
2V-24\le7c<336V^{3/4}-252,
$$

and hence $V+114<168V^{3/4}$. This forces $V^{1/4}<168$, proving (6).

When no divisor is contracted, the exceptional locus of $f$ has dimension at most one and maps to finitely many points. Thus $f$ is small. Since $X$ is smooth and $f$ is crepant, every divisorial valuation exceptional over $Y$ has positive discrepancy: none is represented by a divisor on $X$. Hence $Y$ is terminal. Its canonical divisor is Cartier, as above.

The small-map identity $Rf_*\mathbf Q_X[3]=IC_Y$ proves (4), with its pure Hodge structures. Formula (13) becomes simply

$$
\boxed{c_2(X)H=\widehat c_2(Y)A.}
\tag{17}
$$

Neither assertion identifies ordinary cohomology of $Y$ with its intersection cohomology.

## The Euler inequality still needs an extension

[Kanazawa, *Chern bounds and tangent geometry of polarized Calabi–Yau threefolds*, arXiv:2609.17513v2, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5.SS2) proves $c_3(X)+6c_2(X)B\ge0$ for a very ample divisor $B$ on a smooth $K$-trivial threefold. Its proof uses nefness of the tautological class of the first jet bundle. The small-model reduction above does not supply that positivity on $X$.

Indeed, for a contracted smooth rational curve $R$, $H|_R$ is trivial, and restriction of first jets supplies a quotient

$$
J_X^1(kH)|_R\twoheadrightarrow J_R^1(\mathcal O_R)
\simeq\mathcal O_R\oplus\mathcal O_R(-2)
\tag{18}
$$

for every positive integer $k$. Thus $J_X^1(kH)$ is not nef. The same conclusion follows after normalization for a contracted rational curve with singular image. Increasing the multiple does not repair this contracted direction.

The useful reduction is therefore exact but limited: the source Hodge structures are those of the small ample model, with no divisor-supported correction, and their second-Chern pairing is (17). A bound for the relevant intersection Hodge numbers, or a singular jet inequality controlling their Euler characteristic, is still missing. Even an Euler inequality would initially control a Hodge-number difference and would need a separate Picard-number estimate to control the sum at arbitrary Picard rank.

The [controlled original pencil base](jet-pencil-hodge-trace.md) and [branch-degree budget](high-jet-extraction.md) remain available. This note does not assert that their bounds control every later resolution cover or the trace-surviving conductor. The task stopped at the recorded batch limit; no uniform conductor estimate or absolute Hodge bound is claimed.
