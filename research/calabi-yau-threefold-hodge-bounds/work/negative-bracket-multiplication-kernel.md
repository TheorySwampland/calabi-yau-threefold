# Negative bracket and multiplication kernel

Date: 2026-10-14. Status: new geometric bracket identity and sufficient integration criterion, pending review. The numerical application uses the previously recorded canonical-surface theorem. No general vanishing of the weight-four obstruction is claimed.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, let $H$ be very ample, and put

$$
U=\operatorname{Tot}(H^{-1})\setminus X,\qquad
R=\bigoplus_{m\ge0}H^0(X,mH),
$$

with fiber grading $(\pi_*\mathcal O_U)_j=H^j$. Write

$$
V_i=H^1(X,T_X(-iH)),\qquad
W_i=H^2(X,T_X(-iH)),\qquad
B_i=H^1(X,\Omega_X^1(iH))=W_i^*.
$$

For $f\in R_1$, define

$$
K_f=\ker(f:V_2\longrightarrow V_1),\qquad
C_f=\ker(f:W_4\longrightarrow W_3).
$$

The actual primary obstruction $q_4(y)=\tfrac12[y,y]$ satisfies

$$
\boxed{q_4(K_f)\subseteq C_f.}
\tag{1}
$$

Consequently

$$
\boxed{\dim K_f>\dim C_f
\quad\Longrightarrow\quad
\text{a canonical Gorenstein Fano extension with normal bundle }2H.}
\tag{2}
$$

For a smooth canonical surface $S=(f)$, $K=K_S=H|_S$, the two spaces have exact geometric descriptions:

$$
\begin{aligned}
K_f&\simeq H^0(S,T_X|_S(-K)),&\dim K_f&\le1,\\
C_f&\simeq H^1(S,T_S(-3K))/\operatorname{res}(V_3),&
C_f^*&\simeq B_4/fB_3.
\end{aligned}
\tag{3}
$$

Moreover, $K_f\ne0$ is equivalent to splitting the tangent-normal sequence of $S\subset X$. Thus the smooth-section mechanism concerns a specific geometric splitting class, rather than an arbitrary large subspace of $V_2$.

## Bracket identity

All finite-weight calculations can be made in the Dolbeault resolutions on the proper base $X$ of the coherent bundles $(\pi_*T_U)_j$ and $H^j$. Locally their coefficients are smooth on the base and homogeneous Laurent monomials in the fiber. This avoids identifying algebraic cohomology with unrestricted analytic cohomology on the nonproper space $U$.

Put $d=\bar\partial$. For closed degree-one vector-valued forms $\alpha,\beta$ and homogeneous holomorphic functions $f,g$, the coordinate Kodaira–Spencer bracket gives

$$
[f\alpha,g\beta]
=fg[\alpha,\beta]+f\alpha(g)\wedge\beta+g\beta(f)\wedge\alpha.
\tag{4}
$$

