# Nef volume throughout a smooth deformation class

Research date: 2026-10-16. Status: new deduction from the Wilson–Lutz deformation theorem, pending independent mathematical review. The assertion concerns the entire smooth projective deformation class, including equivalence through an arbitrary finite chain of families.

## Result

Let $X$ be a smooth projective strict Calabi–Yau threefold and $H$ an ample Cartier divisor. Set

\[
d=H^3>0,\qquad c=c_2(X)\cdot H.
\tag{1}
\]

Every smooth projective threefold $Y$ deformation-equivalent to $X$ has a nef and big Cartier divisor $L_Y$ satisfying

\[
\boxed{L_Y^3=d,\qquad c_2(Y)\cdot L_Y=c.}
\tag{2}
\]

The class $L_Y$ need not be ample or be the parallel transport of $H$ along a prescribed path. The correction allowed below preserves the two numerical invariants exactly.

Consequently, the entire smooth projective deformation class of $X$ is birationally bounded. The conclusion is uniform for any collection of deformation classes for which a representative of each class admits an ample divisor with $(d,c)$ in a fixed finite set. In particular, it applies to finitely many classes represented in bounded smooth polarized families.

## Local deformation input

Choose a small full Kuranishi family $p:\mathcal X\to B$ of a strict Calabi–Yau threefold, with $B$ a contractible ball. It can be chosen projective and locally miniversal at every fibre. The integral $H^2$ lattice, its cubic form, and $c_2$ are identified by parallel transport. Since $H^1(\mathcal O)=H^2(\mathcal O)=0$, every integral class is a line-bundle class and extends locally over the base.

