# Conic divisor along an abelian null direction

Research date: 2026-10-12. This note proves a restriction on smooth primitive rational conic divisors in an abelian surface fibration. In a pairwise disjoint collection, every divisor with at least nine ordinary reducible conic fibres is vertical, with at most one exception. A horizontal divisor with eight reducible fibres has a semiample anticanonical direction, and its adjoint Chern weight tends to zero along the abelian fibre class. The argument is a new deduction recorded pending independent review; existence of this last configuration in a compact primitive example is not established here.

## Setting

Let $X$ be a smooth strict projective Calabi–Yau threefold over $\mathbf C$. Suppose

\[
g:X\longrightarrow\mathbf P^1
\]

has connected fibres and general fibre an abelian surface. Put $F=g^*\mathcal O_{\mathbf P^1}(1)$, so

\[
F^2=0,\qquad c_2(X)F=0.
\tag{1}
\]

This includes the morphism defined by a semiample rational nef divisor of numerical dimension one and zero $c_2$ pairing, after Stein factorization. The base has genus zero because $h^1(X,\mathcal O_X)=0$. A general fibre has trivial canonical bundle by adjunction and Euler number zero by the Chern pairing, hence is an abelian surface. No condition is imposed on the singular fibres of $g$.

Let $E\subset X$ be a smooth exceptional divisor of a primitive type-III contraction, whose restriction is a conic bundle

\[
p:E\longrightarrow\mathbf P^1.
\]

Assume that its singular fibres are $N$ ordinary pairs of $(-1)$-curves. Write $f$ for the class of a general conic fibre. Then

\[
K_E^2=8-N,\qquad K_Ef=-2,\qquad f^2=0.
\tag{2}
\]

