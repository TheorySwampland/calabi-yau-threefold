# Non-cone endpoint production and the effective boundary obstruction

Date: 2026-10-28. Status: the deductions below have complete arguments from the stated inputs and await independent review. No universal non-cone degeneration or bounded endpoint is produced. The statements concern normal birational log-Calabi–Yau endpoints, actual finite-cover algebra families, and components of actual slc central models; they do not exclude every non-isotrivial deformation.

For a Picard-number-one source, effective log boundary and nef generalized data cannot create a different log-Calabi–Yau model anywhere in its birational class. A direct finite-cover degeneration is globally projective, but its natural scalar deformation is forced to be isotrivial and ends at a nonreduced scheme. An slc $K$-trivial degeneration with nonzero conductor cannot retain a component birational to, or generically finitely dominating, the original smooth $K$-trivial source. These restrictions identify what a new construction must change.

## Setting

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. The principal intended sector is simply connected with $\rho(X)=1$, but several statements below do not require either additional hypothesis.

The earlier [non-isotrivial endpoint note](nonisotrivial-endpoint-production.md) treats cone smoothing and the controlled transition topology. Those results are baseline and are not rederived here. The current note concerns different constructions.

## Effective canonical divisor on every birational model

Fix a nowhere vanishing rational three-form $\eta$ on $X$. For a normal projective variety $Y$ birational to $X$, use the same function field and form to choose

$$
K_Y=\operatorname{div}_Y(\eta).
$$

**Lemma.** This canonical Weil divisor is effective.

**Proof.** Take a smooth common resolution $p:W\to X$, $q:W\to Y$. Since $X$ is smooth and $\eta$ has no zero or pole on $X$,

$$
\operatorname{div}_W(\eta)=K_W-p^*K_X
$$

is effective and supported on the $p$-exceptional divisors. Its pushforward by $q$ is $K_Y$, proving effectivity. Equivalently, a prime represented on $X$ has order zero, while a prime exceptional over the smooth terminal $X$ has positive ordinary discrepancy. No $\mathbf Q$-factoriality of $Y$ is required. $\square$

This applies after arbitrary extractions and contractions. It is not limited to a birational morphism starting on $X$.

## A generalized log-Calabi–Yau endpoint cannot add boundary

**Theorem.** Suppose $Y$ is normal, projective and birational to $X$. Let $\Delta\ge0$ be a rational Weil divisor, and let $M_Y$ be the trace of a nef rational Cartier divisor $M_V$ on a projective birational model $p:V\to Y$. Assume that

$$
K_Y+\Delta+M_Y
$$

is rational Cartier and numerically trivial. Then

$$
\boxed{K_Y=0,\qquad \Delta=0,\qquad M_Y\equiv0,}
$$

where the first equality uses the volume-form representative above. In particular $Y$ has canonical singularities and trivial Cartier canonical divisor.

If $\rho(X)=1$, then $Y\simeq X$.

**Proof.** Let $A$ be an ample Cartier divisor on $Y$. Intersection with $A^2$ makes sense separately for the Weil cycles involved, even when $Y$ is not $\mathbf Q$-factorial. By the projection formula,

$$
M_Y\cdot A^2=M_V\cdot(p^*A)^2\ge0,
$$

because all three divisors on the right are nef. The lemma gives $K_Y\ge0$, and $\Delta\ge0$ is assumed. Every nonzero effective Weil divisor has strictly positive $A^2$-degree. Thus

$$
0=(K_Y+\Delta+M_Y)\cdot A^2
$$

forces $K_Y=\Delta=0$. Now $M_Y$ itself is rational Cartier, since it equals the assumed rational-Cartier adjoint, and the numerical triviality gives $M_Y\equiv0$.

On a smooth common resolution $q:W\to Y$, the chosen form has effective divisor. Since $K_Y=0$ is Cartier,

$$
K_W=q^*K_Y+\operatorname{div}_W(\eta)
$$

shows that all exceptional discrepancies over $Y$ are nonnegative. Hence $Y$ is canonical.

