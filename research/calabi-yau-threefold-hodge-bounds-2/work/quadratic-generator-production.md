# A weighted inverse form and the quadratic normalization defect

Date: 2026-10-28. Starting state: `876fc24`. Status: new source deductions, pending separate mathematical review. Reducibility of an actual weighted inverse form gives a uniform Hodge bound in Picard rank one, without assuming generation in degree one. A linear presentation of the actual normalization module confines the one-generator defect to the vertex, a point, or a line; the line case gives an actual genus-one conductor curve of degree two on the ample model. These results do not remove the general quadratic defect or produce the required factorization or deformation.

## Actual source

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be its actual integral nef-big minimum positive movable-volume selector in a nonfibred smooth flop class. Throughout this note assume

$$
V=H^3\ge730,
\qquad c=c_2(X)H,
\qquad 0\le c\le2V,
\qquad |H|\text{ free}.
\tag{1}
$$

Put

$$
r=h^0(X,H)=\frac{2V+c}{12},
\qquad R=\bigoplus_{m\ge0}H^0(X,mH),
\qquad T=\mathbf C[R_1].
\tag{2}
$$

The inherited minimum-selector theorem makes the complete first morphism birational. The preceding [quadratic-generation theorem](nonstandard-selector-production.md) supplies the actual identities

$$
R=\mathbf C[R_1,R_2],
\qquad R_m=R_1R_{m-1}\quad(m\ge3),
\qquad R=T+\sum_{j=1}^g Tq_j,
\tag{3}
$$

where $q_j\in R_2$ lift a basis of $R_2/R_1^2$, and $g$ is its dimension. Four general linear parameters give a graded Artinian Gorenstein quotient $A$ with

$$
h_A=(1,a,b,a,1),
\qquad a=r-4,
\qquad b=V-2r+6=4a+22-\frac c2,
\qquad V=2a+b+2.
\tag{4}
$$

The primitive quadratic generator count of $A$ is also $g$. The source in (1) has $a\ge118$, so the dimension hypothesis $a\ge70$ of the earlier ordinary inverse-quartic lemma is automatic.

Choose minimal algebra generators of $A$ in weights one and two. Its weighted Macaulay inverse polynomial has the form

$$
F(x,z)=F_4(x)+\sum_{j=1}^{g}z_jQ_j(x)+Q_0(z),
\qquad \operatorname{wt}(x_i)=1,
\quad\operatorname{wt}(z_j)=2.
\tag{5}
$$

Here $F_4$ is an ordinary quartic, each $Q_j$ an ordinary quadratic, and $Q_0$ a quadratic in the $z$ variables. The full middle dimension is

$$
\boxed{b=\dim\left\langle
\frac{\partial^2F}{\partial x_i\partial x_k},
\frac{\partial F}{\partial z_j}
\right\rangle.}
\tag{6}
$$

There is no nonzero linear $x$-derivative annihilating $F$, since $\dim A_1=a$. Minimality of the quadratic generators in particular excludes a nonzero pure $z$-derivative annihilating $F$. We use an inverse polynomial belonging to this actual quotient, not an arbitrary polynomial with its numerical Hilbert vector.

## Reducibility gives a bounded source sector

**Theorem.** Under (1)–(6), suppose an actual weighted inverse polynomial $F$ is reducible over $\mathbf C$. Then

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)\le42,
\quad\text{or}\quad V<120^4,
\quad\text{or}\quad g\le2\text{ and }46\le c\le90.
}
\tag{7}
$$

If additionally $\rho(X)=1$, the whole stated sector is uniformly Hodge bounded. In the third alternative,

$$
\boxed{h^{2,1}(X)\le540,
\qquad h^{1,1}(X)+h^{2,1}(X)\le541.}
\tag{8}
$$

A coarse bound covering every alternative in the low-Chern sector (1) is $12\cdot120^4+1$ for the Hodge sum. No standard-generation assumption $g=0$ is used.

### A factor of weight one

Factors of a weighted homogeneous polynomial can be chosen weighted homogeneous. A weight-one factor can be made $x_1$ by a linear change of the $x$ variables. Write

$$
F=x_1\left(G_3(x)+\sum_jz_j\ell_j(x)\right).
\tag{9}
$$

Every second $x$-derivative not involving $x_1$ belongs to $x_1\langle x_1,\ldots,x_a\rangle$, an ambient space of dimension $a$. There are only $a$ second derivatives involving $x_1$, so they add at most $a$ dimensions. Finally every $z$-derivative equals $x_1\ell_j(x)$ and belongs to the same first ambient space. Equation (6) therefore gives

$$
\boxed{b\le2a.}
\tag{10}
$$

