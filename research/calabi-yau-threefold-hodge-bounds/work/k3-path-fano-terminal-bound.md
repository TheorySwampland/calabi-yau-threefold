# K3 path with a Fano terminal model at each end

Date: 2026-10-27. Status: derived bound for the specified smooth degeneration route. The hypothesis concerns the two Mori programs selected by an actual common ample polarization. The original cap normals may be rigid, mixed, non-nef, or non-pseudoeffective. Repeated boundary roots, arbitrary smooth internal links, and arbitrary gluing isomorphisms are retained. No reduction of every Calabi–Yau threefold to this route is asserted.

## Theorem

Consider a projective simple normal crossing path

$$
X_0=V_-\cup U_1\cup\cdots\cup U_k\cup V_+,
\tag{FT1}
$$

with smooth projective components, smooth K3 double surfaces, no triple intersection, and trivial dualizing sheaf. Suppose that the two caps are rationally connected and that the path has a proper semistable smoothing, with smooth total space and strict projective Calabi–Yau general fiber. Identify the boundary K3 surfaces by the orbit correspondences of the internal links and the actual gluing maps.

Choose an ample rational divisor on $X_0$, and run the ordinary $K$-MMP with scaling of its restriction on each cap. Suppose that **both final Mori bases are points**. Then the Hodge numbers of the smooth fibers are uniformly bounded, independently of the path, the ample divisor, the two scaling programs, and the number of internal links.

This includes rigid original caps. It does not assume that their anticanonical divisors move, that either original boundary normal is nef or big, or that the two terminal normal classes have bounded mutual intersection.

The proof has three parts. The actual polarization allocates every effective boundary increment between two terminal nef and big K3 classes. A surface estimate bounds its total coefficient and genus. Intersection cohomology then carries this bound through arbitrary terminal cap MMP steps.

## Terminal datum and allocation

Use the notation and the effective increments of [the polarized cap MMP](k3-cap-polarized-mmp.md). On the common smooth K3 surface $S$,

$$
\begin{gathered}
N_\pm=n_\pm-D_\pm,
\qquad H_\pm=t_\pm n_\pm-E_\pm,\\
D_\pm=\sum_i\Gamma_{\pm,i},
\qquad E_\pm=\sum_i\tau_{\pm,i}\Gamma_{\pm,i},
\qquad 0<\tau_{\pm,i}\le t_\pm.
\end{gathered}
\tag{FT2}
$$

Here each $\Gamma_{\pm,i}$ is an effective rational divisor. The absence of the base terms in (FT2) is exactly where the point-base hypothesis is used. The terminal models $W_\pm$ are terminal $\mathbb Q$-factorial Fano threefolds of Picard number one, and

$$
n_\pm\text{ is nef and big},
\qquad n_\pm^2=(-K_{W_\pm})^3.
\tag{FT3}
$$

