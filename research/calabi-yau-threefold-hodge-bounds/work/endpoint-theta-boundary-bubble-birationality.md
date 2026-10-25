# Endpoint theta boundary bubble and birationality

Date: 2026-10-25. Status: new argument, pending separate mathematical review. A simple boundary of the rank-eight theta star produces a degree-one ruling-plane component in the graph compactification. This forces the generic theta projection to be birational. The same boundary has a length-one defect in the opposite halfspinor: a flat extension with the fixed quotient exists, but its special fibre is not reflexive. Neither statement proves that the projection is an embedding or bounds the gonality.

## Result

Retain the smooth nef-big source and endpoint notation of [the theta charge theorem](endpoint-theta-rank-eight-charge.md) and [the fixed-kernel theorem](endpoint-theta-rank-eight-fixed-kernel.md):

$$
V=H^3=3b+6,\qquad T=H^0(C,A-E),\qquad \deg E=k,
\qquad F=\operatorname{Fix}|A-E|,\quad \nu=\deg F.
\tag{1}
$$

Assume that the fixed-section theta star has generic rank eight. Choose its fixed section $s$ generally, so that

$$
D_s=F+D_s',\qquad D_s'\text{ reduced},\qquad
N=\deg D_s'=V-k-\nu.
\tag{2}
$$

Then the support map of a general member is birational onto its image:

$$
\boxed{\deg\bigl(\operatorname{Bl}_{F}X\longrightarrow Y_t\subset Q_t^6\bigr)=1.}
\tag{3}
$$

In particular, the general reduced image itself has ruling charges $\{k,V-k-\nu\}$; no division by a generic map degree is needed. The statement applies to a general fixed $s$ for which the star has generic rank eight. If one starts with a rank-eight pair, rank eight remains open when $s$ varies, so this general choice of $s$ is available.

The proof uses the actual parameter boundary, rather than a Chern-class contradiction on a hypothetical family of fibrewise reflexive hulls.

The independent [finite-field and one-point-fibre proof](endpoint-theta-rank-eight-birationality.md) obtains the same generic birationality from descent through the fixed four-coordinate map. It does not require the selected boundary member itself to have rank eight. The rank-eight boundary chosen here also permits the local halfspinor calculation below.

## A simple boundary retains rank eight

The [residual-birationality theorem](endpoint-theta-residual-birationality.md) says that the complete basepoint-free series $M=A-E-F$ is birational and that

$$
\nu+\varepsilon\le3,\qquad k+\nu+\varepsilon\le b+6.
\tag{4}
$$

The morphism defined by $M$ is an isomorphism onto its image outside a finite set. A general divisor $D_s'$ is reduced and avoids that set. Thus its $N$ points have distinct images under the residual morphism. Equivalently, the evaluation hyperplanes

$$
H_p=\{[t]\in P:=\mathbf P(T/\mathbf C s):t(p)=0\},
\qquad p\in D_s',
\tag{5}
$$

are pairwise distinct. Evaluation descends to $T/\mathbf C s$ because $s(p)=0$.

The lifted quadric is linear in $[t]$. Since its generic rank is eight, some $8\times8$ minor of its ambient symmetric matrix is a nonzero homogeneous polynomial of degree eight on $P$. If every $H_p$ lay in the rank-drop locus, all their distinct linear equations would divide that polynomial. This is impossible because

$$
N=3b+6-k-\nu\ge2b+\varepsilon>8.
\tag{6}
$$

Choose one $H_p$ not contained in the rank-drop locus. At its generic point, the quadric still has rank eight, $t$ vanishes at $p$ and at no other point of $D_s'$, and the exact-base theorem gives

$$
\Xi_t=F+p.
\tag{7}
$$

The fixed part has no multiplicity increase because $s$ has precisely its fixed multiplicity there. No rank-seven degeneration or constant-rank assumption on the entire projective star is required.

## The graph acquires one ruling plane

Let $R=\mathcal O_{P,\eta(H_p)}$ be the discrete valuation ring at the generic point of this chosen hyperplane. Write $\tau$ for a uniformizer, $K$ for its fraction field, and $\kappa$ for its residue field. Both the generic and special quadratic forms have rank eight. Their supports therefore form a rank-eight vector bundle over $R$, and define a smooth relative quadric $\mathcal Q\to\operatorname{Spec}R$.

The eight supporting sections define a rational map from $X_R$ to $\mathcal Q$. At the persistent base $F_R$ its base ideal is the pullback of the fixed ideal of $F$. This follows directly from the local equality of the coordinate ideal with $(\ell_1,\ell_2,s,t)$: near $F$, the section $s$ already has exactly the fixed multiplicity.

