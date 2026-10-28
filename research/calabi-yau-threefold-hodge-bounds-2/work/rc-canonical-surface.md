# A bounded model for the rationally connected canonical target

Date: 2026-10-28. Starting state: `610b294`. Status: new bounded-target construction and an exact branch-degree inequality for the actual canonical map, with proofs below and pending separate mathematical review. No uniform branch bound or finite realization from the original Calabi–Yau source is claimed.

## Result

Retain the actual jet-adjoint field of [the adjoint-section theorem](jet-adjoint-section-field.md):

$$
\mathbf C(t)\subset R\subset F=\mathbf C(X),
\qquad d=[F:R]\le9,
\tag{1}
$$

where $X$ is the original smooth strict Calabi–Yau threefold. The generic surface of $F/\mathbf C(t)$ has a complete generically finite canonical map whose image field is precisely $R/\mathbf C(t)$. Assume that $R$ is rationally connected and that this geometric generic image surface is of general type with $p_g=q=0$. Its smooth minimal model $\Sigma_0$ has

$$
k=K_{\Sigma_0}^2\in\{1,\ldots,9\}.
\tag{2}
$$

**Theorem A.** The actual target field $R$ has a projective birational model

$$
T\subset\mathbf P^N,
\qquad
\boxed{N\le1000,\quad \deg T\le825k\le7425.}
\tag{3}
$$

It can be chosen inside one of finitely many projective bundles over $\mathbf P^1$, retaining the original pencil parameter $t$. Hence this target-field sector is birationally bounded. Its construction uses neither the original image polarization nor a bound on that polarization.

In this nonruled image sector the inherited canonical-degree estimate improves (1) to $d\le4$. A general finite linear projection of (3) therefore also produces an actual rational subfield $K\subset R$ with

$$
\boxed{K\simeq\mathbf C(u,v,w),\qquad [F:K]\le4\cdot7425=29700.}
\tag{4}
$$

The map from $X$ to this rational model is still only rational. Equation (4) is not a finite-source assertion.

**Theorem B.** Resolve the actual generic canonical map over the algebraic closure of $\mathbf C(t)$ as

$$
g:S\longrightarrow Z,
\qquad
\nu:Z\longrightarrow\Sigma\subset\mathbf P^{p-1},
\qquad
\pi:Z\longrightarrow\Sigma_0,
\tag{5}
$$

where $S,Z$ are smooth, $g$ has degree $d$, $p=p_g(S)$, and $\Sigma$ is the actual complete canonical image. Put

$$
H_\Sigma=\nu^*\mathcal O_\Sigma(1),
\qquad A=\pi^*K_{\Sigma_0}.
$$

Let $B\subset Z$ be the reduced divisorial branch support of the finite Stein factor of $g$. Then

$$
\boxed{
B\cdot A\ge\frac d{d-1}
\left(\sqrt{k(2p-4)}-k\right).
}
\tag{6}
$$

Conversely, an upper bound $B\cdot A\le b$ would give

$$
\boxed{
p\le2+\frac{\left(k+\frac{d-1}{d}b\right)^2}{2k}.
}
\tag{7}
$$

Thus (3) supplies a bounded target model, while (6) identifies a distinct branch-degree production problem. No identification $H_\Sigma=K_{\Sigma_0}$ is made. The actual image polarization remains present throughout the branch calculation.

## Input and scope