The bracket convention is the one in [Manetti, *Lectures on deformations of complex manifolds*, Proposition IV.24 and its coordinate formula, printed pp. 55–56](https://arxiv.org/pdf/math/0507286#page=61). Formula (4) follows directly by differentiating the coefficients $f\alpha^i$ and $g\beta^i$.

Strictness, Kodaira vanishing, and Serre duality give

$$
H^1(U,\mathcal O_U)_j=H^1(X,H^j)=0
\qquad(j\in\mathbf Z).
$$

The scalar forms $\alpha(g)$ and $\beta(f)$ are closed and therefore exact in their respective weights. Their products with the closed forms $\beta,\alpha$ are exact. Hence the induced cohomology bracket is $R$-bilinear:

$$
\boxed{[f[\alpha],g[\beta]]=fg[[\alpha],[\beta]].}
\tag{5}
$$

In particular, if $\alpha$ has weight $-2$ and $f$ weight one, write $\alpha(f)=dh$, where $h$ has weight $-1$. There is the explicit chain identity

$$
\frac12[f\alpha,f\alpha]
=f^2\frac12[\alpha,\alpha]+d(fh\alpha).
\tag{6}
$$

Thus $q_2(fy)=f^2q_4(y)$. The mixed form of (5) is stronger for a multiplication kernel:

$$
2f q_4(y)=[fy,y]=0\qquad(y\in K_f),
$$

which proves (1). These identities concern the actual geometric primary bracket. No assertion of $R$-linearity of every higher transferred Kuranishi operation is needed.

## Integration criterion

Restrict the quadratic map $q_4$ to the vector space $K_f$. By (1), it is cut out by at most $\dim C_f$ homogeneous quadratic equations. If $\dim K_f>\dim C_f$, the height theorem gives a nonzero common zero; its projectivization has dimension at least $\dim K_f-\dim C_f-1$.

On the pure weight-$-2$ tangent slice, every operation of order at least three has output weight at most $-6$. The established [jet-bundle cutoff](jet-bundle-obstruction-cutoff.md) kills the obstruction groups in all these weights. Consequently $q_4(y)=0$ is the full Kuranishi condition on this slice. The even-weight descent and positive-weight algebraization in [the negative-direction dimension criterion](negative-direction-dimension-criterion.md) produce the extension in (2).

More generally, for any linear subspace $F\subseteq R_1$, intersecting the multiplication kernels gives

$$
q_4\left(\bigcap_{f\in F}K_f\right)
\subseteq\bigcap_{f\in F}C_f.
$$

The same dimension comparison applies. Outside the normal-$2H$ extension class, it follows that the tangent intersection has dimension at most the obstruction intersection for every $F$. This is additional information about the actual multiplication maps; it does not follow from the dimensions $v_i,b_i$ alone.

## Canonical surface

Suppose $S=(f)$ is smooth. The restriction sequence

$$
0\longrightarrow T_X(-2H)\xrightarrow{f}T_X(-H)
\longrightarrow T_X|_S(-K)\longrightarrow0
$$

identifies $K_f$ with $H^0(S,T_X|_S(-K))$, since $H^0(X,T_X(-H))=0$. This last vanishing follows from $T_X\simeq\Omega_X^2$ and negative Kodaira–Akizuki–Nakano vanishing. The same theorem on $S$ gives $H^0(S,T_S(-K))=H^0(S,\Omega_S^1(-2K))=0$. See [Akizuki–Nakano, Theorem 1′, p. 269](https://www.jstage.jst.go.jp/article/pjab1945/30/4/30_4_266/_pdf/-char/ja#page=4).

The twisted tangent-normal sequence is

$$
0\longrightarrow T_S(-K)\longrightarrow T_X|_S(-K)
\longrightarrow\mathcal O_S\longrightarrow0.
$$

Thus $K_f$ injects into $H^0(S,\mathcal O_S)=\mathbf C$. A nonzero section maps to a nonzero constant and splits this sequence; conversely a splitting supplies such a section. Tensoring with $K$ gives the claimed equivalence with the original tangent-normal splitting.

For the obstruction target, use

$$
0\longrightarrow T_X(-4H)\xrightarrow{f}T_X(-3H)
\longrightarrow T_X|_S(-3K)\longrightarrow0.
$$

Its long exact sequence identifies $C_f$ with $H^1(S,T_X|_S(-3K))/\operatorname{res}(V_3)$. In

$$
0\longrightarrow T_S(-3K)\longrightarrow T_X|_S(-3K)
\longrightarrow\mathcal O_S(-2K)\longrightarrow0,
$$

both $H^0(\mathcal O_S(-2K))$ and $H^1(\mathcal O_S(-2K))$ vanish, the latter by Serre duality and Kodaira vanishing. This proves the second identification in (3), with the restriction image understood through this isomorphism. Dualizing multiplication by $f$ gives $C_f^*=B_4/fB_3$.

When $V_3=0$, the full group $H^1(S,T_S(-3K))$ is the remaining obstruction target. Without that assumption, omitting the restriction quotient would be incorrect.

## Chern-number branch

Assume $\operatorname{Pic}(X)=\mathbf ZH$, and put $d=H^3$, $c=c_2(X)H$. The previously recorded [canonical-surface negative-tangent theorem](canonical-surface-negative-tangent-bound.md), applied with $m=3$, gives

$$
c<2d\quad\Longrightarrow\quad H^1(S,T_S(-3K))=0
$$

for very general smooth $S\in|H|$. Thus $C_f=0$, and every member of $K_f$ has zero primary obstruction. A nonzero $K_f$ then produces the normal-$2H$ extension by (2).

Combining this with the [rank-one extension bound](rank-one-ample-extension-degree.md) yields

$$
\boxed{\operatorname{Pic}(X)=\mathbf ZH,\quad d>128,\quad c<2d
\quad\Longrightarrow\quad
f:V_2\hookrightarrow V_1
\text{ for very general }f.}
\tag{7}
$$

In particular $v_2\le v_1$. The quantifier is very general; (7) does not justify a Hopf-lemma estimate requiring injectivity for every nonzero section. If $c<d$, the earlier surface theorem already gives $V_2=0$, so the additional application lies in $d\le c<2d$.

## Divergence and weight zero

Let $\Omega=(dt/t)\wedge\pi^*\omega_X$ and let $E=t\partial_t$. Use coefficient divergence $D_\Omega$, so $D_\Omega d=dD_\Omega$, $D_\Omega E=0$, and $D_\Omega(hE)=E(h)$. For a closed vector-valued form of nonzero weight $j$, write $D_\Omega\alpha=dh$. Then

$$
\alpha-j^{-1}d(hE)
$$

is a divergence-free representative of the same class. If $\alpha$ has weight $-2$ and is already divergence-free, $\alpha(f)=dh$ has weight $-1$ and

$$
\beta=f\alpha+d(hE)
$$

is divergence-free and represents $f[\alpha]$. Changing a closed representative by a coboundary leaves its primary bracket class unchanged. Hence this correction preserves (5)–(6); it supplies no additional vanishing of $q_4$.

Multiplying all the way to ordinary weight-zero deformations also gives no new condition in Picard rank one. The weight-zero Atiyah extension gives

$$
H^2(U,T_U)_0
=\ker\bigl(H^2(X,T_X)\longrightarrow H^3(X,\mathcal O_X)\bigr).
$$

The connecting map is Serre-dual to $1\mapsto c_1(H)$, hence is surjective. Therefore

$$
\dim H^2(U,T_U)_0=h^{1,1}(X)-1.
$$

In rank one this target is zero: the relation $q_0(f^2y)=f^4q_4(y)=0$ is automatic. Even if one works in $H^2(X,T_X)$, multiplication from a negative twist to weight zero is dual to multiplying $H^1(X,\Omega_X^1)$ by a positive section. In rank one the source is spanned by $c_1(H)$, and its products vanish by the first-jet calculation in [the negative-weight cohomology note](negative-weight-semiregularity-gap.md). Ordinary Calabi–Yau unobstructedness therefore cannot be substituted for the missing negative mixed-bracket calculation.

## Concrete limitation

The spaces in (3) need not vanish merely because $S$ is canonically embedded. Take the smooth Fermat quintic

$$
X=\{x_0^5+\cdots+x_4^5=0\}\subset\mathbf P^4,
\qquad S=(x_4=0),\qquad f=x_4.
$$

The normal and Euler sequences identify

$$
V_2\simeq H^0(X,\mathcal O_X(3)),\qquad
V_1\simeq H^0(X,\mathcal O_X(4))/\langle x_0^4,\ldots,x_4^4\rangle.
$$

Thus $K_f=\mathbf C\,x_4^3\ne0$. The tangent-normal splitting is also visible directly: the normal derivative $\partial F/\partial x_4$ vanishes on $S$.

On the canonical quintic surface, the Euler sequence gives $H^0(T_{\mathbf P^3}|_S(-3))=H^1(T_{\mathbf P^3}|_S(-3))=0$. For the latter assertion, its Serre-dual cohomology map is the surjection $H^0(\mathcal O_S(3))^{\oplus4}\to H^0(\mathcal O_S(4))$ given by the coordinates. The normal sequence therefore gives

$$
H^1(S,T_S(-3K))\simeq H^0(S,\mathcal O_S(2)),\qquad h^1=10.
$$

But $V_3\simeq H^0(X,\mathcal O_X(2))$ restricts surjectively onto this group, so $C_f=0$. This confirms both the sharp one-dimensional tangent-kernel bound and the need to retain the restriction quotient. It disproves a naive universal vanishing argument for the surface term; it is not a counterexample to obstruction multiplication injectivity or a geometrically obstructed cone.

The remaining issue is the actual quadratic value in $C_f$ when that group survives, or another geometric control of the multiplication maps. No new absolute degree or Hodge bound follows from the present identity alone.