There is one nef cone $C_B$ shared by sufficiently very general fibres. Restricting to any nonempty analytic open subset does not change this generic cone. These are the specialization statements in [Lutz, Proposition 3.1 and §3.1](https://arxiv.org/html/2410.05949v3#S3.SS1).

The second input is [Lutz, Theorem 4.15(1)](https://arxiv.org/html/2410.05949v3#S4.SS4). A nef and big class on a very general deformation of $Y$ can be transformed to a nef and big class on $Y$ by an integral lattice automorphism. Its construction uses a finite chain of flops of total deformation spaces, with central fibres isomorphic to $Y$ and very general fibre maps biregular. The induced lattice map therefore preserves triple products and the second Chern class: it is computed by parallel transport and isomorphisms of smooth fibres. This is the small Wilson Weyl-group correction. The big Wilson group, which can involve genuine threefold flops on general fibres, is not needed here.

## Constancy of the invariant pair

For positive integer $d$ and integer $c$, let $P_{d,c}(Y)$ mean that $Y$ has a nef and big Cartier divisor with the invariants (2). We prove that this property is constant on a sufficiently small full Kuranishi chart $B$.

First suppose $L$ is nef and big on a fibre $X_b$. Extend it to a nearby family. A positive multiple $mL$ is generated and has vanishing higher cohomology. Base change extends its sections, and properness of the evaluation cokernel shows that $mL$ remains generated after shrinking about $b$. All nearby restrictions are therefore nef; their constant positive cube makes them big. This proves that this particular class has the same invariants and remains nef and big on a nonempty neighborhood of $b$.

Choose a point of that neighborhood which is sufficiently very general for the entire chart. Under the marked lattice identification, the class of $L$ then belongs to $C_B$ and has positive cube $d$.

Now take any other fibre $X_a$ of $B$. Because the chart is locally miniversal at $a$, a sufficiently small neighborhood of $a$ is a full local deformation chart for $X_a$. Its generic nef cone is again $C_B$. Thus the same marked integral class is nef and big on a very general deformation of $X_a$. Apply the Wilson–Lutz correction to obtain an integral nef and big class on $X_a$. Its cube and $c_2$ pairing remain $d$ and $c$. The exponential sequence represents this integral class by a Cartier line bundle.

We have proved

\[
P_{d,c}(X_b)\Longrightarrow P_{d,c}(X_a)
\quad\text{for every }a,b\in B.
\tag{3}
\]

This is constancy of an existence property. The actual nef cones of the fibres may vary, and one fixed line bundle need not remain nef across the whole chart.

## Arbitrary deformation chain

Two full local charts at an identified fibre have common full analytic neighborhoods, up to their classifying maps. The same generic-cone comparison therefore applies on overlaps. The local-completeness and overlap argument is recorded in [small-deformation-closure.md](small-deformation-closure.md); only that local deformation input is used here.

Consider any connected smooth projective family, even one lying in a proper sublocus of its full deformation spaces. Near each parameter, it is induced from a full Kuranishi chart. Equation (3) shows that $P_{d,c}$ is locally constant on its base, and hence constant on the connected family. Apply this successively to every family in a finite chain witnessing deformation equivalence.

The initial ample $H$ is nef and big, so $P_{d,c}(X)$ holds. It follows that $P_{d,c}(Y)$ holds throughout the entire deformation class. The values $(d,c)$ do not change with the length of the chain. No common algebraic parameter space for the whole class, global marking, or simultaneous choice of all $L_Y$ is required.

## Bounded birational image

We include the image argument to make the birational-boundedness conclusion explicit. Put $m=1536$. The effective base-point-free theorem applied to a nef and big Cartier divisor on a smooth Calabi–Yau threefold makes $mL_Y$ generated, with this uniform value of $m$: see [Fujino, Theorem 1.1 and Remark 1.2](https://arxiv.org/html/0709.0332#S1).

Its complete section ring defines a projective birational morphism with connected fibres

\[
f_Y:Y\longrightarrow \bar Y,
\qquad mL_Y=f_Y^*A_Y,
\tag{4}
\]

where $\bar Y$ is normal and $A_Y$ is ample and generated. One may obtain (4) by taking the Stein factorization of the generated linear-system map. Bigness makes the section-ring morphism birational.

A nowhere-zero canonical form on $Y$ pushes forward to a rational form with canonical Weil divisor zero on $\bar Y$. Hence $K_{\bar Y}=0$ is Cartier and $f_Y$ is crepant. On a common resolution, every discrepancy is nonnegative, so $\bar Y$ is canonical. It has rational singularities; therefore $R^if_{Y*}\mathcal O_Y=0$ for $i>0$.

The dimension-independent very-ampleness lemma [Fujino, Lemma 7.1](https://www.math.kyoto-u.ac.jp/~fujino/Fujita-type3.pdf#page=19) makes $4A_Y$ very ample: $A_Y$ is ample and generated and $A_Y-K_{\bar Y}$ is nef and log big. Let $M=4m=6144$. Projection formula and Calabi–Yau Riemann–Roch give the Hilbert polynomial

\[
\chi\bigl(\bar Y,\mathcal O_{\bar Y}(4nA_Y)\bigr)
=\chi(Y,\mathcal O_Y(MnL_Y))
=\frac{M^3d}{6}n^3+\frac{Mc}{12}n.
\tag{5}
\]

Vanishing also fixes the embedding dimension to $\chi(Y,ML_Y)-1$. Thus all $\bar Y$ lie in one finite-type Hilbert family for a fixed pair $(d,c)$, and in finitely many such families for a finite list. Every $Y$ is birational to its image $\bar Y$, proving the asserted birational boundedness.

## Scope

This theorem proves boundedness of birational images throughout each specified deformation class. It does not prove that the original varieties form a bounded polarized family or that the same ample class works on every member.

The result can be combined with [bounded-birational-cy-model.md](bounded-birational-cy-model.md) to choose bounded polarized smooth flop representatives of this entire deformation class. Extending from a collection to its alternating closure under deformation and arbitrary birational models involves an additional compatibility step; that step is separate from the fixed-class theorem proved here.
