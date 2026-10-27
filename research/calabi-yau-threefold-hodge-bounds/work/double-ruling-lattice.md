# Double-ruling lattice and Chern budget

Date: 2026-10-14. Status: new deductions, pending independent review. The lattice calculation below does not exclude degrees $1,2,4$ for a normal exceptional prime supporting two primitive type-III contractions. It instead identifies the precise integral quotient compatible with both rulings. A separate Chern argument bounds the number of such primes annihilated by a common nonzero rational nef class. That argument does not require the nef class to be big or semiample.

Scope updated: 2026-10-27. The [paired-prime theorem](paired-prime-normality.md#result) establishes normality for every paired prime. The Chern count below retains its proof using only the integral Euler characteristic and the degree list from [the active-facet calculation](chern-null-active-facet.md#double-ruling). The later surface lattice calculation still requires its stated smooth-surface hypothesis; normality alone does not supply smoothness.

Let $X$ be a smooth strict projective Calabi–Yau threefold. A paired prime $E$ is a normal rational Gorenstein del Pezzo surface with degree $k=E^3\in\{1,2,4,8\}$, by [the active-facet calculation](chern-null-active-facet.md#double-ruling) and [paired-prime normality](paired-prime-normality.md#result). The budget proof uses only the integral Gorenstein identities. If $f,g\in N_1(X)$ are the whole general fibre classes of its two primitive type-III contractions, then

$$
Ef=Eg=-2,\qquad
q_E=\frac{k}{8}(f\otimes g+g\otimes f),\qquad
E^2=-\frac{k}{4}(f+g).
\tag{1}
$$

Distinct paired primes are disjoint, by [Nikulin–Shokurov, Lemma 1.2.5, p. 6](https://arxiv.org/pdf/alg-geom/9401010v2#page=6).

## Budget with nonbig nef support

**Proposition.** Let $E_1,\ldots,E_b$ be a nonempty finite set of paired primes. Suppose a nonzero rational nef divisor $D$ satisfies $D|_{E_i}\equiv0$ for every $i$. Then

$$
\Gamma:=6c_2(X)+4\sum_{i=1}^bE_i^2
\in\overline{\operatorname{NE}}(X),\qquad \Gamma\ne0.
\tag{2}
$$

For any integral ample divisor $H$, put $c=c_2(X)H$ and

$$
w_i=-HE_i^2=(-K_{E_i})\,H|_{E_i}
=\frac{k_i}{4}(Hf_i+Hg_i).
$$

Then

$$
\boxed{\sum_iw_i<\frac32c.}
\tag{3}
$$

If $H$ is very ample, then $w_i\ge3$, and

$$
\boxed{b<\frac c2,\qquad b\le\frac c2-1.}
\tag{4}
$$

Here $c$ is even by threefold Riemann–Roch, so the second expression is an integer. In particular, $c=12$ gives $b\le5$.

**Proof.** The differential-sheaf construction from [reduced-type-ii-budget.md](reduced-type-ii-budget.md#differential-sheaf) applies to any disjoint reduced Cartier divisors, independently of the dimension of their ambient curve spaces. Put $B=\sum_iE_i$ and locally define

$$
\mathcal V=\Omega_X^1+\mathcal O_X\frac{df}{f}\subset\Omega_X^1(*B),
$$

where $f$ defines $B$. This is a torsion-free rank-three sheaf, with exact sequence

$$
0\longrightarrow\Omega_X^1\longrightarrow\mathcal V
\longrightarrow\bigoplus_i\mathcal O_{E_i}\longrightarrow0.
\tag{5}
$$

The local kernel calculation uses only that $f$ is reduced: if $a\,df/f$ is regular, every prime factor of $f$ divides $a$, by generic smoothness in characteristic zero. Thus $f\mid a$. In particular, no smoothness of the surfaces is needed.

Every torsion-free quotient of $\mathcal V$ has pseudoeffective determinant. Indeed, the image of $\Omega_X^1$ in that quotient is a quotient of $\Omega_X^1$ of the same generic rank. Its determinant is pseudoeffective by [Campana–Păun, Theorem 1.3 with zero boundary, p. 3](https://arxiv.org/pdf/1508.02456v4#page=3); passing to the full quotient adds an effective divisorial class.

Fix any integral ample $A$ and clear denominators in $D$. The curve class $DA$ is movable, as a limit of products of ample classes, and is nonzero since $DA^2>0$. Every quotient of $\mathcal V$ therefore has nonnegative $(D,A)$-slope. But

$$
c_1(\mathcal V)DA=BDA=0.
$$

Hence $\mathcal V$ is slope-semistable for the ordered nef tuple $(D,A)$, with slope zero. [Langer, Theorem 3.13, p. 8](https://arxiv.org/pdf/2107.03125v2#page=8) allows exactly this tuple: its hypothesis is that the product of the nef divisors is numerically nontrivial. It gives

$$
\Delta(\mathcal V)A\ge0.
$$

The order matters: $D$ enters the slope but drops out of the discriminant intersection. Thus $D$ may have numerical dimension one or two. No big supporting class, simultaneous contraction, or effective multiple of $D$ is used.

Sequence (5) and disjointness give

$$
c_1(\mathcal V)=B,\qquad c_2(\mathcal V)=c_2(X)+\sum_iE_i^2,
$$

and consequently

$$
\Delta(\mathcal V)=6c_2(X)+4\sum_iE_i^2=\Gamma.
$$

Since $A$ was arbitrary, $\Gamma$ belongs to the closed cone of curves. To prove that it is nonzero, divisor Riemann–Roch on $X$ gives

$$
c_2(X)E_i=12\chi(\mathcal O_{E_i})-2k_i.
$$

Using disjointness again,

$$
\Gamma E_i=72\chi(\mathcal O_{E_i})-8k_i
=8\bigl(9\chi(\mathcal O_{E_i})-k_i\bigr)\ne0
\tag{6}
$$

because $\chi(\mathcal O_{E_i})$ is an integer and $k_i\in\{1,2,4,8\}$ is not divisible by nine. Positivity of this particular pairing is unnecessary; its nonvanishing proves $\Gamma\ne0$. Any nonzero class of the closed cone of curves has positive intersection with an ample divisor. Thus $\Gamma H>0$, proving (3). The general integral Gorenstein del Pezzo lemma in [reduced-type-ii-budget.md](reduced-type-ii-budget.md#very-ample-weight) gives $w_i\ge3$ for very ample $H$, proving (4) without a smoothness hypothesis on $E_i$. Finally, $2H^3+c_2(X)H=12\chi(\mathcal O_X(H))$ shows that $c$ is even. $\square$

In particular the common nef class in this proposition may be the active Chern-null ray itself. Under the hypotheses of [chern-null-active-facet.md](chern-null-active-facet.md#result), if that ray is not semiample and $r=\operatorname{rank}q_D$, its total active paired-prime count satisfies

$$
\begin{array}{c|c|c}
 & \text{lower bound} & \text{consequence for very ample }H\\\hline
\nu(D)=1 & r\le b & r\le c/2-1\\
\nu(D)=2 & r-1\le b & r\le c/2
\end{array}
\tag{7}
$$

For $c=12$, these are respectively $r\le5$ and $r\le6$. This bounds the Hessian rank, not the full Picard number. No normality of the paired primes is required for this numerical consequence.

If every selected surface has degree eight, (1) gives $w_i=2(Hf_i+Hg_i)\ge4$, since both whole-fibre degrees are positive integers. This argument requires no identification of the surface, and gives

$$
4b<\frac32c,\qquad
b\le\left\lfloor\frac{3c/2-1}{4}\right\rfloor.
\tag{8}
$$

At $c=12$ this is $b\le4$. Every degree-eight paired prime is $\mathbf P^1\times\mathbf P^1$ by [paired-prime normality](paired-prime-normality.md#result); this geometric identification is not used in (8).

## Smooth surface model

The following calculation concerns smooth del Pezzo surfaces. It shows that the degree possibilities $1,2,4$ are compatible with the integral restriction plane and with numerical proportionality of every reducible-fibre component. It does not construct an embedding into a compact Calabi–Yau threefold.

Fix $k\in\{1,2,4\}$ and let

$$
S=\operatorname{Bl}_{9-k}\mathbf P^2,
\qquad \operatorname{Pic}(S)=\mathbf Z h\oplus\bigoplus_{i=1}^{9-k}\mathbf Z e_i,
$$

with the points in del Pezzo general position, $h^2=1$, $e_i^2=-1$, and all other basis pairings zero. Set

$$
K=-3h+\sum_i e_i,\qquad F=h-e_1,
\qquad n=\frac4k,\qquad G=-nK-F.
\tag{9}
$$

Then

$$
F^2=G^2=0,\qquad KF=KG=-2,\qquad FG=2n=\frac8k.
$$

Both $F$ and $G$ are conic-bundle fibre classes. One can see that $G$ is nef by the exceptional-curve calculation below; the basepoint-free theorem applied to $G-K$ then gives its ruling. These are the familiar complementary pencils. For degree one, the complementary-class symmetry is recorded explicitly in [Dolgachev, *Classical Algebraic Geometry*, §8.8.1, p. 459](https://mathweb.ucsd.edu/~eizadi/207A-14/CAG.pdf#page=471).

The $F$-ruling has $8-k$ singular fibres

$$
e_i+(F-e_i),\qquad i=2,\ldots,9-k.
\tag{10}
$$

Each component $C$ has

$$
(KC,FC,GC)=(-1,0,n).
\tag{11}
$$

The components of a singular $G$-fibre instead have $(-1,n,0)$. Consequently every divisor in the rational plane $\mathbf Q\{K,F\}=\mathbf Q\{F,G\}$ gives equal degrees to the two components of each singular fibre of either ruling. All components of one ruling have the same ambient numerical class whenever this plane is the ambient restriction image.

This is the component-equality condition imposed by two primitive contractions. It is satisfied in all three degrees.

## Saturation and integral degree

The full integral lattice in the restriction plane is

$$
M:=\operatorname{Pic}(S)\cap\mathbf Q\{K,F\}
=\mathbf ZK+\mathbf ZF.
\tag{12}
$$

Indeed, for $aK+bF$ to be integral, its coefficient on any $e_i$ with $i\ge2$ forces $a\in\mathbf Z$, and then its coefficient on $h$ forces $b\in\mathbf Z$. Its Gram matrix and discriminant are

$$
\begin{pmatrix}k&-2\\-2&0\end{pmatrix},\qquad \det M=-4.
\tag{13}
$$

Thus the saturated restriction lattice has the same discriminant in degrees one, two and four.

If an actual embedding has this rational restriction plane, its integral restriction image is a full-rank sublattice of $M$; it need not equal $M$. Let $r_f=f/2$ and $r_g=g/2$ be the ambient numerical classes of singular-fibre components. These are represented by integral curves and satisfy $Er_f=Er_g=-1$. For an ambient integral divisor with restriction $aK+bF$, put

$$
u=A r_f=-a,\qquad v=A r_g=-a+nb.
$$

It follows that

$$
\boxed{u\equiv v\pmod n.}
\tag{14}
$$

The moduli in degrees $1,2,4$ are respectively $4,2,1$. The whole fibre classes pair evenly with every ambient integral divisor. Neither property contradicts primitivity of the contraction, which is a statement about the extremal ray and relative Picard number, not primitivity of the whole fibre in an integral curve lattice.

In these variables (1) reads

$$
q_E=\frac{k}{2}(r_f\otimes r_g+r_g\otimes r_f),\qquad
EA^2=kuv,\qquad E^2A=-\frac{k}{2}(u+v).
\tag{15}
$$

All the displayed intersections are integral; for $k=1$, congruence (14) supplies the required parity. This remains true if the actual restriction image is a proper sublattice of $M$.

For degree eight, $S=\mathbf P^1\times\mathbf P^1$ has $\operatorname{Pic}(S)=\mathbf ZF+\mathbf ZG$, and $\mathbf ZK+\mathbf ZF$ has index two. Thus the saturation calculation in (12) is deliberately restricted to degrees $1,2,4$.

## Curve quotient

Put $m=8-k$ and, for $i=2,\ldots,9-k$, write

$$
v_i=e_i-F/2.
$$

These rational vectors are orthonormal with negative sign. The integral kernel of the two restriction functionals is

$$
K^\perp\cap F^\perp
=\left\{\sum_i a_i v_i:\ a_i\in\mathbf Z,\ \sum_i a_i\equiv0\pmod2\right\}
\simeq D_m(-1).
\tag{16}
$$

To check integrality directly, the coefficient of $h$ in the sum is $-\tfrac12\sum_i a_i$, the coefficient of $e_1$ is $\tfrac12\sum_i a_i$, and the remaining coefficients are the integers $a_i$. Conversely, the equations of orthogonality give exactly this representation.

The two components in (10) differ by $2e_i-F=2v_i$. Their differences generate $2\mathbf Z^m$ inside $D_m$, of index $2^{m-1}$. Its saturation is the entire kernel (16). This is expected: if a multiple of an integral curve class is numerically zero after pushforward to $X$, that class is already numerically zero. One must saturate the subgroup generated by the visibly identified components before using it as the numerical kernel.

More concretely, the map

$$
q:\operatorname{Pic}(S)\longrightarrow\mathbf Z^2,
\qquad C\longmapsto(-KC,FC)
$$

is surjective, since $q(e_2)=(1,0)$ and $q(e_1)=(1,1)$. Its kernel is (16), so

$$
\operatorname{Pic}(S)/D_m\simeq\mathbf Z^2.
\tag{17}
$$

In this quotient the two primitive component-ray generators are

$$
(1,0),\qquad(1,n).
$$

They generate a sublattice of index $n=4/k$. Thus degree one gives index four and degree two gives index two. A two-dimensional extremal face need not be unimodular, so this is not an exclusion. The surface quotient also need not be saturated in the ambient numerical curve lattice.

The two rulings together give no hidden obstruction. In degrees one and two the $G$-component differences are the same signed vectors $\pm2v_i$ as the $F$-component differences. In degree four they add vectors whose four coordinates are all $\pm1$. The combined difference-subgroup indices in $D_m$ are

| Degree $k$ | Kernel | Index from $F$ | Index from both rulings | Index of the two primitive rays |
| --- | --- | ---: | ---: | ---: |
| $1$ | $D_7$ | $64$ | $64$ | $4$ |
| $2$ | $D_6$ | $32$ | $32$ | $2$ |
| $4$ | $D_4$ | $8$ | $4$ | $1$ |

All these difference subgroups have the same saturated kernel (16).

## Reproducible calculation

[double-ruling-lattice.py](double-ruling-lattice.py) uses only the Python standard library. Run it from the repository root with

```sh
uv run python research/calabi-yau-threefold-hodge-bounds/work/double-ruling-lattice.py
```

It enumerates the exceptional classes $C$ with $C^2=KC=-1$, identifies both sets of singular-fibre pairs, and computes the subgroup index modulo two. Its output includes the full distribution

| Degree $k$ | Pair $(FC,GC)$ and multiplicity |
| --- | --- |
| $1$ | $(0,4):14$, $(1,3):64$, $(2,2):84$, $(3,1):64$, $(4,0):14$ |
| $2$ | $(0,2):12$, $(1,1):32$, $(2,0):12$ |
| $4$ | $(0,1):8$, $(1,0):8$ |

In particular $G$ has nonnegative intersection with every exceptional curve, hence is nef on these smooth del Pezzo surfaces. The index statements also follow directly from (16), so the calculation is reproducible support rather than a substitute for the saturation proof.

## Very ample refinement and limit

For a smooth paired prime of degree two, (14) implies that $w=u+v$ is even. The general lower bound $w\ge3$ therefore improves to $w\ge4$. In degree four, $w=2(u+v)\ge4$ since $u,v$ are positive integers for ample $H$. In degree eight the same lower bound was proved above without an extra smoothness assumption. Degree one retains $w\ge3$.

Thus if the selected degree-one, degree-two and degree-four primes are smooth, and $b_k$ counts primes of degree $k$, then

$$
\boxed{3b_1+4(b_2+b_4+b_8)<\frac32c.}
\tag{18}
$$

The smooth-surface lattice calculation does not by itself establish the degree-two parity statement for every singular normal surface. Inequalities (2)–(8), including the universal count $b<c/2$, apply to every paired prime in the stated setup, including singular ones. The completed normality theorem does not remove the smoothness hypothesis from the later parity calculation.

These local lattice conditions do not yield a uniform bound on the number of paired primes without a global input: direct sums of the displayed surface quotient models preserve all the calculated integrality and saturation conditions. The Chern budget supplies such an input once the primes share a nonzero rational nef class vanishing on them. Even then it is a bound in terms of $c_2(X)H$ for the chosen very ample divisor. It neither provides a uniform value of that degree nor proves that the residual Chern-null ray is effective or semiample.
