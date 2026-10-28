# Selecting a primitive endpoint through an actual degeneration

Date: 2026-10-28. Status: the statements below are deductions from the stated sources, with complete arguments and pending independent review. The isotriviality obstruction is a consequence of classical separatedness, not a literature-priority claim. No bounded endpoint is produced for every nonfibred Picard-number-one Calabi–Yau threefold.

The new restriction is stronger than the earlier absence of a projective contraction at Picard number one. An isotrivial polarized $\mathbf Q$-Gorenstein degeneration cannot acquire a different normal klt $K$-trivial central fibre, at any Picard number. This excludes a whole proposed source of endpoint selection: a nontrivial weighted or Rees degeneration of the section ring of one fixed polarized variety cannot itself supply a canonical Calabi–Yau endpoint.

There is an actual universal hyperplane degeneration, but its cone has log discrepancy $-1$. Its explicit semistable model has a relative log MMP returning the original product. A separate corollary gives a uniform Hodge budget for the specified smooth-del-Pezzo divisorial path, so inverse transitions of that type would be useful if they could be produced.

## Baseline and distinction

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$.

[bounded-endpoint-production.md](bounded-endpoint-production.md) already proves the divisor-to-fibration criterion, the extendable-central-divisor criterion, and the bounded-central-smoothing lemma. [primitive-endpoint-production.md](primitive-endpoint-production.md) records the projective-bundle obstruction and the conditional Fano cone-smoothing and categorical-host criteria. Those results are baseline here.

This note makes two further distinctions.

* A section-ring construction that keeps every punctured fibre polarized-isomorphic to $(X,H)$ is isotrivial. A general deformation of $X$ need not be isotrivial, even though its smooth fibres belong to the same deformation class.
* A normal canonical Calabi–Yau central fibre is much stronger than a central fibre with trivial dualizing sheaf. The explicit construction below has the latter property and fails even log canonicity.

The supplied generalized minimal-model and log-abundance papers remain accepted at their specified versions and hypotheses. They do not invalidate separatedness, and their existence conclusions do not supply a new non-isotrivial family.

## Isotrivial canonical limits are trivial

Let $R$ be a characteristic-zero discrete valuation ring with algebraically closed residue field $\mathbf C$, uniformizer $t$, and fraction field $K$. One may take the local ring of a smooth complex pointed curve. Let

$$
\pi:(\mathcal X,\mathcal L)\longrightarrow\operatorname{Spec}R
$$

be a flat projective family with normal total space, relatively ample line bundle $\mathcal L$, and $\mathbf Q$-Cartier relative canonical divisor. Assume that its special fibre $Z$ is normal and klt, that $K_Z\sim_{\mathbf Q}0$, and that there is a polarized generic isomorphism

$$
(\mathcal X_K,\mathcal L_K)\simeq(X,H)_K.
$$

**Theorem.** The generic isomorphism extends to an isomorphism

$$
\boxed{\mathcal X\simeq X\times\operatorname{Spec}R.}
$$

A common positive power of the polarizations is identified. In particular, $Z\simeq X$.

**Proof.** Choose $m$ so that $mH$ is very ample, and choose a smooth divisor $B\in|mH|$ on $X$. Under the generic isomorphism, its section is a rational section of $\mathcal L^m$. The module $\pi_*\mathcal L^m$ is a finite torsion-free $R$-module. Multiply the section by a suitable power of $t$ so that it belongs to this module but not to $t\pi_*\mathcal L^m$.

Its restriction to $Z$ is nonzero. Indeed, the kernel of restriction on global sections is exactly $t\pi_*\mathcal L^m$, by the exact sequence for the Cartier fibre. Because $Z$ is integral, the restricted section cuts out an effective Cartier divisor $B_0$; the section on $\mathcal X$ cuts out a relative effective Cartier divisor $\mathcal B$ with no whole fibre component.

Choose one sufficiently small positive rational $\epsilon$ so that both $(Z,\epsilon B_0)$ and $(X,\epsilon B)$ are klt. Their log canonical divisors are ample:

$$
K_Z+\epsilon B_0\sim_{\mathbf Q}\epsilon m\mathcal L|_Z,
\qquad
K_X+\epsilon B\sim_{\mathbf Q}\epsilon mH.
$$

After restricting to the pointed base if necessary, $K_{\mathcal X/R}+\epsilon\mathcal B$ is relatively ample. Thus the original family and the product family, furnished with these boundaries, are two extensions of the same generic log pair.

To spell out the separatedness hypothesis, inversion of adjunction makes

$$
(\mathcal X,\epsilon\mathcal B+Z)
$$

log canonical near the central fibre. For any divisorial valuation $E$ centred over that fibre, ordinary discrepancies satisfy

