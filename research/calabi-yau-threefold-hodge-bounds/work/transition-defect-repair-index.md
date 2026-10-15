# Transition defect and the polarization repair index

Research date: 2026-10-16. Status: new quantitative transport theorem, pending independent mathematical review. The number of crepant exceptional divisors needed by the relative polarization repair is bounded by the original transition's Picard loss. Picard loss zero gives deformation/flop equivalence; Picard loss one gives a Cartier multiple of two, with a description of the possible fractional cases.

Batch-thirty-three update: [the compact exact-index calculation](prepared-hyperconifold-polarization-index.md) gives numerical repair index three at Picard loss two and Hodge gain one. Thus the index-two conclusion for loss one cannot be reformulated with gain one. The Picard-loss bound below remains valid; a general gain-dependent index bound or optimized class selection remains open.

Batch-thirty-two update: [a compact prepared three-node transition](prepared-repair-hodge-counterexample.md) has Picard loss two, Hodge gain one, and a specified ample polarization forcing two crepant repair divisors, even after finite curve preparation. Thus the possible strengthening r≤Hodge gain is false for arbitrary specified prepared classes. The r≤δ theorem below is sharp in that example; its repaired class is Cartier, so optimized movable-volume or index bounds are not disproved.

## Result

Let

\[
X\longrightarrow Y\rightsquigarrow Z
\tag{1}
\]

be an actual projective small transition of smooth strict complex Calabi–Yau threefolds. An analytic projective smoothing is allowed. Suppose a smooth Calabi–Yau model birational to \(Z\) carries a nef and big Cartier divisor \(L\), and put

\[
d=L^3,\qquad c=c_2\cdot L,\qquad
\delta=\rho(X)-\rho(Z).
\tag{2}
\]

The construction in [rational-nef-smoothing-transport.md](rational-nef-smoothing-transport.md) can be chosen to give

