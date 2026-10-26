# Two-section fixed component and the genus-two ideal-power obstruction

Date: 2026-10-27. Status: new classification of a two-section fixed component and a second fixed-component genus gap, pending separate mathematical review. In the established large-volume minimum-selector branch, a fixed component with exactly two intrinsic canonical sections has degree one and arithmetic genus zero, or degree two and arithmetic genus one. In particular every fixed component of canonical degree at least three has at least three intrinsic canonical sections and arithmetic genus at most its degree minus two. The new local obstruction excludes a degree-three genus-two component, including its possible contact with a Du Val singularity, by the actual fifth power of its ideal.

## Result

Let $X,H$ be the actual nonfibred minimum-selector source in the established range $V=H^3\ge730$. Let $S\in|H|$ be a general normal Du Val member and write

$$
\pi:\Sigma\longrightarrow S,\qquad
K=K_\Sigma=\pi^*(H|_S),\qquad
|K|=|M|+Z,\qquad r=h^0(X,H).
\tag{1}
$$

The accepted source estimates give

$$
r\ge\lceil V/6\rceil\ge122,\qquad
KZ\le\frac{3V}{10}+6.
\tag{2}
$$

Thus $r\ge122$. Let $C\subset\operatorname{Supp}Z$ be an integral positive-degree fixed component. Then

$$
\boxed{
h^0(C,K|_C)=2
\quad\Longrightarrow\quad
(KC,p_a(C),C^2)=(1,0,-3)\ \text{or}\ (2,1,-2).
}
\tag{3}
$$