Fix a universal upper bound $v$ for (FT3), and a universal upper bound $B_F$ for $b_3(W)$ in this Fano class. Both exist by [Birkar's boundedness theorem, Theorem 1.1](https://arxiv.org/abs/1609.05543), applied with dimension three and $\epsilon=1$, followed by a finite topological stratification of a bounded projective family. No effective value is required below.

The [actual link transport formula](k3-link-polarization-transport.md) gives

$$
N_-+N_+=F,
\qquad H_+=H_-+LN_--Z,
\qquad 0\le Z\le LF,
\tag{FT4}
$$

where $F=\sum_j E_j$ is the effective integral total link defect and $L\ge0$ is the sum of the actual ruling degrees. Put $\Theta=t_-+t_++L$. The joint identities become

$$
\begin{aligned}
\Theta n_-
&\equiv(t_++L)D_-+E_-+(t_+D_+-E_+)+t_+F+Z,\\
\Theta n_+
&\equiv(t_-+L)D_++E_++(t_-D_--E_-)+(t_-+L)F-Z.
\end{aligned}
\tag{FT5}
$$

Regard every prime summand of every $\Gamma_{\pm,i}$ as a separate occurrence, and also include the prime summands of $F$. Write these occurrences as $c_aC_a$. Their original coefficients will have the uniform lower bound established below. Equation (FT5) says

$$
n_-\equiv\sum_a\lambda_a c_aC_a,
\qquad
n_+\equiv\sum_a(1-\lambda_a)c_aC_a,
\qquad 0\le\lambda_a\le1.
\tag{FT6}
$$

The coefficient is explicit:

$$
\lambda_a=
\begin{cases}
(t_++L+\tau_{-,i})/\Theta,&c_aC_a\subset\Gamma_{-,i},\\
(t_+-\tau_{+,i})/\Theta,&c_aC_a\subset\Gamma_{+,i},\\
(t_++z_a/c_a)/\Theta,&c_aC_a\subset F,
\end{cases}
\tag{FT7}
$$

where $z_a$ is the coefficient of $Z$ on the corresponding prime of $F$. The last case satisfies $0\le z_a\le Lc_a$. In particular the two allocated coefficients always add to the original coefficient. This is stronger than an effective representative of $n_-+n_+$ alone.

## Uniform index and nonzero charge

Set

$$
r=\operatorname{lcm}(1,2,\ldots,20)=232792560.
\tag{FT8}
$$

For every cap MMP model $(Y,T)$, the boundary $T$ is Du Val K3, $K_Y+T\sim0$, and its different is zero. The minimal resolution is the original $S$. Its contracted ADE configuration has total rank at most 19.

First, $Y$ is smooth away from $T$. This is true initially. For a divisorial contraction, the formula

$$
K_{Y'}=f^*K_Y+aE,
\qquad T'=f^*T-aE,
\qquad a>0,
\tag{FT9}
$$

puts its entire center in $T$, so the target away from $T$ is identified with a smooth open subset of the source. For a flip, every flipped curve has negative intersection with the effective new boundary, because $T^+=-K_{Y^+}$ and $K_{Y^+}$ is positive on the flipped ray. Thus the flipped locus is contained in $T^+$; the target is again smooth off its boundary.

Let $p\in T$ and take the local cyclic index-one cover of $K_Y$, of degree $m$. Its pulled-back boundary $T'$ is Cartier, normal, and plt. Adjunction and the zero different make $T'\to T$ quasi-étale. The restriction has degree $m$: the cover is connected at the closed point, the plt boundary has only one component there, and a nontrivial subgroup acting trivially on that component would ramify in ambient codimension one. These are the usual index-cover and adjunction constructions; see [Kollár, Chapter 2, the index-one-cover construction and adjunction sections](https://web.math.princeton.edu/~kollar/book/chap2.pdf).

A connected quasi-étale cover of a Du Val germ $\mathbb C^2/G$ comes from a subgroup of its finite $G\subset\mathrm{SL}_2(\mathbb C)$. Its cyclic deck group is a cyclic quotient of $G$. The abelianizations have orders $a+1$ for $A_a$, at most four for $D_a$, and three, two, one for $E_6,E_7,E_8$, respectively. Since $a\le19$, one has $m\mid r$. The ADE quotient description and group table are recalled in [Reid's Du Val notes](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf).

If $T$ is smooth at $p$, purity makes this connected cover trivial. Then $K_Y$ and $T$ are Cartier at $p$, and the regularity of the Cartier hypersurface $T$ implies regularity of $Y$. Consequently

$$
\operatorname{Sing}Y\subset\operatorname{Sing}T,
\qquad \#\operatorname{Sing}Y\le19,
\qquad rK_Y\text{ is Cartier}.
\tag{FT10}
$$

The final assertion also uses smoothness away from $T$. In particular $rn_\pm$ is an integral class on the smooth K3. Thus

$$
\frac{2}{r^2}\le n_\pm^2\le v.
\tag{FT11}
$$

For a birational MMP step, on a common resolution the effective difference $p^*K_{Y'}-q^*K_Y$ has integral coefficients after multiplication by $r$. Its restriction to the strict boundary and pushforward to the fixed $S$ therefore gives

$$
r\Gamma_i\text{ is an effective integral divisor}.
\tag{FT12}
$$

Every divisorial step has $\Gamma_i\ne0$. Indeed its exceptional surface meets the boundary in a curve: a contracted $K$-negative curve has positive boundary degree, while the boundary itself is not contracted. The positive discrepancy coefficient in (FT9) leaves a nonzero curve after restriction and passage to the minimal K3. Hence every divisorial step consumes at least $1/r$ in the sum of the coefficients of the increments.

More precisely, if the exceptional divisor maps onto a curve $C\subset T$, then the generic points of $C$ and its inverse image are smooth. The contraction is the ordinary blowup there, its discrepancy is one, and the strict boundary maps birationally to $T$. The corresponding prime $\widetilde C\subset S$ occurs in $\Gamma_i$ with coefficient one. Its normalization has the same genus as the normalization of $C$.

Equations (FT12) and the integrality of $F$ show that every nonzero original occurrence in (FT6) has

$$
c_a\ge1/r.
\tag{FT13}
$$

## Coefficient estimate on a K3 surface

Let $\kappa_{\mathrm{ADE}}$ be the maximum row sum of the inverse of a positive ADE Cartan matrix of total rank at most 19. Solving $\mathsf Cx=\mathbf1$ gives a maximum of 50 for $A_a$ with $a\le19$, a maximum of 170 for $D_a$ with $a\le19$, and maxima 21, 48, 135 for $E_6,E_7,E_8$. The maximum in the $D_a$ case is $(a-2)(a+1)/2$, attained at the trivalent vertex; disconnected configurations do not increase the maximum row sum. Thus $\kappa_{\mathrm{ADE}}=170$. Put

$$
C_{\mathrm{ADE}}=1+57\kappa_{\mathrm{ADE}}=9691.
\tag{FT14}
$$

**Surface lemma.** Let $n$ be a nef and big rational class on a smooth projective K3, with $rn$ integral. For any effective real divisor $A=\sum_C d_CC\equiv n$,

$$
\sum_Cd_C\le r n^2 C_{\mathrm{ADE}}.
\tag{FT15}
$$

Write $s=n^2$. For $n\cdot C>0$, integrality gives $n\cdot C\ge1/r$, and therefore

$$
\sum_{n\cdot C>0}d_C\le rs.
\tag{FT16}
$$

All curves perpendicular to $n$ form a negative definite ADE configuration $R_1,\ldots,R_q$, with $q\le19$. For a prime $C$ of positive $n$-degree $d$, the Hodge index theorem and $C^2\ge-2$ give

$$
0\le C\cdot R_i
\le\sqrt{\frac{2d^2}{s}+4}
\le3rd.
\tag{FT17}
$$

The last inequality uses $s\ge2/r^2$ and $rd\ge1$. Include every null root, assigning coefficient zero if absent from $A$. Intersecting $A\equiv n$ with the roots gives the Cartan system

$$
\mathsf C(d_{R_1},\ldots,d_{R_q})^{\mathsf t}=b,
\qquad
b_i=\sum_{n\cdot C>0}d_C(C\cdot R_i)\le3rs.
\tag{FT18}
$$

The inverse Cartan matrix is nonnegative. Hence each root coefficient is at most $3rs\kappa_{\mathrm{ADE}}$, and their total is at most $57rs\kappa_{\mathrm{ADE}}$. Together with (FT16), this proves (FT15). The argument controls multiplicity, rather than merely the number of root curves.

Apply (FT15) to the two representatives in (FT6). Their coefficient sums add exactly to the original coefficient sum. Consequently

$$
M:=\sum_a c_a
\le r(n_-^2+n_+^2)C_{\mathrm{ADE}}
\le M_0:=2rvC_{\mathrm{ADE}}.
\tag{FT19}
$$

The original occurrences count every repeated cap root separately. They also count the full integral multiplicity of every internal defect.

## Genus estimate

Assign each occurrence in (FT6) to a side whose allocation coefficient is at least $1/2$. On that side write its allocated coefficient as $d_a\ge c_a/2\ge1/(2r)$, and write $n$ for that side's nef and big class. Then

$$
n\cdot C_a\le\frac{n^2}{d_a}\le2rn^2.
\tag{FT20}
$$

For the assigned curves of nonnegative square, Hodge index gives

$$
\begin{aligned}
\sum_a c_aC_a^2
&\le\frac{2}{n^2}\sum_a d_a(n\cdot C_a)^2\\
&\le\frac{2}{n^2}\left(\max_a n\cdot C_a\right)
                  \sum_a d_a(n\cdot C_a)
\le4rn^2.
\end{aligned}
\tag{FT21}
$$

The last sum is at most $n^2$, since it uses only part of an effective representative of $n$. A negative prime curve on a smooth K3 is a rational $(-2)$-curve. Adjunction therefore proves

$$
G:=\sum_a c_a g(\widetilde C_a)
\le M+2r(n_-^2+n_+^2)
\le G_0:=M_0+4rv.
\tag{FT22}
$$

Here $\widetilde C_a$ denotes normalization. No mutual-intersection bound between curves allocated to different sides is used.

## Local comparison with intersection cohomology

There is a uniform constant

$$
K_{\mathrm{link}}=19\cdot119
\tag{FT23}
$$

such that every cap MMP model $Y$ satisfies

$$
0\le b_3(Y)-\dim IH^3(Y,\mathbb Q)\le K_{\mathrm{link}}.
\tag{FT24}
$$

Here and below all cohomology has rational coefficients. To prove the local bound, use the index-one cover at $p\in\operatorname{Sing}Y$. Its boundary is a Du Val cover of the boundary germ at $p$. The latter has ADE rank at most 19, so its finite subgroup of $\mathrm{SL}_2$ has order at most 120. The covered boundary corresponds to a subgroup of this group; its ADE rank is at most 119. This deliberately coarse estimate follows directly from the ADE group table.

The covered ambient germ is Gorenstein terminal and therefore an isolated cDV hypersurface. Its Cartier boundary is a Du Val hypersurface section. The corresponding Milnor open book on the five-dimensional link has the Du Val Milnor fiber as its page; see [Evans–Lekili, Remark 1.2](https://lekili.freemath.xyz/research/cdv.pdf). That page has $H^1=0$ and second Betti number equal to its ADE rank. Its boundary is a Du Val link, a rational homology three-sphere.

The Wang sequence bounds $H^2$ of the page mapping torus by $H^2$ of the page. Filling the binding preserves this bound: in Mayer–Vietoris the only additional $H^1$ from the binding times a circle maps isomorphically to the base-circle $H^1$ of the mapping torus. Thus the covered ambient link has $b_2\le119$. The finite quotient to the original link has rational cohomology given by invariants, so

$$
b_2(\operatorname{Link}(Y,p))\le119.
\tag{FT25}
$$

The same cover gives $H^1(\operatorname{Link}(Y,p),\mathbb Q)=0$: the link of an isolated three-dimensional hypersurface is simply connected, and the finite quotient has no rational first cohomology. The cover is unramified away from the isolated point.

For clarity, (FT25) bounds the cohomology of the **link**. It does not bound the Milnor number or vanishing-cycle space of the threefold singularity. A fixed Du Val section does not supply such a bound.

Normalize $IC_Y$ to be $\mathbb Q_Y[3]$ on the smooth locus. For isolated singularities with rational $H^1$ of the link zero, the cone of

$$
\mathbb Q_Y\longrightarrow IC_Y[-3]
\tag{FT26}
$$

is the point-supported sheaf with stalk $H^2(\operatorname{Link}(Y,p))$, placed in degree two. This is the local truncation description of the intersection complex; see [de Cataldo–Migliorini, §3.8](https://arxiv.org/pdf/math/0306030). The associated global exact sequence contains

$$
\bigoplus_pH^2(\operatorname{Link}(Y,p))
\longrightarrow H^3(Y)
\longrightarrow IH^3(Y)
\longrightarrow0.
\tag{FT27}
$$

Equations (FT10), (FT25), and (FT27) prove (FT24).

## A curve contraction and a small map

Let $f:Y\to Z$ be a terminal threefold divisorial contraction with center an irreducible curve $C$. All fibers have dimension at most one: a two-dimensional fiber would contain the irreducible exceptional divisor and make its center a point.

The only nonconstant cohomology sheaves of $IC_Y$ are supported at isolated singular points and have degrees $-2,-1$. For a fiber of dimension at most one, the spectral sequence of its restricted cohomology sheaves consequently shows

$$
H^j(i_z^*Rf_*IC_Y)=0\qquad(j\ge0).
\tag{FT28}
$$

Together with proper self-duality, this proves that $Rf_*IC_Y$ is perverse: along a generic center curve its top stalk degree is $-1$, and at a point it has no positive degree. The projective decomposition theorem gives an $IC_Z$ summand and summands supported on $C$ or on points. Equation (FT28) excludes point summands. Over a dense smooth open subset of $C$, the contraction is an ordinary blowup with fiber $\mathbb P^1$. The remaining local system has rank one and is constant, being generated by the oriented fiber class. Thus

$$
Rf_*IC_Y\simeq IC_Z\oplus IC_C(\mathbb Q)(-1),
\tag{FT29}
$$

where $IC_C=\nu_*\mathbb Q_{\widetilde C}[1]$ for the normalization $\nu:\widetilde C\to C$. Taking degree-zero hypercohomology proves

$$
\dim IH^3(Y)=\dim IH^3(Z)+2g(\widetilde C).
\tag{FT30}
$$

This proof is valid for a singular center curve. Its arithmetic genus and branch graph are not substituted for the normalization genus. The needed decomposition theorem and semisimplicity are in [de Cataldo–Migliorini, Theorem 2.3.1](https://arxiv.org/pdf/math/0306030); (FT28)–(FT30) are the application here.

For a small birational contraction, the exceptional image consists of points. The same fiber calculation gives the strict support and cosupport conditions for intermediate extension, hence

$$
Rf_*IC_Y\simeq IC_Z.
\tag{FT31}
$$

Applying (FT31) to both sides of a flip proves invariance of $IH^3$. The [small-map lemma](movable-k3-cap-betti-bound.md) gives the same argument for the more general klt setting. No invariance of ordinary $b_3$ under a flip is assumed.

## A point contraction and MMP depth

Let $d_\pm$ be the number of divisorial contractions in the two cap programs. Picard number and (FT12) give

$$
\rho(V_\pm)=1+d_\pm,
\qquad d_-+d_+\le rM_0.
\tag{FT32}
$$

The depth of a terminal threefold is the minimum number of minimal-discrepancy non-Gorenstein extractions needed to reach a Gorenstein model. It starts at zero for a smooth cap. Under a flip it strictly decreases; under a divisorial contraction to a curve it does not increase; under a divisorial contraction to a point it increases by at most one. These are [Cascini–Zhang, Proposition 2.17](https://www.numdam.org/item/10.5802/aif.2841.pdf), quoting the Chen–Hacon factorization results. Therefore every model in either program has

$$
\operatorname{dep}(Y)\le d_\pm\le rM_0.
\tag{FT33}
$$

This argument covers every individual MMP step and does not require a minimal-model, rather than Mori-fiber, endpoint.

For an extremal divisorial contraction $f:Y\to Z$ to a point, [Hsin-Ku Chen, Proposition 4.3 of the arXiv version](https://arxiv.org/pdf/1605.04372) proves

$$
|e(Y)-e(Z)|\le D'_{\operatorname{dep}(Y)},
\tag{FT34}
$$

where the controlling depth is that of the **source**. The other Betti numbers agree except that $b_2,b_4$ each drop by one. Hence

$$
|b_3(Y)-b_3(Z)|\le D'_{\operatorname{dep}(Y)}+2.
\tag{FT35}
$$

These other-degree formulas are Chen's Lemma 1.1 and Corollary 2.10. The corresponding article appeared in [the Bulletin of the London Mathematical Society, 51 (2019), 563–576](https://doi.org/10.1112/blms.12252); the displayed proposition numbering refers to the linked preprint.

Set

$$
R_0=\lceil rM_0\rceil,
\qquad
Q_0=\max_{0\le d\le R_0}D'_d+2+K_{\mathrm{link}}.
\tag{FT36}
$$

Combining (FT24), (FT33), and (FT35) gives the direction needed to recover the original cap:

$$
\dim IH^3(Y)\le\dim IH^3(Z)+Q_0
\tag{FT37}
$$

at every point contraction. In particular the one-sided global inequality in Chen's main theorem is not being reversed.

Let $G_{\mathrm{cap}}$ be the part of the weighted genus sum (FT22) contributed by the cap increments. Each curve contraction has its center curve as a coefficient-one summand of its increment. Equations (FT30), (FT31), and (FT37), read backward from the bounded Fano endpoints, therefore give

$$
b_3(V_-)+b_3(V_+)
\le2B_F+2G_{\mathrm{cap}}+rM_0Q_0.
\tag{FT38}
$$

The initial smooth caps have ordinary cohomology equal to intersection cohomology. Their rational connectedness also gives $b_2(V_\pm)=\rho(V_\pm)$. This proves a uniform cap Betti bound without requiring a factorization into smooth boundary-curve blowups.

## Smoothing bound

For the internal link $U_j$, let $a_j$ denote the number of its interior fixed curves plus one half the number of its isolated fixed points, and let $g_j$ be the sum of the genera of its interior fixed curves. The [smooth-link divisor budget](link-divisor-budget.md) gives

$$
\begin{gathered}
b_2(U_j)=23+a_j,\qquad b_3(U_j)=2g_j,\\
\sum_j a_j\le\operatorname{mass}(F)\le M_0,
\qquad
\sum_jg_j\le G_{\mathrm{link}},
\qquad G_{\mathrm{cap}}+G_{\mathrm{link}}\le G_0.
\end{gathered}
\tag{FT39}
$$

Write $\delta$ for the difference-of-restriction map from component $H^2$ to double-surface $H^2$. Restriction from an internal link $U_j$ to its source K3 is surjective. Indeed, resolve the rational orbit projection $U_j\dashrightarrow S$ by $p:Y\to U_j$ and $q:Y\to S$, choosing $p$ to be an isomorphism over the whole source open cell, where the projection is already regular. Then $p_*q^*:H^2(S)\to H^2(U_j)$ restricts to the identity on that boundary. Choosing these 22-dimensional subspaces one link at a time makes the restriction matrix triangular on the first $k$ double surfaces. Hence

$$
\operatorname{rank}\delta=22k+\kappa,
\qquad 0\le\kappa\le22.
\tag{FT40}
$$

The [semistable path formula](link-topology-projectivity.md) now yields

$$
\begin{aligned}
h^{1,1}(X_t)
&=b_2(V_-)+b_2(V_+)+\sum_j a_j-\kappa-1,\\
b_3(X_t)
&=b_3(V_-)+b_3(V_+)+2\sum_jg_j+44-2\kappa.
\end{aligned}
\tag{FT41}
$$

Thus one possible qualitative bound is

$$
\boxed{\begin{aligned}
h^{1,1}(X_t)&\le1+(r+1)M_0,\\
h^{2,1}(X_t)&\le B_F+G_0+\tfrac12rM_0Q_0+21.
\end{aligned}}
\tag{FT42}
$$

In the second line use $b_3(X_t)=2+2h^{2,1}(X_t)$. Every constant in (FT42) depends only on the fixed dimension, the rank-19 ADE table, and the stated Fano and point-contraction boundedness theorems. The number $k$ cancels directly. No contraction or new smoothing of a shortened path is required.

## Scope

The new input is the simultaneous allocation (FT6), including the root coefficients, combined with the terminal-MMP topology argument. It proves a bound for a smooth K3 degeneration path whenever the two ordinary cap MMPs selected by one actual ample polarization both end over points. The caps themselves may be rigid and their original normals may have mixed sign.

If either Mori base has positive dimension, the terms $B_--B_+$ and $B_+-B_-$ remain on the left of the joint identities in the polarized cap note. They are not controlled by the argument above. The theorem also does not assert that every strict projective Calabi–Yau threefold has such a degeneration or such a choice of scaled cap MMPs.
