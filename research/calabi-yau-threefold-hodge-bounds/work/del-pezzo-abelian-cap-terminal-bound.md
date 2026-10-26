# Del Pezzo abelian cap terminal bound

Date: 2026-10-27. Status: completed terminal boundedness lemma, pending separate mathematical review. A bound on the negative square of the boundary normal produces a uniformly bounded ample Cartier polarization on a smooth del Pezzo Mori cap. An explicit adjoint embedding gives a bounded family. A globally generated twisted tangent bundle also gives a direct numerical third-Betti bound. This closes the terminal-topology input for the direct two-cap, two-del-Pezzo-output case of [the polarized defect theorem](abelian-cap-polarized-defect-bound.md), which supplies the required normal bound. It does not address internal links or conic Mori outputs.

## Result

Let $f:W\to E$ be a del Pezzo Mori fibration from a smooth projective complex threefold to an elliptic curve. Suppose that $A\sim-K_W$ is a smooth abelian surface, that $\alpha=f|_A$ has connected fibres, and that

$$
q(W)=1,\qquad h^{2,0}(W)=0.
\tag{1}
$$

These are the terminal del Pezzo caps in [the smooth Mori reduction](rational-abelian-cap-mori-reduction.md). Let $F$ be a fibre divisor of $f$, let $C=F|_A$, and put

$$
N=A|_A,\qquad
d=N\cdot C=K_{F_{\mathrm{gen}}}^2\in\{1,\ldots,9\},
\qquad
n=-\frac{N^2}{2d}.
\tag{2}
$$

The individual-cap normal obstruction gives $n\ge0$. Let $M$ be a fixed positive integer and assume

$$
0\le n<M.
\tag{3}
$$

Then $P=A+MF$ is an ample Cartier divisor with

$$
P^3=d(3M-2n)\le27M,
\qquad
K_WP^2=-2d(M-n)\in[-18M,0).
\tag{4}
$$

The threefolds $W$ satisfying these conditions form a bounded family. More explicitly,

$$
\boxed{b_3(W)\le2+1275968232\,M.}
\tag{5}
$$

For the input $n<36$ supplied by the polarized defect theorem, one may take $M=36$. This gives

$$
P^3\le972,
\qquad -648\le K_WP^2<0,
\qquad
\boxed{b_3(W)\le45934856354.}
\tag{6}
$$

The constant is intentionally coarse. The argument needs no list of del Pezzo fibrations or classification of their singular fibres.

## Ample boundary shift

Define

$$
Q=\frac{N+nC}{d}.
\tag{7}
$$

Then $Q^2=C^2=0$, $Q\cdot C=1$, and $Q$ is nef on the abelian surface. The positive intersection with $C$ selects the positive component of the isotropic cone. Thus

$$
N=dQ-nC.
\tag{8}
$$

For every real number $c>n$, the real divisor

$$
D_c=A+cF
\tag{9}
$$

is ample. Here is a direct Nakai–Moishezon proof, including the horizontal subvarieties.

On $A$, the restriction is $dQ+(c-n)C$. It is nef of positive square $2d(c-n)$ and hence ample on the abelian surface. A curve contained in $A$ therefore has positive $D_c$-degree. A vertical curve has positive degree because $A=-K_W$ is relatively ample. Any remaining curve is horizontal and is not contained in $A$, so effectivity of $A$ and $c>0$ give $D_c$-degree strictly positive. Hence $D_c$ is nef.

The square on $A$ is positive. On a vertical irreducible surface, the restriction of $A$ is ample, so $D_c^2$ is positive. If $T\ne A$ is an irreducible horizontal surface, $A\cdot T$ is an effective curve and $F\cdot T$ is a nonzero effective vertical curve. Consequently

$$
D_c^2T=D_cAT+cD_cFT>0.
\tag{10}
$$

Finally, using $A^3=N^2=-2dn$, $A^2F=d$, and $F^2=0$ gives

$$
D_c^3=d(3c-2n)>0.
\tag{11}
$$

Nakai–Moishezon now proves ampleness. Conversely, $c\le n$ makes the square of the restriction to $A$ nonpositive, so $D_c$ is not ample. Thus $c>n$ is the exact ample condition in this one-parameter direction.

Taking the integer $c=M$ proves the ampleness assertion and the intersection formulas (4).

## Explicit adjoint embedding

