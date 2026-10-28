# Rational polarization transfer across a small transition

Date: 2026-10-28. Status: new reduction using a relative minimal-model program and threefold crepant terminalization; the argument below awaits separate mathematical review. It produces a rational nef-big class with the endpoint's exact numerical pair. A bound for its integral denominator remains missing.

## Result

Let

$$
f:X\longrightarrow Y=\mathcal Y_0,
\qquad \pi:\mathcal Y\longrightarrow (C,0)
\tag{1}
$$

be a projective small transition over a smooth complex curve germ. Assume:

* $X$ is a smooth connected projective strict Calabi–Yau threefold.
* $Y$ has isolated terminal Gorenstein singularities and $f$ is a smooth small crepant resolution.
* $\pi$ is a projective smoothing with smooth total space, irreducible reduced central fibre $Y$, and smooth strict Calabi–Yau general fibre $W$.

Work after shrinking the germ and, if necessary, an étale localization. Let $L$ be an integral nef-big line bundle on the general fibre, extended to the smoothing family. Put

$$
v=L^3,
\qquad c=c_2(W)L,
\qquad r=\rho(X)-\rho(W).
\tag{2}
$$

The extension condition holds for endpoint line bundles in this isolated-hypersurface setting, as explained below. It is not a demand for a simultaneous resolution of (1).

**Theorem.** There are a smooth projective threefold $X'$ obtained from $X$ by flops, a normal projective Gorenstein canonical threefold $Y'$, a crepant morphism

$$
g:X'\longrightarrow Y',
$$

and a rational nef-big divisor $P$ on $X'$ such that

