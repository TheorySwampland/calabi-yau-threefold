# Algebraic replacement of an analytic smoothing with a bounded polarization

Research date: 2026-10-16. Status: new scoped deduction, pending independent mathematical review. This note replaces a projective analytic smoothing by an algebraic curve family with the same central variety and the same prescribed polarization polynomial on a smooth birational model of its generic fiber. The original analytic germ need not be algebraizable or preserved. Smooth central fibers are included.

## Result

Let

\[
f:\mathcal V\longrightarrow\Delta
\tag{1}
\]

be a flat projective morphism of complex analytic spaces over a connected disc, with distinguished point $0$. Projective means that a relative ample line bundle exists; projectivity of the individual fibers alone is not the hypothesis. Suppose the central fiber $Y$ is an irreducible normal projective Gorenstein canonical threefold with $\omega_Y\simeq\mathcal O_Y$, and the fibers $Z_t$ for $t\ne0$ are smooth strict projective Calabi–Yau threefolds. In particular this includes the isolated terminal case and the smooth central case.

Suppose that for one $t_1\ne0$ there is a smooth projective Calabi–Yau threefold $Z'_1$ birational to $Z_{t_1}$, together with a very ample line bundle $H'_1$ of Hilbert polynomial

\[
P(m)=\chi(Z'_1,(H'_1)^{\otimes m}).
\tag{2}
\]

Then there are a smooth connected algebraic curve $C$, a point $c_0\in C$, and a projective flat algebraic family

\[
g:\mathcal U\longrightarrow C
\tag{3}
\]

with the following properties:

* $\mathcal U_{c_0}\simeq Y$, as an actual complex projective variety.
* After removing finitely many points other than $c_0$, all other fibers are smooth strict projective Calabi–Yau threefolds.
* Over the function field $K=\mathbf C(C)$, the generic fiber $U_K$ has a smooth projective birational Calabi–Yau model $U'_K$ with a very ample line bundle $H'_K$ whose Hilbert polynomial is exactly $P$.
* The generic birational map is an isomorphism in codimension one. In particular the strict transform of $H'_K$ is big and movable and has the same section ring.

The construction is allowed to make a finite cover of an initially selected algebraic curve. Such a cover does not change the central fiber over a chosen complex point. It does not replace $H'_1$ by a multiple.

Consequently, if the polynomials in (2) range over a fixed finite set, the generic polynomials in (3) range over that same finite set. No bound on the original relative polarization, the degree of a graph, or the degree of the finite cover is required.

## Analytic Hilbert map

Choose a relative projective embedding after shrinking the original disc sufficiently to retain the central fiber and a chosen smooth fiber carrying the stated data. A high power of the given relative ample line bundle supplies

\[
\mathcal V\hookrightarrow\mathbf P^N\times\Delta.
\tag{4}
\]

If the named point has already been fixed in a representative of the germ, one can instead retain a connected neighborhood of a compact path from $0$ to that point. Relative Serre vanishing and triviality of a vector bundle over a disc give one embedding on a smaller such neighborhood. The argument below needs only a connected analytic parameter domain containing both neighborhoods.

Flatness makes the embedded Hilbert polynomial $Q$ constant. The analytic family (4) has a holomorphic classifying map

\[
h:\Delta\longrightarrow
\mathsf H^{\mathrm{an}},
\qquad
\mathsf H=\operatorname{Hilb}_{Q}(\mathbf P^N),
\qquad
h(0)=[Y].
\tag{5}
\]

