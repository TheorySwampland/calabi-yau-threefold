# Primitive Castelnuovo pencil descent

Date: 2026-10-23. Status: new synthesis of the accepted primitive conductor inequality with surface-pencil geometry and primary classification results, pending separate mathematical review. The argument excludes irregular canonical resolutions and the first two Castelnuovo lines. It does not bound the remaining regular branch.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, and let $L$ be numerically primitive and ample. Put

$$
d=L^3\ge730,\qquad c=c_2(X)L\ge2d,\qquad
r=h^0(X,L)=\frac{2d+c}{12}.
$$

Take a general integral stable member $D\in|L|$, let $q:Z\to D$ be the smooth boundary resolution from [the conductor inequality](primitive-conductor-canonical-volume-bound.md), and let $\mu:Z\to S$ be its smooth minimal model. Write

$$
p=p_g(S),\qquad v=K_S^2,\qquad
e=L\cdot T,
$$

where $T$ is the reduced nonnormal locus of $D$. Then:

* $p=r-1$ and $q(S)=0$.
* $S$ has no morphism to a smooth curve with connected general fibre of genus at most four.
* $v\ge3p-5$. If $v=3p-5$, the canonical system of $S$ is not base point free.
* If $D$ is normal, it has only Du Val singularities, and $v=d$.

The resulting numerical reduction is

$$
\boxed{0\le c-2d\le32.}
\tag{1}
$$

More precisely, put $j=(c-2d)/4$ and $\delta=d-v$. Both are nonnegative integers, and

$$
\boxed{j+\delta\le8.}
\tag{2}
$$

Together with the accepted conductor bound $e\le2$, this gives:

| Reduced conductor degree | Further necessary condition |
| --- | --- |
| $e=0$ | $D$ is Du Val and $\delta=0$ |
| $e=1$ | $\delta\ge4$ and $c-2d\le16$ |
| $e=2$ | $c=2d$, $\delta=8$, $v=3p-5$, and $|K_S|$ is not base point free |

The degree-two row has an additional isotropic boundary described below. None of these statements turns the remaining regular surfaces into a bounded family.

## The canonical volume deficit

The accepted resolution has

$$
A=q^*(L|_D)=K_Z+\Gamma,
$$

with $\Gamma$ reduced and effective. Write

$$
K_Z=P+E,\qquad P=\mu^*K_S,\qquad Q=E+\Gamma.
$$

Here $E$ is the effective integral exceptional divisor of the sequence of blowups inverse to $\mu$. In particular,

$$
A=P+Q,\qquad A^2=d,\qquad P^2=v,
\qquad A,P\text{ nef and big},\qquad Q\ge0.
\tag{3}
$$

The earlier argument gives a birational canonical map on $S$, $p\ge r-1$, and

$$
3r-10\le v\le d,\qquad
0\le\delta=d-v\le10,\qquad e\le2.
\tag{4}
$$