These follow by contracting one component of every reducible fibre to obtain a ruled surface; they are also the smooth ordinary-fibre case of [Wilson, Lemma 3.2](https://arxiv.org/pdf/alg-geom/9707008#page=8).

Call $E$ horizontal if $g(E)=\mathbf P^1$, and vertical if $g(E)$ is a point.

## Primitive restriction

Every ambient divisor class restricts to the two-dimensional subspace

\[
\operatorname{im}\bigl(N^1(X)\longrightarrow N^1(E)\bigr)
\subseteq\mathbf R K_E+\mathbf R f.
\tag{3}
\]

Indeed, all conic-fibre components are contracted by one primitive extremal ray. Adjunction gives $E\cdot f=-2$, while $E\cdot A=-1$ for either component $A$ of an ordinary reducible fibre. Thus $[A]=[f]/2$ in $N_1(X)$. If $M=L|_E$ and $k=Mf/2$, then $M+kK_E$ has degree zero on every conic-fibre component. Contracting one component of each singular fibre shows that this class comes from the base, hence

\[
M\equiv-kK_E+b f.
\tag{4}
\]

For $N=0$, (3) holds because $\rho(E)=2$. For an integral $L$ and $N>0$, the coefficient $k=MA$ is integral. This is precisely where ambient primitivity enters the argument.

## Horizontal restriction

Suppose $E$ is horizontal and set $D=F|_E$. Then $D$ is a nonzero semiample nef class with $D^2=0$. Write

\[
D\equiv-kK_E+b f.
\]

On a smooth general abelian fibre $A$ of $g$, the nonzero effective divisor $C=E|_A$ satisfies

\[
0\leq C^2=E^2F=K_ED.
\tag{5}
\]

Here every effective divisor on an abelian surface is nef: translating it avoids any specified curve while preserving its numerical class.

Since $D$ is nef, $k=Df/2\geq0$. If $k=0$, nonzero nefness gives $D\equiv b f$ with $b>0$, contradicting $K_ED=-2b<0$. Consequently $k>0$. Equations (2) and $D^2=0$ give

\[
b=\frac{k(N-8)}4,
\qquad
K_ED=\frac{k(N-8)}2.
\tag{6}
\]

It follows that

\[
\boxed{E\text{ horizontal}\ \Longrightarrow\ N\geq8.}
\tag{7}
\]

If $N=8$, then $D\equiv-kK_E$ and $K_ED=0$. In this case $k$ is a positive integer. On a rational surface numerical equivalence of integral line bundles implies linear equivalence, so

\[
F|_E\simeq\mathcal O_E(-kK_E).
\tag{8}
\]

In particular, $-K_E$ is semiample. After Stein factorization, its morphism has a smooth connected general fibre of genus one: its fibre class is proportional to $D$, with square zero and zero canonical degree. Thus the abelian null direction forces an anticanonical genus-one fibration on this $N=8$ divisor. This conclusion does not follow from $N=8$ alone, as shown by the [compact primitive anticanonical obstruction](compact-conic-anticanonical-obstruction.md).

If $N\geq9$, then $C^2>0$. A nonzero effective divisor of positive square on an abelian surface is ample. For example, if it had zero intersection with an integral curve, Hodge index would force that curve to have negative square, whereas effective divisors on an abelian surface are nef.

## Disjoint collection

Let $E_1,\ldots,E_s$ satisfy the setting and be pairwise disjoint. If one horizontal $E_i$ has $N_i\geq9$, its restriction to a general abelian fibre is ample. Every other horizontal $E_j$ would restrict to a nonzero effective divisor disjoint from that ample divisor, which is impossible. Therefore

\[
\boxed{\text{There is at most one horizontal }E_i\text{ with }N_i\geq9.}
\tag{9}
\]

If such an $E_i$ exists, every other member of the collection is vertical, including those with $N_j=8$. Otherwise every horizontal member has $N_j=8$, and their general-fibre curves are disjoint elliptic curves, possibly with several connected components.

In particular, a collection with every $N_i\geq9$ has $F|_{E_i}=0$ for all but at most one member. This uses the geometry of the abelian fibre and the primitive restriction (3). The different at-most-one statement for the signs of $HE_i^2$ is already proved in [the compact ambient restriction](balanced-conic-surface.md#compact-ambient-restriction).

A vertical $E$ also satisfies a useful global effectivity condition. Write the fibre containing it as

\[
g^{-1}(b)=m_EE+\sum_{G\ne E}m_GG.
\]

Restricting this fibre class, whose line bundle is trivial on $E$, and using adjunction gives

\[
-m_EK_E\sim\sum_{G\ne E}m_G(G|_E)\geq0.
\tag{10}
\]

The right side is nonzero, since otherwise $m_EK_E$ would be trivial, contradicting $K_Ef=-2$. Hence a positive anticanonical multiple is effective for every vertical member, and $-MK_E>0$ for every ample $M$. No semiampleness of that anticanonical class is inferred.

## Adjoint weight along the null ray

Fix an integral ample $H$, and for integers $t\geq0$ put

\[
H_t=H+tF,\qquad c=c_2(X)H_t=c_2(X)H.
\]

All $H_t$ are ample. If $H$ is very ample, they remain very ample because $F$ is globally generated. For a fixed $E$, put

\[
M=H|_E,\qquad a_0=-MK_E,\qquad m_0=M^2.
\]

The weight in [the adjoint Chern budget](adjoint-conic-budget.md#general-conic-weight) is

\[
w_E(t)=\frac{a_t^2}{m_t},\qquad
a_t=a_0-tK_ED,\qquad
m_t=m_0+2tMD,
\tag{11}
\]

whenever $a_t>0$.

For a vertical divisor $D=0$, both $a_t$ and $m_t$ are constant. Thus this particular null ray cannot diminish its weight.

For a horizontal $N=8$ divisor, $D=-kK_E$ with $k>0$, so $a_0=MD/k>0$ and

\[
\boxed{w_E(t)=\frac{a_0^2}{m_0+2tk a_0}\longrightarrow0.}
\tag{12}
\]

For a horizontal $N\geq9$ divisor, $K_ED>0$, so $a_t$ eventually becomes nonpositive. The disjointness theorem allows at most one such divisor, and all remaining members are vertical. This is compatible with omitting at most one nonpositive-charge member in the general adjoint budget.

## Remaining gap

Equation (12) is a conditional mechanism for weight degeneration at fixed $c_2H$. This note does not construct a compact strict Calabi–Yau example in which an $N=8$ conic divisor is simultaneously primitive and horizontal for an abelian surface fibration. The compact $N=8$ construction in the linked anticanonical note establishes neither this fibration nor a $c_2$-null ray.

The theorem addresses a fixed semiample numerical-dimension-one null direction on a fixed model. It gives no compactness statement for all polarizations in a $c_2$ slice, no uniform bound across models, and no replacement for semiampleness of an irrational or nonsemiample null class. Hodge bounds for the actual abelian-fibration branch are treated separately in [the critical-locus budget](critical-locus-budget.md); the present contribution is the restriction on which primitive conic divisors can change their adjoint weight along that fibration class.