For $\rho(X)=1$, take a projective crepant terminalization of $Y$. It is connected to $X$ by flops, but there can be no first nontrivial projective flop from a rank-one smooth Calabi–Yau threefold. The terminalization and its contraction to $Y$ are consequently isomorphisms. This is the canonical-model uniqueness argument already recorded in [bounded-endpoint-production.md](bounded-endpoint-production.md#a-canonical-birational-model-does-not-bypass-the-obstruction), using [BCHM, Corollary 1.4.3](https://arxiv.org/pdf/math/0610203v2) and [Kawamata, Theorem 1](https://arxiv.org/pdf/0704.1013). $\square$

The theorem applies to every admissible generalized numerically log-Calabi–Yau endpoint in the accepted MMP's birational category, not only to nef data descending to the original $X$. It does not require the generalized pair's singularity inequalities; the effective boundary, nef higher-model data, and numerical adjoint identity already force the conclusion.

It therefore rules out a proposed selection mechanism that extracts divisors, adds effective boundary and nef data, and expects a different bounded log-Calabi–Yau endpoint in the same function field. On the rank-one source, the underlying endpoint is still $X$.

This does not say that arbitrary log-general-type pairs on extracted models have the same ample model. The conclusion concerns the numerically trivial adjoint. On the original rank-one $X$, any nonzero effective rational boundary is ample, so its positive-coefficient log canonical model is $X$ itself; decreasing that coefficient to zero gives the trivial canonical ring, not a new threefold.

## An actual finite-cover degeneration is forced to be scalar

There is a direct non-cone construction available on the free-polarization sector. Let $H$ be ample and globally generated. Four general sections with no common zero give a finite morphism

$$
f:X\longrightarrow S=\mathbf P^3,\qquad
f^*\mathcal O_S(1)=H,\qquad
d=\deg f=H^3.
$$

Finiteness follows because a positive-dimensional fibre would contain a curve of zero $H$-degree. The morphism is flat: its source is Cohen–Macaulay, its target is regular, and the finite map has equidimensional zero-dimensional fibres. Thus $\mathcal A=f_*\mathcal O_X$ is locally free of rank $d$.

In characteristic zero its trace splits

$$
\mathcal A=\mathcal O_S\oplus E,
\qquad E=\ker(\operatorname{Tr}),
$$

and multiplication of trace-free elements has the form

$$
ef=q(e,f)\,1+m(e,f),
$$

with symmetric bundle maps

$$
q:\operatorname{Sym}^2E\to\mathcal O_S,
\qquad
m:\operatorname{Sym}^2E\to E.
$$

Here $q(e,f)=\operatorname{Tr}(ef)/d$. At the generic point of $S$, the cover is separable and this pairing on $E$ is nondegenerate.

Let $T$ be a smooth connected parameter curve, and let $\alpha,\beta$ be regular functions on $T$. On the fixed bundle $\mathcal O_S\oplus E$ over $S\times T$, keep the unit and scalar multiplication, and replace the trace-free product by

$$
e\circ f=\alpha q(e,f)\,1+\beta m(e,f).
$$

**Proposition.** If $d\ge3$, this product is associative exactly when

$$
\boxed{\alpha=\beta^2.}
$$

On the locus $\beta\ne0$, the resulting cover is isomorphic to the original $X\times T$ by trace-free rescaling. At a zero of $\beta$, its algebra is $\mathcal O_S\oplus E$ with $E^2=0$, so its fibre is nonreduced.

**Proof.** The scalar part of the associator vanishes because the original algebra is associative. Its $E$-part is

$$
(\alpha-\beta^2)
\bigl(q(e,f)g-q(f,g)e\bigr).
$$

At the generic point, $E$ has dimension $d-1\ge2$. Choose $e,f$ with $q(e,f)=1$, and choose a nonzero $g$ orthogonal to $f$. The bracket is then $g\ne0$. Associativity therefore forces $\alpha-\beta^2=0$. The converse follows directly from the displayed associator.

When $\beta$ is invertible, the map $1\mapsto1$, $e\mapsto\beta e$ identifies the new algebra with the old one. When $\beta=0$, also $\alpha=0$, so all products of elements of $E$ vanish. $\square$

For degree two, $E$ has rank one and its trace-free product $m$ is zero. Scaling $q$ alone is likewise isotrivial after the finite base change adjoining a square root of the scalar; its zero fibre is square-zero. The degree-one case is trivial.

Taking $\alpha=t^2$ and $\beta=t$ therefore gives an **actual globally projective flat family**

$$
\operatorname{Spec}_{\mathbf P^3\times\mathbf A^1}
\bigl(\mathcal O\oplus E,\ t^2q+tm\bigr)
\longrightarrow\mathbf A^1.
$$

It is finite over $\mathbf P^3\times\mathbf A^1$, and its underlying module is constant and locally free. Every noncentral fibre is isomorphic to $X$, so the Hodge numbers there are unchanged. Its central scheme has reduced support $\mathbf P^3$, generic multiplicity $d$, and square-zero nilradical $E$ of rank $d-1$.

Discarding this nilradical is not a bounded-central-model construction. Indeed,

$$
H^3(\mathbf P^3,E)
\simeq H^3(X,\mathcal O_X)
\simeq\mathbf C,
$$

whereas $H^3(\mathbf P^3,\mathcal O_{\mathbf P^3})=0$. The actual central scheme has $\chi(\mathcal O)=0$, while its reduction has $\chi(\mathcal O)=1$. Replacing it by the reduction therefore cannot preserve the displayed flat family. Its unbounded multiplicity also remains part of the central scheme, even though the reduced support is fixed.

This proposition excludes the natural universal two-scalar interpolation of a trace algebra as a source of a non-isotrivial canonical endpoint. It does not exclude arbitrary deformations of the tensors $q$ and $m$. Such a construction would have to solve their global associativity equations, retain flatness and projectivity, and produce the required singularity class. A deformation of an Artinian reduction alone supplies none of those conclusions; the inherited [apolar lifting obstruction](../../calabi-yau-threefold-hodge-bounds/work/rank-one-apolar-block-lifting-obstruction.md) already distinguishes Artinian algebras from integral projective lifts.

## A reducible log-Calabi–Yau fibre cannot retain the source

Let $Z$ be a projective slc variety with $K_Z\sim_{\mathbf Q}0$. Write its normalization as

$$
\nu:\coprod_iY_i\longrightarrow Z,
$$

and let $\Delta_i$ be the conductor boundary on $Y_i$. The normalization formula gives

$$
K_{Y_i}+\Delta_i\sim_{\mathbf Q}0.
$$

This is the standard slc normalization adjunction in [Kollár, Families of Varieties of General Type, Definition 11.11](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook.pdf#page=405).

**Proposition.** A component $Y_i$ with $\Delta_i\ne0$ cannot be birational to $X$. More generally it admits no dominant generically finite rational map to any smooth projective threefold with trivial canonical bundle.

**Proof.** Resolve such a rational map to a morphism $g:W\to X$ with $W$ smooth and projective and $q:W\to Y_i$ birational. Pullback of a nowhere vanishing volume form on $X$ is a nonzero regular canonical form on $W$. Its divisor is effective. Pushing forward by $q$ gives an effective canonical Weil divisor $K_{Y_i}$.

Then $K_{Y_i}+\Delta_i$ is a nonzero effective rational divisor which is rationally linearly trivial. A suitable multiple is an effective principal divisor on the projective integral $Y_i$, which is impossible. $\square$

For a connected reduced SNC central fibre $Z=\bigcup_iZ_i$ with trivial dualizing sheaf and at least two components, every component meets the double locus. Adjunction gives

$$
K_{Z_i}+D_i\sim0,\qquad
D_i=\sum_{j\ne i}(Z_i\cap Z_j)\ne0.
$$

For any ample $A_i$ on $Z_i$,

$$
K_{Z_i}\cdot A_i^2=-D_i\cdot A_i^2<0.
$$

Thus $K_{Z_i}$ is not pseudo-effective, and every component is uniruled by [Boucksom–Demailly–Păun–Peternell, Corollary 0.3](https://arxiv.org/abs/math/0405285).

Consequently an actual reducible log-Calabi–Yau degeneration must replace the source's birational geometry on every conductor-bearing component. Attaching caps to a retained copy of $X$, or to a component generically finitely covering $X$, cannot create the required $K$-trivial central fibre. The ordinary deformation-to-the-normal-cone construction is consistent with this obstruction: it retains $X$, but its reducible central fibre does not have trivial dualizing sheaf.

The proposition does not forbid a degeneration whose components are genuinely different uniruled varieties. Producing that degeneration, its global conductor identifications, and its smoothing remains a separate global task.

## Fixed boundary coefficients retain the primitive volume

There is also an exact obstruction to hiding the missing polarization bound inside a bounded stable-pair theorem.

Assume $\rho(X)=1$, let $H$ represent the positive primitive numerical Cartier class, and put $d=H^3$. Let

$$
B=\sum_i b_iD_i\ne0
$$

be an effective rational boundary with coefficients in one fixed DCC set $I\subset[0,1]$. The positive part of a DCC set has a positive minimum $\delta$. Write $D_i\equiv m_iH$, where $m_i\ge1$ is an integer. Then

$$
\boxed{\operatorname{vol}(K_X+B)
=\left(\sum_i b_im_i\right)^3d
\ge\delta^3d.}
$$

Thus a uniform upper bound for the log volume already supplies a uniform bound for the primitive integral volume. Choosing coefficients tending to zero to normalize an unbounded $d$ leaves every fixed DCC coefficient set. In particular it cannot be inserted into [Hacon–McKernan–Xu, Theorem 1.1](https://arxiv.org/pdf/1412.1186v2), whose boundedness statement fixes the dimension, positive log volume, and a DCC coefficient set.

This conclusion concerns boundaries on the original rank-one source. It does not identify the volume of an arbitrary log-general-type pair on an extracted model.

## Remaining non-cone production problem

No operation above changes the Hodge numbers of the original smooth threefold in a controlled nontrivial way. The generalized log-Calabi–Yau endpoint is the same rank-one variety; the trace-scaling family has isomorphic smooth fibres; and the gluing argument excludes source-retaining central fibres rather than supplying new ones.

The unresolved alternatives are therefore precise. A useful non-cone construction must deform the actual global cover multiplication beyond scalar rescaling, or produce an slc central model whose conductor-bearing components are not built by retaining the source birational class, or supply a controlled inverse transition by another global mechanism. A bounded log-pair theorem still needs its independent volume and coefficient input.

The accepted MMP and abundance results process admissible pairs and divisors after those data have been supplied. The arguments here show that effective boundaries and nef generalized terms cannot themselves manufacture a different numerically log-Calabi–Yau endpoint in the rank-one birational class. They do not prove boundedness of the remaining simply connected primitive class, and they do not assume Reid connectivity, a Fano ambient extension, or a formal central fibre with an unproved projective smoothing.
