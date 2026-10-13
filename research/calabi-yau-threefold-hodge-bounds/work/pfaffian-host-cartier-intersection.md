# Cartier divisor intersection on the Pfaffian host

Date: 2026-10-14. Status: complete arguments below, pending independent review. Scope: the two hosts constructed in [Pfaffian Fano host bound](pfaffian-fano-host-bound.md). This note does not assert normality, klt singularities, or boundedness of their degrees.

Let $Y\subset\mathbf P^N$ be the integral codimension-three host, let $H=\mathcal O_Y(1)$, and let $X\subset Y$ be its smooth Calabi–Yau threefold, where $N=13$ or $39$. Every nonzero effective Cartier divisor on $Y$ meets $X$. If $Y$ is normal, the same holds for every nonzero effective $\mathbf Q$-Cartier Weil divisor. Thus a divisor supported on the additional bad locus, which is disjoint from $X$, must evade Cartier or $\mathbf Q$-Cartier control.

## Integral cohomology

The required singular Lefschetz result is Mathias Peternell, *Ein Lefschetz-Satz für Schnitte in projektiv-algebraischen Mannigfaltigkeiten*, Math. Ann. **264** (1983), 361–388, Satz 11, p. 387; see the [original article scan](https://gdz.sub.uni-goettingen.de/dms/resolveppn/?PPN=GDZPPN002324008), [statement on p. 361](https://images.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0264:00000365/full/full/0/default.jpg), and [Satz 11 on p. 387](https://images.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0264:00000391/full/full/0/default.jpg).

Precisely, let $A\subset\mathbf P^N$ be an analytic subset whose irreducible components have codimension at most $q$, and let $B\subset\mathbf P^N$ be a complex submanifold. The inclusions induce isomorphisms

$$
\pi_j(A\cap B)\longrightarrow\pi_j(B),
\qquad
H_j(A\cap B,\mathbf Z)\longrightarrow H_j(B,\mathbf Z)
\quad\text{for }j<\frac{\dim_{\mathbf C}B+1}{q}-2,
$$

and surjections for $j<(\dim_{\mathbf C}B+1)/q-1$. The paper initially assumes that $A$ is not contained in a hyperplane, but explicitly removes that assumption on p. 361. Smoothness is required of $B$, not of $A$.

Apply the theorem with $A=Y$, $B=\mathbf P^N$, and $q=3$. The isomorphism range is $j<8/3$ for $N=13$ and $j<34/3$ for $N=39$. In particular,

$$
H_1(Y,\mathbf Z)=0,
\qquad
H_2(Y,\mathbf Z)\xrightarrow{\sim}H_2(\mathbf P^N,\mathbf Z)=\mathbf Z.
$$

The natural universal coefficient sequence

$$
0\longrightarrow\operatorname{Ext}^1(H_1(Y,\mathbf Z),\mathbf Z)
\longrightarrow H^2(Y,\mathbf Z)
\longrightarrow\operatorname{Hom}(H_2(Y,\mathbf Z),\mathbf Z)
\longrightarrow0
$$

therefore identifies restriction from projective space with an isomorphism

$$
H^2(\mathbf P^N,\mathbf Z)\xrightarrow{\sim}H^2(Y,\mathbf Z)
=\mathbf Z\,c_1(H).
\tag{1}
$$

This is a statement about integral singular cohomology. It does not by itself identify $\operatorname{Pic}(Y)$, rule out $\operatorname{Pic}^0(Y)$, or identify the Weil divisor class group.

## Intersection obstruction

**Proposition.** Every nonzero effective Cartier divisor $D$ on $Y$ meets $X$.

**Proof.** Write $c_1(\mathcal O_Y(D))=a\,c_1(H)$ using (1). If $D\cap X=\varnothing$, the canonical section of $\mathcal O_Y(D)$ is nowhere zero on $X$, so its restriction is trivial. Consequently

$$
0=a\int_X c_1(H|_X)^3=a\deg_HX,
$$

and hence $a=0$. On the other hand, if $n=\dim Y$, the Cartier divisor cycle gives

$$
0<\deg_H D
=\int_Y c_1(\mathcal O_Y(D))\,c_1(H)^{n-1}
=a\deg_HY.
$$

This is a contradiction. The argument uses the fundamental cycle of the integral projective variety $Y$ and does not require normality. $\square$

If $Y$ is normal and $D$ is a nonzero effective $\mathbf Q$-Cartier Weil divisor, a positive integral multiple is an effective Cartier divisor, so the proposition applies. In fact, the same proof works with any positive-dimensional projective subvariety of $Y$ in place of $X$.

In particular, the normal host cannot possess an effective divisor disjoint from $X$ if that divisor is $\mathbf Q$-Cartier. This conclusion does not depend on proving $\operatorname{Pic}(Y)=\mathbf Z$: even a topologically trivial line bundle cannot have a nonzero effective Cartier divisor on a projective variety.

## Local obstruction in the corank-five case

Suppose $N=13$ and $Y$ is normal. Then $U=Y\setminus X$ is locally a complete intersection. If a nonzero effective Weil divisor $D$ is disjoint from $X$, its non-$\mathbf Q$-Cartier locus has a component of codimension two or three in $Y$. In particular, there is a closed irreducible singular subvariety of dimension eight or seven disjoint from $X$.

Here is a direct argument. The divisor $D$ is zero, and thus Cartier, near $X$. Its $\mathbf Q$-Cartier locus is open; it cannot be all of $Y$, since a finite open cover and a common multiple would make $D$ globally $\mathbf Q$-Cartier, contradicting the proposition. Let $\eta$ be the generic point of a component of the complement. On the punctured spectrum of $\mathcal O_{Y,\eta}$, the divisor is $\mathbf Q$-Cartier. This punctured spectrum is quasi-compact, so some positive multiple is Cartier everywhere on it. If $\operatorname{codim}_Y\overline{\{\eta\}}\ge4$, Grothendieck's parafactoriality theorem for complete intersection local rings extends that line bundle trivially across the closed point; normality identifies the resulting Cartier divisor with the given Weil divisor multiple. This contradicts the choice of $\eta$. Codimension one is excluded by normality, leaving codimension two or three.

The parafactoriality input is SGA 2, Exposé XI, Théorème 3.13(ii). A primary modern treatment stating this theorem and proving the stronger detection of local divisor classes in codimension at most three is Daniel Windisch, [*On local divisor class groups of complete intersections*, Fact 1.1 and Theorem 1](https://arxiv.org/html/2303.05270#S3).

Local complete intersection singularities alone do not imply $\mathbf Q$-factoriality. For example, the normal Gorenstein complete intersection

$$
R=\mathbf C[a,b,c,d,t_1,\ldots,t_7]_{(a,b,c,d,t_1,\ldots,t_7)}/(ab-cd)
$$

has dimension ten and a singular locus of dimension seven. The prime divisor $(a,c)$ has infinite order in the local class group: the ordinary threefold quadric cone has class group $\operatorname{Pic}(\mathbf P^1\times\mathbf P^1)/\mathbf Z[\mathcal O(1,1)]\simeq\mathbf Z$, with a ruling as generator, and adjoining smooth variables preserves this obstruction. This local model can occur at the level of a residual corank-three Pfaffian presentation: take its three residual entries to be $ab-cd,u,v$ in a regular ambient ring of dimension thirteen. This is a local compatibility example, not a global counterexample satisfying the prescribed $X$.

For $N=39$, the non-lci locus includes intermediate Pfaffian strata outside $X$. The preceding codimension-two-or-three conclusion cannot be applied to all of $Y\setminus X$ without additional analysis. The Cartier intersection proposition applies unchanged.

## Conductor gap

The normalization conductor is supported away from $X$, since the host is normal near $X$. If that support carried a nonzero effective Cartier divisor on $Y$, the proposition would rule it out. But a conductor ideal on a Gorenstein, or even locally complete intersection, nonnormal variety need not be invertible. Its divisor on the normalization is not a Cartier divisor on $Y$, and (1) is not a cohomology assertion about the normalization.

Thus the new unconditional output is the intersection obstruction and, for a normal corank-five host, the localization of any disjoint Weil divisor obstruction to codimension two or three. No argument here produces a Cartier multiple of the conductor, rules out those local divisor classes, or bounds the host degree.
