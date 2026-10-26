# Minimal elliptic cycle and actual base obstruction

Date: 2026-10-27. Status: new production and scheme-descent theorem, followed by an ideal-power obstruction, pending separate mathematical review. Every degree-one Francia fixed cycle contains a minimal elliptic cycle whose actual image is a Gorenstein lci subscheme of the complete base. The image cannot equal that base on a neighborhood of its entire support. Both the construction and the obstruction retain reducible, nonreduced and null structure. The result does not exclude the resulting non-clean base or the separate null-root quartic obstruction.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be integral nef and big, and assume

$$
r=h^0(X,H)\ge16,\qquad
h^0(X,H-D)\le1\quad(D>0\text{ effective}).
\tag{1}
$$

Let $S\in|H|$ be integral normal Du Val, and write

$$
\pi:\Sigma\longrightarrow S,\qquad
K=K_\Sigma=\pi^*(H|_S),\qquad
V=K^2=H^3>16,\qquad |K|=|M|+Z.
\tag{2}
$$

Suppose the actual fixed divisor contains a degree-one Francia cycle:

$$
0<A\le Z,\qquad KA=1,\qquad A^2=-1,\qquad p_a(A)=1.
\tag{3}
$$

Then there is an effective subcycle $0<F\le A$ and an actual closed subscheme $C\subset S\subset X$ such that

$$
\boxed{
\begin{gathered}
KF=1,\qquad F^2=-1,\qquad p_a(F)=1,\qquad
\omega_F\simeq\mathcal O_F,\\
\pi_*\mathcal O_F=\mathcal O_C,\qquad
R^1\pi_*\mathcal O_F=0,\\
C\text{ is a pure Gorenstein lci curve},\qquad
\omega_C\simeq\mathcal O_C,\qquad
h^0(C,\mathcal O_C)=1.
\end{gathered}}
\tag{4}
$$

The equality in the second line is induced by the actual quotient $\mathcal O_S\twoheadrightarrow\pi_*\mathcal O_F$. Thus $C$ is a closed subscheme, rather than just a finite image algebra. If $B$ is the complete base scheme of $|H|$ and $L=H|_C$, then

$$
\boxed{
C\subset B,\qquad HC=p_a(C)=1,\qquad
h^0(C,L^m)=m,\quad H^1(C,L^m)=0\quad(m\ge1).
}
\tag{5}
$$

Moreover,

$$
\boxed{
I_B|_U\ne I_C|_U
\quad\text{for every open neighborhood }U\supset\operatorname{Supp}C.
}
\tag{6}
$$

Here $F$ and $C$ are not assumed reduced or irreducible. The curve $C$ need not be Cartier on $S$. The proof repairs this possible failure of Cartier descent before using its ambient ideal powers. The actual minimum-selector range $V\ge730$ satisfies (1)–(2), since atomicity is established there and nef Riemann–Roch gives $r\ge V/6$.

## Production of the minimal cycle

Choose $F\le A$ minimal among the nonzero effective subcycles with $p_a(F)\ge1$. Such a cycle exists by (3), and every proper nonzero subcycle has arithmetic genus at most zero. If $F=F_1+F_2$ with both summands nonzero, genus additivity gives

$$
F_1F_2=p_a(F)-p_a(F_1)-p_a(F_2)+1\ge2.
\tag{7}
$$

