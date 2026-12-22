# The Enriques target and the remaining elliptic torsor

Date: 2026-10-28. Status: new actual target-model and field constructions, with the arguments below and in the linked descent note, pending separate mathematical review. The Kodaira-dimension-zero target sector is birationally bounded. An independent lattice construction gives an explicit rational subfield of bounded degree while preserving the original pencil parameter. The properly elliptic sector retains a torsor and multiple-fibre problem.

## Actual target and result

Retain the actual canonical-field tower

$$
k=\mathbf C(t)\subset R\subset F=\mathbf C(X),
\qquad d=[F:R]\le4,
\tag{1}
$$

where $X$ is the original smooth strict Calabi–Yau threefold, $R$ is rationally connected, and the geometric generic surface of $R/k$ is nonruled with $p_g=q=0$. The degree bound and the identification with the actual complete canonical image are the inherited inputs recorded in [rc-canonical-surface.md](rc-canonical-surface.md). The ruled degree-five-through-nine case is outside this note.

**Theorem A.** If the geometric generic surface has Kodaira dimension zero, the field $R$ has a projective birational model in one universal bounded family. More precisely, it has a projective $\mathbf Q$-factorial terminal model

$$
g:Y\longrightarrow\mathbf P^1
$$

retaining $t$, with connected fibres, such that

$$
\boxed{K_Y\sim_{\mathbf Q}-\lambda G,
\qquad 0<\lambda\le2,}
\tag{2}
$$

where $G$ is a fibre divisor. Eight general fibres $G_1,\ldots,G_8$ give

$$
\boxed{B=\frac\lambda8\sum_{i=1}^8G_i,
\qquad (Y,B)\text{ is }\frac12\text{-klt},
\qquad K_Y+B\sim_{\mathbf Q}0.}
\tag{3}
$$

A fixed-discrepancy birational boundedness theorem then applies. Neither a bound for the Cartier index of $K_Y$ nor descent of a geometric-fibre polarization is required.

**Theorem B.** The geometric generic surface in Theorem A is Enriques. There is an actual rational subfield preserving $t$,

$$
\boxed{k(u,v)=\mathbf C(t,u,v)\subset R,
\qquad [R:k(u,v)]\le168,
\qquad [F:k(u,v)]\le672.}
\tag{4}
$$

This comes from a nef-big generated line bundle defined over $k$, not from an unproved descent of a geometric Enriques polarization.

Theorems A and B have different outputs. The first controls the birational complexity of the target threefold. The second gives an explicit finite degree of an actual rational field inclusion. Neither controls source extraction or the branch divisor of $F/R$, so neither alone bounds the original source Hodge numbers.

## Producing the anticanonical model

Resolve a projective model of $R$ and the pencil map to obtain

$$
f:Q\longrightarrow\mathbf P^1
$$

with $Q$ smooth projective and rationally connected. The fibres are connected because $k$ is algebraically closed in $R$. Let $G_Q$ denote a fibre.

For a positive integer $m$ divisible by the generic canonical index, the relative pluricanonical direct image

$$
E_m=f_*\omega_{Q/\mathbf P^1}^{\otimes m}
$$

