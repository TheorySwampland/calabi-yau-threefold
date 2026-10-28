# Descending a rational ruled target over the actual pencil field

Date: 2026-10-28. Starting state: `b151f8f`. Status: new application of the surface minimal-model classification to the actual retained field, with an explicit degree-two construction and a conditional compatibility statement for its given polarization. The deductions below await separate mathematical review. No bound for coefficient height in the pencil parameter or for source extraction is proved.

## Actual field and result

Let

$$
k=\mathbf C(t),\qquad k\subset R\subset F=\mathbf C(X),
\qquad [F:R]=4,
\tag{1}
$$

be the retained quartic field after the [actual partial jet deletion](elliptic-excess-production.md) (twenty points for the current one-fewer count, twenty-one for the older reserve-186 count). Suppose the geometric generic canonical image is ruled. The actual source surface has $q=0$, as proved in [low-degree-canonical-core.md](low-degree-canonical-core.md#the-original-jet-surface-has-zero-irregularity); pullback of one-forms makes the smooth target surface $T/k$ have geometric irregularity zero. A geometric ruling base therefore has genus zero, so $T_{\bar k}$ is rational.

Let $L$ denote the actual generated nef-big line bundle on $T$ defining its birational canonical-image model. Put

$$
\delta=L^2,\qquad p=h^0(T,L),\qquad
\delta<2p-4,
\qquad \delta\le v/4<29V^{3/4}/4.
\tag{2}
$$

**Theorem A.** There is an actual subfield

$$
\boxed{
k(u,v)\subset R,
\qquad [R:k(u,v)]\in\{1,2\},
\qquad [F:\mathbf C(t,u,v)]\in\{4,8\}.
}
\tag{3}
$$

The elements $u,v$ are algebraically independent over the original $k$, so this construction preserves $t$. In the degree-two case $R/k(u,v)$ is a quadratic Galois extension. No rationality of $T$ over $k$ is assumed.

The actual polarization also satisfies

$$
\boxed{
h^1(T,L)=0,
\qquad g(C)=\delta-p+2,
\qquad K_T\cdot L=\delta-2p+2\le-3
}
\tag{4}
$$

for a smooth geometric general $C\in|L|$.

**Theorem B.** Suppose a conic-bundle endpoint of the surface minimal-model program gives a morphism $f:T\to\mathbf P^1_k$. Let $G$ denote its general geometric fibre and put $a=L\cdot G$. If

$$
p>a+1,
\tag{5}
$$

then there are three sections $s_0,s_1,s_2\in H^0(T,L)$ for which

$$
\boxed{
u=s_1/s_0,\qquad v=s_2/s_0,
\qquad k(u)=k(\mathbf P^1),
\qquad [R:k(u,v)]=a.
}
\tag{6}
$$

Thus $a=2$ makes the degree-two map compatible with the given generic-fibre canonical system itself; $a=1$ gives a birational map from that system. Independently, odd $a$ forces the generic conic to split and hence makes $R$ rational over $k$, although the resulting birational functions need not be supplied by (6).

Theorem A does not establish $a\le2$ or (5) for the chosen MMP ruling. The sections in Theorem B are $k$-sections of the actual generic-fibre system. Their rational $t$-dependent coefficients need not have bounded height, so (6) does not by itself produce a fixed constant-coefficient subspace of the global adjoint space on $X$.

## The minimal-model dichotomy over k

The surface minimal-model classification over a characteristic-zero nonclosed field gives a smooth projective $k$-birational model of $T$ which is either a del Pezzo surface or a conic bundle over a smooth geometrically rational curve. One can reach an endpoint by contractions over $k$; the composite from the original smooth surface is a birational morphism. The primary source is [Iskovskikh, *Minimal models of rational surfaces over arbitrary fields*, Theorem 1](https://www.mathnet.ru/eng/im1576).

The base curve in the conic-bundle case is a form of $\mathbf P^1$. Since

$$
\operatorname{Br}(k)=\operatorname{Br}(\mathbf C(t))=0,
$$

it is $\mathbf P^1_k$. Here the Brauer vanishing is [Tsen's theorem, Stacks Project, Lemma 59.67.11](https://stacks.math.columbia.edu/tag/03RF). It is applied to the one-variable field $k$, not to $k(u)$.

Every smooth geometrically rational surface over $k$ has a $k$-point by [Graber–Harris–Starr, *Families of rationally connected varieties*, Theorem 1.2](https://arxiv.org/pdf/math/0109220#page=2). In particular, this applies to any del Pezzo endpoint. Rational-point existence will be used explicitly below; it is not replaced by a rationality assertion.

## The conic endpoint

Let $u$ be a coordinate on the descended base $\mathbf P^1_k$. The generic fibre is a smooth conic over

$$
K=k(u)=\mathbf C(t,u),
$$

with function field $R$. It need not have a $K$-point. Its anticanonical system nevertheless embeds it as a plane conic over $K$. Projection from a $K$-point of the ambient plane outside the conic gives a degree-two morphism to $\mathbf P^1_K$. Such a centre exists because $K$ is infinite. Its target coordinate $v$ gives

$$
[R:K(v)]=2.
\tag{7}
$$

If the conic splits, one may instead choose a parameter of the conic itself and obtain degree one. This proves (3) in the conic case. The same construction is explicitly recorded in [Logan–Várilly-Alvarado–Zureick-Brown, *The degree of irrationality of del Pezzo surfaces*, §4.1](https://arxiv.org/html/2510.24665v1#S4.SS1).

Diagonalizing the generic ternary quadratic gives a presentation

$$
R=K(v)\left(\sqrt{A(u)v^2+B(u)}\right),
\qquad A(u),B(u)\in k(u),
\tag{8}
$$

after changing its coordinates. This bounds the degree in the final fibre variable $v$ by two. It does not bound degrees in $u$, or heights of coefficients as functions of $t$.

## The del Pezzo endpoint

Write $d=K_D^2\in\{1,\ldots,9\}$ for the degree of the smooth del Pezzo endpoint $D/k$.

* If $d\ge5$, its $k$-point makes it $k$-rational.
* If $d=1$, its anticanonical graded ring gives a double cover of the split weighted plane $\mathbf P_k(1,1,2)$, which is $k$-rational.
* If $d=2$, the anticanonical map is a double cover of $\mathbf P^2_k$.
* If $d=3$, its anticanonical cubic model has a $k$-point; projection from that point gives a dominant rational map to $\mathbf P^2_k$ of degree two.
* If $d=4$, its rational points are Zariski dense. Blow up a point outside the geometric exceptional curves to obtain a cubic del Pezzo surface with a $k$-point, and use the preceding projection.

The high-degree rationality theorem is Iskovskikh's rationality criterion; the degree-four density statement is Manin's unirationality theorem over an infinite field. Precise statements and the described low-degree maps appear in [Logan–Várilly-Alvarado–Zureick-Brown, Theorems 2.7–2.8 and §3](https://arxiv.org/html/2510.24665v1#S3), with their original references. These conclusions apply over the actual $k$; they require no extension that would change the pencil parameter.

For clarity, the degree-four step uses density to choose a point avoiding the sixteen geometric exceptional curves. Blowing it up preserves geometric anticanonical ampleness and lowers the degree to three. The exceptional divisor is a $k$-rational projective line, so the cubic has a $k$-point for projection. Alternatively, two suitable rational points in the original anticanonical degree-four embedding give a secant-line projection of degree two.

This proves (3) in all del Pezzo cases. It also supplies a limited relative branch control. For degrees two, three, and four, the construction can be expressed over $k$ as a double plane with branch polynomial of degree at most four. In the cubic case, choose coordinates with the projection point at $[0:0:0:1]$ and write

$$
z^2\ell(x_0,x_1,x_2)+zq(x_0,x_1,x_2)+c(x_0,x_1,x_2)=0;
$$

the quadratic discriminant $q^2-4\ell c$ has degree four. For degree one, a weighted equation has the form

$$
w^2=z^3+f_4(x,y)z+f_6(x,y).
$$

On $y\ne0$, set $u=x/y$ and $v=z/y^2$. This gives a quadratic field with radicand $v^3+f_4(u,1)v+f_6(u,1)$ of total degree at most six. These are bounds in the relative surface variables. The coefficient functions in $t$ remain uncontrolled.

## What the actual polarization supplies

The strict inequality in (2) retains information beyond geometric rationality. Since $q(T)=0$, restriction to a smooth general $C\in|L|$ gives

$$
h^0(C,L|_C)=p-1.
$$

If $L|_C$ were special, Clifford's theorem would imply $p-1\le\delta/2+1$, contradicting $\delta<2p-4$. Hence $h^1(C,L|_C)=0$. Curve Riemann–Roch gives

$$
g(C)=\delta-p+2.
$$

The same restriction sequence, with $H^1(T,\mathcal O_T)=H^2(T,\mathcal O_T)=0$, gives $h^1(T,L)=0$. Adjunction now proves (4).

This calculation concerns the original $L$. Its pushforward through an MMP contraction need not have the same square or the same complete section space. For example, if $\sigma:T\to D$ contracts an exceptional curve $E$ and $L=\sigma^*L_D-bE$ with $b=L\cdot E\ge0$, then

$$
L_D^2=L^2+b^2.
\tag{9}
$$

Thus the small original square is not automatically a bound for the endpoint polarization. The constructions proving Theorem A use the endpoint's anticanonical system or conic structure, rather than an unproved identification with $L$.

## A map inside the generic-fibre section space

Suppose the endpoint is a conic bundle, and compose its projection with the contraction morphism to obtain $f:T\to\mathbf P^1_k$. The generic conic $G_K$ is disjoint from the finitely many contraction centres. Its line bundle $L|_{G_K}$ has degree $a>0$, so

$$
\mathcal V=f_*L
$$

is a vector bundle of rank $a+1$ on $\mathbf P^1_k$. Torsion-freeness follows from the integral source and flatness of a torsion-free sheaf on a smooth curve; the rank follows from genus-zero Riemann–Roch on the generic conic.

Split this actual vector bundle over $k$ as

$$
\mathcal V\simeq\bigoplus_{j=1}^{a+1}\mathcal O_{\mathbf P^1}(b_j).
\tag{10}
$$

If $p>a+1$, some $b_j$ is positive, since otherwise $h^0(\mathcal V)\le a+1$. In this summand choose the two sections given in homogeneous base coordinates by $x_0^{b_j}$ and $x_0^{b_j-1}x_1$. Their images $s_0,s_1\in H^0(T,L)$ satisfy

$$
s_1/s_0=x_1/x_0=u.
$$

The section $s_0$ has exactly $a$ zeros, counted with multiplicity, on the generic conic. Global generation of $L$ lets one choose a further $k$-section $s_2$ which is nonzero at every geometric point in that finite zero scheme. There are only finitely many proper linear avoidance conditions, and $k$ is infinite. Therefore $v=s_2/s_0$ has pole degree exactly $a$ on $G_K$, so

$$
[k(G_K):K(v)]=a.
$$

This proves (6). If $a$ is odd, the line bundle

$$
L|_{G_K}\otimes\omega_{G_K}^{\otimes(a-1)/2}
$$

has degree one. Genus-zero Riemann–Roch gives it a section, hence a degree-one effective divisor and a $K$-point. The generic conic then splits. This proves the odd-degree criterion without assuming $\operatorname{Br}(K)=0$.

## The remaining coefficient and source condition

The map in Theorem A exists inside the actual field and has degree at most two over $k$. Theorem B gives the additional section-space realization only under its displayed ruling-degree condition. No argument here bounds $a$ by two for an arbitrary MMP ruling, or expresses the general map from Theorem A in a fixed tensor power of $L$.

Even in Theorem B, $H^0(T,L)$ is a vector space over $k=\mathbf C(t)$. Under the residue identification with the source canonical space, a chosen section can be a rational $t$-dependent linear combination of the global adjoint sections. Clearing those coefficients may require an uncontrolled twist in $t$, and hence an uncontrolled increase in the global source trace. It would be incorrect to identify the three sections in (6) with three constant-coefficient elements of the global adjoint space without this further control.

Finally, the rational degree-eight map from $X$ obtained by composing (3) need not be a finite morphism from a Calabi–Yau model. The surface construction supplies no bound for primes extracted on normalizing the chosen rational target in $F$, and no non-general-type assertion for the normal closure. A bounded map degree, the relative branch descriptions above, and a bounded global source presentation are distinct conclusions. Only the first and the stated conditional refinements are established here.
