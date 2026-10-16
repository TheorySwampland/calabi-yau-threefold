# A deformation-branch obstruction to neutral elliptic trees

Batch-forty-one geometric restriction: the [ambient normal quotient](neutral-crossing-ambient-normal-obstruction.md) excludes neutrality for nef-normal regular embeddings and for Gross’s standard obstructed scroll. A rational leaf requires a negative normal quotient; in an anticanonical hypersurface its degree is exactly −2. The abstract reducible-base possibility below remains open in other ambients.

## Result and scope

Consider an actual projective strict Calabi–Yau transition

\[
f:X\longrightarrow Y\rightsquigarrow Z
\]

in the exact scope of the [intrinsic crossing calculation](nodal-a1-curve-intrinsic-cost.md). Thus the entire singular locus is a connected reduced nodal curve \(C\), the transverse singularity is A1 on its smooth stratum, and every crossing has equation \(xy=z^2w^2\). There is no additional point singularity or exceptional point divisor. Suppose

\[
p_a(C)=q=1,\qquad \delta>0.
\]

The normalization has one elliptic component and \(\delta\) rational components, with tree dual graph. Let \(L\) be the number of rational leaves of that graph, let \(d=h^{2,1}(X)\), and put

\[
G=h^{2,1}(Z)-d,\qquad
\ell=h^{1,1}(X)-h^{1,1}(Z),\qquad
e=\dim\operatorname{Ext}^1(\Omega_Y,\mathcal O_Y).
\]

This note proves the following necessary condition for neutrality:

\[
\boxed{G=0\quad\Longrightarrow\quad
\operatorname{Def}(Y)_{\mathrm{red}}\text{ is reducible at }0.}
\tag{1}
\]

In particular, **analytic irreducibility of the local deformation base implies \(G\ge1\) on every smoothing**. The result does not assume that a smoothing has a nonzero first-order smoothing parameter.

There is a precise dichotomy for one elliptic component with exactly one rational tail, so \(\delta=L=1\). If \(Y\) is smoothable, then

\[
\boxed{e=d+1,\qquad
\operatorname{Ext}^1(\Omega_Y,\mathcal O_Y)
\longrightarrow H^0(\mathcal T_Y^1)\simeq\mathbf C^2
\text{ is onto}.}
\tag{2}
\]

Moreover:

* If \(\operatorname{Def}(Y)\) is regular, every smoothing has \(G=1\).
* If \(\operatorname{Def}(Y)\) is obstructed, every smoothing has \(G=0\). The reduced base then has at least two distinct \(d\)-dimensional components: one contains the deformations obtained by blowing down \(X\), and another contains smooth fibers.

Thus a neutral one-tail example, if it exists, must have a higher-order obstruction despite having no first-order local-to-global obstruction. The [constructed one-tail example](elliptic-tail-crossing-complete-intersection.md) belongs to the first case; it is not reconstructed here.

For a general elliptic tree, there are additional uniform numerical consequences:

\[
\boxed{h^0(\omega_C^2)=h^1(\omega_C^2)=L,}
\tag{3}
\]

\[
\boxed{d+1\le e\le d+\delta+L-1,\qquad
0\le G\le\delta+L-1,\qquad
\ell\ge\delta-L+1\ge1.}
\tag{4}
\]

The first lower bound in (4) requires actual smoothability. The other bounds apply to every actual smoothing. The formal local obstruction space has dimension \(L\), giving the further necessary condition

\[
\boxed{G=0\quad\Longrightarrow\quad 1\le e-d\le L.}
\tag{5}
\]

For a chain attached to the elliptic component, \(L=1\). Neutrality consequently requires the smallest possible tangent excess \(e-d=1\), and a nonzero obstruction equation. If such a chain has \(e\ge d+2\), all its smoothings have positive gain.

These deductions are new and pending separate independent review. They reduce the remaining problem to reducible deformation bases; they do not establish that all exact elliptic-tree deformation bases are irreducible and do not construct a neutral example.

## The leaf calculation

Let \(a_i\) be the valence of a normalized component. On the elliptic component \(E\),

\[
\omega_C^{-1}|_E\simeq
\mathcal O_E\!\left(-\sum_{\text{attachment }p}p\right).
\]

Its degree is strictly negative because \(\delta>0\). Every global section of \(\omega_C^{-1}\) therefore vanishes on \(E\).

On a rational component \(R_i\),

\[
\omega_C^{-1}|_{R_i}\simeq
\mathcal O_{\mathbf P^1}(2-a_i).
\tag{6}
\]