The primary external theorem is [Demailly, *Effective Bounds for Very Ample Line Bundles*, Theorem (0.2)(a), p. 2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/very_ample.pdf#page=2): if $L$ is ample on a smooth projective variety of dimension $r$, then $2K+mL$ is very ample for $m\ge2+\binom{3r+1}{r}$. For $r=3$ the threshold is $122$.

Apply this to the ample Cartier divisor $P=A+MF$. The divisor

$$
H=2K_W+122P=120A+122MF
\tag{12}
$$

is very ample. Its degree satisfies

$$
H^3=d(5270400M-3456000n)
\le47433600M.
\tag{13}
$$

In particular, for $M=36$, this degree is at most $1707609600$.

## Chern calculation

Put

$$
k=dn=-\frac{A^3}{2}.
\tag{14}
$$

The intersection form of an abelian surface is even, so $k$ is an integer. Assumption (3) gives $0\le k<Md$.

The tangent sequence along the abelian divisor, whose tangent bundle is trivial, gives $c_2(W)A=0$. The normal bundle of a smooth fibre is trivial, so $c_2(W)F$ is its Euler number. Noether's formula for a smooth rational del Pezzo surface therefore gives

$$
c_2(W)A=0,
\qquad c_2(W)F=12-d.
\tag{15}
$$

Let

$$
J=K_W+3H=359A+366MF,
\qquad \mathcal E=T_W\otimes\mathcal O_W(J).
\tag{16}
$$

The very ample embedding by $H$ makes $\mathcal E$ globally generated. Indeed, $\Omega_{\mathbf P^N}^2(3)$ is globally generated, and its restriction surjects onto

$$
\Omega_W^2(3H)\simeq T_W\otimes\mathcal O_W(K_W+3H)=\mathcal E.
\tag{17}
$$

A general section of this globally generated rank-three bundle on the smooth threefold has a zero scheme of nonnegative length, or no zero. Hence $c_3(\mathcal E)\ge0$. The Chern-root formula, with $c_1(W)=A$, reads

$$
c_3(\mathcal E)=c_3(W)+c_2(W)J+AJ^2+J^3.
\tag{18}
$$

For $a=359$ and $b=366M$, use $J=aA+bF$ and (15) to obtain

$$
\begin{aligned}
c_2(W)J+AJ^2+J^3
&=b\bigl((3a^2+2a-1)d+12\bigr)-2ka^2(a+1)\\
&=366M(387360d+12)-92794320k\\
&\le1275968232M.
\end{aligned}
\tag{19}
$$

Thus $c_3(W)\ge-1275968232M$.

The relative Picard number of the Mori contraction is one. Equation (1) and the Lefschetz $(1,1)$ theorem give $b_2(W)=\rho(W)=2$, while $b_1(W)=2$. Poincaré duality and Chern–Gauss–Bonnet then give

$$
c_3(W)=e(W)=2-b_3(W).
\tag{20}
$$

Combining (19) and (20) proves (5). This is a direct Betti bound; no inference from bounded volume alone is used.

## Bounded family

For completeness, the same construction gives boundedness as algebraic varieties, not only bounded Betti numbers. The general fibre has no canonical section, so $h^{3,0}(W)=0$ and $\chi(\mathcal O_W)=1-1=0$. Riemann–Roch and (15) give

$$
\chi(W,mP)
=\frac{Md}{2}m^2(m+1)+Mm
-\frac{k}{6}m(m+1)(2m+1).
\tag{21}
$$

For fixed $M$, there are only finitely many possibilities: $1\le d\le9$ and $0\le k<Md$. For $M=36$ this gives at most $1620$ pairs $(d,k)$.

The same calculation applies to the very ample $H=aA+bF$, with $a=120$ and $b=122M$:

$$
\chi(W,mH)
=\frac{-2ka^3+3a^2bd}{6}m^3
+\frac{-2ka^2+2abd}{4}m^2
+\frac{-2ka+12b}{12}m.
\tag{22}
$$

These Hilbert polynomials form a finite set. Moreover $H-K_W=121A+122MF$ is ample by the criterion above, since $122M/121>M>n$. Kodaira vanishing therefore identifies $h^0(H)$ with $\chi(H)$, and (22) yields

$$
h^0(W,H)=885720Md+122M-583220k
\le7971602M.
\tag{23}
$$

Consequently all the embeddings (12) can be placed in one fixed projective space, with Hilbert polynomial in the finite list (22). The corresponding finite collection of projective Hilbert schemes, with their universal families, proves boundedness. Restriction to their smooth-fibre loci also gives a uniform topological bound independently of the explicit calculation (19).

## Direct-cap application

The [polarized defect theorem](abelian-cap-polarized-defect-bound.md#intersection-estimate) proves $n_-<36$ and $n_+<36$ for two directly glued rational-type caps whose programs chosen with the common ample polarization both end in del Pezzo Mori fibrations, after the actual product-cover normalization. Therefore (6) applies to each terminal cap.

The same defect theorem bounds the total centre count by $46655$ and the sum of centre self-intersections by $646$. Combining these with the smooth blowup formula from the Mori reduction gives, for the two original caps together,

$$
b_3(V_-)+b_3(V_+)
\le2(45934856354)+2(46655)+646
=91869806664.
\tag{24}
$$

Their total second Betti number is at most $4+46655=46659$. These are cap-topology bounds under the stated direct-gluing and two-del-Pezzo-output hypotheses. Passing from them to the smoothing uses the degeneration argument separately; no conclusion for internal-link chains or conic-output endpoints is included here.
