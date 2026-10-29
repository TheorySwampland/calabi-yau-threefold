# Divisorial defect forces linear quadratic-generator growth

Date: 2026-10-28. Starting state: `f74f431`. Status: a new actual-module bound for every generic surface-defect rank, pending separate mathematical review. No primitive inverse divisor is assumed. The result is a necessary lower bound on generator growth and an explicit Hodge bound at fixed generator count in the divisorial sector; it is not a universal upper bound for that count.

## Source and theorem

Retain the smooth strict Picard-one Calabi–Yau source with ample free numerically primitive actual minimum $H$ and the actual linear normalization presentation. Write

$$
V=H^3\ge730,\qquad
0\le c=c_2(X)H\le2V,\qquad
r=h^0(X,H)=\frac{2V+c}{12}\ge122,
\tag{1}
$$

$$
R=\bigoplus_{m\ge0}H^0(X,mH),\quad
T=\mathbf C[R_1],\quad
Q=R/T,\quad
g=\dim Q_2.
$$

The complete first map is a finite birational normalization $\nu:X\to C=\operatorname{Proj}T$. The [actual module theorem](quadratic-generator-production.md#the-actual-normalization-module-has-a-linear-presentation) and [degree-three budget](higher-conductor-repair.md#the-actual-degree-three-budget) give

$$
P(-3)^h\xrightarrow M P(-2)^g\longrightarrow Q\longrightarrow0,
\qquad
\dim Q_3\le r+4g-4,
\tag{2}
$$

where $P=\operatorname{Sym}R_1$. Suppose first that $\pi_1(X)$ is finite. The inherited infinite-fundamental-group alternative is already Hodge bounded by $42$.

**Theorem.** If the projective normalization defect has any surface component, then

$$
\boxed{r\le8g-5,\qquad 2V+c\le96g-60.}
\tag{3}
$$

In particular,

$$
\boxed{r>8g-5\quad\Longrightarrow\quad C\text{ is normal in codimension one}.}
\tag{4}
$$

No hypothesis on the numerical class, normality or multiplicity of an inverse prime is inserted into (3). The proof treats every prime class $aH$, $a\ge1$, and every generic defect rank. It does not replace the full module by its hull or its reduced support.

In the range (1), every $g\le15$ therefore has no divisorial normalization defect. More generally, a source with such a defect requires

$$
\boxed{g\ge\left\lceil\frac{r+5}{8}\right\rceil
\ge\left\lceil\frac{V+30}{48}\right\rceil.}
\tag{5}
$$

The retained Picard-one Chern estimate gives the explicit consequence

$$
\boxed{s(X)=h^{1,1}(X)+h^{2,1}(X)\le288g-179}
\tag{6}
$$

in this divisorial sector. Including the infinite-fundamental-group alternative gives the maximum of the right side and $42$.

## Independent generic directions in the true module

Let $Z\subset C$ be any surface component, put $K=\mathbf C(Z)$, and let

$$
s=\dim_K(\widetilde Q\otimes K)
\tag{7}
$$

be its actual generic defect rank. Choose a nonzero ambient linear form to trivialize $\mathcal O_C(1)$ at the generic point. The source linear forms then give a complex subspace

$$
W_Z\subset K,
\qquad w=\dim_{\mathbf C}W_Z.
$$

An inverse prime $D\subset X$ dominates $Z$. Ambient linear forms vanishing on $Z$ pull back exactly to source sections vanishing on $D$. Minimum-selector atomicity gives

$$
\boxed{w\ge r-1.}
\tag{8}
$$

The images of the $g$ true quadratic generators span $\widetilde Q\otimes K$ over $K$. Choose $s$ of them, $q_1,\ldots,q_s$, which are independent over $K$. Evaluation of the actual degree-three space contains the complex subspaces

$$
W_Zq_1,\ldots,W_Zq_s.
$$

Their sum is direct because the $q_i$ are independent over the field $K$. This is an evaluation of the original quotient $Q_3$; all its relations remain in the map. Therefore

$$
\boxed{s(r-1)\le sw\le\dim Q_3\le r+4g-4.}
\tag{9}
$$

When $s\ge2$, (9) already yields

$$
\boxed{r\le4g-2.}
\tag{10}
$$

More precisely, the actual generic rank satisfies $(s-1)(r-1)\le4g-3$. No choice of a rank-one quotient, parameter curve, or primitive inverse divisor is needed for this part.

## Rank one supplies the actual pencil automatically

Suppose $s=1$. Choose a nonzero quadratic generator in the one-dimensional $K$-space $\widetilde Q\otimes K$. The other generators become ratios $\lambda_1,\ldots,\lambda_g\in K$, one of which is $1$. They define the actual rational incidence map

$$
Z\dashrightarrow\mathbf P^{g-1}.
$$

This map is nonconstant. Otherwise its value $[\lambda]$ would be fixed, and all of $Z$ would satisfy the linear equations $\lambda M(x)=0$. The corresponding ambient linear space lies in the complete first image. The retained no-plane property bounds its dimension by one, whereas $Z$ is a surface.

Thus one generator ratio $t\in K$ is nonconstant. Evaluation of the true $Q_3$ now contains $W_Z+tW_Z$. For any inverse prime $D\to Z$, pullback of rational functions is injective, and $W_Z$ becomes exactly the actual restriction space

$$
W=\operatorname{im}\bigl[H^0(X,H)\to H^0(D,H|_D)\bigr]
$$

after the same rational trivialization. Consequently

$$
\boxed{\dim(W+tW)\le r+\beta,\qquad\beta=4g-4.}
\tag{11}
$$

This produces both the nonconstant parameter and the restriction-space identity. They are not extra assumptions about an auxiliary evaluation space. Since $\rho(X)=1$ and $H$ is numerically primitive, the actual integral prime has class

$$
D\equiv aH,\qquad a\in\mathbf Z_{>0}.
\tag{12}
$$

The next argument includes all values of $a$.

## The pencil estimate for a nonprimitive prime

Let $D\equiv aH$ be any integral Cartier prime on $X$, possibly nonnormal, with a nonconstant $t\in\mathbf C(D)$ and actual budget (11). Define

$$
\mathcal F=\mathcal O_D+t\mathcal O_D\subset\mathbf C(D),
\qquad
0\to\mathcal K\to\mathcal O_X^2\to i_*\mathcal F\to0,
\qquad
\mathcal E=\mathcal K^*.
\tag{13}
$$

The [fractional-pencil construction](nonnormal-ruling-descent.md#the-fractional-pencil-and-its-dual) uses only torsion-freeness of $\mathcal F$ on integral $D$ to prove that $\mathcal E$ is rank-two reflexive, with determinant $\mathcal O_X(D)$ and exact dual sequence. Twisting that sequence gives

$$
\mathcal G=\mathcal E(H-D),\qquad
\det\mathcal G=\mathcal O_X(2H-D),
\tag{14}
$$

$$
0\to\mathcal O_X(H-D)^2\to\mathcal G
\to i_*\mathcal H om_D(\mathcal F,\mathcal O_D(H))\to0.
\tag{15}
$$

The codimension-one conductor of $D$ remains in $\mathcal F$. In particular no formula for $c_2(\mathcal E)$ is used.

**Lemma.** For every $a\ge1$, the sheaf $\mathcal G$ has no rank-one subsheaf whose reflexive hull is numerically $kH$ with $k\ge1$.

**Proof.** Such a hull is a line bundle $L$, and its map into the reflexive $\mathcal G$ extends across codimension two. There is no nonzero map $L\to\mathcal O_X(H-D)^2$, since $H-D-L$ is numerically $(1-a-k)H<0$. Sequence (15) would therefore give a nonzero map

$$
\mathcal F\longrightarrow\mathcal O_D(H)\otimes L^{-1}|_D.
\tag{16}
$$

Evaluation at $1$ is injective on this Hom space, since the target is torsion-free and the map is determined generically by that value. For $k>1$ the target line bundle is negative, so has no section. For $k=1$ it is numerically trivial; a nonzero section trivializes it, and the image of $t$ would make $t$ a global regular function on integral projective $D$. This contradicts nonconstancy. $\square$

It follows that any two independent global sections of $\mathcal G$ are generically independent. Otherwise their rank-one saturation would have a line-bundle hull with at least two sections, which on a Picard-one source must have positive numerical class. If $n=h^0(X,\mathcal G)\ge2$, the wedge kernel therefore avoids the Plücker Grassmannian, giving

$$
\boxed{2n-3\le h^0(X,\det\mathcal G).}
\tag{17}
$$

This is the same projective dimension argument as in [the primitive case](nonnormal-ruling-descent.md#the-determinant-cannot-accommodate-these-sections); no stability assertion for $\mathcal E$ with $a\ge3$ is required.

For $a\ge2$, the line bundle $\mathcal O_X(H-D)$ is anti-ample. Kodaira vanishing and Serre duality give $H^0(X,H-D)=H^1(X,H-D)=0$. Hence $W$ has dimension $r$, and (11) supplies at least $r-\beta$ actual homomorphisms in the quotient of (15). They lift by the same vanishing, so

$$
\boxed{n\ge r-\beta.}
\tag{18}
$$

For $a=2$, the determinant in (14) is numerically trivial and has at most one section. Equation (17) gives $n\le2$. For $a\ge3$, that determinant is negative and has no section, so even two independent sections are impossible and $n\le1$. Consequently

$$
\boxed{
a=2\Longrightarrow r\le\beta+2,\qquad
a\ge3\Longrightarrow r\le\beta+1.
}
\tag{19}
$$

These two bounds do not require finite fundamental group. When $a=1$, the already proved primitive theorem gives $r\le2\beta+3$ in the finite-fundamental-group sector. Together with (11), all prime classes therefore satisfy

$$
\boxed{
\begin{array}{ll}
a=1:&r\le8g-5,\\
a=2:&r\le4g-2,\\
a\ge3:&r\le4g-3.
\end{array}}
\tag{20}
$$

The divisorial inverse may have other components or nonreduced generic multiplicity. Neither changes this argument on a selected actual prime, and no replacement of its full inverse cycle by a primitive divisor was made.

## Consequence for generator growth and Hodge number

For generic rank at least two, (10) implies (3). For rank one, (20) implies (3). This proves the theorem for every surface component of the true defect. The normalization is an isomorphism at the remaining codimension-one points, proving (4).

The volume relation in (1) converts (3) into (5). Thus a source sequence with divisorial defect and $r\to\infty$ must have generator count at least linear in $r$, rather than merely unbounded. If $g=o(r)$ along a sequence, its complete first images eventually have no divisorial defect.

For the explicit Hodge consequence, the actual ring generated in weights one and two makes $2H$ very ample. The retained [Picard-one Chern estimate](nonstandard-selector-production.md#a-direct-picard-one-hodge-consequence) gives $h^{2,1}(X)\le6c$ for $c>0$, and $h^{2,1}(X)\le1$ for $c=0$. Since $c\le2V$ and $12r=2V+c$, one has $c\le6r$. Therefore

$$
s(X)\le36r+1\le288g-179,
$$

with the $c=0$ case included. This proves (6). At each fixed $g$, the entire divisorial-defect sector is thus uniformly Hodge bounded, without a bound on inverse-prime classes or parameter degrees.

## Remaining scope

No upper bound for $g$ has been proved. The regime $g\ge(r+5)/8$ can still grow with the source volume, and (6) remains parameter-dependent there. Defect supported only on curves, points or the affine vertex contributes no source prime to which this argument applies.

Normality in codimension one does not establish $S_2$, normality, projective normality or very ampleness of $H$. If $S_2$ is separately supplied, Serre's criterion identifies the first image with the normal source; that extra property is not inferred here. The unrestricted Hodge-bound proposition remains unresolved.
