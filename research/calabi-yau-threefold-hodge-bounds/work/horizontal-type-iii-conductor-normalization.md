# The normalization of horizontal type III

Date: 2026-10-27. Status: a normalization theorem and an exact numerical reduction, pending separate mathematical review. The proof does not assume a smooth centre, a reduced conductor, or a semismooth exceptional surface. It does not yet prove the general horizontal Chern floor.

## Result

Let $f:X\to Y$ be a projective primitive type-III contraction from a smooth projective Calabi–Yau threefold. Let $E$ be its exceptional prime, let $B=f(E)_{\mathrm{red}}$ be the integral centre, and suppose that the general transverse singularity is $A_2$. Thus the general geometric fibre consists of two smooth rational curves meeting transversely, exchanged by monodromy, and each component has $E$-degree $-1$.

Write

$$
\nu:S=E^\nu\longrightarrow E,
\qquad
S\xrightarrow{q}B'\xrightarrow{\pi}\widetilde B\xrightarrow{\beta}B,
$$

where the last three maps are the Stein factorization of $f\nu$ and the normalization of $B$. Then $B'$ is a smooth connected curve, $\pi$ is a double cover, and the following statements hold.

* The surface $S$ is smooth, and $q$ is a $\mathbf P^1$-bundle.
* There is a section $H\subset S$ and an effective integral divisor $A$ on $B'$ such that the actual conductor ideal on $S$ is

$$
\mathfrak c\mathcal O_S=\mathcal O_S(-H-q^*A),
\qquad
\nu^*K_E=K_S+H+q^*A.
\tag{1}
$$

* Every fibre of $q$ maps isomorphically onto an embedded smooth rational curve in $X$.

Set

$$
g=g(\widetilde B),\qquad g'=g(B'),\qquad
\delta=p_a(B)-g,\qquad h=H^2,\qquad M=\deg A.
$$

The exact numerical formulas are

$$
\boxed{
E^3=4-4g'-h-2M,
\qquad
c_2(X)E=4-12g-12\delta+8g'+2h+4M.
}
\tag{2}
$$

In particular, putting $Q=h+2M$, the two numerical questions become

$$
\boxed{
\begin{aligned}
c_2(X)E\ge-6
&\quad\Longleftrightarrow\quad Q\ge6g+6\delta-4g'-5,\\
-E^3\le2c_2(X)E
&\quad\Longleftrightarrow\quad Q\ge8g+8\delta-4g'-4.
\end{aligned}
}
\tag{3}
$$

Neither inequality in (3) is proved here in unrestricted scope. The unresolved quantity is the self-intersection of the horizontal conductor together with its vertical contribution. The vertical generic-$A_1$ argument that pushes the conductor down to the centre gives zero in the present case and therefore supplies no substitute bound.

## The ruled resolution

The normalization $S$ is integral. At the generic point of $B$, normalizing the geometric $A_2$ fibre separates its two components. The algebraic closure of $\mathbf C(B)$ in $\mathbf C(S)$ therefore has degree two; its smooth projective model is $B'$. Since $E$ is integral, this cover is connected. This gives the displayed factorization and a geometrically integral generic rational fibre of $q$.