\[
g:X'\longrightarrow Y^+,\qquad P=g^*D_0,
\qquad
P^3=d,\quad c_2(X')\cdot P=c,
\tag{3}
\]

where \(X'\) is smooth and birational to \(X\), \(Y^+\) is normal Gorenstein canonical, and \(D_0\) is an integral nef and big \(\mathbf Q\)-Cartier Weil divisor. If \(r\) is the number of \(g\)-exceptional prime divisors, then

\[
\boxed{r\le \rho(X')-\rho(Y^+)\le\delta.}
\tag{4}
\]

Consequently, for

\[
B(0)=1,\qquad B(s)=\frac{18^{2^s}}3\quad(s\ge1),
\]

there is an integer \(m\le B(\delta)\) such that \(mP\) is Cartier, and

\[
\boxed{
\mu_{\mathrm{mov}}(X)\le B(\delta)^3d.
}
\tag{5}
\]

Here \(\mu_{\mathrm{mov}}\) is the minimum positive volume of an integral big movable divisor. In particular \(d\) can be taken to be \(\mu_{\mathrm{mov}}(Z)\), by passing to a nef flop model.

For \(\delta=1\), the general bound has the following much sharper replacement:

\[
\boxed{
2P\text{ is Cartier},\qquad
\mu_{\mathrm{mov}}(X)\le8d.
}
\tag{6}
\]

More precisely, \(P\) itself is Cartier except possibly when \(g\) contracts one of the following:

* a smooth quadric surface or a quadric cone to a point;
* a smooth \(\mathbf P^1\)-bundle to a curve of genus at least two.

The statement is sufficient, not a sharpness claim. In particular it does not show that a compact transition requires the factor eight, or exclude a different integral movable class of volume at most \(d\).

The proof of (4) also applies when \(Y\) is normal Gorenstein canonical with \(K_Y\sim0\), \(X\) is a smooth projective strict Calabi–Yau threefold birational to \(Y\), and \(Y\rightsquigarrow Z\) is an actual projective algebraic curve smoothing or projective analytic smoothing in the decorated algebraization scope used below. The named fibre \(Z\) is smooth and strict Calabi–Yau. No small contraction is required in this broader scope. It proves \(\delta\ge0\); if \(\delta=0\), \(X\) and \(Z\) are equivalent under a finite chain of smooth projective deformations and flops. The primitive conclusion (6) applies whenever \(\delta=1\).

## Preserve the generic Picard rank

For an algebraic smoothing, its smooth fibres have constant second Betti number, and \(H^2(\mathcal O)=0\) identifies their Picard ranks with that number. The same holds for any smooth generic flop model.

For an analytic smoothing, use the decorated Hilbert-curve replacement in [analytic-smoothing-polarization-algebraization.md](analytic-smoothing-polarization-algebraization.md) and the final section of the rational transport note. In its finite-type smooth source and target parameter, impose in addition

\[
b_2=\rho(Z).
\tag{7}
\]

This is a union of connected components of the smooth proper parameter strata, hence is an algebraic constructible restriction. It retains the entire small analytic neighborhood of the named smooth fibre used in that construction. The identity-principle and curve-selection argument therefore still applies and retains exactly the original central \(Y\). It gives a geometric generic smooth fibre of Picard rank \(\rho(Z)\), together with the original nef numerical pair \((d,c)\).

Let \(K\) be the function field of the algebraic base curve. A finite collection of divisors giving a basis of the geometric generic \(N^1_{\mathbf Q}\) is defined over some finite extension of \(K\). Make that extension **before** the relative minimal-model construction. Normalize the base curve and choose a point above the original distinguished point. Its residue field is \(\mathbf C\), so the central scheme fibre remains exactly \(Y\).

After shrinking, the base-changed family has normal fibres, and flatness over the smooth curve gives normality of the total space. Its Gorenstein and plt properties near the canonical central fibre follow as in the relative construction. Thus the additional finite cover does not interfere with that construction or change \(d,c\).

Run the relative divisor program and stop at its good minimal model

\[
f^+:\mathcal Y^+\longrightarrow C.
\tag{8}
\]

The total space is \(\mathbf Q\)-factorial and terminal, and \(Y^+=\mathcal Y^+_0\) is irreducible normal Gorenstein canonical. Each generic small modification transports the full generic divisor-class basis. In particular the basis remains defined over \(K\).

The geometric generic fibre of (8) is smooth. The initial total-space \(\mathbf Q\)-factorialization is an isomorphism over the smooth generic fibre. Every subsequent nontrivial generic restriction of a relative small \(K\)-trivial step is a threefold flop. Starting with a smooth threefold, its flop is smooth, so induction gives the assertion. Equivalently one can apply three-dimensional flop factorization and preservation of analytic singularities to the generic minimal models. These inputs, including the precise Kollár references, are recorded in [bounded-birational-cy-model.md](bounded-birational-cy-model.md). Openness of smoothness and properness allow the base to be shrunk so that all noncentral fibres are smooth.

## Independent specialization of the full generic basis

Here is the elementary specialization argument needed for (4). It uses algebraic \(\mathbf Q\)-factoriality of the total space and does not assume that its analytic local rings or completions are \(\mathbf Q\)-factorial.

Choose integral divisors

\[
A_{1,\eta},\ldots,A_{s,\eta},
\qquad s=\rho(Z),
\tag{9}
\]

whose numerical classes form a basis of the generic \(N^1_{\mathbf Q}\). Close each divisor on \(\mathcal Y^+\), omitting the central fibre from its support. The closures are integral Weil divisors. Total-space \(\mathbf Q\)-factoriality supplies positive integers \(u_i\) for which

\[
\mathcal M_i=\mathcal O_{\mathcal Y^+}(u_i\overline A_i)
\tag{10}
\]

are line bundles on a neighborhood of the entire central fibre. Quasi-compactness makes each \(u_i\) one integer valid on that whole neighborhood.

Suppose their central restrictions are numerically dependent. Clearing denominators gives a nonzero integer vector \((a_i)\) such that

\[
\mathcal M=\bigotimes_i\mathcal M_i^{a_i},
\qquad
\mathcal M|_{Y^+}\equiv0.
\tag{11}
\]

The rational singularities of \(Y^+\), together with the smooth Calabi–Yau model \(X'\), give \(H^1(Y^+,\mathcal O)=0\). Therefore its numerically trivial line bundles are torsion: \(\operatorname{Pic}^0(Y^+)=0\), and the group of numerically trivial classes modulo \(\operatorname{Pic}^0\) is finite. Some power \(\mathcal N=\mathcal M^v\) has

\[
\mathcal N|_{Y^+}\simeq\mathcal O_{Y^+}.
\tag{12}
\]

Since \(H^1(Y^+,\mathcal N|_{Y^+})=0\), cohomology and base change lifts the section \(1\) to a section of \(\mathcal N\) over a neighborhood of \(0\). Its zero locus misses the whole central fibre. The image of that zero locus under the proper map (8) is closed and misses \(0\), so after shrinking the section is nowhere zero. Thus \(\mathcal N\) is trivial there, in particular on the generic fibre.

This contradicts (9), since its generic numerical class is

\[
v\sum_i a_i u_i[A_{i,\eta}],
\]

with not all coefficients zero. Consequently the \(s\) central classes in (10) are independent, and

\[
\boxed{\rho(Y^+)\ge\rho(Z).}
\tag{13}
\]

There is a closely related primary result: [Gross, *Primitive Calabi–Yau Threefolds*, Propositions 3.1–3.2, pp. 22–23](https://arxiv.org/pdf/alg-geom/9512002#page=22) makes a finite base change killing Picard monodromy and then \(\mathbf Q\)-factorializes the total space, obtaining constant Picard rank. The argument above proves just the inequality required here, and spells out the role of the complete generic basis. Extending only the chosen polarization would not prove (13).

## Extraction count and the general index bound

The crepant terminalization \(g:X'\to Y^+\) is smooth by the same three-dimensional flop argument. Its exceptional prime divisors are linearly independent in \(N^1(X'/Y^+)\): an exceptional real divisor numerically trivial over \(Y^+\) and its negative are both relatively nef, so applying the negativity lemma to both forces that divisor to be zero.

Together with (13) and \(\rho(X')=\rho(X)\), this proves

\[
r\le\rho(X')-\rho(Y^+)
\le\rho(X)-\rho(Z)=\delta.
\]

The integral Weil property of \(D_0\) is essential. It follows from regularity in codimension two of the terminal total space, exactly as proved in [crepant-index-smoothing-transport.md](crepant-index-smoothing-transport.md). That note applies [Han–Liu–Zhuang, Lemma 2.11](https://arxiv.org/html/2509.01501v1#S2.SS3) with Gorenstein discrepancy gap one and with precisely \(r\) discrepancy-zero exceptional divisors. It gives an integralizing multiple \(m\le B(r)\).

If \(r=0\), the morphism \(g\) is small, so \(P\) is the strict transform of the integral Weil divisor \(D_0\) on smooth \(X'\), hence is Cartier. The convention \(B(0)=1\) is therefore valid without the general index theorem.

In all cases \(mP\) is nef and big. Its strict transform on \(X\) is integral and movable with the same section ring and volume \(m^3d\), proving (5). This controls the actual repaired class, rather than only asserting the existence of some unrelated bounded-volume class.

## Picard loss zero

Under the canonical-smoothing scope just stated, suppose \(\rho(X)=\rho(Z)\). Let \(\operatorname{Sat}(X)\) denote the equivalence class generated by smooth projective deformation and birational maps between smooth strict Calabi–Yau threefolds; those birational maps factor into flops. Then

\[
\boxed{
Z\in\operatorname{Sat}(X),\qquad
h^{p,q}(Z)=h^{p,q}(X),\qquad
\mu_{\mathrm{mov}}(Z)=\mu_{\mathrm{mov}}(X).
}
\]

To retain the named deformation class in the analytic case, make the following choice in the decorated algebraization. Use the connected analytic parameter domain containing the central point and the named smooth point \(t_1\), with the relative projective embedding used in [analytic-smoothing-polarization-algebraization.md](analytic-smoothing-polarization-algebraization.md). The identity principle there places the entire image of this domain in the same irreducible algebraic \(W\), including both \([Y]\) and \(h(t_1)=[Z]\).

Choose the replacement algebraic curve through **both** these points and meeting the generic good locus of the decorated diagram parameter. This is precisely the finite-set curve-selection option proved in that note; it preserves the nef divisor decoration and the restriction (7). After normalization and every subsequent finite field extension, the universal source family \(\mathcal U\to C\) still has an exact fibre \(Y\) at a chosen point over \(0\) and an exact fibre \(Z\) at a chosen point over \(t_1\). If \(W\) is zero-dimensional, the original embedded family is constant, so \(Y\simeq Z\) is already smooth and the conclusion follows directly from the birationality of \(X\) and \(Y\).

The smooth strict Calabi–Yau locus of the nonconstant algebraic source family is open and contains both the generic point and the retained fibre \(Z\). Removing the finitely many other fibres therefore gives a connected open subset of the irreducible smooth curve \(C\). All fibres over this open subset are smoothly projectively deformation equivalent to \(Z\). For an initially algebraic smoothing, keep its named fibre in the source curve before making the finite extensions; the same conclusion holds without the Hilbert replacement.

Now apply the relative construction near the point with central fibre \(Y\). Equation (4) gives the full relative-rank statement

\[
0\le\rho(X')-\rho(Y^+)\le\delta=0.
\]

A nontrivial projective birational morphism to a normal variety contracts a curve: otherwise it is finite and hence an isomorphism. Any contracted curve has positive degree against an ample divisor on \(X'\), giving a nonzero relative numerical class. Therefore \(g\) must be an isomorphism. In particular \(Y^+\simeq X'\) is smooth, and the actual modified projective family (8) is smooth over a neighborhood of \(0\).

The generic birational correspondence between \(\mathcal U\) and \(\mathcal Y^+\) spreads to a nonempty open subset of their common curve. Choose a complex point \(t\) there, sufficiently near \(0\), where both fibres are smooth. This gives the explicit chain

\[
X\dashrightarrow X'\simeq Y^+
\ \overset{\mathrm{smooth\ deformation}}{\sim}\
\mathcal Y^+_t
\dashrightarrow\mathcal U_t
\ \overset{\mathrm{smooth\ deformation}}{\sim}\ Z.
\]

The first birational map preserves the source class because the central variety \(Y\) was retained exactly and \(X'\) is birational to \(Y\). The last deformation preserves the named target class because \(Z\) was retained as an exact source fibre. Shrinking the modified family near \(0\) may discard the point carrying \(Z\), which is why the overlap fibre \(\mathcal U_t\) is used.

This proves the saturation assertion. Hodge numbers are invariant under the displayed deformations and smooth threefold flops. The equality of movable-volume minima follows from [movable-volume-saturation.md](movable-volume-saturation.md).

The corollary requires the actual projective smoothing and the decorated algebraization with this named-fibre retention. It does not assert algebraization of the original analytic germ, direct deformation equivalence without flops, or a conclusion from equality of Picard ranks for an unrelated pair of threefolds.

## Picard loss one

Assume \(\delta=1\). If \(r=0\), \(P\) is integral. Otherwise (4) gives

\[
r=1,\qquad \rho(X'/Y^+)=1.
\tag{14}
\]

Let \(E\) be the unique exceptional prime divisor and write

\[
P=\widetilde D_0+aE,\qquad a\in\mathbf Q,
\tag{15}
\]

where \(\widetilde D_0\) is integral Cartier on \(X'\).

The negativity lemma gives \(E\cdot C<0\) for some contracted curve. Since all contracted curves lie in one numerical ray, every such curve has negative intersection with \(E\), and therefore is contained in \(E\). There is no separate small exceptional locus. Thus \(g\) is a primitive divisorial contraction: type II if \(g(E)\) is a point, and type III if it is a curve.

### Contraction to a point

Here \(E\) is an integral Gorenstein del Pezzo surface, with

\[
e=K_E^2=E^3\in\{1,\ldots,9\}.
\tag{16}
\]

The possible nonnormal and nonrational surfaces are included in this assertion; see [Kapustka–Kapustka, Proposition 2.3](https://arxiv.org/html/math/0703810v3#S2). Adjunction and the numerical triviality of \(P|_E\) give, for the actual line bundle \(M=\widetilde D_0|_E\),

\[
M\equiv-aK_E,\qquad M^2=a^2e\in\mathbf Z.
\tag{17}
\]

Write \(a=p/q\) in lowest terms. Then \(q^2\mid e\). Hence \(q\le3\), with \(q=3\) possible only at \(e=9\), and \(q=2\) possible only at \(e=4,8\).

The degree-four possibility is excluded by Riemann–Roch. Since \(E\) is a Cartier surface in a smooth threefold, the surface formula applies also when \(E\) is singular or nonnormal:

\[
\chi(E,M)-\chi(E,\mathcal O_E)
=\frac{M^2-MK_E}{2}
=\frac{(a^2+a)e}{2}\in\mathbf Z.
\tag{18}
\]

For \(e=4\) and \(a=p/2\) with \(p\) odd, the right side is \((p^2+2p)/2\), a contradiction.

The degree-nine possibility cannot occur in this smoothing. The classification gives \(E=\mathbf P^2\), with normal bundle \(K_E=\mathcal O_{\mathbf P^2}(-3)\); see [Tamás, §3.1](https://arxiv.org/pdf/math/0204015#page=4). [Tamás, Theorem 1.1 and Definition 2.2](https://arxiv.org/pdf/math/0204015#page=1) makes its contraction germ uniquely determined by this divisor and normal bundle. Compare with the zero-section contraction in \(\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3)\), or its smooth projective compactification. Its affine image is

\[
\operatorname{Spec}\bigoplus_{n\ge0}
H^0(\mathbf P^2,\mathcal O(3n))
\simeq\mathbf A^3/\mu_3(1,1,1).
\tag{19}
\]

This isolated quotient threefold singularity is rigid by [Schlessinger, *Rigidity of quotient singularities*](https://doi.org/10.1007/BF01418741). In this example the usual rigidity calculation is particularly direct: on the punctured quotient, the finite étale cover \(\mathbf A^3\setminus\{0\}\) makes \(H^1\) of the tangent sheaf vanish, since \(H^2_{\{0\}}(\mathbf A^3,\mathcal O)=0\). The depth-three deformation comparison identifies this group with \(T^1\). Thus every small deformation of the germ retains the singularity.

But (8) is an actual flat projective deformation of \(Y^+\) with smooth general fibre, as verified before (9). It would smooth the germ (19), which is impossible. Hence \(e\ne9\).

Only \(e=8\) can have a nonintegral coefficient in (15), and then \(2a\in\mathbf Z\). The degree-eight classification consists of \(\mathbf P^1\times\mathbf P^1\), a quadric cone, and \(\mathbb F_1\). In the last case its \((-1)\)-curve \(\ell\) has \(E\cdot\ell=K_E\cdot\ell=-1\), so \(P\cdot\ell=0\) forces \(a\in\mathbf Z\). Therefore the only remaining fractional type-II possibilities are the two quadric surfaces.

### Contraction to a curve

The restriction \(E\to g(E)\) is a conic bundle over a smooth curve, including the case of nonnormal \(E\). This is the conic-bundle assertion of [Gross, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9512002#page=5), also stated and used in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants*, §1 and §3](https://arxiv.org/pdf/alg-geom/9707008#page=1).

For the full fibre cycle \(F\), adjunction gives

\[
E\cdot F=\deg\omega_F=-2.
\]

Consequently \(P\cdot F=0\) and (15) imply

\[
2a=\widetilde D_0\cdot F\in\mathbf Z.
\tag{20}
\]

If any fibre is a pair of lines or a double line, take a reduced line component \(\ell\). The dualizing line bundle of a plane conic is \(\mathcal O_F(-1)\); its restriction to \(\ell\) has degree \(-1\). Thus \(E\cdot\ell=-1\), and \(P\cdot\ell=0\) gives \(a\in\mathbf Z\). This includes the nonnormal case, whose general geometric fibre is a line pair.

Therefore a fractional \(a\) can occur only if every fibre is a smooth conic. Then \(E\) is a smooth \(\mathbf P^1\)-bundle over the base curve. In every case (20) proves that \(2P\) is Cartier.

In the present Picard-loss-one setup, the base genus is at least two. The rational smooth-scroll case is unsmoothable, while every smoothing of the elliptic smooth-scroll case is deformation equivalent to \(X'\); both assertions are proved in [elliptic-scroll-smoothing-neutrality.md](elliptic-scroll-smoothing-neutrality.md). The latter would give \(\rho(Z)=\rho(X')\), contradicting \(\delta=1\). Here the exclusion uses that \(g\) has no other exceptional locus, as established after (15).

The point and curve cases prove (6) and its stated exceptions.

## Local charge and remaining limit

For a nodal transition with \(N\) nodes and

\[
\gamma=h^{2,1}(Z)-h^{2,1}(X),
\]

the usual transition relation gives \(\delta=N-\gamma\). Hence (4) also gives

\[
r\le N-\gamma.
\tag{21}
\]

For general isolated cDV singularities, if \(n_p\) is the number of irreducible exceptional curves and \(\mu_p\) the Milnor number, the Euler identity gives

\[
r\le\delta
=\frac12\sum_p(n_p+\mu_p)-\gamma.
\tag{22}
\]

These are bounds using the full local charge. They do not prove \(r\le\gamma\). Picard loss and Hodge gain are distinct quantities, so the large-defect, gain-one circuit examples cannot be bounded by replacing \(\delta\) with \(\gamma\) in this argument.

If a chain is already factored into actual transitions with Picard loss one, arbitrary smooth deformations and flops preserve \(\mu_{\mathrm{mov}}\), while each transition multiplies the backward estimate by at most eight. Thus a chain of length \(s\) satisfies

\[
\mu_{\mathrm{mov}}(X_{\mathrm{start}})
\le8^s\mu_{\mathrm{mov}}(X_{\mathrm{end}}).
\tag{23}
\]

For small transitions each step has \(\gamma\ge1\), so \(s\le h^{2,1}(X_{\mathrm{end}})\), and

\[
\boxed{
\mu_{\mathrm{mov}}(X_{\mathrm{start}})
\le8^{h^{2,1}(X_{\mathrm{end}})}
\mu_{\mathrm{mov}}(X_{\mathrm{end}}).
}
\tag{24}
\]

This supplies an explicit bound for the primitive-step class across arbitrary deformation and flop bridges. No factorization of an arbitrary small transition into such actual primitive smoothable steps is asserted. In particular the existing [53-node circuit](schoen-fifty-three-node-circuit.md) has \(\delta=52\) and \(\gamma=1\), and admits no such primitive smooth factorization.
