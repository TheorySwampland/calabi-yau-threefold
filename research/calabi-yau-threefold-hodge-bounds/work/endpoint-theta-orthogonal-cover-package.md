# Endpoint theta orthogonal cover package

Date: 2026-10-25. Status: a new direct-image formulation and an explicit compatibility obstruction, pending separate mathematical review. In the favorable case where the fixed theta projection becomes finite after blowing up its reduced base, its relative theta bundle is orthogonal and has an exact cohomology table. An explicit orthogonal Steiner model reproduces the entire table, the Chern class, and the number of linear theta relations for arbitrarily large endpoint parameters. This does not construct a Calabi–Yau cover or exclude the constant-rank-eight branch.

## The finite-projection hypothesis

Retain the notation of the [fixed-projection calculation](endpoint-theta-rank-eight-secant-condition.md):

$$
d=H^3=3b+6,\qquad h^0(X,H)=b+4,\qquad
T=H^0(C,A-E),\qquad n=\dim T,
$$

where $E$ is a gonality pencil of degree $k$. Put

$$
\varepsilon=2n+k-2b-4,\qquad
0\le\varepsilon\le3.
\tag{1}
$$

For this note's direct-image theorem, impose the following additional hypotheses: the residual series has no fixed divisor, its general section $s$ has reduced zero divisor $D_s$, and the morphism

$$
g:Y=\operatorname{Bl}_{D_s}X\longrightarrow\mathbf P^3
\tag{2}
$$

defined by $W=\langle\ell_1,\ell_2,fs,gs\rangle$ is finite. Finiteness in (2) is an additional assumption; the accepted projection calculation establishes only generic finiteness. It is not inferred from constant rank eight.

Write $D$ for the exceptional divisor and $L=\pi^*H-D$. There are $d-k$ disjoint ordinary exceptional planes. Therefore

$$
K_Y=2D,\qquad L=g^*\mathcal O_{\mathbf P^3}(1),\qquad
\deg g=k.
\tag{3}
$$

Because both source and target in (2) are smooth of the same dimension, a finite $g$ is flat. In particular the following sheaf is a vector bundle of rank $k$:

$$
\mathcal B=g_*\mathcal O_Y(D+2L).
\tag{4}
$$

## Orthogonality and cohomology

There is a perfect symmetric pairing

$$
\mathcal B\otimes\mathcal B\longrightarrow\mathcal O_{\mathbf P^3},
\qquad \mathcal B\simeq\mathcal B^*.
\tag{5}
$$

Indeed, $\mathcal O_Y(D+2L)^{\otimes2}=\omega_{Y/\mathbf P^3}$. Multiplication followed by the relative dualizing trace gives (5). Locally, finite flat duality identifies the dualizing module with $\operatorname{Hom}_R(S,R)$; applying this to an invertible square root of that module proves perfection. Commutativity of multiplication proves symmetry.

The exact cohomology table in the four relevant twists is

| Twist $t$ | $h^0(\mathcal B(t))$ | $h^1(\mathcal B(t))$ | $h^2(\mathcal B(t))$ | $h^3(\mathcal B(t))$ |
| --- | --- | --- | --- | --- |
| $-3$ | $0$ | $0$ | $0$ | $b+4$ |
| $-2$ | $1$ | $0$ | $0$ | $1$ |
| $-1$ | $b+4$ | $0$ | $0$ | $0$ |
| $0$ | $2b+7+n+k$ | $n-1$ | $0$ | $0$ |

To check the table, projection formula gives

$$
H^i(\mathbf P^3,\mathcal B(t))
=H^i\bigl(Y,(t+2)\pi^*H-(t+1)D\bigr).
\tag{6}
$$

For $t=-1$, this is the cohomology of $H$ on $X$. For $t=-2$, the exact sequence with quotient $\mathcal O_D(D)=\bigoplus\mathcal O_{\mathbf P^2}(-1)$ identifies its cohomology with that of $\mathcal O_X$. Serre duality gives the row $t=-3$.