$$
a(E;\mathcal X,\epsilon\mathcal B)
=a(E;\mathcal X,\epsilon\mathcal B+Z)+\operatorname{ord}_E(Z)
\ge -1+\operatorname{ord}_E(Z)\ge0.
$$

The same holds for the product family. Hence every divisor with negative discrepancy for either small-boundary total pair dominates the base. [Kollár, Families of Varieties of General Type, August 30, 2021 draft, Theorem 2.47 and §2.46](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook.pdf#page=93) now extends the generic isomorphism. The inversion input is [Kawakita, Inversion of adjunction on log canonicity, main theorem, version 2](https://arxiv.org/pdf/math/0511254v2). Forgetting the auxiliary boundaries proves the assertion. Since $\mathcal B$ and the product boundary represent the corresponding $m$th polarization powers, those powers are identified as well. $\square$

The theorem assumes a generic polarized isomorphism. If a family is only known to become polarized-isotrivial after a finite base change, apply it to that base change. A test configuration already has the generic trivialization built into its definition.

This argument uses actual Cartier sections on an actual family. It neither constructs a smoothing from a tangent vector nor assumes that a prescribed boundary section extends without modification. Multiplication by the uniformizer and removal of a whole-fibre factor are exactly what produce the required relative Cartier divisor.

### Consequence for a rigid threefold

Suppose $h^{2,1}(X)=0$. A connected smooth family of strict Calabi–Yau threefolds containing $X$ is locally trivial: its deformation tangent space is

$$
H^1(X,T_X)\simeq H^{2,1}(X)=0.
$$

With a relative polarization, the isomorphism monodromy is finite. The polarized automorphism group is of finite type and has zero tangent space, because $H^0(X,T_X)\simeq H^0(X,\Omega_X^2)=0$. A finite base change therefore trivializes the polarized family.

It follows that an actual projective $\mathbf Q$-Gorenstein degeneration of such a rigid smooth family, with normal canonical $K$-trivial central fibre, has central fibre isomorphic to $X$. In particular, a rigid $X$ cannot initiate a nontrivial inverse transition through a central fibre in that category.

If it also has Picard number one, the classical no-contraction argument excludes forward projective birational transitions as well. This is a conditional structural statement; no existence claim for the simultaneous rank-one rigid sector is made.

## The universal principal Rees degeneration

There is a genuine global construction which explains why a canonical-ring argument can look promising while missing the required singularity class.

Choose a sufficiently positive very ample, normally generated line bundle $H$ and put

$$
R(X,H)=\bigoplus_{n\ge0}H^0(X,nH)=:R.
$$

Choose $s\in R_1$ with smooth zero divisor $S$. Write $L=H|_S$. Adjunction gives $K_S=L$.

For all integers $k$, Kodaira vanishing, Serre duality, and the strict Calabi–Yau vanishings give

$$
H^1(X,kH)=H^2(X,kH)=0.
$$

Thus $R$ is Cohen–Macaulay with graded canonical module $\omega_R\simeq R$. The section sequence also identifies

$$
R/(s)\simeq\bigoplus_{n\ge0}H^0(S,nL).
$$

Define the graded $\mathbf C[t]$-algebra

$$
\mathcal R=R[t,u]/(tu-s),
\qquad \deg t=0,\quad \deg u=1.
$$

Since $s$ is a non-zero-divisor, $\mathcal R$ embeds into $R[t,t^{-1}]$ by $u\mapsto s/t$ and is $\mathbf C[t]$-torsion-free. Therefore

$$
\mathcal X=\operatorname{Proj}_{\mathbf C[t]}\mathcal R
\longrightarrow\mathbf A^1
$$

is flat and projective. Every fibre with $t\ne0$ is polarized-isomorphic to $(X,H)$. The central fibre is the normal projective cone

$$
Z=\operatorname{Proj}\bigl((R/(s))[u]\bigr)
$$

over $(S,L)$. This is the section-ring form of the sweeping-out-the-cone construction; see [Pinkham, Deformations of algebraic varieties with $\mathbf G_m$ action, Remark 7.6(iii)](https://www.numdam.org/item/AST_1974__20__1_0.pdf#page=46).

The canonical-module shifts cancel:

$$
\omega_{R/(s)}\simeq(R/(s))(1),
\qquad
\omega_{(R/(s))[u]}\simeq(R/(s))[u].
$$

Consequently $\omega_Z\simeq\mathcal O_Z$. Nevertheless, $Z$ is not log canonical.

Indeed, blow up the cone vertex. The exceptional divisor is $E\simeq S$ with $E|_E=-L$. If

$$
K_{\widetilde Z}=f^*K_Z+aE,
$$

adjunction on $E$ gives

$$
L=K_S=(K_{\widetilde Z}+E)|_E=-(a+1)L.
$$

Hence

$$
\boxed{a=-2,\qquad A(E;Z,0)=a+1=-1.}
$$

Thus the construction gives an actual isotrivial smoothing of a dualizing-trivial non-lc cone. It does not give a canonical Calabi–Yau degeneration to which the bounded canonical endpoint argument applies.

### The corresponding relative log MMP returns the source

The deformation-to-the-normal-cone model is

$$
g:W=\operatorname{Bl}_{S\times\{0\}}(X\times\mathbf A^1)
\longrightarrow X\times\mathbf A^1.
$$

Its reduced central fibre is

$$
W_0=X'\cup P,\qquad
X'\simeq X,\qquad
P=\mathbf P_S(\mathcal O_S\oplus N_{S/X}),
$$

with double locus $S$. The centre has codimension two, so

$$
K_{W/\mathbf A^1}=P,\qquad
K_W+W_0\equiv_{\mathbf A^1}P.
$$

A ruling curve $\ell$ of $P\to S$ satisfies $P\cdot\ell=-1$. The morphism $g$ is therefore an explicit $(K_W+W_0)$-negative divisorial contraction to the product, where the log canonical divisor is relatively trivial. This is an actual terminating relative log MMP, with the original $X$ as its central model.

The other contraction, which contracts $X'$ and produces the Rees cone, has the opposite sign for this log MMP:

$$
(K_W+W_0)|_{X'}=S=H.
$$

The accepted MMP cannot turn the existence of the non-lc Rees cone into a forced different canonical endpoint. The displayed program already terminates at the product, and any isotrivial polarized normal canonical $K$-trivial replacement satisfying the earlier theorem is again the product.

## A controlled divisorial direction is available

There is a useful Hodge budget for one enlarged transition class. It does not require a new local smoothing calculation.

Use the inherited [Type-II smoothing gain table](../../calabi-yau-threefold-hodge-bounds/work/type-ii-smoothing-depth.md#positive-case), with its recorded pending-review status and primary source [Kapustka–Kapustka, Theorem 3.3 and Remark 3.6](https://arxiv.org/pdf/math/0703810). For every actual primitive type-II transition whose exceptional surface is a **smooth** del Pezzo surface and whose smoothing exists,

$$
\Delta h^{1,1}=-1,\qquad
1\le g:=\Delta h^{2,1}\le29.
$$

The upper bound in this paragraph is not asserted for arbitrary singular or nonnormal exceptional surfaces.

**Corollary.** Suppose a collection of initial smooth threefolds has

$$
h^{1,1}\le R,\qquad h^{2,1}\le H.
$$

Allow arbitrary finite forward chains of the just-specified primitive type-II transitions, with smooth deformation and flops between stages. Every resulting smooth threefold $Y$ satisfies

$$
\boxed{h^{1,1}(Y)+h^{2,1}(Y)\le H+29R-28.}
$$

**Proof.** At each step, the change in $h^{2,1}+29h^{1,1}$ is $g-29\le0$. Deformation and flops preserve this expression. Since $h^{1,1}(Y)\ge1$,

$$
h^{1,1}(Y)+h^{2,1}(Y)
\le H+29R-28h^{1,1}(Y)
\le H+29R-28.
$$

The number of transitions is at most $R-1$, by the exact Picard drop. $\square$

In particular, if a rank-one threefold can reach a bounded fibred class by traversing only these type-II arrows backwards, its Hodge numbers are bounded: reverse the path and apply the corollary. This provides a legitimate controlled inverse direction. No such inverse transition is constructed for an arbitrary rank-one $X$ here.

An arbitrary zigzag is different. Oppositely oriented arrows with different gains do not give a single monotone expression, and the displayed estimate does not control repeated changes of orientation. Likewise, adding unrestricted small transitions introduces smoothing gains not bounded above by this del-Pezzo table.

## The remaining selector

The Picard-number-one production problem has not become a local deformation problem. The canonical ring of $K_X$ is trivial data, while a section ring $R(X,H)$ retains the unbounded integral polarization degree. A nontrivial isotrivial filtration cannot remove that difficulty by producing a different normal canonical central fibre.

A successful use of these routes must therefore supply at least one genuinely new global input:

* an actual non-isotrivial projective family whose central models lie in a bounded algebraic class;
* an actual inverse transition of a controlled type leading toward an already bounded class;
* a bounded integral polarization, or the stronger ambient realization required by the earlier Fano smoothing or host criteria.

The relative MMP processes a supplied family, and abundance processes a supplied adjoint. Neither presently supplies this selector for the nonfibred rank-one class. The explicit Rees construction and separatedness theorem show why isotrivial canonical-ring degenerations cannot substitute for it. No formal smoothing, tangent-space globalization, or globally glued divisor is assumed.