Thus $F$ is numerically two-connected, with its coefficients retained. In particular $h^0(F,\mathcal O_F)=1$, by the [one-connected cycle section lemma](atomic-nef-genus-two-cycle-exclusion.md#a-section-on-a-one-connected-cycle).

Since $K$ is nef and $F\le A$, its degree is either zero or one. If $KF=0$, adjunction and $p_a(F)\ge1$ would give $F^2\ge0$, contradicting negative definiteness on $K^\perp$. Therefore $KF=1$. Hodge index and adjunction give

$$
2p_a(F)-3=F^2\le\frac1V<1.
\tag{8}
$$

The left side is an odd integer at least $-1$. It follows that $p_a(F)=1$ and $F^2=-1$.

Duality supplies a nonzero section $\eta\in H^0(F,\omega_F)$. Its annihilator quotient $\mathcal O_G$ embeds in $\omega_F$, so it is pure Cohen–Macaulay of dimension one. A pure codimension-one subscheme of the smooth surface is Cartier; hence $G$ is an actual effective subcycle of $F$. Finite duality identifies $\eta$ with a section of $\omega_G$ generating at every generic point. Its finite zero scheme therefore gives

$$
2p_a(G)-2\ge0.
\tag{9}
$$

Minimality forces $G=F$. The resulting generically regular section of $\omega_F$ has total zero length $2p_a(F)-2=0$, so it is nowhere zero. This proves $\omega_F\simeq\mathcal O_F$, including at nonreduced components.

There is exactly one positive-degree prime component $E$ of $F$, and its coefficient is one. Write $F=E+T$, where $KT=0$. Adjunction on $F$ gives

$$
(K+F)|_F\simeq\mathcal O_F,\qquad
FE=-1,\qquad FR=0
\quad\text{for every null prime }R\subset F.
\tag{10}
$$

Since $E^2=2p_a(E)-3$ and $ET\ge0$, one has $p_a(E)\le1$. If $p_a(E)=1$, then $E^2=-1$ and $ET=0$; two-connectedness makes $T=0$. Otherwise $E$ is a smooth rational curve and

$$
\boxed{E^2=-3,\qquad ET=2,\qquad T^2=-2.}
\tag{11}
$$

The second alternative includes minimal elliptic cycles built from a rational positive-degree component and a possibly nonreduced null cycle. It is not covered by assuming that the positive component itself has one canonical section.

## The full exceptional contact

Let $R_j$ run over the entire exceptional locus of $\pi$, let $\mathsf A$ be its block-diagonal positive ADE Cartan matrix, and put

$$
v_j=FR_j,\qquad u=\mathsf A^{-1}v,\qquad
P=F+\sum_j u_jR_j,\qquad
q=v^{\mathsf T}\mathsf A^{-1}v.
\tag{12}
$$

All $v_j$ are nonnegative integers. For a component contained in $F$, equation (10) gives zero; for any other component, effectivity gives nonnegative intersection. The divisor $P$ is orthogonal to the exceptional roots, and

$$
KP=1,\qquad P^2=-1+q,\qquad
\boxed{q\le1+\frac1V.}
\tag{13}
$$

This uses every exceptional component, including those not initially present in the fixed cycle.

The inverse-Cartan diagonal entries are

$$
(A_n^{-1})_{jj}=\frac{j(n+1-j)}{n+1},\qquad
(D_n^{-1})_{jj}=
\begin{cases}
j,&1\le j\le n-2,\\
n/4,&j=n-1,n,
\end{cases}
\tag{14}
$$

with the $D_n$ chain $1,\ldots,n-2$ forking to the final two vertices. The minimum diagonal entries for $E_6,E_7,E_8$ are $4/3,3/2,2$. These matrices are recorded in [Bertsch–Gyenge–Szendrői, Appendix A, p. 23](https://arxiv.org/pdf/2310.14361v4#page=23).

An entry $v_j\ge2$ contributes at least two to $q$. Two positive entries in a connected block contribute at least $4/3$, since that block has rank at least two and every diagonal entry is at least $2/3$. Thus (13) leaves at most one entry, equal to one, in each active block. Each such block contributes at least $1/2$. Any sum of the remaining diagonal contributions that exceeds one is at least $7/6$: the smallest such sum is $1/2+2/3$, while a single diagonal value above one is at least $6/5$. Since $V>16$, only the following possibilities remain.

| Exceptional contact vector | $q$ |
| --- | --- |
| Zero | $0$ |
| One $A_n$ endpoint, with coefficient one | $n/(n+1)$ |
| One vertex in each of two $A_1$ blocks | $1$ |
| The middle vertex of $A_3$ | $1$ |
| The long endpoint of $D_n$, including the equivalent ends of $D_4$ | $1$ |

This classification did not use a reduced support graph or a forest hypothesis for $F$.

## Contact energy one is impossible

In each of the last three rows, $2u$ is integral and nonnegative. For $2A_1$ it has coefficients $(1,1)$; for the middle of $A_3$ they are $(1,2,1)$; for the long end of $D_n$ they are $(2,\ldots,2,1,1)$. Therefore

$$
Q=2F+2\sum_j u_jR_j
\tag{15}
$$

is an actual effective integral divisor satisfying $KQ=2$ and $Q^2=0$. No inclusion $Q\le Z$ is needed.

Every null prime $R$ has $R^2=-2$, and Hodge index gives

$$
(QR)^2\le\frac8V<1.
\tag{16}
$$

Hence $QR=0$ for every null prime, not just for the exceptional roots in (12). The unique positive-degree prime in $Q$ is $E$. Equations (10)–(11) give $E^2\ge-3$, so the same inequality after orthogonal projection to $K$ gives

$$
\left|QE-\frac2V\right|
\le\frac2V\sqrt{1-VE^2},\qquad
|QE|\le\frac{2+2\sqrt{1+3V}}{V}<1.
\tag{17}
$$

The final inequality is equivalent to $V>16$. Thus $QE=0$. The divisor $Q$ has zero intersection with every component of its support, and nonnegative intersection with every other prime by effectivity. It is nef.

The [nef degree-two square-zero exclusion](atomic-nef-genus-two-cycle-exclusion.md#result), valid for $V>8$ and $r\ge12$, now excludes $Q$. That theorem automatically supplies connectedness, primitivity, numerical one-connectedness and actual Cartier descent for such a cycle; none is being inferred from a merely rational numerical vector here.

Consequently the exceptional contact of $F$ is either zero or a single $A_n$ endpoint.

## An actual closed image without Cartier descent

We prove

$$
\boxed{R^1\pi_*\mathcal O_\Sigma(-F)=0.}
\tag{18}
$$

For a minimal resolution of rational surface singularities, a relatively nef line bundle has vanishing first direct image; see [Nakayama, Theorem 3.1, printed pp. 320–321](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms140301.pdf#page=28). If the contact vector is zero, $-F$ is relatively nef, proving (18).

In the remaining case, label the exceptional chain so that $FR_1=1$, and let

$$
\Gamma=R_1+\cdots+R_n.
\tag{19}
$$

The divisor $F+\Gamma$ has nonpositive intersection with every exceptional curve: on this chain its only negative intersection is $-1$ at the opposite endpoint, with the same conclusion when $n=1$. Thus $-(F+\Gamma)$ is relatively nef. On the reduced rational tree $\Gamma$, the line bundle $\mathcal O_\Gamma(-F)$ has multidegree $(-1,0,\ldots,0)$. A section vanishes on its first component and then successively on the degree-zero components, so $H^0$ is zero. Its Euler characteristic is zero, so $H^1$ is also zero. Pushing forward

$$
0\longrightarrow\mathcal O_\Sigma(-F-\Gamma)
\longrightarrow\mathcal O_\Sigma(-F)
\longrightarrow\mathcal O_\Gamma(-F)\longrightarrow0
\tag{20}
$$

proves (18). The argument remains valid if some components of $\Gamma$ also occur in $F$.

The divisor sequence for $F$, rationality of $S$, and (18) now give an actual quotient

$$
\mathcal O_S\twoheadrightarrow\pi_*\mathcal O_F=\mathcal O_C.
\tag{21}
$$

There are no second direct images for $\pi$, whose fibres have dimension at most one. The same sequence therefore gives

$$
R^1\pi_*\mathcal O_F=0.
\tag{22}
$$

In particular, the finite discrepancy between an image algebra and a structure sheaf, present for a general cycle, vanishes for this minimal elliptic cycle. Equations (21)–(22) do not claim that $F$ is the pullback of a Cartier divisor on $S$.

## Gorenstein duality repairs the regular immersion

Apply proper duality to $\pi$ and the Cartier divisor $F\subset\Sigma$. With the natural dualizing complexes on the two surfaces, it gives

$$
\begin{aligned}
R\mathcal Hom_S(\mathcal O_C,\omega_S[2])
&\simeq R\pi_*R\mathcal Hom_\Sigma
(\mathcal O_F,\omega_\Sigma[2])\\
&\simeq R\pi_*\omega_F[1]
\simeq\mathcal O_C[1].
\end{aligned}
\tag{23}
$$

The first isomorphism uses (21)–(22); the last uses $\omega_F\simeq\mathcal O_F$. Proper duality and the closed-immersion description of a dualizing complex are summarized in [Stacks, Duality for Schemes, overview](https://stacks.math.columbia.edu/tag/0AU3). The left side is the dualizing complex of the actual closed subscheme $C$.

Consequently $C$ is pure Cohen–Macaulay of dimension one and Gorenstein, with $\omega_C\simeq\mathcal O_C$. In particular, it has no residual zero-dimensional or embedded summand. These conclusions also follow directly from the [curve duality criterion](https://stacks.math.columbia.edu/tag/0E31), which identifies such summands with the degree-zero cohomology of the dualizing complex.

A codimension-two Cohen–Macaulay Gorenstein subscheme of a smooth threefold is lci. Locally, its minimal free resolution over the regular local ring has the Hilbert–Burch form

$$
0\longrightarrow R^t\longrightarrow R^{t+1}
\longrightarrow R\longrightarrow\mathcal O_C\longrightarrow0.
\tag{24}
$$

The Gorenstein type is $t=1$, so its ideal has two generators of height two. They form a regular sequence. This proves the actual ambient regular immersion needed below even when $C$ is non-Cartier on the singular surface $S$.

Projection formula and (21)–(22) preserve the cohomology of $\mathcal O_F$ and all powers of the pulled-back polarization. Thus $h^0(C,\mathcal O_C)=1$, $p_a(C)=1$, and $HC=KF=1$. Every canonical section on $\Sigma$ vanishes on $F\le Z$. Restriction from $H^0(X,H)$ onto $H^0(S,H|_S)$ is surjective because $H^1(X,\mathcal O_X)=0$. Using (21), every ambient section therefore vanishes on the actual scheme $C$. Hence $C\subset B$.

## The line-bundle calculation with the full curve retained

The following intrinsic observation applies to any proper Gorenstein curve $C$ with

$$
\omega_C\simeq\mathcal O_C,\qquad
h^0(C,\mathcal O_C)=1,
\tag{25}
$$

and a nef line bundle $L$ of total degree one. It requires neither irreducibility nor reducedness.

Let $C'\subsetneq C$ be a nonempty pure Cohen–Macaulay subcurve. Finite duality gives $\omega_{C'}\simeq\mathcal Hom_C(\mathcal O_{C'},\mathcal O_C)$. A global homomorphism is determined by the image of one, a global function on $C$. By (25), any nonzero such function is an invertible constant; it cannot annihilate the nonzero ideal of a proper subcurve. Therefore

$$
H^0(C',\omega_{C'})=0,\qquad
H^1(C',\mathcal O_{C'})=0,\qquad p_a(C')\le0.
\tag{26}
$$

Suppose a nonzero section of $L^{-m}$ exists for some $m\ge1$. Its annihilator quotient is a pure Cohen–Macaulay subcurve $C'\subset C$. Since $\omega_C\simeq\mathcal O_C$, finite duality turns it into a generically generating section of $\omega_{C'}\otimes L^{-m}|_{C'}$. Its finite zero cokernel forces

$$
2p_a(C')-2-m\deg(L|_{C'})\ge0.
\tag{27}
$$

For a proper subcurve this contradicts (26) and nefness. For $C'=C$, its left side is $-m<0$. Thus $H^0(C,L^{-m})=0$. Duality and Riemann–Roch give the exact dimensions

$$
\boxed{
h^0(C,L^m)=m,\qquad h^1(C,L^m)=0,\qquad
h^0(C,L^{-m})=0,\qquad h^1(C,L^{-m})=m
\quad(m\ge1).
}
\tag{28}
$$

The annihilator argument uses the generic Artin algebras of the actual curve. It does not replace them by their residue fields or by the reduced support.

## A clean base would split the conormal bundle

The remaining argument proves a slightly more general statement: any actual lci $C\subset B$ satisfying (25) and $\deg L=1$, with $L$ nef, violates equality $I_B=I_C$ near its entire support under (1). The cycle construction above supplies every one of these hypotheses.

Suppose such equality holds, let $I=I_{C/X}$, and put

$$
E=(I/I^2)\otimes L=N^*_{C/X}\otimes L.
\tag{29}
$$

The actual ambient first normal jets globally generate this rank-two bundle. Adjunction on the Calabi–Yau threefold and (25) give

$$
\det E=L^2,\qquad h^0(C,\det E)=2.
\tag{30}
$$

Three general actual jets generate $E$ everywhere: for a fixed closed point, failure of three sections to generate a rank-two fibre has codimension two, while the support of $C$ has dimension one. Generation on residue fibres implies generation over the full nonreduced curve by Nakayama.

Their quotient defines a morphism $C\to\operatorname{Gr}(2,3)\simeq\mathbf P^2$. The Plücker coordinates lie in the two-dimensional section space in (30), so the morphism factors scheme-theoretically through a line. Its determinant has positive degree, so the image is not a point. The universal quotient restricted to a line is $\mathcal O\oplus\mathcal O(1)$; pulling back gives

$$
\boxed{E\simeq\mathcal O_C\oplus L^2,\qquad
N^*_{C/X}\simeq L^{-1}\oplus L.}
\tag{31}
$$

The scheme-theoretic factorization follows from a linear relation that vanishes as a section on all of $C$, so it retains possible nilpotents. By (28), $h^0(C,E)=3$. The actual jet space has dimension at least three, since two everywhere-generating sections would trivialize the positive-degree determinant. It is therefore all of $H^0(C,E)$.

## Two actual ideal-power neighborhoods

Let $C^{(j)}=V(I^j)\subset X$. These are actual closed subschemes. Since $C\subset B$, every ambient section vanishes on $C$, and the first neighborhood sequence is

$$
0\longrightarrow E\longrightarrow\mathcal O_{C^{(2)}}(H)
\longrightarrow L\longrightarrow0.
\tag{32}
$$

The actual restriction rank on $C^{(2)}$ is exactly three by (31), and $\chi(C^{(2)},H)=2+1=3$. The [section-atomic scheme theorem](section-atomic-serre-cohomology.md#result) says that $H^1(W,H)=0$ whenever the actual restriction rank $\rho_W$ satisfies $2\rho_W<r-1$. Since $r\ge16$, this applies to $C^{(2)}$ and gives

$$
h^0(C^{(2)},H)=3,\qquad H^1(C^{(2)},H)=0,\qquad
H^0(X,H)\twoheadrightarrow H^0(C^{(2)},H).
\tag{33}
$$

The regular immersion identifies $I^2/I^3$ with $\operatorname{Sym}^2N^*_{C/X}$. Hence the next neighborhood has kernel

$$
G=\operatorname{Sym}^2N^*_{C/X}\otimes L
=L^{-1}\oplus L\oplus L^3,
\qquad h^0(C,G)=4,\quad h^1(C,G)=1,
\tag{34}
$$

where (28) supplies the dimensions. In the exact sequence

$$
0\longrightarrow G\longrightarrow\mathcal O_{C^{(3)}}(H)
\longrightarrow\mathcal O_{C^{(2)}}(H)\longrightarrow0,
\tag{35}
$$

the connecting map from $H^0(C^{(2)},H)$ is zero: every such section comes from $X$ by (33), and therefore lifts to $C^{(3)}$. Consequently

$$
\boxed{h^0(C^{(3)},H)=7,\qquad h^1(C^{(3)},H)=1.}
\tag{36}
$$

Its actual restriction rank is at most seven, so $2\rho_{C^{(3)}}\le14<r-1$. Atomicity forces the opposite vanishing, a contradiction. This proves (6).

The proof generalizes the integral genus-one argument in [the one-section base-curve theorem](one-section-base-curve-obstruction.md#genus-one-and-the-actual-ideal-power-neighborhood). Here the section calculation, bundle generation and ideal filtration are justified on the full Gorenstein curve obtained from $F$. No extension of a primitive ribbon, unobstructed deformation or unproved Cartier descent is used.

## The quartic interface and its boundary

The [canonical quartic obstruction](even-cover-quartic-fixed-cycle.md#the-disconnecting-cycle-is-fixed-and-small) turns a nonzero primitive quartic into a fixed disconnecting cycle of canonical degree zero, one or two. The present result applies to its degree-one alternative whenever the ambient polarization satisfies the atomic hypothesis (1) and has a section as in (2). Together with the nef degree-two exclusion, it replaces that positive alternative by an actual lci elliptic base subscheme carrying unavoidable additional base structure.

Atomicity must be checked on the ambient threefold being used. In particular, this note does not transfer atomicity from a minimum-selector source to an auxiliary even-cover polarization without a separate argument. The canonical-ring reduction itself is applicable more generally than the atomic exclusion proved here.

No conclusion here removes the degree-zero null-root alternative, bounds the number or multiplicity of the surviving elliptic cycles, or bounds the amount of additional structure in $I_C/I_B$. Even a finite first-jet defect need not control its higher ideal-power layers. The outstanding issue is whether that actual non-clean structure has a uniform total bound or forces a controlled global change of the minimum-selector source. Cubic generation and a uniform Hodge bound remain unresolved.
