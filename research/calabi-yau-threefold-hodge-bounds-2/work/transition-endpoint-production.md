# One canonical degeneration to a primitive endpoint

Date: 2026-10-28. Status: an extension of the uniform source comparison to canonical degenerations, combined with an actual primitive-endpoint construction; pending separate mathematical review. The endpoint is produced, but its volume is not proved uniformly bounded.

Every smooth strict projective Calabi–Yau threefold has a smooth birationally primitive endpoint $W$ for which

$$
\boxed{\mu(X)\le C_3\mu(W),}
\tag{1}
$$

with the same universal constant $C_3=m_3^3$ as in [integral-Weil movable extraction](transition-denominator-repair.md). The constant is applied once. There is no power depending on the number of contractions used to produce $W$.

Two inputs give this statement. Gross's construction, with the now-available fourfold MMP operations, produces one projective analytic canonical degeneration whose central fibre is birational to $X$ and whose smooth general fibre is birationally primitive. An algebraic curve representative retains the endpoint's smooth deformation type and hence its minimum volume. The comparison theorem below applies to that canonical central fibre. It requires neither isolated singularities nor a smooth total space. This is not compression to an arbitrarily prescribed endpoint after a sequence of special deformation choices.

## Comparison for a canonical degeneration

**Theorem.** Let $\pi:\mathcal Y\to(C,0)$ be a flat projective family over a smooth complex curve germ. Assume that

* $Y=\mathcal Y_0$ is normal, irreducible, Gorenstein and canonical, with $K_Y\sim0$;
* $Y$ is birational to a smooth strict projective Calabi–Yau threefold $X$;
* the general fibre $W$ is a smooth strict projective Calabi–Yau threefold.

Then

$$
\boxed{\mu(X)\le C_3\mu(W).}
\tag{2}
$$

More generally, if an integral nef-big line bundle on a smooth projective flop model of the general fibre has cube $v$, then $\mu(X)\le C_3v$. Here $\mu$ is the minimum positive integral movable volume evaluated on smooth nef models. No equality of central and general Picard ranks is assumed.

### The total space and the central pair

After shrinking the curve germ, the family is Gorenstein: the central fibre is Gorenstein, the base is smooth, and the other fibres are smooth. Its total space is normal. One can check this by Serre's criterion: flatness with Cohen–Macaulay fibres gives the required depth, while regularity in codimension one follows from the smooth general fibre and the generic smooth point of the normal central fibre.

Canonical singularities are rational. Since $Y$ is birational to the strict Calabi–Yau $X$, it has $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$. These vanishings persist after shrinking. The relative canonical pushforward is a line bundle, and its evaluation is an isomorphism on the central fibre because $\omega_Y\simeq\mathcal O_Y$. Properness and openness make it an isomorphism near that fibre. Trivializing the line bundle on the base gives

$$
K_{\mathcal Y/C}\sim0.
\tag{3}
$$