This is precisely the analytic universal property in [Simpson, *Moduli of representations of the fundamental group of a smooth projective variety I*, Proposition 5.3, pp. 112–113](https://www.numdam.org/item/PMIHES_1994__79__47_0.pdf#page=67), applied to quotients of the structure sheaf of projective space. It is stronger than the assertion that each individual analytic fiber is algebraic.

We use $\mathsf H$ with its finite-type projective scheme structure. The map (5) need not be algebraic, and its Zariski closure need not be a curve.

## Transport near one smooth fiber

A birational map between the smooth projective Calabi–Yau threefolds $Z_{t_1}$ and $Z'_1$ factors into a finite chain of smooth projective flops. The full deformation-germ transport recorded in [birational-deformation-transport.md](birational-deformation-transport.md) extends this fixed chain near $t_1$. Its primary input is [Lutz, Lemma 3.4 and the proof of Proposition 5.4](https://arxiv.org/pdf/2410.05949).

Thus on a nonempty open subdisc $B$ near $t_1$ there is a smooth projective target family $\mathcal Z'\to B$, fiberwise birational and isomorphic in codimension one to $\mathcal V|_B$. The line bundle $H'_1$ extends because $H^2(Z'_1,\mathcal O)=0$, and its very ampleness persists after shrinking $B$. Denote the extension by $\mathcal H'$.

The Hilbert polynomial stays equal to (2). Kodaira vanishing gives $h^0(H'_1)=P(1)$, so a local frame of the direct image embeds the target family in a fixed projective space

\[
\mathcal Z'\hookrightarrow\mathbf P^M\times B,
\qquad M=P(1)-1.
\tag{6}
\]

The relative birational correspondence has a proper analytic graph. After restricting to a nonempty smaller open subset, its fibers are the graphs of the fiberwise birational maps and form a flat family. Its Hilbert polynomial $R$ with respect to $\mathcal O_{\mathbf P^N\times\mathbf P^M}(1,1)$ is therefore constant there. Only this one graph polynomial is used; it may depend on the original diagram.

Apply Simpson's analytic Hilbert universal property again, now to the target and to the graph. This gives a holomorphic parameterization of actual embedded birational diagrams on a nonempty analytic open subset of the original disc.

## Finite-type diagram parameter

The diagrams just obtained lie in a finite-type algebraic parameter space. One construction starts with the target Hilbert scheme $\operatorname{Hilb}_P(\mathbf P^M)$ and the relative Hilbert scheme of graph subschemes of the product of the universal source and target, with polynomial $R$.

Restrict and stratify so that:

* source and target fibers are smooth, geometrically integral, strict Calabi–Yau threefolds;
* the graph fiber $\Gamma$ is geometrically integral of dimension three;
* both projections from $\Gamma$ are birational;
* the induced birational map is an isomorphism in codimension one.

These are constructible conditions, with a direct description of the last two. For a projection $p:\Gamma\to X$, the intersection

\[
(p^*\mathcal O_X(1))^3=\deg X>0
\tag{7}
\]

forces dominance and then generic degree one. The analogous equality applies to the target projection $q:\Gamma\to X'$. The multidegrees are locally constant after finite flat stratification. Positivity in (7) excludes an image of dimension at most two.

For the codimension-one assertion, let $F_p,F_q$ be the non-quasi-finite loci of the two projections. They are closed, and their images under the opposite proper projections are closed. Require

\[
\dim q(F_p)\le1,
\qquad
\dim p(F_q)\le1.
\tag{8}
\]

Fiber dimension is upper semicontinuous for these proper images. Since the targets of the graph projections are smooth and normal, a proper birational projection is an isomorphism wherever it is quasi-finite. Conditions (8) say exactly that no prime divisor on either threefold is lost by the induced rational map. The graph projections themselves may have exceptional divisors, as they do for a flop.

The strict Calabi–Yau condition also has an algebraic open description near the target fibers under consideration. Restrict first to smooth connected fibers with $H^1(\mathcal O)=H^2(\mathcal O)=0$. Here $\chi(\mathcal O)=0$ and relative duality make the direct image of the relative canonical bundle a line bundle. Triviality of the fiberwise canonical bundle is the open condition that its evaluation map be an isomorphism, obtained by removing the proper image of its failure locus.

We therefore obtain a finite-type algebraic parameter space $T$ and a morphism

\[
\pi:T\longrightarrow\mathsf H
\tag{9}
\]

whose points carry the desired smooth source, smooth polarized target of polynomial $P$, and small birational correspondence. By construction its image contains $h(B')$ for some nonempty analytic open subdisc $B'\subset\Delta$.

Chevalley's theorem makes

\[
E=\pi(T)
\tag{10}
\]

a constructible subset of $\mathsf H$; see [Stacks Project, Theorem 29.23.3](https://stacks.math.columbia.edu/tag/054K). One may replace each constructible stratum by a reduced locally closed scheme, so that (9) is a finite union of ordinary finite-type morphisms.

## Connecting the central point

Write the reduced Zariski closure of $E$ as a finite union of irreducible closed subvarieties

\[
\overline E=W_1\cup\cdots\cup W_s.
\tag{11}
\]

The analytic sets $h^{-1}(W_i^{\mathrm{an}})$ cover $B'$. A proper analytic subset of a connected complex disc is discrete. A finite union of such subsets cannot contain an open subdisc. Hence one of these inverse images contains an open subset and, by the identity principle, equals the whole disc. For that component $W$,

\[
h(\Delta)\subset W^{\mathrm{an}},
\qquad [Y]\in W.
\tag{12}
\]

Because $E$ is constructible and dense in this irreducible component of its closure, there is a nonempty Zariski-open subset

\[
W^\circ\subset W,\qquad W^\circ\subset E.
\tag{13}
\]

This is the crucial use of an actual analytic family of polarized birational models. Knowing only that $Y$ has some smoothing, or that two fibers have the same Hodge numbers, would not yield (12) for the locus (10).

If $\dim W>0$, choose an integral algebraic curve $A\subset W$ passing through $[Y]$ and meeting $W^\circ$. This standard curve selection can be obtained by successive sufficiently ample irreducible hypersurface sections through $[Y]$ and a chosen point of $W^\circ$. For completeness, sections of a sufficiently high power vanishing on a finite set generate an immersion away from that set by [Stacks Project, Lemma 33.47.1](https://stacks.math.columbia.edu/tag/0FD4); irreducibility of a general section follows from [Lemma 37.32.3](https://stacks.math.columbia.edu/tag/0G4C). Iterate until the dimension is one and take the reduced structure.

Normalize $A$ to obtain a smooth algebraic curve $C_0$. Pulling back the universal Hilbert family gives a flat projective family whose fiber at a point over $[Y]$ is exactly $Y$ and whose generic point maps into $E$. Since $E$ consists of smooth strict Calabi–Yau sources, this is an algebraic smoothing after deleting the finitely many other nonsmooth fibers.

If $\dim W=0$, (12) makes the original embedded family constant. In this case $Y$ is smooth and isomorphic to the named smooth fiber. Use $Y\times\mathbf A^1$ and the given fixed polarized birational model instead. This handles the constant smooth case without a positive-dimensional curve-selection claim.

One can, if desired, also require $A$ to pass through $h(t_1)$, since that point belongs to $W$ by (12). The same finite-set version of Bertini then retains $Z_{t_1}$ as an exact source fiber after normalization. This extra conclusion is not needed below.

## Lifting the generic diagram

Let $\eta$ be the generic point of $C_0$. Since its image is in $E$, the finite-type fiber of $T$ over $\eta$ is nonempty. It has a closed point with residue field a finite extension

\[
K'/\mathbf C(C_0).
\tag{14}
\]

Normalize $C_0$ in $K'$. This produces a finite surjective morphism of smooth curves $C\to C_0$. Pull back the original source family without modifying its total space. At a chosen point over the distinguished point, the residue field is still $\mathbf C$, and the scheme fiber remains exactly $Y$.

The chosen point of the generic parameter fiber gives the desired diagram over $\mathbf C(C)$, including the very ample line bundle of polynomial $P$. In particular,

\[
(H'_K)^3=(H'_1)^3.
\tag{15}
\]

The generic graph and target spread out over a nonempty algebraic open subset of $C$. No extension of their polarization across the distinguished fiber is being asserted at this stage. Normality identifies section rings under the generic small birational map, so its transformed polarization meets the hypotheses of [relative-generic-model-replacement.md](relative-generic-model-replacement.md).

The source family is Gorenstein after shrinking near the distinguished point, since its central fiber is Gorenstein and its nearby fibers are smooth. Its relative canonical bundle is pulled back from the base: every fiber has trivial canonical bundle and $h^0(\omega)=1$, so cohomology and base change make the evaluation from the pullback of $g_*\omega_{\mathcal U/C}$ an isomorphism. Thus the family has precisely the algebraic hypotheses required in that relative replacement lemma.

## Uniform degeneration consequence

Suppose $\mathscr B$ is a collection of smooth strict projective Calabi–Yau threefolds admitting smooth birational representatives with very ample polarization polynomials in a fixed finite set $\mathcal P$. Consider every irreducible normal Gorenstein canonical $K$-trivial threefold $Y$ which occurs as the central fiber of a projective analytic family (1) having at least one smooth fiber in $\mathscr B$.

Apply the result to that named fiber and its chosen representative. The new algebraic source family has the same $Y$ and a generic smooth birational model polarized by some $P\in\mathcal P$. The relative replacement lemma then gives a projective algebraic degeneration with generic fiber this polarized model and with a normal Gorenstein canonical central fiber $Y^+$ birational to $Y$.

Although that earlier lemma is stated for terminal $Y$, its proof works for the present canonical $Y$ without any other change: a canonical variety is klt, so inversion of adjunction still gives the plt pair $(\mathcal U,Y)$ and the klt total space. The movable extension, terminating big-boundary MMP, preservation of the unique central divisor, and Cartier adjunction use precisely these properties together with the Gorenstein and canonical-trivial hypotheses. Neither isolatedness nor positivity of terminal discrepancies is used in those steps.

The generic ample volume belongs to the finite set of leading coefficients determined by $\mathcal P$. [Jiao, *Boundedness of slc degenerations of polarized log Calabi–Yau pairs*, Theorem 1.1](https://doi.org/10.1017/fms.2024.149), therefore places all such $Y^+$, and hence all such $Y$, in a birationally bounded collection. This also bounds birationally every smooth projective Calabi–Yau model birational to one of these central fibers, including any smooth projective crepant resolution. Smallness of the resolution is not required for this consequence. The Hodge boundedness bridge for smooth $K$-trivial models is recorded in [crepant-bounded-family.md](crepant-bounded-family.md).

For backward iteration, membership in $\mathscr B$ is used at the named original smooth fiber to choose its bounded polynomial. The newly selected generic target need not belong to $\mathscr B$ as an isomorphism class or birational class: its retained polynomial already supplies the uniform input to Jiao. No deformation-saturation hypothesis on $\mathscr B$ is needed for this one-disc conclusion.

The same argument works when $Y$ is smooth. It therefore transports birational boundedness across one projective analytic disc, while preserving enough polarized data for another application. Uniform control over arbitrarily many independently chosen deformation charts is a further saturation statement; that statement is not inferred merely by iterating an unspecified number of finite bounds here.

## Scope

The result preserves the actual central variety, a finite set of generic polarization polynomials, and a genuine generic birational diagram. It provides these data directly, without relying on uniqueness of a terminal smoothing component or equality of Hodge numbers.

It does not identify the new family with the original analytic germ, transport a selected ample class to an ample class on $Y$, or preserve the exact generic isomorphism or birational class of every fiber of the original disc. A singular polarized birational target would require a suitable deformation theorem in place of the smooth flop input. Merely fiberwise projective analytic families are outside the stated relative-projectivity hypothesis.