Combining this with the [one-section classification](atomic-fixed-cycle-multiplicity.md#result) gives

$$
\boxed{
KC\ge3
\quad\Longrightarrow\quad
h^0(C,K|_C)\ge3,
\qquad p_a(C)\le KC-2.
}
\tag{4}
$$

The decisive new case is

$$
\boxed{KC=3,\quad p_a(C)=2\quad\text{is impossible}.}
\tag{5}
$$

The arithmetic genera in (3)–(5) initially refer to the actual curves on the smooth canonical resolution. In proving (5), the curve is shown to descend isomorphically to an actual integral lci curve in $X$ before any ambient ideal power is used.

The proof uses section-atomicity, the [canonical-resolution transfer](atomic-canonical-resolution-transfer.md#result), the [fixed-degree estimate](low-chern-quartic-ring-interface.md#the-defect-and-fixed-degree-estimate), and the [small nef square-zero cycle theorem](atomic-nef-genus-two-cycle-exclusion.md#result). It does not assume that the higher-section component belongs to the previously selected one-section forest.

## A local ideal-power obstruction

We first isolate the ambient calculation. Let $C_0\subset X$ be an integral lci curve with

$$
p_a(C_0)=2,\qquad L=H|_{C_0},\qquad \deg L=3.
\tag{6}
$$

Suppose a member $S\in|H|$ containing $C_0$ has conormal section whose saturated image is the line subbundle $L^{-1}(D)\subset N^*_{C_0/X}$, where $D=0$ or $D=p$ for a smooth point $p\in C_0$. Write $\delta=\deg D\in\{0,1\}$. Adjunction in the smooth Calabi–Yau threefold gives the exact sequence of vector bundles

$$
0\longrightarrow A:=L^{-1}(D)
\longrightarrow F:=N^*_{C_0/X}
\longrightarrow B:=\omega_{C_0}^{-1}\otimes L(-D)
\longrightarrow0,
\tag{7}
$$

with

$$
\deg A=-3+\delta,\qquad
\deg B=1-\delta,\qquad \deg F=-2.
\tag{8}
$$

No splitting is assumed. For each $j\ge0$, the symmetric-power filtration gives line-bundle quotients of $F_j=L\otimes\operatorname{Sym}^jF$ of degrees

$$
d_{j,i}=3+j(1-\delta)-i(4-2\delta),
\qquad 0\le i\le j.
\tag{9}
$$

For a line bundle of degree $d$ on the integral Gorenstein genus-two curve, the following bounds suffice:

$$
h^0\le
\begin{cases}
0,&d<0,\\
1,&d=0\text{ or }1,\\
2,&d=2,\\
d-1,&d\ge3.
\end{cases}
\tag{10}
$$

Degree zero follows from the fact that a nonzero section has an effective zero scheme of length equal to the degree. A degree-one line bundle with two sections would pull back to the complete degree-one pencil on the normalization; its sections would generate the original line bundle and define a finite degree-one map to $\mathbf P^1$. This would make the original curve $\mathbf P^1$, a contradiction. The degree-two and higher assertions follow from Gorenstein duality and Riemann–Roch, since $\deg\omega_{C_0}=2$.

Applying (10) to every quotient in (9) gives

| Layer $F_j$ | $j=0$ | $j=1$ | $j=2$ | $j=3$ | $j=4$ | Sum |
| --- | --- | --- | --- | --- | --- | --- |
| $\delta=0$ | $2$ | $4$ | $5$ | $7$ | $8$ | $26$ |
| $\delta=1$ | $2$ | $3$ | $3$ | $3$ | $3$ | $14$ |

Let $I=I_{C_0/X}$ and let $W=V(I^5)$ be the actual fifth ideal-power neighborhood. Regular immersion identifies $I^j/I^{j+1}$ with $\operatorname{Sym}^jF$. The preceding table therefore bounds

$$
h^0(W,H|_W)\le26.
\tag{11}
$$

The Euler characteristic is independent of $\delta$ and of the extension class in (7). Since $\operatorname{rk}F_j=j+1$ and $\deg F_j=(j+1)(3-j)$,

$$
\chi(F_j)=(j+1)(2-j),\qquad
\chi(W,H|_W)=\sum_{j=0}^{4}(j+1)(2-j)=-10.
\tag{12}
$$

Thus $H^1(W,H|_W)\ne0$. But the actual ambient restriction rank is at most $26$. If $r\ge54$, then $2\cdot26<r-1$, so the [section-atomic scheme theorem](section-atomic-serre-cohomology.md#result) forces $H^1(W,H|_W)=0$, a contradiction. When $\delta=1$, the bound $14$ already gives the contradiction for $r\ge30$.

This local calculation uses the actual ideal $I$ in the smooth threefold. It does not extend a primitive ribbon, require a split normal bundle, or infer actual ambient sections from formal sections. The base-scheme condition is not needed for this local lemma once (6)–(7) are established.

## Null attachment without a forest hypothesis

Suppose now, towards proving (5), that $C$ is an integral fixed component with $KC=3$ and $p_a(C)=2$. Adjunction gives $C^2=-1$.

Every integral $K$-null curve is a smooth rational $(-2)$-curve. Its canonical restriction is trivial. If it meets $C$, every canonical section vanishes at their intersection, hence vanishes on the whole null curve. This propagates across the entire connected null configuration. The null configurations are negative-definite ADE trees; in particular the attached configurations are finite and fixed.

Let $A$ be the block-diagonal positive Cartan matrix of all connected null configurations meeting $C$, and put $v_i=CR_i\in\mathbf Z_{\ge0}$. Set

$$
P=C+\sum_i(A^{-1}v)_iR_i,\qquad
q=v^{\mathsf T}A^{-1}v.
\tag{13}
$$

Then $PR_i=0$, $KP=3$, and $P^2=-1+q$. Hodge index gives

$$
\boxed{q\le1+\frac9V<\frac76.}
\tag{14}
$$

The inverse-Cartan data used in the [one-section attachment calculation](atomic-fixed-cycle-multiplicity.md#an-inverse-cartan-bound) apply without its forest hypothesis. Every inverse diagonal is at least $1/2$, and the inverse entries in a connected block are positive. Thus a contact multiplicity at least two already contributes at least two to $q$. Two distinct contact vertices in one block also violate (14): for $A_n$ with $n\ge2$, each diagonal is at least $2/3$, and for $D_n,E_n$ each is at least one. Therefore every contact is transverse of multiplicity one, and each connected null block has only one contact vertex.

For completeness, the relevant diagonal values are $j(n+1-j)/(n+1)$ for $A_n$, and $j$ at the chain vertices $1\le j\le n-2$, with $n/4$ at the two short ends, for $D_n$. The minimum exceptional values are $4/3,3/2,2$ for $E_6,E_7,E_8$. A sum of the allowed contributions strictly exceeding one is at least $7/6$. Consequently (14) leaves exactly the following possibilities.

| Null attachment to $C$ | $q$ |
| --- | --- |
| None | $0$ |
| One $A_n$ at an end | $n/(n+1)$ |
| Two disjoint $A_1$ curves | $1$ |
| One $A_3$ at its middle | $1$ |
| One $D_n$ at its long end | $1$ |

This classification was derived from the energy bound (14). The component $C$ has two intrinsic canonical sections and is not placed in the one-section forest.

## Exclusion of the parabolic attachment

Each of the last three attachment patterns gives the actual effective cycle

$$
\begin{array}{c|l}
\text{Attachment}&Q\\ \hline
2A_1&2C+R_1+R_2,\\
A_3\text{ middle}&2C+R_1+2R_2+R_3,\\
D_n\text{ long end}&2C+2\sum_{i=1}^{n-2}R_i+R_{n-1}+R_n.
\end{array}
\tag{15}
$$

In the $A_3$ row, $C$ meets $R_2$; in the $D_n$ row, it meets $R_1$, with the chain $1,\ldots,n-2$ forking to the last two vertices. Direct intersection gives

$$
QC=QR_i=0,\qquad Q^2=0,\qquad KQ=6.
\tag{16}
$$

Every other integral curve meets the effective cycle $Q$ nonnegatively, so $Q$ is nef. The displayed coefficients make it primitive and connected. The [numerical one-connectedness lemma](atomic-nef-genus-two-cycle-exclusion.md#numerical-one-connectedness) applies. Since $2(KQ)^2=72<V$, the Cartier-descent part of that theorem also supplies an actual effective Cartier curve on $S$ whose pullback is $Q$. Its section bound gives

$$
r\le2KQ+7=19,
\tag{17}
$$

contrary to $r\ge122$. Thus only the isolated case or one $A_n$ end attachment remains. This use of the nef-cycle theorem is in canonical degree six; it is distinct from the prior degree-two genus-two exclusion.

## The actual image and conormal zero

Let $C_0=\pi(C)\subset S\subset X$. If $C$ meets no $\pi$-exceptional curve, then $\pi$ is an isomorphism in a neighborhood of $C$, and $S$ is smooth along $C_0$. The integral curve is Cartier on that smooth surface and lci in $X$. The surface conormal sequence is (7) with $D=0$, even if the integral curve has an intrinsic singularity.

Otherwise the connected exceptional configuration meeting $C$ is an $A_k$ initial segment of the unique allowed null chain. The contact is transverse, at a smooth point of $C$ and away from every intersection of exceptional components. There is only one such contact. An end chart resolving the local equation $xy=z^{k+1}$ has coordinates $(a,b)$ and map

$$
x=b,\qquad y=a^{k+1}b^k,\qquad z=ab,
\tag{18}
$$

where the end exceptional curve is $b=0$. The chart covers the end away from its adjacent exceptional intersection. For $A_1$, exchanging $x$ and $y$ supplies the chart at the remaining point.

By transversality, the curve has the formal or analytic local equation $a=\varphi(b)$. Its image is therefore the smooth graph

$$
y=Y(x):=x^k\varphi(x)^{k+1},\qquad
z=Z(x):=x\varphi(x).
\tag{19}
$$

The ambient coordinate $x$ is its local parameter. Thus $C\to C_0$ is locally an isomorphism at the contracted fibre and is already an isomorphism elsewhere. In particular

$$
C\simeq C_0,\qquad p_a(C_0)=2,\qquad HC_0=3.
\tag{20}
$$

At its point on the singular locus of $S$, the curve $C_0$ is smooth, hence lci in the smooth threefold. At every other point it is Cartier on the smooth surface $S$. This verifies lci everywhere without identifying a strict transform with a possibly nonnormal image by assumption.

The vanishing order of the surface conormal section must also be retained. Put $u=y-Y(x)$ and $v=z-Z(x)$, which generate the actual curve ideal in the completed smooth ambient local ring. Modulo $(u,v)^2$, the surface equation is

$$
xy-z^{k+1}
\equiv xu-(k+1)Z(x)^k v.
\tag{21}
$$

Both coefficients are divisible by $x$, and the coefficient of $u$ is exactly $x$. Their common zero on $C_0$ therefore has order exactly one. Dividing by $x$ gives a primitive vector with first coefficient one, so its saturated image is a line subbundle and its quotient is locally free. Away from this point, smoothness of $S$ makes the conormal vector primitive. Thus the global sequence is exactly (7) with $D=p$ and no additional zero or torsion term.

The local coordinate calculation is unchanged by a unit multiplying a local defining equation of $S$. Formal coordinates suffice to determine smoothness, the lci property, and the zero order; no formal section is asserted to algebraize.

In both possible local cases, (6)–(7) are now established on the actual ambient curve $C_0$. The ideal-power contradiction (11)–(12), using $r\ge122$, proves (5).

## Classification of a two-section component

Let $h^0(C,K|_C)=2$, and set $e=KC>0$. The [fixed-subcycle vanishing](atomic-canonical-resolution-transfer.md#fixed-subcycle-vanishing) gives $H^1(C,K|_C)=0$. Riemann–Roch and adjunction yield

$$
p_a(C)=e-1,\qquad C^2=e-4.
\tag{22}
$$

By (2), $e\le3V/10+6\le V-5$. If $e\ge5$, Hodge index would give

$$
e^2-Ve+4V\ge0.
\tag{23}
$$

On $5\le e\le V-5$, this convex polynomial is at most its common endpoint value $25-V<0$. Hence $e\le4$.

If $e=4$, then $C^2=0$. An integral effective curve of square zero on a smooth surface is nef, primitive and connected. Since $2e^2=32<V$, the [nef-cycle theorem](atomic-nef-genus-two-cycle-exclusion.md#result) provides Cartier descent and gives $r\le2e+7=15$, again impossible. If $e=3$, (22) is exactly the genus-two case (5). The remaining possibilities are $e=1,2$, and (22) gives precisely (3).

Every positive fixed component has $H^1(C,K|_C)=0$ and at least one intrinsic canonical section. The one-section theorem confines its one-section case to degree one; (3) confines its two-section case to degrees one and two. For $e\ge3$, therefore, $h^0(C,K|_C)\ge3$, and Riemann–Roch gives (4).

The conclusion does not bound the number or multiplicity of the surviving degree-one rational and degree-two genus-one components, the higher-section part of $Z$, or $KZ$ by an absolute constant. The normal-slope theorem in [the finite-jet note](positive-normal-finite-jet-bound.md) provides a separate reduction for smooth higher-genus base curves, but leaves a nonpositive normal-quotient branch. An unrestricted moving-volume or Hodge bound remains open.
