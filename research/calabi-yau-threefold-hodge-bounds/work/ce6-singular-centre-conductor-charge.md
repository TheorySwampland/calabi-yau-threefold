# A cE6 centre obstruction and conductor charge

Date: 2026-10-27. Status: a primary-source correction, an explicit local obstruction to the cA proof mechanism, and a new conductor calculation with conditional compact degree and Chern consequences, pending separate mathematical review. The local example is projective over an affine target; no compact projective strict Calabi–Yau realization is asserted.

## The local input

[Brown–Wemyss, *The classification of smooth 3-fold flops*, Example 9.13, Proposition 9.14 and Remark 9.17](https://arxiv.org/pdf/2610.31073#page=49), submitted 2026-10-22, constructs

$$
Y=\{x^5-3x^2yz+xy^3+z^3-t^2=0\}\subset\mathbf A^4,
\qquad f:X=\operatorname{Bl}_C Y\longrightarrow Y,
\tag{1}
$$

where

$$
I_C=(t,u,v,w),\qquad
u=xz-y^2,\quad v=x^2y-z^2,\quad w=x^3-yz.
\tag{2}
$$

The blowup is smooth and crepant, with one exceptional divisor $E$ and reduced central fibre $C_0\simeq\mathbf P^1$ of scheme multiplicity three. The centre is parametrized by

$$
s\longmapsto(s^3,s^4,s^5,0).
\tag{3}
$$

Its general transverse singularity is $A_1$; the origin is cE$_6$. Remark 9.17 expressly corrects the unrestricted smooth-centre claim in Wilson's Proposition 3.1. The construction supplies a projective algebraic morphism over an affine target and a formal contraction. It does not supply a compact Calabi–Yau threefold.

The deductions below use the displayed polynomial and blowup to compute the normalization, conductor, and numerical consequences. They do not assume that the example exhausts the possible cE centre germs.

## Why the small-transition test is locally empty

The curve ring at the origin is $\mathbf C\{s^3,s^4,s^5\}$. It is unibranch, has embedding dimension three, and has

$$
\delta(C,0)=2,
\tag{4}
$$

because the only gaps in the numerical semigroup $\langle3,4,5\rangle$ are $1,2$. In particular, it is not a plane-curve germ. The quadratic part of (1) has rank one, so it lies outside the cA normal form. For example, the section $y=x$ has weighted leading equation $-t^2+z^3+x^4$, of type $E_6$; its remaining terms have higher weight.

The exceptional ideal is invertible on the ordinary blowup. It has generic order one along the unique exceptional divisor, since the generic contraction is the ordinary $A_1$ resolution. Thus

$$
I_C\mathcal O_X=\mathcal O_X(-E),\qquad -E\text{ is }f\text{-ample}.
\tag{5}
$$

There is no second exceptional prime over the origin, whose fibre has dimension one. Therefore the normalized blowup used in the singular-centre production theorem is already the smooth $X$ itself. It has no nodes and no auxiliary small-resolution curves at this point.

The normalization calculation below gives two rational components over the single preimage of the centre origin, both mapping isomorphically onto $C_0$. Hence the generic ruling class satisfies

$$
\gamma=2[C_0].
\tag{6}
$$

All contracted curves over this local target lie on that one numerical ray. Any contraction over this target which kills $C_0$ therefore also kills the generic ruling and is divisorial. There is no projective small face over the local target, of rank one or rank two, to which the saturation theorem could apply.

This differs from the cA crossing mechanism in two precise ways: the centre normalization has only one point above the singularity, so there are no two distinct branch fibres to subtract; and the blowup is smooth, so there is no pair of zero-$E$ small curves. This is a local obstruction to extending that argument. It is not a proof that a compact globally saturated endpoint containing (1) exists.

## The normalization chart

Work first in the blowup chart associated with $u$. Put

$$
a=t/u,\qquad b=v/u,\qquad c=w/u.
\tag{7}
$$

The defining identities give

$$
b=c^2-xa^2,\qquad z=yc-xb,\qquad t=au,
\qquad x-ya^2-xa^2c+c^3=0.
\tag{8}
$$

Thus the chart is the smooth hypersurface

$$
X_u=\{x(1-a^2c)=ya^2-c^3\}\subset\mathbf A^4_{x,y,a,c}.
\tag{9}
$$

Indeed, if $a\ne0$ its derivative with respect to $y$ is nonzero; if $a=0$ its derivative with respect to $x$ is one. The fibre ideal at the origin gives

$$
f^{-1}(0)\cap X_u=\operatorname{Spec}\mathbf C[a,c]/(c^3).
\tag{10}
$$

On the exceptional surface insert (3) into (8), and take the closure from $s\ne0$. The equation supplied by $z=yc-xb$ is

$$
c^2-sc+s^2-s^3a^2=0.
\tag{11}
$$

Set $d=c/s$. The normalized surface chart is

$$
S_u=\{d^2-d+1=sa^2\},
\qquad
(x,y,z,t,c)=(s^3,s^4,s^5,0,sd).
\tag{12}
$$

This surface is smooth. The map is finite because $s$ and $d$ satisfy monic equations over the surface ring, and it is birational since $s=y/x$ and $d=c/s$ where $x\ne0$. It is therefore the normalization on this chart.

The other chart over the central fibre is equally explicit. Write

$$
e=a^{-1},\qquad q=d/a.
\tag{13}
$$

Then (12) becomes

$$
S_t=\mathbf A^2_{e,q},\qquad s=q^2-eq+e^2.
\tag{14}
$$

In the $t$-blowup chart, use the ratios $e=u/t$, $j=v/t$, $k=w/t$. The morphism from (14) is

$$
j=s^2(q-e),\qquad k=sq,
\qquad x=s^3,\quad y=s^4,\quad z=s^5,\quad t=0.
\tag{15}
$$

For instance $x=k^2-ej$, $y=jk+xe^2$, and $z=j^2+xek$ verify these identities directly. Finiteness follows from the monic equation

$$
q^3-eq^2+e^2q-k=0.
\tag{16}
$$

Together (12) and (14) cover the normalization over $C_0$. The fibre $s=0$ consists of two smooth rational curves $F_1,F_2$, meeting transversely at $(e,q)=(0,0)$, and each maps isomorphically onto $C_0$. They are the completions of the two affine lines given by the distinct roots of $d^2-d+1=0$ in (12). Thus

$$
F=F_1+F_2,\qquad F_1F_2=1,\qquad F_1^2=F_2^2=-1.
\tag{17}
$$

The last equalities use $F F_i=0$, since $F$ is a complete fibre. This is an ordinary split conic fibre on the smooth normalization. Its pushforward is $2C_0$, proving (6).

## The conductor is four full fibres

Near a general point of $C_0$ in (9), use $a,c,y$ as smooth ambient coordinates. On each of the two normalized branches in (12), the implicit function theorem solves $d$ as an analytic function of $s,a$ near one of the two roots of $d^2-d+1=0$. Eliminating $s$ using $c=sd$ gives

$$
y=\alpha_i c^4+O(c^5),\qquad i=1,2,
\qquad\alpha_1\ne\alpha_2.
\tag{18}
$$

The constants satisfy $\alpha_i^2+\alpha_i+1=0$. Consequently the two smooth surface branches meet to transverse order four along $C_0$. A transverse plane section has type $A_7$: after an analytic coordinate change its equation is $Y^2-C^8=0$.

For two smooth plane branches of contact order four, the conductor in either normalized branch is the fourth power of the branch parameter. This follows directly by writing the ring as $(Y-\varphi_1(C))(Y-\varphi_2(C))=0$: the difference $\varphi_1-\varphi_2$ has order four, and a pair of branch functions lies in the original ring precisely when their difference is divisible by it.

Hence the conductor divisor on $S$ has coefficient four on both $F_i$. There is no other divisorial support near this fibre. Since $E$ is Gorenstein and its normalization is smooth here, finite duality identifies the conductor with the canonical normalization divisor; it is Cartier and is determined by those generic coefficients. Thus

$$
\boxed{D=4F=4(F_1+F_2),\qquad \nu^*K_E=K_S+4F.}
\tag{19}
$$

The multiple conductor is vertical. It is outside the smooth-centre nonnormal conic model whose horizontal conductor has coefficient one.

## A conditional compact charge

The calculation glues to the following precisely specified compact situation. Let $f:X\to Z$ be a projective crepant contraction from a smooth strict projective Calabi–Yau threefold, with one exceptional prime $E$, integral centre $B$, generic transverse type $A_1$, and $-E$ relatively nef. Assume:

* The only singularities of $B$ are $k$ points with the exact analytic contraction germ (1).
* Away from those fibres, $E$ is normal and its map to the smooth part of $B$ has the usual normal conic geometry. Concretely, assume its normalization $S\to\widetilde B$ is a normal conic bundle with only Du Val surface singularities, the $k$ marked fibres are (17), and there is no other conductor.

Set $g=g(\widetilde B)$, and let $N\ge0$ be the weighted singular-conic charge of the other fibres, using [the normal-conic degree formula](divisorial-backward-depth.md#cotangent-calculation). Each marked split fibre has charge one. Therefore

$$
K_S^2=8(1-g)-N-k.
\tag{20}
$$

Write $G_1,\ldots,G_k$ for the full marked fibres. The conductor formula $D=4\sum_jG_j$, the identities $K_SG_j=-2$, and disjointness of distinct fibres give

$$
\boxed{E^3=8(1-g)-N-17k.}
\tag{21}
$$

The contribution $17$ comprises the ordinary split-fibre charge $1$ and the canonical-conductor correction $16$.

Relative vanishing gives $p_*\mathcal O_E=\mathcal O_B$ and $R^1p_*\mathcal O_E=0$. By (4), $p_a(B)=g+2k$, so

$$
\chi(\mathcal O_E)=1-g-2k.
\tag{22}
$$

Adjunction and threefold Riemann–Roch, $2E^3+c_2(X)E=12\chi(\mathcal O_E)$, now yield

$$
\boxed{c_2(X)E=4(g-1)+2N+10k.}
\tag{23}
$$

In particular, a divisor in this scope containing at least one marked germ satisfies $E^3\le-9$ and $c_2(X)E\ge6$. The new local example therefore does not itself create a negative-Chern counterexample. Formula (23) supplies an additional sufficient endpoint class for a Chern lower bound; it is not a classification of all singular-centre endpoints.

When these are the actual four $A_1$ centres in [the minimum-selector defect budget](four-a1-centre-defect-budget.md), their total intrinsic defect is at most sixteen. Equation (4) then bounds the total number of marked germs by eight. This observation does not bound other enhancement types or prove a smoothing.

## A tangential conductor forbids a second primitive ray

There is also a global obstruction requiring no assumption about the rest of $E$. Let $E\subset X$ be a prime exceptional divisor on a smooth projective threefold, and suppose a curve $D\subset E$ has at its generic point two smooth surface branches meeting to order greater than one. Then $D$ is contracted by every primitive crepant Type III contraction whose exceptional prime is $E$.

To prove this, suppose $D$ dominates the centre of such a contraction. At a general point of that centre, the transverse crepant resolution is the minimal resolution of a Du Val surface. All its exceptional curves belong to the one prime $E$, so monodromy acts transitively on the vertices of the connected ADE diagram. The only connected ADE diagrams admitting a transitive vertex action are $A_1$ and $A_2$: every larger diagram has vertices of different valency. In type $A_1$, $E$ is smooth along the generic fibre. In the folded $A_2$ case, its two geometric branches meet transversely, with conductor coefficient one. Neither allows the stated tangential conductor along a horizontal $D$. This proves verticality.

If two primitive contractions of $E$ had distinct rays, the nonzero effective class $[D]$ would lie on both rays, which is impossible. Therefore

$$
\boxed{\text{A prime containing this tangential conductor supports at most one primitive Type III ray.}}
\tag{24}
$$

By (18), every prime containing the germ (1) satisfies this obstruction. Thus the new cE$_6$ case cannot serve as a nonnormal double-ruling prime. This does not exclude other nonnormal singular-centre geometries whose conductor is generically transverse.

## What remains open

The local construction meets the one-prime, generic-$A_1$, semismall, smooth-source and relative-nef conditions, while its small-target test is empty. A compact obstruction must therefore use additional global geometry, or a new divisorial deformation mechanism. Neither primitive exposure nor nodality alone supplies it.

The charge theorem assumes the exact marked germ and normal-conic geometry elsewhere. It does not follow merely from cE type or length three. No uniqueness of the length-three geometric germ, compact realization, global smoothing, or uniform Hodge estimate is asserted.
