# A uniform budget for the nonnegative-square fixed part

Date: 2026-10-27. Status: new degree floor and uniform multiplicity bound, pending separate mathematical review. Every integral canonical fixed component of nonnegative self-intersection has canonical degree at least $V/16$, even with arbitrary Du Val contacts. Their total multiplicity in the full fixed divisor is therefore at most four. The proof transfers atomic vanishing to actual ideal-power neighborhoods in a smooth ambient point resolution and controls the ambient discrepancy by the ADE inverse Cartan form.

## Result

Let $X,H$ be the actual nonfibred minimum-selector source with $V=H^3\ge730$. For a general normal Du Val member $S\in|H|$, write

$$
\pi:\Sigma\longrightarrow S,\qquad
K=K_\Sigma=\pi^*(H|_S),\qquad
|K|=|M|+Z,\qquad r=h^0(X,H).
\tag{1}
$$

The accepted source estimates are

$$
r\ge\lceil V/6\rceil\ge122,\qquad
KZ\le\frac{3V}{10}+6.
\tag{2}
$$

For every integral component $C$ of $Z$,

$$
\boxed{C^2\ge0\quad\Longrightarrow\quad KC\ge\frac V{16}.}
\tag{3}
$$

Write $Z=\sum_C m_CC$. Then the full multiplicities satisfy

$$
\boxed{\sum_{C^2\ge0}m_C\le4.}
\tag{4}
$$

An effective integral curve of nonnegative square on a smooth surface is nef. Thus (4) is a uniform bound for the nef integral part of the actual canonical fixed divisor. It does not bound its total degree, the remaining negative-square components, or the self-intersection of a reducible union of such remaining components.