At the new point $p$ in the special fibre, complete locally and use regular parameters $x,y,z$ on $X_\kappa$, with $C=(x,y)$ and $s$ a unit times $z$. The four fixed coordinates generate $(x,y,z)$. Modulo that ideal, one of the opposite coordinates is a unit times $t(p)$, because the gonality pencil is generated at $p$. Transversality to $H_p$ makes $t(p)$ a uniformizer. Hence the total coordinate ideal is

$$
I_{\mathrm{total},p}=(x,y,z,\tau).
\tag{8}
$$

Let $\mathcal G=\operatorname{Bl}_{I_{\mathrm{total}}}(X_R)$, with its induced proper map $\beta:\mathcal G\to\mathcal Q$. It is integral and $R$-flat. Near $F$ this is a product blowup, so it contributes no new vertical three-dimensional component. Near $p$ it is the blowup of the origin in a regular fourfold. Consequently its special-fibre cycle is

$$
[\mathcal G_\kappa]_3=[\widetilde X_\kappa]+[B],
\qquad
\widetilde X_\kappa=\operatorname{Bl}_{F+p}(X_\kappa),
\qquad B\simeq\mathbf P^3_\kappa.
\tag{9}
$$

Both multiplicities are one: locally the divisor of $\tau$ is the strict transform of $\tau=0$ plus the exceptional divisor.

The images of the eight coordinate sections span the four-dimensional vector space $(x,y,z,\tau)/(x,y,z,\tau)^2$. Thus $\beta|_B$ is a linear embedding into $\mathbf P^7_\kappa$. The quadratic relation puts its image inside the smooth special quadric, so

$$
\beta|_B:B\xrightarrow{\sim}\Pi,
\qquad \Pi\simeq\mathbf P^3_\kappa\subset Q_\kappa^6
\tag{10}
$$

is a maximal ruling plane. In particular this component has map degree one, not an unspecified exceptional multiplicity.

The main special component maps onto a threefold $Y_{\mathrm{sp}}$: its moving cube is $V-\nu-1>0$. Moreover $Y_{\mathrm{sp}}$ is nondegenerate in $\mathbf P^7_\kappa$, because the special quadric has eight linearly independent supporting sections. Therefore $Y_{\mathrm{sp}}\ne\Pi$.

## Degree divisibility forces birationality

Let $Y_K$ be the reduced generic image, and let $\delta$ be the generic degree of $\beta_K$. This is the degree over the generic point of the original theta star, since $K=\mathbf C(P)$. Let $\mathcal Y$ be the scheme-theoretic closure of $Y_K$ in $\mathcal Q$. It is integral and $R$-flat.