The central fibre is the principal Cartier divisor $Y=\operatorname{div}(t)$. Inversion of adjunction gives that $(\mathcal Y,Y)$ is plt, since $Y$ is klt; see [Kollár–Mori, *Birational Geometry of Algebraic Varieties*, Theorem 5.50](https://doi.org/10.1017/CBO9780511662560.007). This also proves that the total space is terminal near $Y$. Indeed, for an exceptional divisorial valuation centred in $Y$,

$$
A(E,\mathcal Y)=A(E,\mathcal Y,Y)+\operatorname{ord}_E(t)>1.
\tag{4}
$$

Valuations with horizontal centre are checked on the smooth general fibres. This terminal-total-space fact is also used explicitly in [Gross, *Primitive Calabi–Yau threefolds*, proof of Theorem 3.4, printed p. 24](https://arxiv.org/pdf/alg-geom/9512002).

The argument survives a finite base change: the central fibre remains the same reduced normal Gorenstein fibre, and the preceding flatness, adjunction and terminality argument can be applied again. No smooth-total replacement is being asserted.

### Extend a generic divisor as a Weil divisor

Choose the desired nef-big line bundle on a smooth flop model of the general fibre and transfer it to a movable-big integral divisor on $W$. It can be defined over a finite extension of the generic field and spread over the punctured curve after a finite base change. Equivalently, the relative Picard classes are locally constant in the smooth strict Calabi–Yau family. A relative ample class fixes a negative-definite primitive degree-two lattice, so its integral monodromy has finite image; a further finite base change suffices for the chosen class. The existing deformation invariance of the nef-model numerical spectrum permits choosing a general representative when the given smooth fibre was special.

Take the actual Weil closure of this generic divisor on $\mathcal Y$, and take a projective small $\mathbf Q$-factorialization

$$
q:\mathcal T\longrightarrow\mathcal Y.
$$

Such a model exists for the terminal total space by the klt $\mathbf Q$-factorialization theorem. Its generic fibre is unchanged, since a projective small modification of a smooth factorial target is an isomorphism. The strict transform $\mathcal D$ of the Weil closure is an integral Weil $\mathbf Q$-Cartier divisor on $\mathcal T$.

This replaces the isolated-singularity Picard-specialization argument used in the earlier small-transition note. A generic line bundle need not extend as a Cartier line bundle to the original central fibre. Only its integral Weil closure on a $\mathbf Q$-factorial total model is needed.

### A relative nef model preserves the canonical central fibre

Represent $\mathcal D$ relatively by an effective rational divisor $B$ with no vertical component. Relative bigness supplies an effective multiple; any central-fibre component can be removed because the fibre is principal. Choose a positive rational $\epsilon$ small enough that $(\mathcal T,\epsilon B)$ is klt, and run its terminating relative big-boundary MMP with scaling.

The operations required here are the usual klt minimal-model and $\mathbf Q$-factorialization results; see [BCHM, Theorem 1.2 and Corollaries 1.4.2–1.4.3](https://arxiv.org/pdf/math/0610203). They are also within the accepted minimal-model input used elsewhere in the unit.

Every step is small. A horizontal exceptional divisor of a negative contraction would be a fixed divisor of the generic movable class. A vertical exceptional divisor would be a fibre component, but the sole central component is absent from $\operatorname{Supp}(B)$, whereas a negative exceptional divisor must lie in that support. The argument remains valid after each small step. The divisor is relatively big and pseudo-effective, so no Mori-fibre-space output occurs.

Thus the MMP consists of $K$-crepant flops and ends in a $\mathbf Q$-factorial terminal total space $\mathcal T'$ where the integral Weil transform $\mathcal D'$ is relatively nef. Since the central fibre is always the divisor of the same parameter, all these maps are crepant for the pair consisting of total space and central fibre. The pair stays plt.

Write $Z=\mathcal T'_0$. No total-space prime divisor is extracted or removed, so the divisor of the parameter still has exactly one component with multiplicity one. Cohen–Macaulayness rules out embedded components. Plt adjunction gives normality, and the total space remains Gorenstein with trivial relative canonical class. Consequently $Z$ is a normal Gorenstein canonical threefold with $K_Z\sim0$, birational to $Y$ and therefore to $X$.

Let

$$
A=\mathcal D'|_Z.
\tag{5}
$$

This is a $\mathbf Q$-Cartier nef divisor. It is also an **integral Weil divisor**: at the generic point of every prime divisor of $Z$, the total space has codimension two and is regular because it is terminal. The integral total Weil divisor is therefore Cartier there and restricts with integral coefficients. A common Cartier multiple and flatness identify

$$
A^3=v>0.
\tag{6}
$$

For an endpoint divisor that was nef only after flops, the general-fibre MMP has produced another nef model of the same movable class. Its section ring, and hence its nef volume, is unchanged. Thus (6) still has the specified endpoint value $v$.

Take a projective crepant $\mathbf Q$-factorial terminalization $X'\to Z$. It is birational to $X$, and both are terminal minimal models with trivial canonical divisor. [Kawamata's flop connection theorem](https://arxiv.org/pdf/0704.1013) connects them by threefold flops; these preserve smoothness. Hence $X'$ is a smooth strict Calabi–Yau source flop model.

Now (5)–(6) meet every input of [original-field movable extraction](transition-denominator-repair.md#original-field-movable-extraction). That theorem supplies an actual integral movable-big divisor in $\mathbf C(X')=\mathbf C(X)$ of volume at most $C_3v$. The original source minimum gives $\mu(X)\le C_3v$, proving the theorem. ∎

This proof does not require the singular locus of $Y$ to be finite, a simultaneous resolution of the family, or a Cartier extension of the endpoint polarization to $Y$. It does require an actual projective family with normal canonical central fibre. It does not apply to an arbitrary reducible or merely log-canonical limit.

## The produced primitive endpoint

The companion [primitive-endpoint construction](gross-primitive-endpoint-production.md) applies [Gross, Theorem 3.4](https://arxiv.org/pdf/alg-geom/9512002), with its fourfold $\mathbf Q$-factorialization and flop hypotheses supplied by the modern MMP. It gives, for every smooth strict projective source $X$, a projective analytic canonical degeneration whose central fibre is birational to $X$ and whose smooth general fibre $W$ is birationally primitive. The construction may replace the source by a smooth flop model.

For completeness, the algebraic comparison can be applied without assuming that primitiveness is deformation invariant. A relative ample multiple embeds the analytic family in a fixed Hilbert scheme. The central point and a chosen smooth primitive fibre lie in one irreducible component containing the analytic arc. An algebraic curve through the central point and meeting that component's smooth Calabi–Yau open locus gives a flat projective algebraic representative with the same central fibre. Its smooth general fibre $W_{\mathrm{alg}}$ is smoothly deformation equivalent to $W$, because that smooth open locus is connected. The already established spectrum theorem gives $\mu(W_{\mathrm{alg}})=\mu(W)$. No assertion that every algebraized representative is itself primitive is needed.

Applying the comparison theorem to this single algebraic representative proves (1). If $X$ is already birationally primitive, one uses the trivial family and the same assertion is immediate.

This is genuine endpoint production, but it does not prove that the endpoint class is bounded. A universal upper bound $\mu(W)\le B$ for the produced birationally primitive endpoints would immediately give

$$
\mu(X)\le C_3B
\tag{7}
$$

for all sources, and the existing bounded-volume consequence would then bound their Hodge numbers. For the high-volume residual source sector, the retained explicit estimate gives

$$
\boxed{
s(X)<36\,243\,581\,184\,m_3^{9/4}\mu(W)^{3/4}.
}
\tag{8}
$$

No bound for the primitive endpoint volume is inferred from its being primitive, or merely from a hypothetical bound for its Hodge numbers.

## What happens to transition-chain cost

The comparison is made after producing one canonical family, so there is one factor $C_3$. It is not obtained by multiplying the earlier one-step estimate along a chain. The number of operations in Gross's Picard-rank induction is therefore absent from (1).

The companion describes the compatible polarized-family merging operation underlying Gross's construction; it does not state a universal theorem compressing a preassigned chain to its specified endpoint. A chain which contracts a special member after an arbitrary smooth-deformation jump is not silently included: distinct smoothing components of a canonical target need not be interchangeable. No Reid-connectivity or arbitrary-zigzag assertion is used.

The universal production statement needs only Gross's actually chosen general intermediate fibres and its produced primitive endpoint. It neither constructs a uniformly bounded primitive family nor resolves the existing large-circuit and persistent-coloop configurations by a guessed simultaneous smoothing.

## Remaining global problem

The source-to-endpoint volume comparison now covers the canonical degeneration produced by the primitive reduction, with no accumulated chain factor and no Cartier denominator. The outstanding problem in this route is to control the produced birationally primitive endpoints, or to give a direct Hodge bound for the residual primitive and crepant configurations. The existing circuit and fixed-target obstructions remain in force. No absolute Hodge bound is claimed here.