One also has equality $p=r-1$. The established lifting of the restricted ambient sections gives $H^0(D,\omega_D)\hookrightarrow H^0(Z,K_Z)$. In the other direction, the birational trace gives an injection $H^0(Z,K_Z)\hookrightarrow H^0(D,\omega_D)$. In the nonnormal case this can also be seen on the normalization: a holomorphic two-form on $Z$ has no generic pole along the conductor, so its residue is zero and it satisfies the descent condition of [Liu–Rollenske, Proposition 2.6, p. 5](https://arxiv.org/pdf/1307.1999#page=5). Thus

$$
p=r-1\ge243,\qquad
d=3p+3-j,\qquad
v-3p=3-j-\delta.
\tag{5}
$$

This uses the minimal canonical volume $v$, not the possibly smaller self-intersection $K_Z^2$.

## A small-genus pencil makes the boundary vertical

Suppose $S$ has a morphism $f_S:S\to B$ with connected general fibre of genus $g\le4$. For the moment assume that $B$ is rational or elliptic. General type excludes $g\le1$. Pull the fibration back to $Z$, and let $F$ be its general fibre. Then

$$
F^2=0,\qquad PF=2g-2=:k\le6,
\qquad a:=AF=k+QF\in\mathbf Z_{\ge k}.
$$

The Hodge-index inequality for the three classes $A,P,F$ is

$$
2(AP)ak-dk^2-va^2\ge0.
$$

Since $AP\le d$ by (3), this implies

$$
\boxed{d(a-k)^2\le\delta a^2\le10a^2.}
\tag{6}
$$

If $a\ge k+1$, then $a/(a-k)\le k+1\le7$, so (6) would give $d\le490$. Therefore

$$
a=k,\qquad QF=0.
\tag{7}
$$

Every component of $Q$, including every conductor or discrepancy-boundary component, is vertical.

We must also handle a resolution-exceptional curve $C$ outside $Q$. Since $AC=0$, nefness of $P$ and effectivity of $Q$ give $PC=QC=0$. The curve is not contracted by $\mu$, and $EC=0$ makes it disjoint from the exceptional locus of $\mu$. Its image on $S$ has canonical degree zero. Hodge index and adjunction therefore make that image, and $C$, a smooth rational $(-2)$-curve. In the negative definite space orthogonal to $A$, Cauchy–Schwarz gives

$$
(FC)^2\le(-C^2)\frac{(AF)^2}{d}
=\frac{2a^2}{d}\le\frac{72}{730}<1.
\tag{8}
$$

Thus $FC=0$. All exceptional curves of $Z\to\overline D$ are vertical, where $\overline D$ is the normalization of $D$. Since $\overline D$ is normal, the fibration descends to a morphism $\overline f:\overline D\to B$. For example, the graph construction gives a finite birational projection to $\overline D$, which is an isomorphism.

## The reduced conductor permits bounded-degree descent

Let $\overline T\subset\overline D$ be the conductor. Both conductor schemes are reduced, and the normalization-conductor square is an actual pushout; see [Liu–Rollenske, §2.1 and the diagram following Theorem 2.3, pp. 4–5](https://arxiv.org/pdf/1307.1999#page=4). This is the conductor of the stable section, not a possibly thick base ideal on $X$.

By (7), each component of $\overline T$ maps to a point of $B$. The normalization is finite, so every such component has positive integral $L$-degree. Since the conductor maps generically two-to-one onto $T$,

$$
\#\operatorname{Irr}(\overline T)\le
\deg_{L}\overline T=2e\le4.
\tag{9}
$$

Choose a finite morphism $h:B\to\mathbf P^1$ of degree at most four taking all these, at most four, points to the same value. If $B=\mathbf P^1$, a section vanishing at the marked points and a second section avoiding those zeros give such a pencil in $\mathcal O_{\mathbf P^1}(n)$, with $n\le4$. If $B$ is elliptic, use an effective divisor containing the marked points and of degree between two and four. Its line bundle is globally generated; its defining section and a section avoiding its finite zero set give the required pencil. With no marked points, use degree one or two respectively.

The composite $h\overline f$ is constant as a morphism on the reduced scheme $\overline T$. The conductor pushout consequently gives

$$
\varphi:D\longrightarrow\mathbf P^1.
$$

A general fibre avoids the conductor and the finitely many singular points relevant to the resolution. Its total $L$-degree is

$$
L\cdot F_\varphi=(\deg h)a\le4\cdot6=24
<\sqrt d-1.
\tag{10}
$$

[Paoletti, Theorem 3.1, pp. 9–10](https://arxiv.org/pdf/alg-geom/9303005#page=9), therefore extends this free pencil on the reduced irreducible ample Cartier divisor $D$ to a morphism $X\to\mathbf P^1$. The singular-Cartier elementary-transform scope is also explained in [canonical-section-pencil-descent.md](canonical-section-pencil-descent.md#the-pencil-lemma-for-a-singular-cartier-section). Such a morphism contradicts $\rho(X)=1$: a nonzero fibre divisor has square zero, whereas every nonzero nef divisor class is a positive multiple of the ample class $L$.

We have proved that no free genus-at-most-four pencil with rational or elliptic base can occur on $S$. The finite base change by $h$ is essential: the original pencil need not respect the two conductor branches.

## The irregular case is excluded

Suppose $q(S)>0$. Castelnuovo's irregular form gives

$$
v\ge3p+q(S)-7.
$$

Together with $v\le d\le3p+3$, it gives $q(S)\le10$. If the Albanese image were a surface, [Pardini's Severi inequality, Theorem 2.1, p. 2](https://arxiv.org/pdf/math/0403170#page=2), would imply

$$
3p+3\ge v\ge4\chi(\mathcal O_S)=4(p-q(S)+1),
$$

forcing $p\le4q(S)-1\le39$, contrary to (5). Hence the Albanese image is a curve.

[Konno, *Non-hyperelliptic fibrations of small genus and certain irregular canonical surfaces*, Theorem 6.1, printed p. 590](https://www.numdam.org/item/ASNSP_1993_4_20_4_575_0.pdf#page=17), applies to a minimal surface whose canonical map is birational. It gives

$$
v\ge3\chi(\mathcal O_S)+10(q(S)-1)
=3p+7q(S)-7.
$$

Consequently $q(S)=1$. Since $p\ge243$,

$$
v\le3p+3<\frac{10}{3}p
=\frac{10}{3}\chi(\mathcal O_S).
$$

The same theorem makes the Albanese fibration nonhyperelliptic of genus three. Its base is elliptic, so (6)–(10) give a contradiction. Thus $q(S)=0$.

Any morphism from $S$ to a positive-genus curve would inject its holomorphic one-forms into those of $S$. Every remaining free pencil has rational base, so the preceding descent argument excludes every free pencil of genus at most four.

## A normal section is canonical

Suppose $D$ is normal. Its singularities are isolated. The restriction sequence on $X$ and vanishing give $H^1(D,\mathcal O_D)=0$. Leray for $q:Z\to D$ then gives

$$
0\longrightarrow H^1(Z,\mathcal O_Z)
\longrightarrow H^0(D,R^1q_*\mathcal O_Z)
\longrightarrow H^2(D,\mathcal O_D)
\longrightarrow H^2(Z,\mathcal O_Z)\longrightarrow0.
$$

The first group vanishes by regularity, and the final two groups have equal dimension $r-1$ by (5). Hence $R^1q_*\mathcal O_Z=0$. Thus $D$ has rational singularities. A rational Gorenstein surface singularity is Du Val; equivalently, the noncanonical simple-elliptic and cusp cases of the Gorenstein log-canonical classification have nonzero local geometric genus. The resolution is consequently crepant, $A=K_Z$ is nef, and $v=d$.

This closes the normal noncanonical case through a new argument. Normality alone was not sufficient in the earlier conductor note.

## The first two Castelnuovo lines are excluded

The following primary classification results concern the smooth minimal surface $S$ and its own canonical system.

* If $v=3p-7$ and $p\ge8$, [Ashikaga–Konno, *Algebraic surfaces of general type with $c_1^2=3p_g-7$*, Lemma 1.1, §1.4 and Theorem 1.5, pp. 518–521](https://www.jstage.jst.go.jp/article/tmj1949/42/4/42_4_517/_pdf/-char/en), make the canonical system free and leave the rational-scroll case. The canonical map lifts holomorphically to the scroll's $\mathbf P^2$-bundle model. The surface is a relative plane quartic, giving a free genus-three pencil.
* If $v=3p-6$ and $p\ge12$, Konno's classification again makes the canonical system free and gives a free genus-three pencil. The free-pencil statement is explicit in Proposition 5.6(1); Lemma 1.3, Theorem 4.2 and §6 exclude the exceptional low-$p$ cases. See [the author's institutional preprint, printed pp. 118–119 and 133–134, PDF pp. 122–123 and 137–138](https://eprints.lib.hokudai.ac.jp/dspace/bitstream/2115/5450/1/16.pdf#page=137), published as [*Algebraic surfaces of general type with $c_1^2=3p_g-6$*, Math. Ann. 290 (1991), 77–107](https://doi.org/10.1007/BF01459239).
* If $v=3p-5$, $p\ge14$, and $|K_S|$ is base point free, [Ciliberto–Mendes Lopes–Pardini, §3 and Theorem 3.5](https://arxiv.org/pdf/0706.1784#page=7), give a free genus-three pencil. Their assumption that the canonical map is a morphism must be retained.

The free-pencil exclusion applies to all three statements. Hence

$$
v\ge3p-5,
\qquad
v=3p-5\Longrightarrow |K_S|\text{ is not base point free}.
\tag{11}
$$

Equations (5) and (11) prove (1)–(2). The prior conductor inequality also gives

$$
\delta=d-v\ge4e-\frac{4e^2}{d}.
$$

For $e=1,2$, integrality and $d\ge730$ imply $\delta\ge4e$. Combining this with $j+\delta\le8$ gives the table.

## The degree-two conductor has an isotropic boundary

In the remaining $e=2$ case, $j=0$ and $\delta=8$, so $P^2=d-8$. Since $A\Gamma=4$,

$$
AP=d-AQ\le d-4.
$$

Hodge index gives $(AP)^2\ge d(d-8)>(d-5)^2$. Integrality forces

$$
AP=d-4,\qquad AQ=PQ=4,\qquad Q^2=0,\qquad AE=0.
\tag{12}
$$

Every component of $E$ is annihilated by both $A$ and $P$, so $Q$ is numerically orthogonal to the exceptional locus of $\mu$. The difference between $Q$ and the pullback of $R:=\mu_*Q=\mu_*\Gamma$ is exceptional and orthogonal to every exceptional curve. Negative definiteness makes that difference zero. Thus

$$
Q=\mu^*R,\qquad
R\ge0\text{ reduced},\qquad R^2=0,\qquad K_SR=4,
\qquad p_a(R)=3.
\tag{13}
$$

This is an actual reduced effective divisor, not a numerical pencil. Neither (13) nor its square zero establishes $h^0(S,\mathcal O_S(nR))\ge2$ or semiampleness. If it generated a free genus-three pencil, the preceding argument would exclude it. The residual case therefore retains precisely a possible rigid isotropic boundary, together with the nonfree canonical system on the $3p-5$ line.

## Remaining obstruction

The near-Castelnuovo reduction now leaves regular canonical surfaces with

$$
-5\le v-3p\le3,
$$

subject to the absence of every free genus-at-most-four pencil. The $-5$ endpoint requires a canonical base point. The primary classifications above do not supply a free pencil across the whole remaining interval; the related general quadric-hull assertion is explicitly a conjecture in Konno's §6.

For nonnormal sections, only total conductor degree one or the much narrower degree-two row remains. For normal sections, the new regularity argument supplies Du Val singularities, but no uniform bound on $d$ follows. A further theorem must either produce a free bounded-genus pencil on these regular survivors or control their remaining canonical base locus and isotropic boundary by another mechanism.

## Further consequence

The [semismooth conductor obstruction](semismooth-conductor-exclusion.md) now excludes every nonnormal survivor which is semismooth along its whole conductor, even if its normalization has isolated singularities elsewhere. The exact local correction budget is recorded there. The [Cartier ample-model transfer](minimum-volume-castelnuovo-descent.md) also removes Picard rank one for the corresponding nonfibred birational nef system.

## Current follow-up

The [conductor normality theorem](primitive-conductor-normality.md) now excludes both nonnormal rows in the primitive high-Chern setting of this note. A general section is normal Du Val and its canonical volume is exactly $d$. The row calculations remain useful on singular ample models at arbitrary rank, where [the moving-image refinement](canonical-image-base-defect-bound.md) forces one simple canonical base point in the conductor-degree-two row. No absolute bound for the surviving regular canonical interval is obtained.