For $t=0$, push down to $X$ and use $I_{D_s}(2H)$. The Koszul sequence of $C$ gives

$$
h^0(I_C(2H))=2(b+4)-1=2b+7,\qquad
H^1(I_C(2H))=0.
$$

Since $D_s\sim A-E$ on $C$, Riemann–Roch gives

$$
h^0\bigl(C,2A-D_s\bigr)=h^0(C,A+E)=n+k.
$$

Consequently $h^0(I_{D_s}(2H))=2b+7+n+k$. Its higher cohomology above degree one vanishes, and its Euler characteristic is $2b+8+k$, proving the remaining row.

The complete Hilbert polynomial and Chern class are

$$
\boxed{
\chi(\mathcal B(t))
=k\binom{t+3}{3}+(b+4)(t+2),\qquad
c_2(\mathcal B)=-(b+4)h^2.
}
\tag{7}
$$

Here $h=c_1(\mathcal O_{\mathbf P^3}(1))$, and $c_1(\mathcal B)=c_3(\mathcal B)=0$ by (5). For a direct calculation of (7), endpoint Riemann–Roch gives $c_2(X)H=2d+24$. For $t\ge0$, vanishing of the higher direct images under the ordinary point blowup gives

$$
\begin{aligned}
\chi(\mathcal B(t))
&=\chi_X((t+2)H)-(d-k)\binom{t+3}{3}\\
&=\frac d6(t+2)^3+\left(\frac d6+2\right)(t+2)
 -(d-k)\binom{t+3}{3},
\end{aligned}
$$

which simplifies to (7). Polynomial identity extends it to all $t$.

## The theta relation count

The whole theta star is visible in one additional exact number:

$$
\boxed{h^0\bigl(\mathbf P^3,\Omega^1_{\mathbf P^3}\otimes\mathcal B\bigr)=n+5.}
\tag{8}
$$

The Euler sequence identifies this section space with the kernel of

$$
W\otimes H^0(X,H)\longrightarrow H^0(X,I_{D_s}(2H)).
\tag{9}
$$

There are six Koszul relations from $\bigwedge^2W$. Modulo these, the kernel is precisely $I_X(2)\cap(W\cdot H^0(X,H))$.

To determine its dimension, restrict a quadratic relation to $C$. Its two remaining terms have the form $(fs)\alpha+(gs)\beta$. Cancellation of $s$ and the basepoint-free pencil trick give

$$
\alpha=gt,\qquad \beta=-ft,\qquad t\in T.
$$