The result includes singular integral $C$ and every pattern of intersection with the exceptional locus of $\pi$. The image of $C$ in $X$ need not be lci or have the same arithmetic genus. Unlike the [earlier square-zero cycle floor](atomic-nef-genus-two-cycle-exclusion.md#result), (3) is linear in $V$ without assuming Cartier descent, and it also includes $C^2>0$.

## Atomic transfer through a finite restriction

Let $f:Y\to X$ be a projective birational morphism which is an isomorphism away from finitely many points of $X$. Let $W\subset Y$ be any one-dimensional closed subscheme such that $f|_W$ is finite. Define its actual image algebra by

$$
\mathcal O_{W_X}
=\operatorname{im}\bigl[\mathcal O_X\longrightarrow f_*\mathcal O_W\bigr].
\tag{5}
$$

This is the structure sheaf of an actual closed subscheme $W_X\subset X$. Since $f$ is an isomorphism off finitely many points,

$$
0\longrightarrow\mathcal O_{W_X}
\longrightarrow f_*\mathcal O_W
\longrightarrow T\longrightarrow0,
\qquad \dim\operatorname{Supp}T=0.
\tag{6}
$$

Finiteness, projection formula and (6) give

$$
H^0(W_X,H)\hookrightarrow H^0(W,f^*H),\qquad
H^1(W_X,H)\twoheadrightarrow H^1(W,f^*H).
\tag{7}
$$

The two actual ambient restriction maps have the same rank $\rho_W$. Consequently the [section-atomic scheme theorem](section-atomic-serre-cohomology.md#result) gives

$$
\boxed{2\rho_W<r-1\quad\Longrightarrow\quad H^1(W,f^*H)=0.}
\tag{8}
$$

In particular, suppose the support of $W$ is an integral curve $C\subset Y$ which is not contracted by $f$. Its restriction $C\to f(C)$ is a proper nonconstant map of integral curves, hence has finite fibres. The same holds for every nilpotent thickening supported on $C$. A proper quasifinite morphism is finite, so (8) applies to every actual ideal power $W=V(I_{C/Y}^j)$.

The finite quotient in (6) is retained. No equality of upstairs and downstairs arithmetic genera, no downstairs regular immersion, and no algebraization of a proposed primitive neighborhood is asserted.

## A smooth ambient realization of the canonical resolution

Repeatedly blow up the singular points of the successive strict transforms of $S$, also performing each blowup in the smooth ambient threefold. Rational double points are resolved by this process, and all intermediate surface singularities are again rational double points; see [Stacks, Lemma 54.12.3](https://stacks.math.columbia.edu/tag/0BGE). This gives

$$
f:Y\longrightarrow X
\tag{9}
$$

with $Y$ smooth and the final strict transform equal to the minimal resolution $\Sigma$. All centres are points over the finite singular locus of $S$.

At every step the surface has multiplicity two. If $E_j^*$ denotes the total transform in $Y$ of the exceptional divisor of the $j$th point blowup, the canonical and total-transform formulas give

$$
K_Y=2\sum_jE_j^*,\qquad
\Sigma=f^*H-K_Y.
\tag{10}
$$

Here $K_X$ is trivialized once, so $K_Y$ is the effective relative canonical divisor. In particular

$$
(K_Y+\Sigma)|_\Sigma=K=f^*H|_\Sigma.
\tag{11}
$$

For an integral $C\subset\Sigma$ with $e=KC>0$, set

$$
k=K_YC\ge0.
\tag{12}
$$

The curve is not contained in any exceptional divisor of $f$, since those divisors map to points and $e>0$. Thus its actual ideal-power neighborhoods in $Y$ satisfy the finiteness requirement of the preceding section.

## The ADE discrepancy estimate

Let $A$ be the block-diagonal positive Cartan matrix of the $\pi$-exceptional configurations met by $C$, and put $v_i=CR_i\in\mathbf Z_{\ge0}$. There is no restriction on the number or multiplicity of the contacts. Set

$$
q=v^{\mathsf T}A^{-1}v.
\tag{13}
$$

The divisor $C+\sum_i(A^{-1}v)_iR_i$ has canonical degree $e$, square $C^2+q$, and is orthogonal to these exceptional curves. Hodge index gives

$$
q\le\frac{e^2}{V}-C^2.
\tag{14}
$$

We claim that the ambient point resolution satisfies

$$
\boxed{k\le4q\le4\left(\frac{e^2}{V}-C^2\right).}
\tag{15}
$$

Here is the coefficient calculation, including the resolution multiplicities. For a connected ADE diagram, let $z$ be its fundamental cycle, and let $t$ be the coefficient vector of $\sum_j E_j^*|_\Sigma$ over that singular point. The maximal ideal pulls back to the fundamental cycle; this is recorded for rational double points in [Morrison, *The birational geometry of surfaces with rational double points*, proof on printed p. 420](https://web.math.ucsb.edu/~drm/papers/birgeoRDP.pdf#page=6). Thus the first point blowup contributes $z$ to $t$.

The curves contracted on that blowup are exactly the vertices with $(Az)_i=0$: the relatively ample exceptional line bundle pulls back to $\mathcal O_\Sigma(-z)$, whose degree on $R_i$ is $(Az)_i$. Every connected zero subdiagram gives the rational double point still to be resolved. Consequently

$$
t=z+\sum_{\Gamma\text{ a connected zero subdiagram}}t_\Gamma.
\tag{16}
$$

The smaller vectors are extended by zero outside their subdiagrams. The recurrence retains the total transforms in (10), rather than just the reduced final exceptional curves.

For $A_n$, label the chain $1,\ldots,n$. For $D_n$, label the chain $1,\ldots,n-2$ and attach the last two short ends to $n-2$. Recurrence (16) gives

$$
\begin{array}{c|c|c}
\text{Type and vertex}&t_i&(A^{-1})_{ii}\\ \hline
A_n&\min\{i,n+1-i\}&i(n+1-i)/(n+1)\\
D_n,\ 1\le i\le n-2&2\lceil i/2\rceil&i\\
D_n,\ i=n-1,n&\lfloor n/2\rfloor&n/4.
\end{array}
\tag{17}
$$

For $A_n$, this is the recurrence obtained by removing the two ends. For $D_n$, the fundamental cycle has coefficients $(1,2,\ldots,2,1,1)$; its sole positive Cartan pairing is at vertex two. Removing that vertex leaves $A_1$ and $D_{n-2}$, with the initial cases $D_4\leadsto3A_1$ and $D_5\leadsto A_1+A_3$. These recurrences prove (17) for all $n$.

For the exceptional types, label the central vertex first, followed by the vertices of each arm in order outwards. The arm lengths are $(2,2,1)$, $(3,2,1)$ and $(4,2,1)$ for $E_6,E_7,E_8$ respectively. The exact table is

| Type | $t$ | Diagonal of $A^{-1}$ |
| --- | --- | --- |
| $E_6$ | $(6,4,2,4,2,2)$ | $(6,10/3,4/3,10/3,4/3,2)$ |
| $E_7$ | $(8,7,4,3,6,2,5)$ | $(12,15/2,4,3/2,6,2,7/2)$ |
| $E_8$ | $(14,12,8,6,2,10,4,8)$ | $(30,20,12,6,2,14,4,8)$ |

These entries follow from (16): the remaining zero subdiagram is $A_5$, $D_6$, or $E_7$, respectively. They can also be reproduced by the [exact rational-arithmetic check](ade-point-resolution-discrepancy.py).

Every entry of (17) and the table satisfies $t_i\le2(A^{-1})_{ii}$. Since $v_i$ is a nonnegative integer and the inverse Cartan entries within each block are positive,

$$
\begin{aligned}
k=2\sum_i t_iv_i
&\le4\sum_i(A^{-1})_{ii}v_i\\
&\le4\sum_i(A^{-1})_{ii}v_i^2
\le4v^{\mathsf T}A^{-1}v.
\end{aligned}
\tag{18}
$$

This proves (15). In particular, no forest assumption or classification of the contacts of $C$ is used.

## A Clifford estimate on the integral curve

Let $C$ be any integral Gorenstein projective curve of arithmetic genus $g\ge2$. A line bundle $P$ of degree $0\le d\le2g-2$ satisfies

$$
h^0(C,P)\le\frac d2+1.
\tag{19}
$$

For completeness, when both $h^0(P)$ and $h^0(\omega_CP^{-1})$ are nonzero, multiplication has no zero divisors because $C$ is integral. The bilinear dimension lemma gives image dimension at least $h^0(P)+h^0(\omega_CP^{-1})-1$: equivalently, the projectivized kernel cannot meet the Segre variety. Its target has dimension $g$. Combining this inequality with Riemann–Roch proves (19). If the dual section space is zero, Riemann–Roch proves the same bound directly. Negative degree has no section.

This proof applies to a singular integral Cartier curve on the smooth surface. Smooth normalization genus is not substituted for its arithmetic genus.

## The actual third ideal-power neighborhood

Suppose $C\subset\operatorname{Supp}Z$ and put

$$
e=KC>0,\qquad c=C^2\ge0,\qquad
L=K|_C,\qquad T=\mathcal O_C(C),\qquad J=\mathcal O_C(K_Y).
\tag{20}
$$

The [fixed-subcycle vanishing](atomic-canonical-resolution-transfer.md#fixed-subcycle-vanishing) and adjunction give

$$
H^1(C,L)=0,\qquad H^0(C,T)=0,\qquad
2g-2=e+c,\qquad a:=h^0(C,L)=\frac{e-c}{2}.
\tag{21}
$$

The curve is Cartier in the smooth $\Sigma\subset Y$, hence lci in $Y$. Equations (10)–(11) give its actual conormal sequence

$$
0\longrightarrow L^{-1}J
\longrightarrow F:=N^*_{C/Y}
\longrightarrow T^{-1}\longrightarrow0.
\tag{22}
$$

Let $W=V(I_{C/Y}^3)$. Its two positive ideal layers, after twisting by $f^*H$, have line-bundle filtrations

$$
\begin{array}{c|l|l}
\text{Layer}&\text{Line quotient}&\text{Degree}\\ \hline
L\otimes F&J,\ LT^{-1}&k,\ e-c\\
L\otimes\operatorname{Sym}^2F&L^{-1}J^2,\ JT^{-1},\ LT^{-2}
&2k-e,\ k-c,\ e-2c.
\end{array}
\tag{23}
$$

Every ambient first section vanishes on $C$, so its image on $W$ is contained in the section space of these two positive ideal layers. In particular the degree-zero layer $L$ does not contribute to the upper bound for the actual restriction rank $\rho_W$.

For the Euler characteristic, $\deg N_{C/Y}=e+c-k$. The regular-immersion filtration and Riemann–Roch give

$$
\begin{aligned}
\chi(W,f^*H)
&=a+\bigl(2a-(e+c-k)\bigr)
 +\bigl(3a-3(e+c-k)\bigr)\\
&=\boxed{4k-e-7c.}
\end{aligned}
\tag{24}
$$

Assume, towards a contradiction, that $e<V/16$. Then (15) gives

$$
0\le c\le\frac{e^2}{V}<\frac e{16},\qquad
0\le k\le4\left(\frac{e^2}{V}-c\right)<\frac e4-4c.
\tag{25}
$$

Equation (24) is strictly negative, so $H^1(W,f^*H)\ne0$. Also $2k-e<0$, and all other nonnegative degrees in (23) are at most $2g-2=e+c$. Applying (19) to those quotients gives

$$
\begin{aligned}
\rho_W
&\le h^0(J)+h^0(LT^{-1})+h^0(JT^{-1})+h^0(LT^{-2})\\
&\le\left(\frac k2+1\right)
 +\left(\frac{e-c}{2}+1\right)
 +\left(\frac k2+1\right)
 +\left(\frac{e-2c}{2}+1\right)\\
&=e-\frac{3c}{2}+k+4.
\end{aligned}
\tag{26}
$$

For the third term, a negative degree has no section; a nonnegative degree $k-c$ has the displayed weaker upper bound $k/2+1$. Thus (26) includes either sign of $k-c$.

By the contrapositive of (8), nonvanishing in (24) forces $r\le2\rho_W+1$. If $c\ge1$, equations (25)–(26) therefore imply

$$
r\le2e-3c+2k+9
<\frac{5e}{2}-11c+9
\le\frac{5e}{2}-2.
\tag{27}
$$

But $e<V/16$ and (2) give $r\ge V/6>8e/3$, contradicting (27).

## The square-zero case and the missing section

It remains to handle $c=0$ under the same assumption $e<V/16$. The degree-zero line bundle $T$ has no section by (21), hence is nontrivial. A degree-zero line bundle on an integral projective curve has a section exactly when it is trivial. Therefore $T^2$ and $T^3$ cannot both have a section.

Since $\omega_C=LT$ and $g=e/2+1$, duality gives the exact identities

$$
h^0(LT^{-1})=\frac e2+h^0(T^2),\qquad
h^0(LT^{-2})=\frac e2+h^0(T^3).
\tag{28}
$$

Their sum is at most $e+1$, improving (26) by one:

$$
\rho_W\le e+k+3.
\tag{29}
$$

The same nonvanishing and (25) now give

$$
r\le2e+2k+7<\frac{5e}{2}+7,
\qquad r>\frac{8e}{3}.
\tag{30}
$$

These two inequalities force $e<42$ and then $r<112$, contrary to $r\ge122$. This excludes $c=0$ as well and proves (3).

Both cases use the actual ideal $I_{C/Y}^3$ on the smooth projective threefold $Y$, followed by the actual image algebra (5) in $X$. They do not require the downstairs curve to be lci, require a primitive neighborhood to extend, or ignore the finite genus discrepancy at a Du Val point.

## Consequence for the full fixed divisor

Nefness and bigness of $K$ imply that a nonzero integral curve of nonnegative square has positive canonical degree. Applying (3) with the actual fixed multiplicities gives

$$
\frac V{16}\sum_{C^2\ge0}m_C
\le\sum_{C^2\ge0}m_CKC
\le KZ
\le\frac{3V}{10}+6.
\tag{31}
$$

Consequently

$$
\sum_{C^2\ge0}m_C
\le\frac{24}{5}+\frac{96}{V}<5,
\tag{32}
$$

and integrality proves (4). This is a bound on a specified part of the full fixed divisor, rather than a separate exclusion at one fixed degree.

The unbounded low-Chern defect is not fully removed. At most four occurrences of nonnegative-square components remain, but their degrees may still grow with $V$. There is also no bound here for the number or multiplicity of the negative-square components, for the genus created by their intersections and nonreduced structure, or for $H^1(Z,\mathcal O_Z)$. In particular disjoint genus-one curves with degree-zero semistable normal bundles can satisfy every local $H$-twisted ideal-power vanishing while their untwisted cohomology grows with their number. A further global constraint on the remaining fixed part is still required for an absolute Hodge bound.