This dimension argument does not assume that the first group of actual second derivatives already spans every $x_1x_i$. It only uses their common ambient space, which also contains all the $z$-derivatives.

### Two factors of weight two

If there is no weight-one factor, reducibility gives

$$
F=(q_1(x)+\lambda_1(z))(q_2(x)+\lambda_2(z)),
\tag{11}
$$

where $q_i$ are quadratics and $\lambda_i$ are linear in $z$. Every $z$ direction annihilated by both $\lambda_i$ annihilates $F$. The chosen quadratic variables are minimal, hence

$$
\boxed{g\le2.}
\tag{12}
$$

If $q_1q_2=0$, all second $x$-derivatives span at most one $z$-linear direction, and the $z$-derivatives add at most two dimensions. Thus $b\le3$. Equation (4) would give $c\ge4V+18$, which contradicts (1). We may therefore assume $F_0=q_1q_2\ne0$.

The ordinary quartic $F_0$ is concise in all $a$ variables. Indeed, if a directional derivative annihilates $q_1q_2$, choose that direction as one coordinate. The product is independent of the coordinate, so both factors are independent of it: polynomial degree in one coordinate is additive under a nonzero product. That direction would then annihilate (11), contradicting conciseness of $F$ in the $x$ variables.

Let $b_0$ be the rank of the ordinary second catalecticant of $F_0$. Projecting the pure $x$-second derivatives to the $x$-quadratic summand gives their second derivatives of $F_0$. Their additional $z$-linear components span at most $g$ dimensions, and the $z$-derivatives add at most another $g$. Consequently

$$
\boxed{b_0\le b\le b_0+2g\le b_0+4.}
\tag{13}
$$

