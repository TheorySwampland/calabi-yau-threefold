# Rational nef transport through a smoothing

Research date: 2026-10-16. Status: new numerical consequence of the relative minimal-model construction, pending independent mathematical review. This note tracks the polarization after positivity repair. It separates preservation of a rational numerical pair from the additional integrality needed to bound the minimum movable volume explicitly.

Batch-thirty-one update: [transition-defect repair](transition-defect-repair-index.md) bounds the actual integralizing index by B(ρ(X)−ρ(Z)), and by two when that difference is one. Actual primitive small-step chains have backward factor at most 8^h21(endpoint). General factor-one transport and primitive factorization of arbitrary faces remain open.

Batch-thirty update: [the crepant extraction index theorem](crepant-index-smoothing-transport.md) bounds the actual repaired class by a Cartier multiple at most $B(\rho(X)-1)$, with $B(0)=1$ and $B(r)=18^{2^r}/3$ for $r\ge1$. Fixed target numerical data therefore give a uniform, non-effective repair-index bound. The numerical transport proved here is unchanged; an explicit source-rank bound and factor-one monotonicity remain open.

## Result

Let

\[
X\longrightarrow Y\rightsquigarrow Z
\tag{1}
\]

be an actual projective small transition of smooth strict complex Calabi–Yau threefolds, with isolated terminal Gorenstein central singularities. The smoothing may be a projective analytic disc family, and $Z$ is a named actual smooth fibre. Suppose a smooth Calabi–Yau threefold $Z'$ birational to $Z$ has a nef and big Cartier divisor $L$. Put