The parameter $t=s$ gives the zero polynomial. Conversely every $t$ gives the uniquely lifted theta determinant, by the [quadratic-lift theorem](endpoint-theta-pencil-rank-eight-family.md#unique-quadratic-lift). Thus this quotient kernel has dimension $n-1$, proving (8).

Equations (5), (7), (8), and the table use the actual projection and actual theta relations. They do not use a clean eight-coordinate embedding.

## An orthogonal Steiner model realizes the same package

Put

$$
a=n-1,\qquad r=b-a=b-n+1=\frac{k-\varepsilon}{2}-1.
\tag{10}
$$

Suppose $r\ge3$. Choose a general tensor defining a locally free Steiner quotient on $\mathbf P^3$:

$$
0\longrightarrow\mathcal O(-1)^a
\xrightarrow{M}\mathcal O^b
\longrightarrow\mathcal G\longrightarrow0.
\tag{11}
$$

Such quotients exist: for fixed $w\in\mathbf P^3$, failure of injectivity of a general $b\times a$ matrix has codimension $b-a+1=r+1\ge4$. Incidence over the three-dimensional base therefore leaves a nonempty open set of tensors injective at every point.

Define

$$
\boxed{
\mathcal B_{\mathrm{mod}}
=\mathcal O(2)\oplus\mathcal O(-2)
 \oplus\mathcal G(1)\oplus\mathcal G^*(-1)
 \oplus\mathcal O^{\varepsilon}.
}
\tag{12}
$$

Pair the first two summands and the middle two summands by their natural hyperbolic pairings, and equip $\mathcal O^\varepsilon$ with a nondegenerate symmetric form. This gives a perfect symmetric self-duality of $\mathcal B_{\mathrm{mod}}$.

The model has rank $2+2r+\varepsilon=k$. From (11),

$$
\operatorname{ch}(\mathcal B_{\mathrm{mod}})
=e^{2h}+e^{-2h}+b(e^h+e^{-h})-2a+\varepsilon
=k+(b+4)h^2.
\tag{13}
$$

It therefore has exactly the Chern data and Hilbert polynomial in (7). The line-bundle cohomology sequences of (11) and its dual give exactly the displayed four-row table. For example,

$$
h^0(\mathcal B_{\mathrm{mod}}(-1))=4+b,
\qquad h^1(\mathcal B_{\mathrm{mod}})=a=n-1,
$$

and

$$
h^0(\mathcal B_{\mathrm{mod}})
=10+4b-a+\varepsilon=2b+7+n+k.
$$

The relation count also agrees. Tensor (11) by $\Omega^1(1)$; the elementary Euler-sequence cohomology $H^1(\Omega^1)=\mathbf C$ and $H^i(\Omega^1(1))=0$ gives

$$
h^0(\Omega^1\otimes\mathcal G(1))=a.
$$

The dual summand contributes zero, while $h^0(\Omega^1(2))=6$. Thus

$$
h^0(\Omega^1\otimes\mathcal B_{\mathrm{mod}})=a+6=n+5.
\tag{14}
$$

## Compatibility with a constant-rank-eight star

The same tensor $M$ in (11) has two parameter directions. Write its entries as linear forms in $w_1,\ldots,w_4$, and let $u_1,\ldots,u_b$ denote independent linear forms. For $t\in\mathbf C^a$, put

$$
q_t=u^{\mathsf t}M(w)t.
\tag{15}
$$

For fixed nonzero $t$, the corresponding map $\mathbf C^4\to\mathbf C^b$ has rank four unless its tensor slice meets the rank-at-most-three locus, of codimension $b-3$. The parameter space has dimension $a-1=b-r-1<b-3$ when $r\ge3$. A second incidence calculation therefore shows that a general $M$ simultaneously makes (11) locally free and makes every nonzero $q_t$ have rank eight.

The ambient linear-form space has dimension $b+4$, the fixed space $W=\langle w_1,\ldots,w_4\rangle$ has dimension four, and the theta-like star has dimension $a=n-1$. These are exactly the actual star's numerical dimensions. The [Steiner completion theorem](endpoint-theta-steiner-completion-limit.md) further shows that the actual two pencil-product rows on $C$ can be retained when completing the constant-rank-eight matrix. Thus losing rank eight is not forced merely by the large parameter space and its four fixed isotropic coordinates.

For example, take any sufficiently large even $b$, and set $k=b$, $\varepsilon=0$, $n=b/2+2$. Then $r=b/2-1\ge3$, so the construction works for arbitrarily large $b$ and is compatible with the existing inequalities $k\le b+6$ and $3b+6\le(k+1)^2$. This is a family of bundle and matrix models, not a family of Calabi–Yau threefolds.

## The remaining geometric input

The relative theta bundle $\mathcal B$ is not the finite algebra $g_*\mathcal O_Y$. A model of its symmetric pairing, cohomology, and theta syzygies does not supply that algebra, its multiplication, the exceptional divisor, or a smooth Calabi–Yau blowdown. The orthogonal models in (12) make no such claim.

Consequently a restriction involving the actual cover algebra, the divisorial elementary modifications relating $g_*\mathcal O_Y$ to $\mathcal B$, or the extension of the unique lifted quadrics on all of $X$ is still required. Even in the favorable finite and reduced-base case, the trace pairing, the negative second Chern class, and all four basic cohomology twists cannot alone exclude the constant-rank-eight star or bound $b$.