Since $b_0\le b\le4a+22$, the established [ordinary reducible-quartic lemma](apolar-selector-geometry.md#linear-algebra-lemma) applies to $F_0$. It gives either

$$
b_0\le3a-2,
\quad\text{hence}\quad b\le3a+2,
\tag{14}
$$

or one quadratic factor has rank four and

$$
4a-23\le b_0\le4a-5,
\quad\text{hence}\quad4a-23\le b\le4a-1.
\tag{15}
$$

### Transfer to the original minimum

Both (10) and (14) imply $V\le5a+4$. Equation (4) then gives

$$
\boxed{c=12a+48-2V\ge\frac25V+\frac{192}{5}.}
\tag{16}
$$

For $V\ge120^4$, this contradicts the inherited [minimum-selector feedback](normal-selector-feedback.md#result)

$$
c<48V^{3/4}-36
\tag{17}
$$

outside its Hodge-sum-at-most-$42$ alternative. This uses the original minimum $H$ throughout. In (15), substitution directly gives $46\le c\le90$. This proves (7).

If $\rho=1$, $H$ is ample, and (3) makes $2H$ very ample on the actual smooth source. The accepted polarized Chern inequality, with its precise hypotheses recorded in [the preceding note](nonstandard-selector-production.md#a-direct-picard-one-hodge-consequence), gives $h^{2,1}(X)\le6c$ for $c>0$, and $h^{2,1}\le1$ for $c=0$. Thus (15) proves (8), while $c\le2V$ handles the bounded-volume branch. This application to $2H$ uses a very-ample inequality which does not require minimum selection; no minimum property is assigned to $2H$.

The theorem requires the existence of one reducible presentation (5) of an actual quotient. Reducibility need not be invariant under every change of weighted generators, and no such factorization has been produced for every source. In particular, an additive form $F_4(x)+Q_0(z)$ can remain irreducible and is not covered merely by having separate summands.

## The actual normalization module has a linear presentation

Put $P=\operatorname{Sym}R_1$, an ordinary polynomial ring in $r$ variables, and keep $T=\mathbf C[R_1]$. These two rings are different: $P$ is the ambient polynomial ring, whereas $T$ is the degree-one image ring. Set

$$
Q=R/T.
\tag{18}
$$

**Theorem.** Under (1), $Q$ has a presentation by a matrix of linear forms:

$$
\boxed{P(-3)^h\longrightarrow P(-2)^g
\longrightarrow Q\longrightarrow0}
\tag{19}
$$

for some finite $h$. This is a presentation of the actual normalization module, not just of its Artinian reduction.

### The linear Koszul strand does not change on normalization

For every $p$, the preceding and middle terms of the Koszul complex defining $K_{p,1}$ agree for $T$ and $R$, since $T_0=R_0=\mathbf C$ and $T_1=R_1$. The outgoing differential for $T$ lands in $T_2\subseteq R_2$; this inclusion does not change its kernel. Hence

$$
\boxed{K_{p,1}(T)=K_{p,1}(R).}
\tag{20}
$$

Let $C=\operatorname{Proj}T\subset\mathbf P^{r-1}$. It is integral, nondegenerate, of dimension three, codimension $a=r-4$, and degree $V$. The inequalities $a\ge5$ and $V\ge a+3$ hold in (1).

[Kim–Moon–Park, *Some remarks on the $K_{p,1}$ theorem*, Theorem 1.1(3)](https://arxiv.org/pdf/2404.03293#page=1), applies to a nondegenerate irreducible projective variety without assuming projective normality or Cohen–Macaulayness. In the degree range just stated, nonzero $K_{a-1,1}(T)$ would put $C$ on a fourfold of minimal degree. Its degree is $a\ge5$, so the minimal-degree classification makes it a rational normal scroll, possibly a cone.

A general ruling $\mathbf P^3$ meets $C$ in a surface; $C$ cannot be contained in one ruling because it is nondegenerate in the full ambient space. A prime divisor $E$ on $X$ dominating a component of this intersection is therefore annihilated by all the ambient linear forms vanishing on that $\mathbf P^3$. Their space has dimension $r-4=a\ge2$. Pullback preserves their independence because the original system is complete. Thus $h^0(X,H-E)\ge2$, contradicting the inherited [minimum-selector section atomicity](../../calabi-yau-threefold-hodge-bounds/work/free-minimum-reduced-vertex-bound.md#divisor-section-exclusion). We conclude

$$
\boxed{K_{a-1,1}(R)=0.}
\tag{21}
$$

This is a statement about the linear Koszul strand. It does not assert that cubic ideal relations vanish.

### Duality removes higher module relations

The finite $P$-module $R$ is Cohen–Macaulay of codimension $a$, and its canonical module is $R$. Its minimal $P$-free resolution is consequently self-dual with terminal twist $r=a+4$. Using total internal degree for the second index,

$$
\beta^P_{1,j}(R)=\beta^P_{a-1,r-j}(R).
\tag{22}
$$

For $j=4$, the right side is $K_{a-1,1}(R)$, zero by (21). For $j\ge5$, it is $K_{a-1,5-j}(R)$. Negative Koszul weights vanish. Weight zero also vanishes: for $p>0$, the exterior differential

$$
\bigwedge^pR_1\otimes R_0
\longrightarrow\bigwedge^{p-1}R_1\otimes R_1
$$

is injective, as composition with exterior multiplication is a nonzero scalar multiple of the identity. Therefore

$$
\boxed{\beta^P_{1,j}(R)=0\qquad(j\ge4).}
\tag{23}
$$

By (3), the minimal $P$-module generators of $R$ are $1$ and the $g$ primitive quadratic elements. Thus the first free module is $P\oplus P(-2)^g$. All its relations have total degree two or three. A degree-two relation has zero component in $P(-2)^g$, since a nonzero constant component would contradict minimality of those quadratic generators. A degree-three relation has linear entries in that component. Quotienting the presentation by the image of the first summand $P\to R$, whose image is $T$, gives (19).

The distinction between a ring presentation and this module presentation is essential. Equation (23) removes total-degree-four and higher first relations among the $P$-module generators $1,q_1,\ldots,q_g$. It does not remove cubic ideal relations, nor does it say that a weighted ring presentation has no quartic equations involving products $q_iq_j$.

## A single generator has three exact support types

Retain (1) and assume $g=1$. Let

$$
f:X\longrightarrow Y=\operatorname{Proj}R,
\qquad \nu:Y\longrightarrow C=\operatorname{Proj}T,
\qquad H=f^*A,
\tag{24}
$$

be the actual ample-model contraction and the finite birational normalization of the complete first image. Here $A=\nu^*\mathcal O_C(1)$ is ample Cartier and free.

**Theorem.** Exactly one of the following types remains possible:

| Normalization defect | Actual projective geometry |
| --- | --- |
| $Q\simeq\mathbf C(-2)$ | $C$ is normal, and $\nu$ is an isomorphism. The full section ring differs from $T$ by exactly one quadratic element; $R_m=T_m$ for every $m\ne2$. |
| $Q\simeq\mathbf C[u](-2)$, $\deg u=1$ | The conductor subscheme in $C$ is one reduced point. Its inverse image on $Y$ is a scheme of length two. |
| $Q\simeq\mathbf C[u,v](-2)$, $\deg u=\deg v=1$ | The conductor subscheme in $C$ is a line. Its inverse image is a connected Gorenstein genus-one curve scheme $D\subset Y$ with $A\cdot D=2$. |

The modules in the last two rows are viewed through the relevant linear quotients of $P$. Their conductor inverse images retain all nilpotents and do not have to be smooth or reduced.

In particular,

$$
\boxed{C\text{ is normal in codimension one}.}
\tag{25}
$$

If $C$ is $S_2$, and hence if it is locally Cohen–Macaulay, it is normal and only the first row occurs. This assertion holds at arbitrary Picard rank. If $H$ is ample, for example when $\rho(X)=1$, then $Y=X$, so the point or curve scheme in the last two rows lies on the actual smooth source.

### A cyclic linearly presented quotient has linear conductor

When $g=1$, (19) says

$$
Q\simeq(P/J)(-2)
\tag{26}
$$

for an ideal $J$ generated by linear forms. To identify its projective scheme, write $R=T+Tq$ with $\deg q=2$. Since $q^2\in T_4+T_2q$, completing the square changes $q$ without changing its primitive class and gives

$$
R=T[q]=T+Tq,
\qquad q^2\in T_4.
\tag{27}
$$

Let $\mathfrak c=(T:R)$. The map $T(-2)\to R/T$, $s\mapsto sq$, has kernel $\mathfrak c(-2)$, because $R=T+Tq$. Consequently

$$
\boxed{Q\simeq(T/\mathfrak c)(-2),
\qquad T/\mathfrak c\simeq P/J.}
\tag{28}
$$

Thus the projective conductor is the actual reduced linear space $Z=\operatorname{Proj}(P/J)$, not merely a scheme with linear support. Birationality makes $\dim Q\le3$, so $Z$ is empty or has dimension at most two.

The dimension-two possibility is excluded by atomicity. If $Z=\mathbf P^2\subset C$, a prime divisor $E\subset X$ dominating this surface would be annihilated by all $r-3$ ambient linear forms vanishing on the plane, contradicting $h^0(X,H-E)\le1$. Thus $Z$ is empty, a point, or a line. If it is empty, a linear ideal with finite-length quotient must equal $P_+$, proving the first row. Since all possible nonnormal points are confined to $Z$, (25) follows. Serre's normality criterion gives the stated $S_2$ consequence.

### The inverse conductor is a finite flat double cover

There is an exact algebra decomposition

$$
\boxed{R/\mathfrak c\simeq
(T/\mathfrak c)\oplus(T/\mathfrak c)(-2).}
\tag{29}
$$

Indeed, if $u+vq\in\mathfrak c$ with $u,v\in T$, then $vq\in T$, so $v\in\mathfrak c$, and then $u\in\mathfrak c$. Multiplication is determined by the square relation in (27).

Sheafifying (29) gives the full inverse conductor scheme $D\subset Y$ and a finite flat map

$$
p:D\longrightarrow Z,
\qquad p_*\mathcal O_D\simeq
\mathcal O_Z\oplus\mathcal O_Z(-2),
\tag{30}
$$

whose algebra is locally $q^2=s$ for the restriction $s\in H^0(Z,\mathcal O_Z(4))$ of the square relation. For a point $Z$, this is a scheme of length two, either reduced or nonreduced.

For $Z=\mathbf P^1$, one has

$$
h^0(D,\mathcal O_D)=1,
\qquad \chi(D,\mathcal O_D)
=\chi(\mathbf P^1,\mathcal O)+\chi(\mathbf P^1,\mathcal O(-2))=0,
\qquad A\cdot D=2.
\tag{31}
$$

The curve is connected and has arithmetic genus one. Its monic hypersurface presentation in the total space of $\mathcal O_{\mathbf P^1}(2)$ makes it Gorenstein, with

$$
\omega_D\simeq p^*\bigl(\omega_{\mathbf P^1}\otimes\mathcal O_{\mathbf P^1}(2)\bigr)
\simeq\mathcal O_D.
\tag{32}
$$

These assertions also allow a reducible cover or a ribbon when the quartic square relation degenerates. The construction is on the conductor schemes only. The field extension $\mathbf C(Y)/\mathbf C(C)$ remains degree one; no degree-two quotient or global involution of $X$ has been produced.

## Remaining source requirement

Weighted reducibility now closes a genuine nonstandard Picard-one source sector, including its possible primitive quadratic variables. The linear module presentation separately makes the single-generator defect completely explicit: it is either one missing quadratic at the affine vertex, or is supported on a point or line with the inverse conductor described above. The first case can remain when the projective image is already normal; the latter two force failure of $S_2$.

No argument here forces the weighted inverse polynomial to factor, bounds the number $g$ in the general case, removes a vertex-supported defect, or produces a smooth source deformation into the bounded sector. The larger nondegenerate-middle additive family and the general mixed weighted inverse form remain open. The unrestricted Hodge-bound proposition is not resolved.
