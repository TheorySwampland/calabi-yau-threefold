# Spherical selector and deformation dimension

Date: 2026-10-28. Status: a deformation-theoretic obstruction to a proposed stable-sheaf boundedness route, with the calculation below. It does not establish an absolute volume or Hodge bound. The deduction awaits separate mathematical review.

The [old selector calculation](../../calabi-yau-threefold-hodge-bounds/work/selector-spherical-evaluation-stability.md) already constructs a stable spherical evaluation sheaf and computes its exact tilt wall. The present observation concerns variation of the underlying threefold. Even a spherical selector carries the full deformation dimension of the threefold. Its rigidity on a fixed threefold does not remove any complex-structure direction.

## Pair deformation calculation

Let $X$ be a smooth connected complex projective threefold with

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
$$

Write $\rho=h^{1,1}(X)$. Let $E$ be a spherical perfect complex on $X$, meaning

$$
\operatorname{Ext}^i_X(E,E)=
\begin{cases}
\mathbf C,&i=0,3,\\
0,&i\ne0,3.
\end{cases}
\tag{1}
$$

Assume $c_1(E)\ne0$ in $H^1(X,\Omega_X^1)$. Let $\mathcal A_E$ denote the derived Atiyah deformation complex, normalized by the exact triangle

$$
R\mathcal Hom_X(E,E)
\longrightarrow\mathcal A_E
\longrightarrow T_X
\xrightarrow{\operatorname{At}(E)}R\mathcal Hom_X(E,E)[1].
\tag{2}
$$

If $E$ is a vector bundle, $\mathcal A_E$ is the ordinary Atiyah sheaf in the exact sequence

$$
0\longrightarrow\mathcal End(E)
\longrightarrow\mathcal A_E
\longrightarrow T_X\longrightarrow0.
$$

