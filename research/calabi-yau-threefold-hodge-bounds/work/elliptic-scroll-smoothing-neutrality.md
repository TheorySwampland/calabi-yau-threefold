# Elliptic scroll smoothing neutrality

Research date: 2026-10-16. Status: new deformation-theoretic synthesis, pending independent mathematical review. The statement concerns every smoothing component, rather than only the smoothing constructed by deforming a resolution.

## Statement

Let $f:X\to Y$ be a projective crepant contraction from a smooth projective strict Calabi–Yau threefold, with exceptional divisor $E$, and suppose:

* $\operatorname{Sing}(Y)=C$ is a smooth elliptic curve;
* $Y$ has an ordinary double surface singularity transversely at every point of $C$;
* $f$ is its resolution, so $p=f|_E:E\to C$ is a smooth $\mathbf P^1$-bundle.

Then the Kuranishi space $\operatorname{Def}(Y)$ is smooth, irreducible, and has dimension $h^{2,1}(X)$. Every smoothing of $Y$ has smooth fibre deformation equivalent to $X$. In particular,

\[
\boxed{h^{1,1}(Z)=h^{1,1}(X),\qquad h^{2,1}(Z)=h^{2,1}(X).}
\tag{1}
\]

For a primitive type III contraction with normal exceptional conic bundle, this includes the elliptic case with no degenerate fibre. The absence of a degenerate conic means that the transverse quadratic form is nondegenerate everywhere. The relative analytic Morse lemma then gives exactly the ordinary double curve condition above. The classification of the exceptional conic bundle is [Gross, *Primitive Calabi–Yau Threefolds*, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9512002#page=5).

The proof below uses one known smoothing coming from deforming $X$, but does not assume that an arbitrary smoothing already lifts to $X$.

The contraction in the statement is primitive: every contracted curve is a ruling fibre, and these fibres span a single numerical ray because $C$ is connected.

## Tangent sheaf calculation

Write $\Theta_X=T_X$ and $\Theta_Y=T_Y$. Locally, $Y$ is the product of a disc with the surface $xy-z^2=0$, and $f$ is the blowup of its singular curve. Every local vector field on $Y$ preserves the intrinsic singular ideal and lifts to this blowup. Conversely, a vector field upstairs descends across the rational singularity. Thus

\[
f_*\Theta_X=\Theta_Y.
\tag{2}
\]

There is a natural identification

\[
R^1f_*\Theta_X\simeq R^1p_*K_E\simeq K_C.
\tag{3}
\]

Here is the formal-functions justification, including the line bundle twist. Let $\ell$ be a ruling fibre. The normal sequence of $\ell\subset E\subset X$ gives $N_{\ell/X}\simeq\mathcal O_\ell\oplus\mathcal O_\ell(-2)$, and then

\[
\Theta_X|_\ell\simeq
\mathcal O_\ell(2)\oplus\mathcal O_\ell\oplus\mathcal O_\ell(-2).
\]

Since $N_{E/X}\simeq K_E$ and $\mathcal O_E(-E)|_\ell\simeq\mathcal O_\ell(2)$, every positive infinitesimal layer

\[
\Theta_X|_E\otimes\mathcal O_E(-nE),\qquad n\ge1,
\]

has vanishing first higher direct image under $p$: its three summands on each fibre have degrees $2n+2$, $2n$, and $2n-2$. In the ordinary double curve model, $f^{-1}\mathcal I_C\cdot\mathcal O_X=\mathcal O_X(-E)$. Formal functions therefore identifies $R^1f_*\Theta_X$ with $R^1p_*(\Theta_X|_E)$, supported scheme-theoretically on $C$. The sequence

\[
0\longrightarrow T_E\longrightarrow\Theta_X|_E
\longrightarrow K_E\longrightarrow0
\]

and $R^1p_*T_E=0$ give the first isomorphism in (3). Relative duality gives the second:

\[
R^1p_*K_E
=K_C\otimes R^1p_*\omega_{E/C}
\simeq K_C\otimes(p_*\mathcal O_E)^\vee
\simeq K_C.
\]

The edge map in the Leray sequence is consequently

\[
H^1(X,\Theta_X)\longrightarrow H^0(C,K_C).
\tag{4}
\]

It is surjective. A nowhere-vanishing three-form identifies the normal quotient $\Theta_X\to K_E$ with restriction $\Omega_X^2\to\Omega_E^2$. The map (4) is therefore restriction $H^{2,1}(X)\to H^{2,1}(E)$, followed by the Leray isomorphism $H^1(E,K_E)\simeq H^0(C,K_C)$. To check surjectivity directly, let $i:E\hookrightarrow X$. The self-intersection formula gives

\[
i^*i_*\alpha=c_1(K_E)\smile\alpha
\qquad(\alpha\in H^{1,0}(E)).
\]

Since $K_E$ has degree $-2$ on a ruling fibre, cup product by $c_1(K_E)$ is an isomorphism $H^{1,0}(E)\to H^{2,1}(E)$. Thus restriction is surjective. This is the smooth scroll case of the Hodge restriction argument in [Gross, Proposition 1.2](https://arxiv.org/pdf/alg-geom/9512002#page=5).

The beginning of the Leray sequence, together with $h^0(K_C)=1$, now gives

\[
h^1(Y,\Theta_Y)=h^{2,1}(X)-1.
\tag{5}
\]

## Transverse deformation line

For an ordinary double curve in a Gorenstein threefold with trivial canonical bundle,

\[
\mathcal T_Y^1
:=\mathcal Ext^1_Y(\Omega_Y^1,\mathcal O_Y)
\simeq K_C^{\otimes2}.
\tag{6}
\]

The twist can be checked intrinsically. Set $V=\mathcal I_C/\mathcal I_C^2$, of rank three, and let $R\subset\operatorname{Sym}^2V$ be the line of quadratic relations in the normal cone. Nondegeneracy gives $(\det V)^2\simeq R^3$, while adjunction gives $\omega_Y|_C\simeq K_C\otimes\det V\otimes R^{-1}$. As $\omega_Y\simeq\mathcal O_Y$, these identities imply $R^{-1}\simeq K_C^2$. The hypersurface deformation module is $R^{-1}$, proving (6).

Because $C$ is elliptic, $h^0(\mathcal T_Y^1)=1$. The local-to-global deformation sequence and (5) imply

\[
\begin{aligned}
\dim T_0\operatorname{Def}(Y)
&=\dim\operatorname{Ext}^1_Y(\Omega_Y^1,\mathcal O_Y)\\
&\le h^1(Y,\Theta_Y)+h^0(C,\mathcal T_Y^1)\\
&=h^{2,1}(X).
\end{aligned}
\tag{7}
\]

## One smoothing determines every component

[Gross, Theorem 1.3 and its proof, pp. 6–7](https://arxiv.org/pdf/alg-geom/9512002#page=6), using Wilson’s Proposition 4.4, produces a deformation of $X$ whose induced contraction is an isomorphism on the general fibre when $E$ is a smooth elliptic scroll. Hence $Y$ has a smoothing with smooth fibre deformation equivalent to $X$.

The component of $\operatorname{Def}(Y)$ containing this smoothing has dimension at least $h^{2,1}(X)$. Indeed, near a smooth fibre its deformation theory is unobstructed, and openness of versality makes the semiuniversal deformation of $Y$ versal at nearby fibres. Its tangent dimension at the origin is bounded above by the same number by (7). Thus the local deformation ring has Krull dimension equal to embedding dimension, both equal to $h^{2,1}(X)$. It is regular. In particular, $\operatorname{Def}(Y)$ is smooth and has a single component.

The smooth-fibre locus in this sufficiently small irreducible base is a nonempty connected open subset. All of its fibres are deformation equivalent. One of them is deformation equivalent to $X$, so every smoothing fibre is as well. A named smooth fibre of an actual curve smoothing has the same deformation type as its nearby smooth fibres, giving (1).

This agrees with Gross’s description at the beginning of §3, p. 22, that contraction of an elliptic scroll does not enlarge the smooth deformation class. The tangent estimate above supplies the explicit all-component justification.

## Rational scroll corollary

Under the same ordinary double curve and smooth $\mathbf P^1$-bundle assumptions, replace the elliptic curve by $C\simeq\mathbf P^1$. Then $Y$ is not smoothable. This applies to a normal rational type III contraction with $E^3=8$, whose exceptional conic bundle has no degenerate fibre.

Indeed, the calculations (2), (3), and (6) do not require genus one. Now

\[
H^0(C,K_C)=H^0(\mathbf P^1,\mathcal O(-2))=0,
\qquad
H^0(C,\mathcal T_Y^1)=H^0(\mathbf P^1,\mathcal O(-4))=0.
\]

Leray and the local-to-global deformation sequence consequently identify

\[
H^1(Y,\Theta_Y)\xrightarrow{\sim}H^1(X,\Theta_X),
\qquad
H^1(Y,\Theta_Y)\xrightarrow{\sim}
T_0\operatorname{Def}(Y).
\tag{8}
\]

Blowing down deformations gives a morphism

\[
b:\operatorname{Def}(X)\longrightarrow\operatorname{Def}(Y).
\]

Its existence is the application of Kollár–Mori, Proposition 11.4, stated explicitly in [Gross, proof of Theorem 1.7, p. 13](https://arxiv.org/pdf/alg-geom/9512002#page=13). The differential of $b$ is the isomorphism obtained from (8): locally trivial infinitesimal deformations glue by vector fields, and lifting those vector fields through $f$ is exactly the first map in (8).

This proves that $b$ is an isomorphism of deformation germs; no separate finite-fibre theorem is needed. To see this directly, put $h=h^{2,1}(X)$. The source is smooth by unobstructedness, while the target has embedding dimension $h$. On completed local rings, the map has the form

\[
\mathbf C[[y_1,\ldots,y_h]]/I
\longrightarrow \mathbf C[[x_1,\ldots,x_h]]
\]

with invertible linear part. Its composition with the quotient map from the power series ring is an isomorphism by the formal inverse theorem. Hence $I=0$. Equivalently, embed the analytic target germ in $\mathbf C^h$ and apply the analytic inverse function theorem to the composite with $b$; its open image forces every defining equation of the target to vanish.

Finally, $H^1(E,N_{E/X})=H^1(E,K_E)=H^0(C,K_C)=0$, so stability of a compact submanifold makes $E$ deform in every sufficiently small deformation of $X$. The induced blowdown remains nontrivial. More concretely, extend an ample divisor $A$ on $Y$ and its pullback $L=f^*A$ in the family. For the deformed effective divisor $E_t$,

\[
L_t^2\cdot E_t=L^2\cdot E=0,
\]

so the induced morphism still contracts $E_t$ to dimension at most one. Its target cannot be smooth: a birational morphism between smooth Calabi–Yau threefolds is an isomorphism, as follows from the ramification divisor formula. Since every deformation of $Y$ comes from $b$, no smoothing exists.

This argument does not cover $E^3=7$, where a degenerate conic contributes additional local deformation data.

## Scope

An elliptic scroll transition can be absorbed into an equivalence relation permitting smooth deformation. Its gain in $h^{2,1}$ is zero, so it cannot be charged one unit in a strictly positive gain argument. Absorbing it into a birational saturation alone requires an additional argument: deformation equivalence is what has been proved.

The calculation does not prove nonnegative gain for arbitrary multiexceptional canonical contractions. A finite blowdown map $\operatorname{Def}(X)\to\operatorname{Def}(Y)$ only controls components containing its image; it does not, by itself, compare every smoothing component. Gross’s statement that a rational type III contraction is smoothable unless $E^3=7$ or $8$ does not itself prove nonsmoothability in those two exceptional cases. The corollary above settles the normal smooth-scroll case $E^3=8$ by an additional argument; the case $E^3=7$ remains outside this note.

Follow-up (2026-10-23). For the rational degree-eight corollary here, [primitive exposure invariance under relative flops](primitive-type-iii-cube-flop-invariance.md) and [persistence under small smooth deformation](rational-null-prime-deformation-persistence.md) show that the same primitive residual cannot enter the low-degree smoothing range through those operations in their proved scope. Relative flops retain the fixed full-ring target. The [residual numerical analysis](residual-ruled-divisor-numerical-obstruction.md) records the remaining numerical limitation. This statement concerns the rational residual, not the elliptic-scroll neutrality result, and does not exclude nonprimitive or simultaneous transitions or changes of target or polarization.
