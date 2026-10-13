# Formal root obstruction to algebraization

Status: complete argument, pending independent review. Batch 20. Work over $\mathbf C$.

## Result

A smooth strict Calabi–Yau threefold with ample normal bundle in a smooth projective ambient variety need not satisfy the effective Lefschetz condition. In fact, the counterexample below is an ample subvariety in Ottem's sense and has the $G3$ and Lefschetz properties.

Thus a construction of a vector bundle on every infinitesimal neighborhood does not by itself give a vector bundle on an actual Zariski neighborhood. This obstruction concerns arbitrary formal bundles; it does not prove that any particular proposed formal extension of the normal bundle fails to algebraize. The separate existence problem for such a formal extension is treated in [Normal bundle formal realization](normal-bundle-formal-realization.md).

## Root lifting

Let $X\subset Y$ be a closed embedding over a field in which the positive integer $d$ is invertible. Put $X_m=V(\mathcal I_X^{m+1})$. Suppose $M$ is a line bundle on $Y$ and $L_0$ is a line bundle on $X$ with $L_0^{\otimes d}\simeq M|_X$. Then there is a compatible system of line bundles $L_m$ on $X_m$, starting with $L_0$, such that

$$
L_m^{\otimes d}\simeq M|_{X_m}.
$$

Consequently $L_0$ extends to a formal line bundle $\widehat L$ on $\widehat Y_X$.

Here is the obstruction calculation. The square-zero ideal for $X_m\subset X_{m+1}$ is

$$
J_m=\mathcal I_X^{m+1}/\mathcal I_X^{m+2}.
$$

The unit sequence gives

$$
H^1(X,J_m)\longrightarrow
\operatorname{Pic}(X_{m+1})\longrightarrow
\operatorname{Pic}(X_m)
\xrightarrow{\delta}
H^2(X,J_m).
$$

Multiplication by $d$ is an automorphism of both cohomology groups involving $J_m$. Since $d\delta(L_m)=\delta(M|_{X_m})=0$, the obstruction to lifting $L_m$ vanishes. Choose a lift $T$. The discrepancy $M|_{X_{m+1}}\otimes T^{-d}$ lies in the image of $H^1(X,J_m)$, so it has a $d$-th root in that image. Correcting $T$ by this root produces $L_{m+1}$. Choosing compatible restriction isomorphisms gives the formal line bundle. The root isomorphisms can also be made compatible. Locally lift the line trivializations and root isomorphisms, and correct each lifted transition function by a unit in $1+J_m$ so that its $d$-th power has the required value. This correction is unique because $1+u\mapsto1+du$ is an automorphism. The corrected transition functions satisfy the cocycle condition, since their triple products lie in $1+J_m$ and have $d$-th power one.