A component of valence at least three has no section. A component of valence two carries a constant section. Every maximal chain of such components meets either the elliptic component or a rational branching component at one end, unless it terminates in a leaf. Starting at its non-leaf end, matching at the nodes forces every constant to vanish. This also handles a path between two branching components.

A rational leaf has restriction \(\mathcal O_{\mathbf P^1}(1)\). Its value at its unique node must be zero, and that condition leaves a one-dimensional space of sections. Such a section extends by zero to all the other components. The leaf contributions are independent. Therefore

\[
H^0(\omega_C^{-1})\simeq
\bigoplus_{\text{rational leaf }R}
H^0\bigl(R,\mathcal O_R(1)(-p_R)\bigr),
\qquad h^0(\omega_C^{-1})=L.
\tag{7}
\]

Serre duality on the Gorenstein nodal curve gives \(h^1(\omega_C^2)=L\). Since \(p_a(C)=1\), Riemann–Roch gives \(\chi(\omega_C^2)=0\). This proves (3).

The case \(\delta=0\) is different: a smooth elliptic curve has \(h^0(\omega_C^2)=1\), while it has no rational leaf. It is excluded from the statement.

## Tangent ceiling and Picard loss

The accepted coherent trace calculation in the one-tail note proves

\[
h^1(T_Y)=d-q=d-1.
\tag{8}
\]

The intrinsic crossing sequence

\[
0\longrightarrow\mathcal T_C^1
\longrightarrow\mathcal T_Y^1
\longrightarrow\omega_C^2
\longrightarrow0
\tag{9}
\]

has point term of length \(\delta\). Hence, by (3),

\[
h^0(\mathcal T_Y^1)=\delta+L,\qquad
h^1(\mathcal T_Y^1)=L.
\tag{10}
\]

The local-to-global Ext sequence gives

\[
e\le d-1+\delta+L.
\tag{11}
\]

A smoothing component has dimension \(h^{2,1}(Z)=d+G\), because its general point is a smooth strict Calabi–Yau and has no infinitesimal automorphism. Its dimension is at most the embedding dimension \(e\) at the central point. The accepted period theorem gives \(G\ge0\). Together with (11), this gives the asserted gain interval.

The accepted intrinsic Euler identity is

\[
\ell+G=2\delta.
\tag{12}
\]

It follows that

\[
\ell\ge2\delta-(\delta+L-1)=\delta-L+1.
\tag{13}
\]

There are \(\delta\) rational vertices, so \(L\le\delta\). Thus every actual genuinely crossed elliptic-tree smoothing loses at least one Picard class. Long chains are quantitatively constrained: if there is only one rational leaf, then \(\ell\ge\delta\). The inequality does not itself exclude \(G=0\).

## A rational exceptional divisor persists under every source deformation

Use the adapted resolution from the intrinsic crossing note. Its Hodge numbers are those of the original \(X\). Since the dual graph is a tree, no normalized component is self-identified at a node. Each exceptional prime over a rational component is a smooth rational ruled surface modified by point blowups. The local toric resolution at a crossing makes this smoothness explicit.

Choose one such prime \(D\subset X\). Adjunction gives

\[
N_{D/X}\simeq K_D.
\tag{14}
\]

As \(D\) is rational,

\[
H^0(K_D)=H^1(K_D)=0.
\tag{15}
\]

There is also a direct line-bundle argument for its persistence. From

\[
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_X(D)
\longrightarrow K_D
\longrightarrow0
\]

and the strict Calabi–Yau vanishings, one obtains

\[
h^0(\mathcal O_X(D))=1,\qquad
H^1(\mathcal O_X(D))=0.
\tag{16}
\]

Every line bundle on \(X\) extends uniquely in a sufficiently small deformation, because \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). Cohomology and base change applied to (16) extend its unique section. Its zero locus gives a relative Cartier divisor \(D_s\), smooth and irreducible after shrinking the base. Thus \(D\) persists under every deformation of \(X\), rather than only under a selected subfamily. Equivalently, the relative deformation problem for \(D\subset X\) has zero tangent and obstruction groups by (15).

Choose an ample line bundle \(A\) on \(Y\), and set \(H=f^*A\). A sufficiently large power of \(H\) has vanishing higher cohomology and is generated. The same holds in a sufficiently small deformation of \(X\). Its relative section algebra blows down that deformation, producing

\[
\beta:\operatorname{Def}(X)\longrightarrow\operatorname{Def}(Y).
\tag{17}
\]

This is the usual blowdown-of-deformations map. The construction is compatible with the original contraction; it does not require changing the chosen smoothing of \(Y\).

For the deformed contraction \(f_s:X_s\to Y_s\),