$$
\boxed{P^3=v,\qquad c_2(X')P=c.}
\tag{3}
$$

Moreover,

$$
\boxed{\rho(Y')=\rho(W),\qquad \rho(X'/Y')=r.}
\tag{4}
$$

The divisor $P$ is the pullback of an integral Weil $\mathbf Q$-Cartier divisor on $Y'$. Its nonintegral coefficients can occur only along $g$-exceptional prime divisors. Their number is at most $r$.

For

$$
d=\min\{a\in\mathbf Z_{>0}:aP\text{ is an integral Cartier divisor on }X'\},
\tag{5}
$$

the actual integral class $dP$ satisfies

$$
(dP)^3=d^3v,
\qquad c_2(X')(dP)=dc.
\tag{6}
$$

Consequently, if $\mu(X)$ denotes the minimum positive integral movable volume, evaluated on smooth nef models, then

$$
\boxed{\mu(X)\le d^3v.}
\tag{7}
$$

In particular, $v<\mu(X)$ forces $d>1$, and

$$
d\ge\left\lceil\left(\frac{\mu(X)}v\right)^{1/3}\right\rceil.
\tag{8}
$$

If $g$ is small, then $P$ is integral and $\mu(X)\le v$. Thus a smaller endpoint polarization cannot be accounted for by a relative model whose central crepant resolution is still small. It forces a fractional correction along a crepant exceptional divisor of the new central model.

The same conclusion applies to a nef-big line bundle on a smooth flop model of $W$: transfer that line bundle to a movable-big divisor on $W$ and use the extension at the end of the proof. Thus $v$ may be taken to be $\mu(W)$, with $c$ its pairing on the chosen nef model.

## Input

The [entry](../ENTRY.md) and [input description](../input/README.md) were read fully for this continuation beyond `b151f8f`. No other research unit was used. The supplied papers remain accepted under their original hypotheses. No statement about a bounded Cartier index is added to them.

The standard minimal-model inputs used here are:

* [Birkar–Cascini–Hacon–McKernan, *Existence of minimal models for varieties of log general type*, Theorem 1.2 and Corollaries 1.4.2–1.4.3](https://arxiv.org/pdf/math/0610203): relative MMP with scaling for a big klt boundary, and projective crepant terminalization of a canonical variety.
* [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013): birational projective $\mathbf Q$-factorial terminal minimal models are connected by flops.
* [Kollár, *Flops*, Theorem 2.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf): a threefold flop preserves the analytic singularities, so a flop starting from a smooth threefold stays smooth.

Inversion of adjunction for a Cartier fibre, crepant invariance of discrepancies, rationality of canonical singularities, and formal existence for line bundles are used in their usual forms. The construction concerns a projective algebraic curve germ; passing to its completion below is only for the Picard-rank argument.

## Picard extension and the original numerical pair

An isolated complex three-dimensional hypersurface Milnor fibre has reduced cohomology only in degree three. The vanishing-cycle sequence therefore gives the integral specialization isomorphism

$$
H^2(Y,\mathbf Z)\simeq H^2(W,\mathbf Z).
\tag{9}
$$

Rational singularities and the small crepant resolution imply

$$
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
$$

The exponential sequence identifies the integral Picard groups with degree-two integral cohomology. Equivalently, after taking a small analytic representative, the smoothing total retracts onto the central fibre, while the corresponding coherent cohomology groups vanish. Thus an endpoint line bundle extends across the germ. The same extension is available formally, and in the projective algebraic deformation it is realized after étale localization. Only finitely many basis line bundles are needed in the rank argument below.

Let $\mathcal L$ be such an extension, and put $D=f^*(\mathcal L|_Y)$. Flatness, rational singularities, and projection formula give

$$
\chi(X,mD)=\chi(Y,m\mathcal L|_Y)=\chi(W,mL).
\tag{10}
$$

Riemann–Roch on the two smooth Calabi–Yau threefolds yields

$$
D^3=v,\qquad c_2(X)D=c.
\tag{11}
$$

Equation (11) does not assert positivity of $D$. The role of the relative construction is to obtain a nef class on a smooth source model without assuming that this direct specialization is movable.

The relative canonical bundle of $\mathcal Y$ is trivial after shrinking. Indeed its evaluation from the rank-one relative canonical pushforward is an isomorphism on the central fibre, where $K_Y\simeq\mathcal O_Y$, and hence on a neighbourhood. Fix this trivialization. Also $Y=\operatorname{div}(t)$ is principal on the local curve germ.

## Relative nef model

Represent the class of $\mathcal L$ by an effective rational divisor $B$ with no vertical component. To do this, use relative bigness to obtain a section of a suitable multiple after a base twist, and remove the central-fibre component. Over the local base that removed component is principal. Choose a sufficiently small positive rational $\epsilon$ so that $(\mathcal Y,\epsilon B)$ is klt.

Run a relative $(K_{\mathcal Y}+\epsilon B)$-MMP with scaling. Since $K_{\mathcal Y/C}\sim0$, this is a $B$-directed MMP. The big-boundary theorem gives a terminating choice.

Every step is small. A horizontal exceptional divisor of a $B$-negative contraction would restrict to a divisor on a general fibre swept out by curves of negative $L$-degree, contradicting generic nefness. A vertical exceptional divisor would be a fibre component. The central fibre is irreducible, and a negative exceptional locus is contained in $\operatorname{Supp}(B)$, which contains no fibre component. The same argument applies inductively after every step. There is no Mori-fibre-space output because the directed divisor is relatively big and pseudo-effective.

Thus the resulting sequence

$$
\mathcal Y\dashrightarrow\mathcal Y'
\tag{12}
$$

consists of $K$-crepant flops. For a generically nef input its steps are vertical, so they are isomorphisms over a general point of $C$. The final strict transform $\mathcal L'$ is an integral Weil $\mathbf Q$-Cartier divisor, nef over $C$. It need not be Cartier.

The final total space is $\mathbf Q$-factorial and terminal. Its canonical divisor remains trivial and Cartier: the crepant rational volume form has no divisorial zero or pole, and normality extends the resulting trivialization of the reflexive canonical sheaf. Terminal singularities are Cohen–Macaulay, so the total space is Gorenstein.

## Central fibre and its smooth crepant model

Initially $(\mathcal Y,Y)$ is plt by inversion of adjunction, since $Y$ is klt. On a common resolution of a step of (12), the pullbacks of the central fibres agree, because both are the divisor of the same base parameter $t$. The step is therefore crepant for $K_{\mathcal Y}+Y$, not just for $K_{\mathcal Y}$. The transformed pair remains plt.

Write $Y'=\mathcal Y'_0$. The total-space map is small, so the divisor of $t$ still has exactly one prime component with multiplicity one. A Cartier divisor in the Cohen–Macaulay total space has no embedded component. Hence $Y'$ is irreducible and reduced. The plt property gives normality. Adjunction gives

$$
K_{Y'}\simeq\mathcal O_{Y'}.
\tag{13}
$$

The total space is smooth in codimension two, so the different in adjunction vanishes at every codimension-one point of $Y'$. Thus $Y'$ is klt. Being Gorenstein, it is canonical. It need not be terminal, and its singular locus need not remain zero-dimensional.

Take a projective crepant $\mathbf Q$-factorial terminalization

$$
g:X'\longrightarrow Y'.
\tag{14}
$$

Both $X'$ and the original $X$ are projective terminal minimal models in the same birational class with trivial canonical divisor. Kawamata's theorem connects them by flops. Kollár's threefold smoothness theorem then shows that $X'$ is smooth. This is the reason a smooth model is available; smoothness of fourfold flops has not been assumed. Rational singularities and birational invariance on smooth resolutions show that $X'$ is strict Calabi–Yau and $H^1(\mathcal O_{Y'})=H^2(\mathcal O_{Y'})=0$.

Define

$$
A=\mathcal L'|_{Y'},\qquad P=g^*A.
\tag{15}
$$

These are $\mathbf Q$-Cartier restrictions and pullbacks. The divisor $A$ is nef. A sufficiently divisible multiple of $\mathcal L'$ is Cartier on a neighbourhood of the central fibre. Flatness of the projective family makes its cubic constant, so $A^3=v>0$. Hence $A$ and $P$ are big.

For every sufficiently divisible positive $m$, flatness and rational singularities give

$$
\chi(X',mP)=\chi(Y',mA)=\chi(W,mL).
\tag{16}
$$

Comparing the cubic and linear terms in the Calabi–Yau Riemann–Roch polynomial proves (3). This argument requires only a common Cartier multiple, not Cartierness of $A$ itself.

## Relative rank and location of the denominator

We show $\rho(Y')=\rho(W)$. First, a line bundle on $Y'$ extends uniquely through each infinitesimal thickening in $\mathcal Y'$, because $H^2(\mathcal O_{Y'})=H^1(\mathcal O_{Y'})=0$. Formal existence realizes it on the completed projective family. If its class becomes torsion on the geometric generic fibre, take a suitable power and a finite base extension that trivializes it there. The family remains normal with irreducible reduced central fibre: its fibres are geometrically normal, and normality is preserved after this base change. A line bundle trivial on the generic fibre is represented by a vertical Cartier divisor, necessarily a multiple of the principal central fibre. Its central restriction is trivial. This proves injectivity on rational Picard classes and gives

$$
\rho(Y')\le\rho(W).
\tag{17}
$$

For the reverse inequality, choose a basis of endpoint Picard classes and extend it on the original smoothing using (9). Take the strict transforms of representative divisors through (12). Since $\mathcal Y'$ is $\mathbf Q$-factorial, positive multiples are Cartier and restrict to line bundles on $Y'$. Their generic restrictions are the original independent endpoint classes. The injectivity just proved shows that their central classes are also independent. Thus $\rho(Y')\ge\rho(W)$.

Since flops preserve $\rho(X)$, (4) follows. The classes of the exceptional prime divisors of $g$ are independent in $N^1(X'/Y')$: an exceptional real divisor numerically trivial over $Y'$ is both relatively nef and relatively antinef, so the negativity lemma forces it to vanish. Consequently their number is at most $r$.

There is also an integrality observation. The integral Weil divisor $\mathcal L'$ is Cartier at the generic point of every divisor of $Y'$, because that point has codimension two in the terminal total space. Its restriction $A$ therefore has integral Weil coefficients. Write

$$
P=\widetilde A+\sum_{i=1}^{s}a_iE_i,
\qquad a_i\in\mathbf Q,
\qquad s\le r,
\tag{18}
$$

where $\widetilde A$ is the integral strict transform and the $E_i$ are the $g$-exceptional prime divisors. Since $X'$ is smooth, $\widetilde A$ is Cartier. Formula (18) locates every possible denominator on those exceptional divisors. If $s=0$, the pullback is already integral. Clearing the denominators in (18) proves (5)–(8).

The denominator in (5) is measured after pullback to the smooth source model. It can be smaller than a Cartier index on $Y'$ or on the fourfold total space. It is not identified with the original node detector's Brauer obstruction.

## Endpoint flop model

Suppose $L^+$ is integral nef-big on a smooth projective flop model $W^+$ of $W$, and let $M$ be its integral strict transform on $W$. Extend $M$ across the original family by (9). It is generically movable and big.

The same relative MMP applies. A horizontal divisorial contraction is still impossible: its generic exceptional divisor would be swept out by curves of negative degree for a movable class. A vertical divisorial contraction is excluded as before. Some flops can now be horizontal, but on a general fibre they are smooth threefold flops. The final generic transform is nef-big. Its sections agree with those of $L^+$ under the small modifications, for every common Cartier multiple. Vanishing and Riemann–Roch on the two smooth generic nef models therefore identify their cubic and second-Chern coefficients.

All the central-fibre and Picard-rank arguments above are unchanged. Equations (3) and (7) hold with

$$
v=(L^+)^3,\qquad c=c_2(W^+)L^+.
$$

This justifies applying the result to an actual minimum movable polarization on the endpoint, rather than silently assuming that the minimum is nef on the original endpoint model.

## Nodal smoothing representative

**Corollary.** For an actual projective nodal full transition $X\to Y\rightsquigarrow W$, the rational-transfer theorem applies to every pair in the endpoint's nef-model spectrum, even if the originally supplied smoothing arc has singular total space. One may first replace the arc by a transverse smoothing with smooth total space. This preserves $\mu(W)$ and the full second-Chern spectrum on its minimum nef models.

Indeed, the necessity direction of [Namikawa's Theorem 2.5](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=12), applied to the given projective small resolution, supplies a relation among all exceptional node curves with every coefficient nonzero. The nodal local-to-global deformation map identifies such a relation with a global first-order deformation whose local smoothing parameter is nonzero at every node; see also [Friedman–Laza, Theorem 5.8 and Corollary 5.10](https://arxiv.org/html/2203.04823v7#S5). The unobstructed Kuranishi space $B=\operatorname{Def}(Y)$ is smooth. Choose a curve through its origin with the resulting tangent vector. If $t_i$ is the smoothing coordinate of the $i$th node, then on this curve

$$
t_i(t)=a_it+O(t^2),\qquad a_i\ne0.
\tag{19}
$$

The local total space is given by a nondegenerate quadratic equation in four variables minus $t_i(t)$; (19) makes its derivative in the base direction nonzero at the central node. Hence the total space is smooth there. It is already smooth near the smooth locus of $Y$, so the whole total space is smooth after shrinking. Projectivity is preserved by extending an ample line bundle. If an algebraic curve germ is desired for the relative MMP, use a polarized algebraic versal chart: after a sufficiently high ample embedding, the forgetful map from embedded deformations is smooth, and a smooth algebraic curve can be chosen with the specified tangent vector. Thus the transverse representative fits the algebraic hypothesis of (1).

To compare endpoints, shrink $B$ to a connected smooth representative. The nonsmoothing locus is the proper analytic subset $\bigcup_i\{t_i=0\}$. Its complement is path connected: a proper complex analytic subset of positive complex codimension does not separate a sufficiently small connected complex ball. The original smoothing arc and the transverse arc both meet this complement. The universal family restricted to it is smooth and projective. Their sufficiently nearby endpoints are therefore smoothly deformation equivalent.

By [the closed joint-spectrum theorem](transition-cone-specialization.md), their spectra $\mathscr S_{\mathrm{bir}}$ agree. Given any endpoint nef-model pair $(v,c)$, choose a nef model of the transverse endpoint attaining the same pair and apply the rational-transfer theorem and its endpoint-flop-model extension. The source remains the original $X$, and the Picard drop $r$ is unchanged. This is equality of numerical spectra, not a claim that an individually marked endpoint line bundle stays nef throughout the connecting family. The corollary is asserted here for nodes; no analogous replacement of an arbitrary mixed cDV arc is inferred.

## Remaining cost

For a transition induced by a source minimizing polarization, the inherited source class supplies an endpoint nef-big candidate of volume $\mu(X)$. Hence $\mu(W)\le\mu(X)$. The new comparison gives the reverse estimate with its actual denominator:

$$
\boxed{\mu(W)\le\mu(X)\le d^3\mu(W).}
\tag{20}
$$

When $d=1$, the minimum volumes agree. When the endpoint minimum is smaller, (18) identifies necessary additional geometry: a crepant divisorial correction with a nonintegral coefficient. The rank of that correction is at most the actual Picard drop $r$, but no bound for its coefficients or common denominator has been proved here in terms of $r$, the exceptional curve count, or the Milnor sum.

Riemann–Roch integrality alone supplies no such bound. Since the endpoint pair satisfies $2v+c\equiv0\pmod{12}$, for every integer $d\ge1$,

$$
2d^3v+dc=d(2v+c)+2v(d^3-d)\equiv0\pmod{12}.
\tag{21}
$$

Thus the integral numerical pair in (6) automatically meets this congruence for every denominator. Nor can primitive divisorial-contraction index estimates be multiplied through the construction without controlling the intervening canonical models. No unbounded-family claim is made: the unresolved step is an upper bound for the denominator in the actual crepant contraction (14), with relative rank (4).