The tangent and an obstruction space for deformations of $(X,E)$ are $\mathbb H^1(X,\mathcal A_E)$ and $\mathbb H^2(X,\mathcal A_E)$, respectively. This is the Atiyah-cone deformation theory of [Si Li, *On the deformation theory of pair $(X,E)$*, arXiv:0809.0344v1, Corollary 3.2 and Lemma 4.1](https://arxiv.org/html/0809.0344v1#S3).

The complete calculation is

$$
\boxed{
\begin{aligned}
\mathbb H^0(X,\mathcal A_E)&\simeq\mathbf C,\\
\mathbb H^1(X,\mathcal A_E)&\simeq H^1(X,T_X),\\
\mathbb H^2(X,\mathcal A_E)&\simeq
\ker\!\left[H^2(X,T_X)\xrightarrow{\,c_1(E)\,}H^3(X,\mathcal O_X)\right],\\
\mathbb H^3(X,\mathcal A_E)&=0.
\end{aligned}}
\tag{3}
$$

In particular,

$$
\boxed{
\dim\mathbb H^1(X,\mathcal A_E)=h^{2,1}(X),
\qquad
\dim\mathbb H^2(X,\mathcal A_E)=\rho-1.}
\tag{4}
$$

When $\rho=1$, the pair has a smooth local deformation space of dimension $h^{2,1}(X)$ after ignoring its scalar automorphisms. This conclusion holds for a perfect sheaf that is not locally free; replacing derived Ext by cohomology of its sheaf of endomorphisms would give the wrong deformation complex at its base locus.

### Proof

Contraction with a nonzero holomorphic three-form gives $T_X\simeq\Omega_X^2$, and hence

$$
H^0(T_X)=H^3(T_X)=0,
\qquad h^1(T_X)=h^{2,1}(X),
\qquad h^2(T_X)=\rho.
$$

Applying hypercohomology to (2) and using (1) already proves the first two lines of (3). It leaves

$$
0\longrightarrow\mathbb H^2(\mathcal A_E)
\longrightarrow H^2(T_X)
\xrightarrow{\delta_E}\operatorname{Ext}^3(E,E)
\longrightarrow\mathbb H^3(\mathcal A_E)
\longrightarrow0.
\tag{5}
$$

Serre duality identifies $\operatorname{Ext}^3(E,E)$ with the dual of $\operatorname{Hom}(E,E)=\mathbf C\operatorname{id}_E$. Its trace map to $H^3(\mathcal O_X)$ is an isomorphism: its dual sends $1$ to $\operatorname{id}_E$.

The trace of the Atiyah class is $c_1(E)$. Therefore, under this trace identification, $\delta_E$ is the Serre pairing with $c_1(E)$:

$$
H^2(T_X)\otimes H^1(\Omega_X^1)
\longrightarrow H^3(\mathcal O_X).
$$

This pairing is perfect. The hypothesis $c_1(E)\ne0$ makes $\delta_E$ surjective of rank one. Equation (5) now proves the last two lines of (3), including the dimension in (4).

## Application to the actual evaluation sheaf

Let $H$ be an ample integral divisor, put

$$
V=H^3,
\qquad c=c_2(X)H,
\qquad r=h^0(X,H)=\frac V6+\frac c{12},
$$

and define the perfect evaluation cokernel

$$
0\longrightarrow\mathcal O_X(-H)
\xrightarrow{\operatorname{coev}}
H^0(X,H)^*\otimes\mathcal O_X
\longrightarrow E_H\longrightarrow0.
\tag{6}
$$

It has $c_1(E_H)=H$ and is spherical. These assertions do not require basepoint freeness. A quick verification is useful here: Kodaira vanishing and the identity evaluation pairing give

$$
H^0(E_H)=H^0(H)^*,\qquad H^i(E_H)=0\quad(i>0),
$$

and

$$
H^0(E_H(H))=\operatorname{End}H^0(H)/\mathbf C\operatorname{id},
\quad H^2(E_H(H))=\mathbf C,
\quad H^1(E_H(H))=H^3(E_H(H))=0.
$$

Applying $R\operatorname{Hom}(-,E_H)$ to (6) gives (1). Thus (3)–(4) apply to $E_H$.

If $\rho=1$, $H$ is the primitive ample generator modulo torsion, and $r\ge2$, this is the stable torsion-free selector sheaf of the old calculation. Indeed, $|H|$ has no fixed divisor. Every nonzero torsion-free quotient $Q$ of $E_H$ is globally generated and has nonzero effective determinant: a numerically trivial determinant would make $Q$ trivial, contradicting $\operatorname{Hom}(E_H,\mathcal O_X)=0$. Therefore $c_1(Q)\equiv kH$ for an integer $k\ge1$. A proper saturated subsheaf $G\subset E_H$ consequently has $c_1(G)H^2\le0$, whereas $\mu_{H^2}(E_H)=V/(r-1)>0$. This proves its slope stability.

The deformation calculation therefore applies to the stable selector itself, including a possible base curve, rather than only to an auxiliary bundle obtained by increasing the polarization.

## Every deformation of the threefold carries the selector

There is also an explicit all-orders construction. Over any local Artinian deformation $X_A$ of $X$, the line bundle $\mathcal O_X(H)$ extends uniquely up to isomorphism: the obstruction and ambiguity groups are $H^2(\mathcal O_X)$ and $H^1(\mathcal O_X)$, both zero. Write the extension as $H_A$.

The vanishing $H^i(X,H)=0$ for $i>0$ makes $W_A=H^0(X_A,H_A)$ a free $A$-module of rank $r$ with base change. Form

$$
E_A=\operatorname{coker}\!\left[
\mathcal O_{X_A}(-H_A)\longrightarrow W_A^*\otimes\mathcal O_{X_A}
\right].
\tag{7}
$$

The map is injective and its cokernel is $A$-flat: this follows from the local criterion for flatness since the source and target are $A$-flat and their special-fibre map is injective. Thus (7) gives an actual flat sheaf deformation even when $E_H$ is not locally free.

More generally, for a prescribed deformation of $X$ across a small Artinian extension, the obstruction to lifting a spherical perfect $E$ lies in $\operatorname{Ext}^2(E,E)$ and the set of lifted isomorphism classes, when nonempty, is a torsor under $\operatorname{Ext}^1(E,E)$. Both vanish. Induction shows that the forgetful map from pair deformations to threefold deformations has exactly one lifted isomorphism class over each base deformation. Scalar automorphisms of $E$ remain; this is a statement about the scalar-rigidified deformation problem, not an assertion that the unrigidified moduli stack has trivial stabilizer.

Consequently the stability and spherical rigidity of $E_H$ do not cut down the local moduli of $X$. All $h^{2,1}(X)$ directions survive.

The line bundle $\mathcal O_X(H)$ is itself spherical, since its self-Ext groups are $H^i(\mathcal O_X)$. The same calculation therefore applies to the polarized pair $(X,H)$. In fact determinant identifies the deformation problems of $(X,E_H)$ and $(X,H)$ on isomorphism classes over a fixed deformation of $X$: each has a unique lift, and $\det E_A\simeq H_A$. The stable evaluation sheaf adds no deformation constraint beyond the polarization.

## Why ordinary sheaf boundedness does not finish selection

The evaluation sheaf's numerical size is not fixed across the research class. Its Hilbert polynomial with respect to $H$ is

$$
\begin{aligned}
\chi(E_H(tH))
&=r\chi(\mathcal O_X(tH))-\chi(\mathcal O_X((t-1)H))\\
&=\frac{(r-1)V}{6}t^3+\frac V2t^2
+\left(\frac{(r-1)c}{12}-\frac V2\right)t+r.
\end{aligned}
\tag{8}
$$

Already its rank $r-1$ grows with the unknown primitive volume: $c\ge0$ gives $V\le6r$. A bound for the ranks of all these selector sheaves would therefore contain the missing volume bound. Standard boundedness of semistable sheaves with prescribed numerical data does not provide that rank bound, and its fixed or bounded underlying polarized family is also absent here.

In the basepoint-free branch, the complete global evaluation of $E_H$ recovers the original morphism defined by $|H|$:

$$
X\longrightarrow\operatorname{Gr}(r-1,H^0(E_H))\simeq\mathbf P^{r-1}.
$$

Its kernel at a point is the line given by the evaluations of the sections of $H$. If $H$ is very ample, this is precisely the original projective embedding. Packaging the polarization as this generated spherical bundle does not replace that embedding by one of bounded dimension.

This closes the specific rigidity shortcut: a stable spherical selector exists throughout the Picard-one branch and deforms along every complex-structure direction, while its rank and Hilbert polynomial retain the unbounded numerical input. No absolute class-selection mechanism or direct middle-Hodge bound has been obtained by this route.

The complementary [tangent stability calculation](tangent-stability-absolute-bridge.md) proves an actual tilt-stability region for $T_X$ and $\Omega_X^1$ and makes the recent generalized Bogomolov–Gieseker correction constant absolute. Its resulting Euler inequality still depends on $c/V$ and $e/V$ after normalization, with an explicit unbounded formal integral ray satisfying those inequalities. Thus the obstacle there is the retained volume scale, even after uniformity of the correction constant has been supplied.