has rank one. [Popa–Schnell, *On direct images of pluricanonical bundles*, Theorem 1.4](https://www.math.stonybrook.edu/~cschnell/pdf/papers/pluricanonical.pdf#page=3), with base $\mathbf P^1$, makes it globally generated, exactly as in the preceding general-type target construction. Thus it has a nonzero section. In particular

$$
\boxed{K_Q+2G_Q\text{ is pseudo-effective}.}
\tag{5}
$$

For an Enriques generic surface one can take $m=2$, even if the chosen generic surface model has exceptional curves: its plurigenus is a birational invariant.

Choose $28$ distinct general smooth fibres and set

$$
\Delta_Q=\frac14\sum_{j=1}^{28}G_{Q,j}
\sim_{\mathbf Q}7G_Q.
$$

The pair is projective klt, and $K_Q+\Delta_Q$ is pseudo-effective by (5). Run its threefold minimal-model program. Existence of the pseudo-effective minimal model is within the adopted minimal-model input; the ordinary threefold MMP and its termination are also sufficient here. The following observation keeps every step over the original pencil, without assuming a relative form of the supplied abundance theorem.

At a $\mathbf Q$-factorial terminal stage $Q_i$, the fibre divisor $G_i$ is Cartier and nef. If an extremal ray is negative for $K_{Q_i}+7G_i$, it is negative for $K_{Q_i}$. The ordinary threefold length bound supplies a rational curve $C$ generating that ray with

$$
0<-K_{Q_i}\cdot C\le6.
$$

If $C$ were horizontal over $\mathbf P^1$, then $G_i\cdot C$ would be a positive integer, giving

$$
(K_{Q_i}+7G_i)\cdot C\ge-6+7>0,
$$

a contradiction. Every negative ray is therefore vertical. Each step is an ordinary $K$-negative step over $\mathbf P^1$, preserves terminality, and retains the morphism to the pencil base. The length bound can be found in [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 2.2](https://arxiv.org/pdf/1804.09127v2#page=7), quoting Kawamata.

Let $Y\to\mathbf P^1$ be the resulting terminal minimal model of the pair. Its divisor

$$
K_Y+\Delta_Y\sim_{\mathbf Q}K_Y+7G
$$

is nef. The adopted [log-abundance theorem](../input/openai/log-abundance/README.md), in its projective effective-rational-boundary form, makes it semiample. This is an application to the actual klt pair just constructed; no independent audit of the supplied theorem is needed.

The restriction of this semiample divisor to the geometric generic surface has Iitaka dimension zero. Its semiample morphism therefore has image of dimension at most one and is constant on the generic fibre of $g$. If its image is a curve, the map factors through $\mathbf P^1$: the induced function field lies in $k$, and the resulting rational map from the smooth projective base curve extends everywhere. Equality on a dense open makes the factorization global. If the image is a point, the divisor is rationally trivial. In either case,

$$
K_Y\sim_{\mathbf Q}g^*D
$$

for a rational divisor $D$ on $\mathbf P^1$.

Rational connectedness is birationally invariant, and a terminal model has the same plurigenera as its resolution. Thus $H^0(Y,mK_Y)=0$ for all $m>0$. This forces $\deg D<0$, proving $K_Y\sim_{\mathbf Q}-\lambda G$ with $\lambda>0$.

The pseudo-effectivity in (5) is preserved by pushforward through the MMP. Hence

$$
K_Y+2G\sim_{\mathbf Q}(2-\lambda)G
$$

is pseudo-effective. Intersecting with the square of an ample divisor shows $2-\lambda\ge0$. This proves the full assertion (2).

## Fixed discrepancy gives birational boundedness

A terminal threefold has only isolated singularities. Choose the eight fibres in (3) over distinct points avoiding their images and the nonsmooth fibres. They are smooth and disjoint. Their coefficients satisfy

$$
0<\frac\lambda8\le\frac14.
$$

Near their support the pair is a smooth simple normal crossing pair, with every log discrepancy greater than $1/2$. Near a singular point the boundary is absent and terminality gives log discrepancy greater than one. Thus the whole pair is $1/2$-klt and (3) follows.

[Chen–Di Cerbo–Han–Jiang–Svaldi, *Birational boundedness of rationally connected Calabi–Yau 3-folds*, arXiv:1804.09127v2, Theorem 1.5](https://arxiv.org/pdf/1804.09127v2#page=3), proves that rationally connected threefolds of fixed $\epsilon$-CY type form a birationally bounded family. Its definition requires an effective boundary giving an $\epsilon$-klt log Calabi–Yau pair. It does not require the boundary coefficients to be bounded away from zero. Apply it with $\epsilon=1/2$ and the boundary (3).

This proves Theorem A. In particular, there exist universal integers $N_0,D_0$ and a projective birational image of each actual field $R$ in $\mathbf P^{N_0}$ of degree at most $D_0$. The theorem does not provide the explicit constants used by the five-canonical general-type construction. Nor does it bound the graph or height of the particular function $t$ on those bounded images: the terminal model above retains $t$, whereas the bounded image supplied by the theorem need not retain it with bounded degree.

The stronger log-boundedness statement in the cited paper has an additional lower bound on boundary coefficients. It is not being invoked: $\lambda$ has no positive lower bound in this argument. The produced conclusion is exactly birational boundedness of the target varieties.

## A descended Enriques polarization and an explicit field

Classification makes the geometric generic minimal surface Enriques. The separate proof in [enriques-target-descent.md](enriques-target-descent.md) gives the following field-level result:

$$
\boxed{\text{Every Enriques form }E/\mathbf C(t)
\text{ has a nef-big generated }H_E
\text{ with }0<H_E^2\le168.}
\tag{6}
$$

Its descent argument retains the actual field throughout. The numerical lattice is the fixed even unimodular $E_{10}$. The Galois action has finite image in its positive-cone orthogonal group. The explicit hyperbolic Weyl chamber supplies a fixed integral positive class of square at most $42$; the unique nef representative under the nodal Weyl group remains Galois invariant. Doubling removes the canonical two-torsion ambiguity in passing from numerical classes to the Picard group. Tsen's theorem, $\operatorname{Br}(\mathbf C(t))=0$, then descends the invariant line-bundle class. Reider's basepoint criterion and numerical evenness prove generation after this doubling.

Three general $k$-sections of $H_E$ have no common zero and give a dominant generically finite $k$-morphism

$$
E\longrightarrow\mathbf P^2_k
$$

of degree $H_E^2\le168$. A nef divisor may contract curves, so this assertion only needs generic finiteness, not a finite morphism everywhere. Choosing affine coordinates on the target gives the actual inclusion $k(u,v)\subset R$, with its degree bound. The field tower (1) proves (4).

The bound comes from a line bundle already defined over $k$. It does not average arbitrary conjugate geometric polarizations, whose mutual intersection numbers would be uncontrolled. No claim is made that a geometric degree-ten polarization descends unchanged.

The new class $H_E$ is auxiliary on the target generic surface. Its extension to a total model can have uncontrolled height along $t$. This is why (6) alone is not substituted for the independent target birational-boundedness proof above.

## The properly elliptic reduction

Suppose instead that the geometric generic surface has $p_g=q=0$ and Kodaira dimension one. Its Iitaka fibration is intrinsic and descends to $k$. The base is a smooth geometrically rational curve over $k$, since its geometric genus is at most the surface irregularity. Tsen's theorem makes this curve $\mathbf P^1_k$. Thus there is an actual intermediate rational surface field

$$
\boxed{k(u)=\mathbf C(t,u)\subset R,}
\tag{7}
$$

and $R/k(u)$ is the function field of a genus-one curve. The extension in (7) has transcendence degree one, not a finite degree; it is not the bounded rational threefold subfield of (4).

The genus-one curve need not have a $k(u)$-rational point. Its Jacobian gives an elliptic surface over $\mathbf P^1_k$ with Euler characteristic $\chi(\mathcal O)=1$, geometrically a rational elliptic surface. A minimal Weierstrass presentation therefore has coefficient sections of degrees four and six in $u$. This controls those relative degrees but gives no bound for their coefficient heights as functions of $t$, and it does not recover the original torsor.

Over the algebraic closure of $k$, the canonical-bundle formula for the minimal genus-one surface reads

$$
K_\Sigma\sim -G_\Sigma+
\sum_i(m_i-1)G_{i,\mathrm{red}},
\qquad m_iG_{i,\mathrm{red}}\sim G_\Sigma.
\tag{8}
$$

Kodaira dimension one says

$$
-1+\sum_i\left(1-\frac1{m_i}\right)>0.
$$

Neither the torsor period/index nor the multiple-fibre integers $m_i$ are bounded by an argument in this note. The vanishing $\operatorname{Br}(k)=0$ used for Enriques line-bundle descent does not assert that genus-one torsors over the two-variable field $k(u)$ are trivial. A geometric polarization on the elliptic surface would not resolve that distinction.

There is also an exact failure of the preceding log-Calabi–Yau construction. On a relative minimal model retaining the original pencil, the generic surface has nef canonical class of Kodaira dimension one. If an effective boundary $B$ made $K_Y+B$ numerically trivial, restriction to that generic surface and intersection with an ample divisor would give

$$
0=(K_\Sigma+B|_\Sigma)\cdot A>0,
$$

a contradiction. Thus that relative minimal model cannot itself be made of $\epsilon$-CY type by adding an effective boundary. A different birational model might change the unresolved pencil geometry, but no such operation is constructed here.

The remaining properly elliptic problem is therefore specific: control the actual genus-one torsor, its multiple fibres, and its variation over $t$, or produce another model or finite subfield with a proved degree bound. Rational connectedness of the total target has not yet supplied those controls. The general-type branch calculation in [rc-canonical-surface.md](rc-canonical-surface.md) does not apply by setting its canonical square to zero.

## Source-boundary distinction

The Enriques results produce actual target models and actual field inclusions. Normalizing a target in $F$ still may extract primes over the original Calabi–Yau source. No assertion makes that normalization a smooth source, a canonical upper normalization, or an extraction-controlled cover. The same branch and extraction questions therefore remain after (2) or (4).

The Kodaira-dimension-zero target-production gap is closed in the stated rationally connected sector. The properly elliptic target-production gap and the original uniform Hodge-bound proposition remain open.