Let $\sigma:T\to S$ be the minimal resolution and $r=q\sigma:T\to B'$. Tsen's theorem supplies a rational point on the generic conic over $\mathbf C(B')$. Properness extends it to a section of $r$. Contracting vertical $(-1)$-curves gives a relatively minimal $\mathbf P^1$-bundle over $B'$. Consequently $T$ is obtained from a ruled surface by point blowups in fibres, and every fibre component is a smooth rational curve. This is the same ruled-resolution argument used in [the vertical full-fibre theorem](vertical-type-iii-full-fibre-conductor.md#the-resolution-is-ruled).

Since $E$ is Cartier in smooth $X$, it is Gorenstein, with $\omega_E=\mathcal O_E(E)$. Normalization duality gives an integral divisor $\Gamma$ on $T$ such that

$$
(\nu\sigma)^*K_E=K_T+\Gamma.
\tag{4}
$$

The nonexceptional part $\Gamma_0$ of $\Gamma$ is the strict transform of the effective normalization conductor. Its horizontal degree is one: a general normalized component of the $A_2$ fibre meets the other branch at one ordinary double point.

The exceptional coefficients of $\Gamma$ are also nonnegative. Write $\Gamma=\Gamma_0+\sum_i a_i C_i$, where the $C_i$ are the $\sigma$-exceptional curves. They are rational, and minimality gives $C_i^2\le-2$. Intersecting (4) with $C_i$ yields

$$
\sum_j a_j C_jC_i=-K_TC_i-\Gamma_0C_i\le0.
\tag{5}
$$

The exceptional intersection matrix is negative definite with nonnegative off-diagonal entries; its inverse has nonpositive entries. Thus $a_i\ge0$, proving

$$
\Gamma\ge0.
\tag{6}
$$

This argument does not require $S$ to be Gorenstein before its smoothness has been proved.

## A reducible fibre is impossible

Put $L=-(\nu\sigma)^*K_E$. For a general fibre $F$ of $r$,

$$
LF=1,\qquad K_TF=-2,\qquad \Gamma F=1.
\tag{7}
$$

Suppose that a fibre is reducible, and write one of its components as $C^2=-n$. If $C$ is not $\sigma$-exceptional, then $n\ge1$, and relative ampleness of $-E$ gives $LC\in\mathbf Z_{>0}$. If $C$ is $\sigma$-exceptional, then $n\ge2$ and $LC=0$. In either case, adjunction and (4) give

$$
\Gamma C=2-n-LC\le0.
\tag{8}
$$

Writing the whole fibre as $F_b=\sum_i m_i C_i$, with all $m_i>0$, now contradicts (7):

$$
1=\Gamma F_b=\sum_i m_i\Gamma C_i\le0.
\tag{9}
$$

Hence $r$ has no reducible fibre. The ruled-resolution description and the existence of a section show that every fibre is a reduced smooth projective line and that $T$ is already a $\mathbf P^1$-bundle. There is no $\sigma$-exceptional curve: such a curve would have to be an entire fibre, whereas a fibre of the surjective map from the surface $S$ to $B'$ has dimension at least one and cannot be the image of a contracted entire fibre. Therefore $\sigma$ is an isomorphism and $S$ is smooth.

The effective divisor $\Gamma$ now has horizontal degree one, so it has a unique horizontal component, with coefficient one, mapping to $B'$ with degree one. This component is a section $H$. Indeed, a degree-one horizontal curve in a projective-line bundle is finite over the base, and a finite birational map to the smooth curve $B'$ is an isomorphism. Every remaining component is a whole reduced fibre, giving $\Gamma=H+q^*A$ with $A\ge0$ integral. Finite duality between the two Gorenstein surfaces $S$ and $E$ identifies the actual conductor with the invertible sheaf in (1); there is no omitted point-supported correction.

## The ruling curve is an embedded line

The [ordinary-blowup theorem](primitive-type-iii-ordinary-blowup.md) gives relative very ampleness of $\mathcal O_X(-E)$. Fix a point $b\in B$ and its local relative projective embedding. Its pullback to every fibre $F$ of $q$ over $b$ has degree one. Thus the composite map from $F\simeq\mathbf P^1$ to the relative projective space is a nonconstant morphism defined by a basepoint-free subspace of $H^0(\mathbf P^1,\mathcal O(1))$; that subspace is necessarily the full two-dimensional space. The composite is an isomorphism onto a line. Since $X$ is closed in that projective space, $\nu|_F$ is an isomorphism onto an embedded smooth rational curve in $X$.

This excludes a multiple cover of a reduced fibre component by a normalized ruling fibre. It does not say that different fibres of $q$ cannot have the same image over a special point of $B$.

The cohomological proof of [the scheme-fibre theorem](primitive-type-iii-scheme-fibre.md) also extends to this generic-$A_2$ setup. Generation, multiplication, purity, and restriction to the actual fibre use only the hypotheses of the ordinary-blowup theorem. The remaining lower generator bound still holds, because the maximal ideal of the generic transverse $A_2$ surface needs three generators. Together with [the cDV generator bound](cdv-centre-type-two.md), this shows that each actual scheme fibre is a connected Cohen–Macaulay curve of arithmetic genus zero and $\mathcal O_X(-E)$-degree two or three. This observation retains all nilpotents; it does not classify how the moving lines meet or coincide in that scheme fibre.

## A Gorenstein centre is smooth

There is a further consequence of the ordinary-blowup presentation. It applies to both generic transverse types $A_1$ and $A_2$: if the reduced centre is Gorenstein at a point, then it is smooth there.

Work in completed local coordinates from [the cDV centre calculation](cdv-centre-type-two.md). Thus

$$
R=\mathbf C[[t,x,y,z]]/(t^2+F(x,y,z)),
\qquad P=\mathbf C[[x,y,z]],
\qquad \mathcal O_B=P/J.
$$

If $P/J$ is Gorenstein, its height-two perfect ideal is a complete intersection $J=(a,b)$. Since $B\subset\operatorname{Sing}(Y)$, the class of $dF$ vanishes on $B$. At each generic point of the reduced curve, $B$ is smooth and therefore $F\in J^2$ after localization. The module $J/J^2\simeq(P/J)^2$ is torsion-free over the reduced curve ring; hence this generic vanishing of the class of $F$ implies $F\in J^2$ globally. Write

$$
F=\alpha a^2+\beta ab+\gamma b^2.
\tag{10}
$$

The reduced centre ideal in $R$ is $(t,a,b)$. Its ordinary blowup has the following $a$-chart:

$$
\operatorname{Spec}
\frac{P[T,V]}{(b-aV,\ T^2+\alpha+\beta V+\gamma V^2)}.
\tag{11}
$$

This is the actual chart, without an unproved saturation assertion. Indeed, $a$ is a nonzerodivisor on $P[V]/(b-aV)$ because $(a,b)$ is a regular sequence. The second equation is monic in $T$, so its quotient is free of rank two over that ring. It therefore remains $a$-torsion-free, and localization at $a$ identifies it with the required subalgebra of $R[1/a]$. Both defining equations form a regular sequence in the regular ring $P[T,V]$.

If $B$ were singular at its closed point, the differentials $da,db$ there would be linearly dependent. After an invertible constant change of generators, arrange $db=0$. The fibre of (11) contains a point with $V=0$ and $T=\tau$, where $\tau^2+\alpha(0)=0$. At that point,

$$
d(b-aV)=db-V\,da-a\,dV=0.
\tag{12}
$$

Thus the two-equation Jacobian has rank at most one, whereas the chart has codimension two in a smooth five-dimensional ambient space. The actual ordinary blowup is singular there, contradicting smoothness of $X$.

It follows that every singular point of an actual centre has Cohen–Macaulay type exactly two, by the cDV bound. This does not alone identify its special scheme fibre: the number of generators of the centre ideal in the hypersurface ring must still be distinguished from the number in the regular three-dimensional ring.

## The numerical identity

Relative vanishing and the exact sequence

$$
0\longrightarrow\mathcal O_X(-E)\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_E\longrightarrow0
$$

give, for $p=f|_E$,

$$
p_*\mathcal O_E=\mathcal O_B,\qquad
R^1p_*\mathcal O_E=0,\qquad
\chi(\mathcal O_E)=1-g-\delta.
\tag{13}
$$

Here $f_*\mathcal O_X(-E)=\mathcal I_B$, either by the ordinary-blowup theorem or directly by the exceptional divisorial valuation. No flatness of $E\to B$ is required.

The ruled surface has $K_S^2=8(1-g')$. Adjunction on its section gives $K_SH=2g'-2-h$, while

$$
K_Sq^*A=-2M,\qquad Hq^*A=M,\qquad(q^*A)^2=0.
$$

Squaring (1) yields

$$
E^3=(K_S+H+q^*A)^2=4-4g'-h-2M.
\tag{14}
$$

Threefold Riemann–Roch and adjunction give $2E^3+c_2(X)E=12\chi(\mathcal O_E)$. Combining (13) and (14) proves (2), and elementary rearrangement gives (3).

## Why the vertical estimate does not transfer

Let $\mathcal I\subset\mathcal O_E$ be the normalization conductor. Formula (1) gives

$$
\mathcal I=\nu_*\mathcal O_S(-H-q^*A).
$$

The line bundle on the right has degree $-1$ on every fibre of $q$, so both of its direct images vanish:

$$
q_*\mathcal O_S(-H-q^*A)=0,
\qquad
R^1q_*\mathcal O_S(-H-q^*A)=0.
\tag{15}
$$

Consequently $p_*\mathcal I=0$. The inclusion of a nonzero normalization ideal into $\mathcal O_B$ used in the vertical proof is absent. The Cohen–Macaulay type bound for $B$ therefore does not by itself yield a lower bound for $M$ in this horizontal calculation.

For comparison, the [explicitly semismooth smooth-centre calculation](nonnormal-type-iii-conductor.md#conductor-calculation) has $\delta=M=0$ and

$$
h=4g-g'-3,
\qquad c_2(X)E=6g'-4g-2.
\tag{16}
$$

Its proof blows up the smooth image of the conductor section in $X$; that image is not yet known to be smooth in the present generality. Formula (16) cannot therefore be imported into (2). A sufficient general replacement would be

$$
h+2M\ge4g-g'-3+6\delta.
\tag{17}
$$

It would imply $c_2(X)E\ge6g'-4g-2\ge-2$ by Riemann–Hurwitz. The weaker exact threshold needed for the requested floor is the first inequality of (3). Establishing either statement requires additional information from the actual gluing inside smooth $X$, or from smoothness of its ordinary blowup presentation.