The underlying exact sequence and divisibility argument are the standard ones in [Stacks, Picard groups of thickenings, Lemma 37.4.1](https://stacks.math.columbia.edu/tag/0C6R). No vanishing of $H^1(X,J_m)$ or $H^2(X,J_m)$ is assumed.

## Calabi–Yau counterexample

Let

$$
X=\{z_0^5+\cdots+z_4^5=0\}\subset\mathbf P^4,
\qquad A=\mathcal O_X(1).
$$

This is a smooth quintic threefold. Adjunction gives $K_X\simeq\mathcal O_X$, the hypersurface sequence gives $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, and the topological Lefschetz theorem gives simple connectedness. The Grothendieck–Lefschetz theorem gives $\operatorname{Pic}(X)=\mathbf Z[A]$.

Embed $X$ by $|A^2|$:

$$
j:X\hookrightarrow Y=\mathbf P^{14}.
$$

Equivalently, restrict the quadratic Veronese embedding of $\mathbf P^4$. The normal bundle $N_{X/Y}$ is ample: it is a quotient of $T_Y|_X$, and the Euler sequence makes $T_Y$ a quotient of $\mathcal O_Y(1)^{\oplus15}$.

Since $j^*\mathcal O_Y(1)=A^2$, root lifting produces a formal line bundle $\widehat L$ on $\widehat Y_X$ with

$$
\widehat L|_X\simeq A,
\qquad
\widehat L^{\otimes2}\simeq\widehat{\mathcal O_Y(1)}.
$$

Suppose $\widehat L$ were the completion of a line bundle $L_U$ on an open neighborhood $U\supset X$ in $Y$. Every hypersurface of $\mathbf P^{14}$ meets the positive-dimensional projective variety $X$. Therefore $Y\setminus U$ has codimension at least two. Since $Y$ is smooth, restriction identifies the divisor class groups and hence

$$
\operatorname{Pic}(U)=\operatorname{Pic}(\mathbf P^{14})
=\mathbf Z[\mathcal O_Y(1)|_U].
$$

Write $L_U\simeq\mathcal O_Y(a)|_U$. Restriction to $X$ would give

$$
A\simeq L_U|_X\simeq A^{2a}.
$$

This is impossible because $A$ has infinite order, as follows already from its positive degree on a curve. This argument uses only the restriction of $L_U$ to $X$; it does not assume that a formal isomorphism $L_U^2\simeq\mathcal O_Y(1)$ has already algebraized.

The same construction works for any positive-dimensional smooth projective $X$ embedded by $|A^d|$ with $A$ ample and $d\ge2$: the formal $d$-th root extending $A$ cannot algebraize on any neighborhood in the resulting projective space.

## Positivity distinction

For an lci embedding of codimension $r$ into a smooth projective variety, Ottem's Theorem 5.4 says that ampleness of the subvariety is equivalent to the two conditions

$$
N_{X/Y}\ \text{ample},
\qquad
\operatorname{cd}(Y\setminus X)=r-1.
$$

His Theorem 7.1 characterizes smooth ample subvarieties of projective space by the rational cohomology restriction isomorphisms in degrees below their dimension. The quintic embedding above satisfies this criterion: in degrees $0,1,2$, its cohomology is that of projective space, and the hyperplane class restricts to twice the generator. Hence this specific strict Calabi–Yau example is an ample subvariety. Ottem's Corollary 5.6 supplies $G3$ and comparison for algebraic bundles. See [Ottem, *Ample subvarieties and q-ample divisors*](https://arxiv.org/pdf/1105.2500).

This agrees with the explicit Veronese counterexample to effective Lefschetz in [de Fernex–Lau, Example 4.3](https://arxiv.org/pdf/1911.10385). That example also distinguishes $\operatorname{Lef}$ from $\operatorname{Leff}$:

* $\operatorname{Lef}(Y,X)$ algebraizes formal morphisms between bundles that are already algebraic near $X$, by applying the section comparison to their Hom bundle.
* $\operatorname{Leff}(Y,X)$ adds existence of an algebraization for every formal vector bundle.

The first property therefore cannot supply the missing existence assertion in the second.

## Sufficient condition

An actual geometric hypothesis giving effective Lefschetz is a set-theoretic complete intersection by the expected number of divisors belonging to positive powers of one ample line bundle.

Precisely, let $Y$ be smooth projective, let $H$ be ample, and let $D_i\in|H^{a_i}|$ for $1\le i\le r$, with $a_i>0$. Suppose

$$
X_{\mathrm{red}}=(D_1\cap\cdots\cap D_r)_{\mathrm{red}},
\qquad
\dim X=\dim Y-r\ge2.
$$

Then $\operatorname{Leff}(Y,X)$ holds. To reduce to the usual hyperplane complete intersection theorem, choose a sufficiently divisible $a$ so that $H^a$ is very ample, and replace the defining section of $D_i$ by its $(a/a_i)$-th power. The resulting scheme $Z$ is cut out by $r$ hyperplanes for the $H^a$ embedding and has codimension $r$. Because $Y$ is smooth, these equations form a regular sequence. Its support is $X_{\mathrm{red}}$, so $\widehat Y_Z=\widehat Y_X$. Hartshorne IV, Theorem 1.5 applies.

This complete intersection version is stated in [Dhillon–Ravindra, Theorem 4.3](https://www.math.uwo.ca/faculty/dhillon/papers/LefGBundles.pdf). The hypothesis that positive multiples of the defining ample divisors lie in one linear system is also recorded explicitly in [Bost's appendix, Section A.5.2, printed p. 39, to *Simply connected varieties in characteristic p>0*](https://page.mi.fu-berlin.de/esnault/preprints/helene/113-ES_B.pdf), citing SGA 2 XII, Corollary 3.4, and Hartshorne IV, Theorem 1.5. Only the common-ample-power version is asserted here.

For the single ample-divisor case, [Stacks, Proposition 52.28.7](https://stacks.math.columbia.edu/tag/0EL7) gives the equivalence explicitly:

$$
\underset{U\supset X}{\operatorname{colim}}\operatorname{Vect}(U)
\ \simeq\
\operatorname{Vect}(\widehat Y_X)
$$

when $X$ is the zero scheme of a section of an ample line bundle and

$$
\operatorname{depth}\mathcal O_{Y,y}
+\dim\overline{\{y\}}>2
\quad(y\in Y\setminus X).
$$

For smooth $Y$ this condition holds when $\dim Y\ge3$. Full faithfulness also algebraizes a formal section or a formal map of the resulting bundles after shrinking the neighborhood.

These statements give a bundle on a neighborhood of $X$. If the bundle is equipped with a formal section whose first normal derivative is the identity, as constructed in [the formal-realization companion](normal-bundle-formal-realization.md), full faithfulness algebraizes this section as well. Nakayama's lemma identifies its ideal with $I_X$ near $X$; after shrinking, it is a regular section with zero scheme exactly $X$. Thus the combined criteria do give a neighborhood zero-locus realization. They do not assert local freeness on all of $Y$ or ampleness of a global extension.

## Formal map distinction

A formal morphism to a quasi-projective variety carries more structure than an arbitrary formal bundle: after embedding the target in projective space, the pulled-back line bundle has finitely many global formal sections generating it. Under $G3+\operatorname{Lef}$, ratios of these sections are rational functions and the sections algebraize after shrinking.

This is the proof mechanism of [Krishnamoorthy–Pál, Theorem 8.3](https://arxiv.org/pdf/1809.02106), whose stated hypothesis is a smooth complete intersection curve in a smooth projective variety. Applying that proof under the explicitly supplied hypotheses $G3+\operatorname{Lef}$ is a proof-level extension of the stated theorem. In particular, a formal vector bundle generated by finitely many global formal sections can be treated using its Grassmannian classifying map. Global generation only on the reduced subvariety does not imply the required formal global generation.