The complete canonical-field identification, $p\ge30$, and $d\le9$ are the inherited results of [jet-adjoint-section-field.md](jet-adjoint-section-field.md). The zero irregularity of both generic surfaces is proved in [low-degree-canonical-core.md](low-degree-canonical-core.md#the-original-jet-surface-has-zero-irregularity). Beauville's nonruled-image degree estimate makes $d\le4$ here; the degree-five-through-nine image is geometrically ruled and lies outside Theorem A.

The new model construction uses [Popa–Schnell, *On direct images of pluricanonical bundles*, Theorem 1.4](https://www.math.stonybrook.edu/~cschnell/pdf/papers/pluricanonical.pdf#page=3), and [Bombieri, *Canonical models of surfaces of general type*, Main Theorem (i), printed p. 173](https://www.numdam.org/article/PMIHES_1973__42__171_0.pdf#page=4). Popa–Schnell directly supplies the global generation needed on $\mathbf P^1$; no semistable base change or bound for the number of singular fibres is used. Bombieri supplies the birational five-canonical map of the geometric generic surface.

The surface canonical-volume bound (2) is the usual Miyaoka–Yau bound with $\chi(\mathcal O_{\Sigma_0})=1$. The branch argument below derives the needed lower bound for the degree of the actual canonical image directly by restriction to a curve, retaining its complete section space.

## Relative pluricanonical degree without a variation bound

Resolve a projective model of $R$ and its rational pencil map to obtain

$$
f:Q\longrightarrow\mathbf P^1
$$

with $Q$ smooth and projective and with connected fibres. The generic connectedness follows because $\mathbf C(t)$ is algebraically closed in $F$, hence in its intermediate field $R$. Resolution changes neither rational connectedness nor the geometric generic surface field.

For every $m\ge1$, set

$$
E_m=f_*\omega_{Q/\mathbf P^1}^{\otimes m}.
\tag{8}
$$

This is torsion-free on a smooth curve, hence locally free. Popa–Schnell with base dimension one, base polarization $\mathcal O_{\mathbf P^1}(1)$, and twist $2m$ says that

$$
f_*\omega_Q^{\otimes m}\otimes\mathcal O_{\mathbf P^1}(2m)=E_m
$$

is globally generated. Write its splitting as

$$
E_m=\bigoplus_{j=1}^{r_m}\mathcal O_{\mathbf P^1}(a_{m,j}).
$$

Global generation gives $a_{m,j}\ge0$. Rational connectedness gives $H^0(Q,mK_Q)=0$ for every $m>0$. By projection formula this is $H^0(\mathbf P^1,E_m(-2m))=0$, so

$$
\boxed{0\le a_{m,j}\le2m-1.}
\tag{9}
$$

Only the vanishing of all global plurigenera is used in the upper bound; rational connectedness is a sufficient hypothesis. This bound controls every summand, without a prior bound for monodromy, variation, or special-fibre complexity.

The rank is the plurigenus of the smooth geometric generic fibre. Plurigenera are birational invariants, and Riemann–Roch and vanishing on its smooth minimal general-type model give, for $m\ge2$,

$$
\boxed{r_m=1+\frac{m(m-1)}2k.}
\tag{10}
$$

In particular,

$$
r_5=1+10k\le91,
\qquad
E_5(1)=\bigoplus_{j=1}^{r_5}\mathcal O_{\mathbf P^1}(a_{5,j}+1),
\quad1\le a_{5,j}+1\le10.
\tag{11}
$$

There are only finitely many possible splitting types in (11).

## An actual birational image of bounded degree

Let $F_0$ denote a fibre divisor of $f$, and put

$$
L=5K_{Q/\mathbf P^1}+F_0=5K_Q+11F_0.
\tag{12}
$$

Its complete section space is $H^0(\mathbf P^1,E_5(1))$. The positive splitting degrees in (11) make the tautological line bundle on

$$
\mathbf P_{\mathbf P^1}(E_5(1))
$$

very ample. The relative evaluation rational map from $Q$ into this projective bundle is birational on the geometric generic fibre by Bombieri. Its absolute tautological map also recovers the base point in $\mathbf P^1$, because the projective bundle is embedded. Therefore the complete system $|L|$ is birational.

The ambient section count is

$$
h^0(Q,L)=\sum_{j=1}^{r_5}(a_{5,j}+2)
\le11r_5\le1001.
\tag{13}
$$

To bound the degree, use all multiples of the actual divisor (12). From (9) and (10), for every integer $n\ge1$,

$$
\begin{aligned}
h^0(Q,nL)
&=h^0\bigl(\mathbf P^1,E_{5n}(n)\bigr)\\
&\le11n\left(1+\frac{5n(5n-1)}2k\right).
\end{aligned}
\tag{14}
$$

Consequently

$$
\operatorname{vol}_Q(L)
=\limsup_{n\to\infty}\frac{6h^0(Q,nL)}{n^3}
\le825k\le7425.
\tag{15}
$$

Resolve the base ideal of $|L|$ and let $M$ be its generated moving divisor. Since the map is birational, the degree of its image $T$ equals $M^3$, and $M^3\le\operatorname{vol}_Q(L)$. Equations (13)–(15) prove (3).

This produces a bounded collection of projective birational images in a fixed projective space. It is enough for birational boundedness; no canonical-singularity assertion about the whole image is needed. Normalization of each $T$ is a projective normal model of the same actual field $R$. If smooth models are desired, resolutions over a finite stratification of the bounded image family give bounded choices; arbitrary resolutions of each member are not claimed bounded.

The morphism to $\mathbf P^1$ is retained on the image inside the embedded projective bundle. The general fibre is the five-canonical model of $\Sigma_0$. A general finite linear projection of $T$ to $\mathbf P^3$ has degree $\deg T$, proving (4) by the tower of function fields.

The new polarization in (12) is an auxiliary polarization on a new birational target model. No comparison with the original canonical-image polarization is inferred. In particular (15) supplies no bound for $H_\Sigma^2$, for its height along the pencil, or for the pullback trace of this new system on $X$.

## Exact branch intersection for the actual canonical map

Work on the common smooth surface models (5). Since the map is defined by the complete canonical system, there is an effective fixed and resolution divisor $Z_S$ such that

$$
K_S\sim g^*H_\Sigma+Z_S.
\tag{16}
$$

For a generically finite morphism between smooth surfaces, the determinant of the differential gives the effective ramification divisor $R_g$ and

$$
K_S\sim g^*K_Z+R_g.
\tag{17}
$$

On the target, $K_Z=A+E_Z$, with $E_Z$ effective and exceptional over the smooth minimal model, and $E_Z\cdot A=0$. Intersecting (16)–(17) with the nef divisor $g^*A$ gives the exact identity

$$
\boxed{
(g_*R_g)\cdot A
=d(H_\Sigma\cdot A-k)+Z_S\cdot g^*A.
}
\tag{18}
$$

The last term is nonnegative; no fixed or exceptional correction has been discarded with an uncontrolled sign.

For a prime curve $C\subset Z$, take the extensions of its discrete valuation in the finite Stein normalization. Let $e_i,f_i$ be their ramification indices and residue degrees. Their generic points are represented on the smooth resolution $S$. The degree and ramification formulas give

$$
\sum_i e_if_i=d,
\qquad
\operatorname{mult}_C(g_*R_g)
=\sum_i(e_i-1)f_i=d-\sum_i f_i.
\tag{19}
$$

Thus the coefficient is zero off the reduced branch support $B$, and lies between $1$ and $d-1$ on $B$. Curves contracted by $g$ push forward to zero. Consequently

$$
0\le g_*R_g\le(d-1)B,
\qquad
\boxed{(d-1)B\cdot A\ge d(H_\Sigma\cdot A-k).}
\tag{20}
$$

Curves exceptional over $\Sigma_0$ have $A$-degree zero and do not affect (18)–(20). The inequality therefore controls the branch degree visible on the minimal canonical model; it does not control exceptional support over its points.

## The original polarization cannot disappear from the bound

The $p$ canonical-image hyperplane sections generate $H_\Sigma$ and define a birational map from $Z$ to its actual image. Take a smooth general member $C\in|H_\Sigma|$, and put $u=H_\Sigma^2$. The restriction sequence gives

$$
h^0(C,H_\Sigma|_C)\ge p-1.
$$

Adjunction and pseudoeffectivity of $K_Z$ give

$$
2g(C)-2=u+K_Z\cdot H_\Sigma\ge u.
$$

If $H_\Sigma|_C$ is special, Clifford gives $h^0(C,H_\Sigma|_C)\le u/2+1$. If it is nonspecial, curve Riemann–Roch gives the stronger upper bound $(u-K_ZH_\Sigma)/2\le u/2$. Hence

$$
\boxed{H_\Sigma^2\ge2p-4.}
\tag{21}
$$

The Hodge index theorem for the nef and big class $A$ gives

$$
H_\Sigma\cdot A\ge\sqrt{kH_\Sigma^2}
\ge\sqrt{k(2p-4)}.
\tag{22}
$$

Combining (20) and (22) proves (6), and rearrangement proves (7). For a coarse bound using only $d,k\le9$, (7) implies

$$
p\le\frac{13}{2}+\frac89b+\frac{32}{81}b^2.
\tag{23}
$$

In the present nonruled-image sector $d\le4$, the sharper uniform expression is $p\le13/2+3b/4+9b^2/32$.

The argument also works for an actual canonical subspace $W\subset H^0(S,K_S)$: replace $p$ everywhere in (21)–(23) by $\dim W$. For the original jet-adjoint field the inherited residue theorem supplies the complete canonical space, so $p=p_g(S)$ is legitimate here.

Equation (6) says that any actual sequence in this sector with $p\to\infty$ would force the intrinsic branch degree $B\cdot A$ to tend to infinity. It does not construct such a sequence or disprove a stronger geometric branch bound. Conversely, producing a uniform upper bound for this branch degree would bound $p$, and then the original jet estimate would bound $c_2(X)H+12j$. That alone is not asserted to bound the source volume at arbitrary Picard rank.

## Why the bounded target is not a finite-source endpoint

Normalizing the bounded model $T$ in $F$ always gives a finite projective map to $T$. Its source can contain divisors exceptional over the original smooth $X$. Neither (9) nor (15) controls these extension valuations, their discrepancies, or the resulting ramification divisor. The normalization is therefore not silently identified with a Calabi–Yau ample model or with a small modification of $X$.

There is a direct reason to retain this distinction when the pencil parameter is preserved. A normal canonical model $X_0$ with $K_{X_0}\sim_{\mathbf Q}0$ cannot have a morphism to $\mathbf P^1$ whose geometric generic fibre is the original general-type surface field $F/\mathbf C(t)$. On a resolution, a general fibre is a resolution of a canonical fibre with numerically trivial canonical class, so it has Kodaira dimension zero. The original pencil surface has positive canonical volume. Thus the rational pencil necessarily remains unresolved on any such $K$-trivial source endpoint.

Accordingly the useful output of Theorem A is a controlled **target field model**. A finite Calabi–Yau source realization, if obtained by further geometry, would have to handle the pencil's source extraction and could not simply preserve this entire morphism diagram over $\mathbf P^1$.

## Other geometric-genus-zero image sector

The general-type hypothesis is essential in the bounded-image construction: five-canonical sections must recover the generic surface field. It fails for rational, Enriques, and properly elliptic image surfaces. In particular $K^2=0$ alone does not supply a birational system for the latter two classes.

There is still a polarization-sensitive version of the branch inequality for a nonruled minimal image with $\kappa=0$ or $1$. Choose a nef and big divisor $A_0$ on that minimal surface, put $a=A_0^2$ and $c=K_{\Sigma_0}\cdot A_0$, and pull it to $Z$ as $A$. The same exact calculation gives

$$
B\cdot A\ge\frac d{d-1}
\left(\sqrt{a(2p-4)}-c\right).
\tag{24}
$$

For $\kappa=0$, $c=0$. Choosing an appropriately controlled $A_0$ over the original pencil field, and then controlling the resulting total target and branch model, remain separate requirements. No bound for multiple fibres in the properly elliptic sector or for the ruled degree-five-through-nine branch is obtained here.

The new general-type result removes target birational-model complexity from this portion of the rationally connected canonical-image problem. The actual branch pair and the source extraction remain the unresolved geometric data. The unrestricted Calabi–Yau Hodge-bound proposition is not settled.