\[
H_s^2\cdot D_s=H^2\cdot D=0.
\tag{18}
\]

Because \(H_s\) is the pullback of an ample class from the target, (18) says that the image of \(D_s\) has dimension at most one. Therefore \(D_s\) remains exceptional. A crepant birational map from a smooth Calabi–Yau to a smooth target cannot have an exceptional divisor. Consequently every \(Y_s\) in the image of (17) is singular.

The argument uses an actual persistent divisor and its constant intersection number. It does not use a Gromov–Witten calculation or assume that a rational fiber curve persists merely from its first-order normal bundle.

## The blowdown image has the full source dimension

The map (17) has finite fibers as a germ. This is the standard finiteness property of blowdown deformations of a crepant resolution: over a fixed target, the possible projective crepant resolutions are discrete and finite. Gross uses precisely the existence and finite-fiber property of this map in the proof of Theorem 1.7 of [Primitive Calabi–Yau Threefolds](https://arxiv.org/pdf/alg-geom/9512002), citing the deformation-of-contractions theorem of Kollár–Mori for its construction. His introduction also states the finiteness of crepant resolutions of a fixed canonical Calabi–Yau threefold.

Only the fixed central target is needed for the germ statement here. In the present exact analytic scope, discreteness can additionally be seen locally: off the crossings the transverse A1 resolution is unique, while at each crossing the possible crepant models are the finitely many chamber choices for \(xy=z^2w^2\). Isomorphisms of two such resolutions over their common target are unique once fixed on the dense smooth locus. There is no continuous gluing parameter. Thus the central fiber of (17) is zero-dimensional; the analytic map is finite onto its image after choosing small representatives. This does not assert that the number of unrelated absolute flop models is finite.

By Bogomolov–Tian–Todorov,

\[
\operatorname{Def}(X)\text{ is smooth of dimension }d.
\]

Its finite image

\[
B_X=\beta(\operatorname{Def}(X))
\subset\operatorname{Def}(Y)
\tag{19}
\]

is an irreducible closed analytic subgerm of dimension \(d\). By the preceding section,

\[
\boxed{\dim B_X=d,\qquad B_X\subset\Delta_Y,}
\tag{20}
\]

where \(\Delta_Y\) is the discriminant of singular fibers.

The smoothability question concerns components of \(\operatorname{Def}(Y)\) outside this persistent-divisor image. In particular, an actual smoothing of \(Y\) does not automatically lift to a smooth deformation of \(X\).

## Neutrality forces another deformation component

Let \(S\) be an irreducible smoothing component with \(G=0\). Its dimension is \(d\). If it contained \(B_X\), the irreducible subgerm \(B_X\) of the same dimension would equal \(S_{\mathrm{red}}\). Equation (20) would then put all of \(S\) in the discriminant, contradicting that it is a smoothing component.

Thus \(B_X\) is not contained in \(S\). An irreducible component containing \(B_X\) is different from \(S\). This proves (1).

A related argument proves the lower tangent bound in (4). If an actually smoothable \(Y\) had \(e\le d\), (20) would force

\[
d\le\dim\operatorname{Def}(Y)\le e\le d.
\]

Equality of Krull dimension and embedding dimension makes the local deformation ring regular of dimension \(d\). Its irreducible germ would equal \(B_X\), leaving no smooth fiber. Therefore

\[
\boxed{\text{actual smoothability implies }e\ge d+1.}
\tag{21}
\]

This argument is stronger than a comparison of tangent maps: (17) may ramify, so its differential need not be injective. Finite fibers, the dimension of its image, and persistence of \(D\) are the required inputs.

There is no general principle allowing one to discard the reducible-base alternative. Canonical Calabi–Yau threefolds can have reducible deformation spaces; Gross constructs such examples in [The Deformation Space of Calabi–Yau \(n\)-folds with Canonical Singularities Can Be Obstructed](https://arxiv.org/pdf/alg-geom/9402014). Those examples are not asserted to satisfy the crossing scope of this note. They show why irreducibility must be proved here, rather than inferred from the smooth Calabi–Yau unobstructedness theorem.

## The formal obstruction is supported on the leaf contribution

Let \(\widehat Y\) be the formal completion of \(Y\) along \(C\). Since \(Y\) is a hypersurface locally, its cotangent complex has amplitude \([-1,0]\), and its local second deformation sheaf vanishes. Formal coherent cohomology has dimension at most one because the underlying proper support is a curve. The local-to-global Ext spectral sequence consequently gives

\[
T^2_{\mathrm{loc}}
:=\operatorname{Ext}^2_Y(\Omega_Y,\mathcal O_{\widehat Y})
\simeq H^1(\mathcal T_Y^1).
\tag{22}
\]

Completion does not change \(\mathcal T_Y^1\), which is annihilated by a power of the ideal of \(C\). Combining (10) and (22) gives

\[
\boxed{\dim T^2_{\mathrm{loc}}=L.}
\tag{23}
\]

Gross's \(T^1\)-lifting theorem injects the effective global obstruction into this formal local obstruction space; see Theorem 2.2 and Remark 2.17 of [Deforming Calabi–Yau Threefolds](https://arxiv.org/pdf/alg-geom/9506022). The associated dimension estimate says that the deformation base is set-theoretically cut out in its tangent space by at most \(\dim T^2_{\mathrm{loc}}\) equations. Gross applies this estimate explicitly when that dimension is one in Step 1 of the proof of Theorem 1.7 in the primary source cited above. Applying the same estimate here gives, for every irreducible component \(S\),

\[
\dim S\ge e-L.
\tag{24}
\]

Accordingly, every smoothing satisfies

\[
\boxed{G\ge\max\{0,e-d-L\}.}
\tag{25}
\]

Combining (25) and (21) proves (5). In particular, if \(e\ge d+L+1\), every smoothing has positive gain, independently of whether the deformation base is irreducible.

This does not say that all global first-order sections lift, or that the obstruction equations vanish. It measures how many independent effective equations are available. The leaf computation places the surviving high-order obstruction in a finite-dimensional space even though the formal local first-order deformation space need not be finite-dimensional.

## The one-tail dichotomy

Suppose \(\delta=L=1\), and suppose \(Y\) is actually smoothable. The upper bound (11) and lower bound (21) force \(e=d+1\). The local-to-global sequence starts as

\[
0\longrightarrow H^1(T_Y)
\longrightarrow\operatorname{Ext}^1(\Omega_Y,\mathcal O_Y)
\longrightarrow H^0(\mathcal T_Y^1).
\]

Its three dimensions are \(d-1,d+1,2\). The last map is therefore onto, proving (2). This is a consequence of actual smoothability and persistent-divisor geometry, not an independent smoothability criterion.

There are now two possibilities.

If \(\dim\operatorname{Def}(Y)=d+1\), equality with its embedding dimension makes the local ring regular. Every smoothing component is this unique component, and every smooth fiber has \(h^{2,1}=d+1\), so \(G=1\).

If the local ring is not regular, its dimension is at most \(d\). Equation (20) forces it to be exactly \(d\). By (24), every irreducible component has dimension at least \(e-1=d\), so the reduced base is pure of dimension \(d\). Every smoothing component therefore has \(G=0\). By (1), such a component differs from the \(d\)-dimensional persistent-divisor component \(B_X\). There are at least two distinct components. Set-theoretically the base is a nonzero hypersurface germ in its \((d+1)\)-dimensional tangent space.

Thus, within the actually smoothable one-tail scope,

\[
\boxed{
\begin{array}{c|c|c}
\text{local deformation base}&\dim\operatorname{Def}(Y)&
\text{gain on every smoothing}\\
\hline
\text{regular}&d+1&1\\
\text{obstructed}&d&0
\end{array}}
\tag{26}
\]

The obstructed row is a conditional characterization, not an existence assertion. Every local first-order direction already lifts in that row; a neutral example must arise from a nonzero high-order equation with another component outside the blowdown image.

## The chain version and the remaining problem

If the dual graph is a chain starting at the elliptic component, then \(L=1\), although \(\delta\) may be larger. Equations (21), (24), and (25) imply

\[
e\ge d+2\quad\Longrightarrow\quad G\ge1
\]

on every smoothing component. A neutral smoothing therefore forces \(e=d+1\). With that tangent dimension, the same dichotomy (26) applies: regularity gives gain one, while an obstructed smoothable base gives gain zero on all smoothing components.

For a branched tree, neutrality still forces reducibility and \(1\le e-d\le L\). The tangent dimension alone leaves up to \(L\) effective obstruction equations. The absence of a first-order obstruction in the one-tail case cannot be promoted to the vanishing of those equations.

The next decisive task is therefore concrete: either prove that the exact crossing geometry prevents the extra deformation component, or produce a compact smoothable one-tail or one-leaf model with the nonzero hypersurface obstruction in (26). A general simultaneous-resolution lift, or analytic irreducibility of \(\operatorname{Def}(Y)\), is not assumed here. The original absolute Hodge-boundedness problem and the unrestricted existence of crossed neutrality remain unresolved.

Only approved own-unit crossing notes and the primary literature linked above were used. No excluded research finding, team-status summary, partner artifact, or other research unit was accessed.