Proper pushforward commutes with specialization on the group of cycles, before passing to rational equivalence; see [Stacks Project, Lemma 62.4.5](https://stacks.math.columbia.edu/tag/0H4H). Applying it to $\beta_{K,*}[\mathcal G_K]=\delta[Y_K]$ and (9) gives an equality of actual three-cycles on $Q^6_\kappa$:

$$
\delta[\mathcal Y_\kappa]_3
=\delta_{\mathrm{sp}}[Y_{\mathrm{sp}}]+[\Pi].
\tag{11}
$$

Here $\delta_{\mathrm{sp}}$ is the degree of the map from the main special component. Since $Y_{\mathrm{sp}}\ne\Pi$, the coefficient of $\Pi$ on the right is exactly one. Every coefficient on the left is divisible by $\delta$. Therefore $\delta=1$, proving (3). A rational inverse over $\mathbf C(P)$ spreads out after shrinking $P$, so a general complex parameter also has a birational support map.

The coefficient comparison would not follow from equality of Chow classes alone: distinct threefolds on $Q^6$ can have the same numerical class. The cycle-level specialization statement is essential.

Geometrically, the flat closure of the generic image has a ruling-plane component in this special fibre. The actual image of the boundary member is its other component. Thus flatness of the image closure does not identify its special fibre with the image of the special rational map.

## The corresponding halfspinor defect

The boundary also makes precise the obstruction to compactifying only the fibrewise hulls in [the fixed-kernel theorem](endpoint-theta-rank-eight-fixed-kernel.md). Work in the local ring

$$
S=\kappa[[x,y,z,\tau]],\qquad
J=(x,y,z)S,\qquad \mathfrak n=(x,y,z,\tau)S.
\tag{12}
$$

A hyperbolic change preserving the distinguished pure spinor, followed by a Koszul skew shear, puts the Clifford operator in the form $w\wedge+\tau\iota_4$, where $w=(x,y,z,0)$. The skew shear removes the first three opposite coordinates using the regular sequence $x,y,z$, and then removes the $J$-part of the fourth. No division by $\tau$ is needed.

Define

$$
\mathscr C=\operatorname{coker}[S\xrightarrow{(x,y,z,\tau)}S^4],
\qquad
\mathscr B=\ker[S^4\xrightarrow{(x,y,z,\tau)}S].
\tag{13}
$$

The two total-space reflexive halfspinor hulls, labeled with the distinguished pure section in $\mathscr E$, are locally

$$
\mathscr E\simeq S\oplus\mathscr C,
\qquad
\mathscr F\simeq S\oplus\mathscr B=\mathscr E^*.
\tag{14}
$$

These formulas follow by splitting the exterior algebra into terms containing its fourth basis vector and terms not containing it, and applying the Koszul complex on $x,y,z,\tau$. The Clifford image before taking the first hull is $\mathfrak n\oplus\mathscr C$; the other image is already $S\oplus\mathscr B$. The depths of $\mathscr C$ and $\mathscr B$ are three and two, respectively, so (14) is reflexive over the regular four-dimensional ring. Both modules are flat over $\kappa[[\tau]]$.

Contraction on the second summand has the explicit form

$$
\mathscr B=\{(u,v)\in S^3\oplus S:(x,y,z)u+\tau v=0\}
\longrightarrow J,\qquad (u,v)\longmapsto v.
\tag{15}
$$

Its image is $J$, and its kernel is $\operatorname{syz}(x,y,z)$. Hence the fixed-quotient extension does extend flatly across the boundary. Its extension class is $-\tau$ times the ordinary Koszul extension of $J$ by its syzygy module.

Set $R_0=S/(\tau)$, $\mathfrak m=(x,y,z)R_0$, and $Q=R_0^3/R_0(x,y,z)$. The special fibre and its reflexive hull are

$$
\mathscr F|_0\simeq R_0\oplus Q\oplus\mathfrak m,
\qquad
(\mathscr F|_0)^{**}\simeq R_0^2\oplus Q,
\qquad
(\mathscr F|_0)^{**}/\mathscr F|_0\simeq\kappa(p).
\tag{16}
$$

The first expression comes from the split specialization of the extension in (15). The fibrewise Clifford hull is the middle expression. Taking that hull replaces the pure-section quotient $\mathfrak m$ by $R_0$, which is exactly the disappearance of $p$ from the quotient ideal in the earlier fixed-kernel calculation. For the other chirality, $\mathscr E|_0$ already equals its fibrewise hull.

In global or supported $K$-theory, (16) gives

$$
[(\mathscr F|_0)^{**}]-[\mathscr F|_0]=[\kappa(p)],
\qquad
\Delta\chi=1,\quad\Delta\operatorname{ch}_3=[p],\quad\Delta c_3=2[p].
\tag{17}
$$

The determinant and the first two Chern classes do not detect this point defect. In ordinary $G_0$ of the regular local ring, $[\kappa(p)]=0$; the global or supported qualification in (17) is necessary.

## Limit of an elementary transformation

There is no correction supported only at this total-space point which is flat and has a torsion-free reflexive special fibre. Indeed, suppose $G$ is flat over $\kappa[[\tau]]$ and agrees with $\mathscr F$ away from the origin. Flatness excludes point-supported torsion in $G$. The reflexive extension property therefore embeds $G$ in $\mathscr F$, with finite-length cokernel $T$. Tensoring with $R_0$ gives

$$
\ker(\tau:T\to T)\hookrightarrow G|_0.
\tag{18}
$$

If $G|_0$ is torsion-free, this finite-length submodule is zero. Since $\tau$ is nilpotent on $T$, it follows that $T=0$. Thus $G=\mathscr F$, whose special fibre in (16) is not reflexive. A lower elementary transformation retains flatness but creates point torsion in the special fibre; an upper point modification cannot be flat.

The fixed maximal isotropic space labels the two rulings over the rank-eight parameter locus, and the relative quadric is smooth at this boundary. There is no obligatory interchange of the rulings around $H_p$. Chern-class and monodromy bookkeeping alone therefore does not bound the number of these hyperplanes. The graph compactification supplies a different restriction: its degree-one bubble forces birationality by (11).

## Scope

The result removes the generic-degree ambiguity from the actual rank-eight theta projection. It does not prove injectivity, immersivity, normality or smoothness of its image, or the absence of contracted curves. The original finite base $F$ may still have length up to three. Thus results requiring a smooth closed embedding into $Q^6$ do not become applicable from (3) alone.

The established inequality $V\le(k+1)^2$ remains unchanged, and the available upper bound on $k$ still grows with $b$. The general uniform Hodge-number question remains unresolved.