\[
d=L^3>0,\qquad c=c_2(Z')\cdot L.
\tag{2}
\]

Then there exist a smooth projective Calabi–Yau threefold $X'$ birational to $X$ and a nef and big rational Cartier divisor $P$ on $X'$ such that

\[
\boxed{P^3=d,\qquad c_2(X')\cdot P=c.}
\tag{3}
\]

There is a positive integer $m$, depending on the particular degeneration and its relative modification, such that $mP$ is Cartier and

\[
h^0\bigl(X',n(mP)\bigr)
=\frac{m^3d}{6}n^3+\frac{mc}{12}n
=h^0(Z',nmL)
\quad(n\ge1).
\tag{4}
\]

Consequently,

\[
\boxed{\mu_{\mathrm{mov}}(X)\le m^3d,}
\tag{5}
\]

where $\mu_{\mathrm{mov}}$ is the minimum positive volume of an integral big movable class, defined in [movable-volume-saturation.md](movable-volume-saturation.md). Taking $L$ to realize $\mu_{\mathrm{mov}}(Z)$ on a nef flop model gives (5) with $d=\mu_{\mathrm{mov}}(Z)$.

No uniform bound for $m$ is proved here. Thus (5) is a bound conditional on the index of the repaired class, not an effective uniform transport theorem. In particular, it does not prove $\mu_{\mathrm{mov}}(X)\le\mu_{\mathrm{mov}}(Z)$.

The same rational transport statement applies when $Y$ is normal Gorenstein canonical with trivial canonical bundle and $X$ is any smooth projective Calabi–Yau model birational to $Y$. The isolated cDV and small-resolution assumptions are needed for the separate lossless integral Picard transport to the **original** central fibre; they are not needed in the relative construction used for (3).

## Generic nef data

First take an algebraic curve smoothing with a nef and big Cartier divisor $L_\eta$ on a smooth generic flop model. The construction in [relative-generic-model-replacement.md](relative-generic-model-replacement.md) uses generic bigness and movability up to its good minimal model. Generic very ampleness is needed only to identify a particular final ample model. Accordingly, stop before that final contraction and retain a rational divisor representing $L_\eta$.

This produces a projective flat family

\[
f^+:\mathcal Y^+\longrightarrow C
\]

with an irreducible normal Gorenstein canonical central fibre $Y^+$ birational to $Y$, and a rational Cartier divisor $\mathcal D^+$ that is nef and big over $C$. Its generic restriction is a nef transform of $L_\eta$ and has the same section ring, hence the same volume and Euler polynomial. The total space is $\mathbf Q$-factorial, its canonical divisor is relatively trivial, and the central fibre is Cartier.

Choose one positive integer $m$ for which $m\mathcal D^+$ is Cartier on a neighborhood of the whole central fibre. Such an integer exists for each construction: the total space is $\mathbf Q$-factorial and the relevant neighborhood is quasi-compact. The construction supplies no common value of $m$ as the degeneration varies.

The generic nef and big divisor is allowed to lie on a wall. Its section ring is unchanged by the generic small modifications. Vanishing on its smooth initial nef model computes the generic Euler polynomial even if an intermediate generic model is only terminal.

## Flat intersection, rather than volume semicontinuity

Set

\[
D_0=\mathcal D^+|_{Y^+}\in\operatorname{Pic}(Y^+)\otimes\mathbf Q.
\]

The restriction is defined by the Cartier multiple just chosen. Relative nefness makes $D_0$ nef. Flatness and the actual line bundle $m\mathcal D^+$ give

\[
\chi\bigl(Y^+,\mathcal O_{Y^+}(nmD_0)\bigr)
=\chi\bigl(\mathcal Y^+_\eta,
\mathcal O_{\mathcal Y^+_\eta}(nm\mathcal D^+_\eta)\bigr)
=\frac{m^3d}{6}n^3+\frac{mc}{12}n.
\tag{6}
\]

The leading coefficient gives

\[
D_0^3=d.
\tag{7}
\]

A nef rational divisor with positive top self-intersection is big, so its volume is exactly $d$. This conclusion is obtained only **after** relative nefness and global rational Cartierness are available.

For comparison, the original Cartier specialization may be big and nonnef, with volume strictly larger than its cube. The compact Schoen calculation in [integral-picard-small-smoothing.md](integral-picard-small-smoothing.md) has unchanged cube $126$ but central volume $261/2$. Upper semicontinuity gives a lower bound on its spaces of sections and does not give (7) as a statement about its volume. Running a divisor program on the original smooth source alone would preserve its own section ring, including any such jump. The relative construction instead compares the Cartier multiple on the final total space with its generic fibre through (6).

## Smooth crepant model

There is a projective crepant terminalization

\[
g:X'\longrightarrow Y^+.
\tag{8}
\]

Here one uses the three-dimensional terminalization construction, or the extraction form of [BCHM, Corollary 1.4.3](https://arxiv.org/pdf/math/0610203#page=10), extracting the finitely many discrepancy-zero divisors on a resolution and leaving a terminal $\mathbf Q$-factorial model. The variety $X'$ is a terminal minimal Calabi–Yau threefold birational to the original smooth $X$. Three-dimensional flop factorization and preservation of analytic singularities under flops therefore make $X'$ smooth; these precise inputs are recorded in [bounded-birational-cy-model.md](bounded-birational-cy-model.md), using [Kollár, *Flops*, Theorem 4.9 and Corollary 4.11](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf).

Define

\[
P=g^*D_0.
\tag{9}
\]

It is nef and big, and $mP$ is Cartier. The central canonical singularities are rational, so $g_*\mathcal O_{X'}=\mathcal O_{Y^+}$ and $R^ig_*\mathcal O_{X'}=0$ for $i>0$. Projection formula identifies the Euler characteristic in (6) with that of $nmP$ on $X'$. Comparing its smooth Calabi–Yau Riemann–Roch polynomial proves both equalities in (3). Kawamata–Viehweg vanishing for $nmP$ then proves (4).

Strict transform along the smooth flop chain from $X'$ to $X$ turns $mP$ into an integral big movable class and preserves its section ring. This proves (5).

## A named fibre and an analytic family

The preceding argument can be used with the data in the result without replacing $L$ by an uncontrolled multiple. First extend a finite smooth flop chain from $Z$ to $Z'$ over a neighborhood of the named fibre. The full deformation transport used in [analytic-smoothing-polarization-algebraization.md](analytic-smoothing-polarization-algebraization.md) supplies this step. Extend $L$ on the target family using $H^2(\mathcal O)=0$.

Choose one generated multiple $kL$ on $Z'$. Vanishing, base change, and the evaluation map show that this same multiple is generated on every fibre of one smaller neighborhood. The constant positive cube then makes $L$ nef and big there. All its positive-power Euler polynomials, and by vanishing all its positive-power dimensions of sections, remain those in (2).

To retain this line bundle in the algebraic-curve replacement, give the smooth target two auxiliary very ample embeddings, by $A$ and $A\otimes L$, after choosing $A$ sufficiently positive. In their product of projective spaces, the given line bundle is the restriction of

\[
\mathcal O(-1,1).
\tag{10}
\]

Record this product embedding together with the source embedding and the birational graph in the Hilbert parameter used by the analytic replacement lemma. Flat multidegree stratification fixes the Euler polynomial of (10). Restrict further to the smooth Calabi–Yau locus where its $k$th power has vanishing higher cohomology and surjective evaluation. These are open conditions near the actual target family: cohomology semicontinuity gives the first, and properness of the evaluation cokernel gives the second. Thus every retained target has a nef and big line bundle with the original pair $(d,c)$.

The identity-principle and curve-selection argument of the cited lemma now gives an algebraic curve degeneration with exactly the same central variety $Y$ and a generic smooth birational model carrying this nef and big $L_\eta$. A finite function-field extension may be used to select the generic diagram. The two auxiliary embedding degrees and the degree of this extension need no uniform bound for the present existence statement.

This records $L$ itself as (10). The integer $k$ is used only to impose an open generation condition. It does not replace $L$ in (2) or multiply the rational volume in (3). The later index $m$ arises from the relative minimal model and is a different integer.

## Where an integral bound would enter

There are three distinct lattices or classes in the argument.

* In the isolated cDV setting, the named smooth-fibre Picard class transports integrally to the original $Y$ and pulls back integrally to $X$, by [integral-picard-small-smoothing.md](integral-picard-small-smoothing.md). This does not imply nefness or preservation of its dimensions of sections.
* The relative divisor program gives a nef rational Cartier class on the modified central $Y^+$. Its cube is fixed by the flat Cartier multiple in (6).
* The pullback $P$ on the smooth crepant model need not be known to lie in its integral Picard lattice. A bound on an integer making $P$ integral would convert (3) into the explicit bound (5).

The construction in [small-smoothing-positivity-index.md](small-smoothing-positivity-index.md) exhibits actual index-two behavior in a projective-over-affine nodal smoothing. After a crepant fourfold flop, the repaired rational class has degree $1/2$ on a proper curve in a smooth crepant central model. This is a numerical obstruction to integral transport in that relative model, not merely a choice of a fractional divisor representative.

That example is noncompact. It proves neither an increase of $\mu_{\mathrm{mov}}$ for compact Calabi–Yau threefolds nor the absence of a different integral class with volume at most $d$. It also gives no unbounded-index sequence. For a compact situation in which $2P$ is globally Cartier, the sufficient volume bound from this particular repair is $8d$; necessity of that factor is not asserted.

Thus two genuine ways to strengthen the theorem remain: control an integral multiple of a repaired class uniformly, or choose a different integral movable class whose volume is bounded directly. The birational boundedness theorem from the preceding batch already supplies an existential bound by a different route; the unresolved point here is a numerical bound extracted from the actual transported polarization.
