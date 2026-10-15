# Quadric-cone contraction germ

Research date: 2026-10-16. Status: a complete analytic argument, pending review. This note proves the local classification. The companion [quotient-smoothing argument](quadric-cone-quotient-smoothing.md) proves that all deformations lift and that every smoothing has type-II gain one.

## Statement

Let $f:X\to Y$ be a proper birational contraction of complex analytic threefolds, with $X$ smooth and $Y$ normal, whose exceptional locus is one reduced Cartier divisor $E$ contracted to $y$, and which is an isomorphism away from $E$. Suppose

$$
E\simeq Q\subset\mathbf P^3,
\qquad
Q=\{x_1^2+x_2^2+x_3^2=0\},
\qquad
\mathcal O_E(E)\simeq\mathcal O_Q(-2).
$$

Then, as a complex analytic germ,

$$
(Y,y)\simeq
\left(\{x_1^2+x_2^2+x_3^2+t^4=0\},0\right)/\langle\sigma\rangle,
\qquad
\sigma(x_1,x_2,x_3,t)=(-x_1,-x_2,-x_3,-t).
\tag{1}
$$

The contraction is the quotient by $\sigma$ of the ordinary blowup of the hypersurface at its origin. In particular, the classification applies to the primitive crepant contraction of a singular degree-eight quadric divisor in a smooth Calabi–Yau threefold. No global Calabi–Yau hypothesis beyond the stated local normal bundle is needed below.

## Analytic square root

Work over sufficiently small neighborhoods $B$ of $y$, and put $U=f^{-1}(B)$. In the analytic topology the Kummer sequence

$$
1\longrightarrow\mu_2\longrightarrow\mathcal O_U^*
\xrightarrow{(\cdot)^2}\mathcal O_U^*\longrightarrow1
$$

is exact: a nowhere-zero holomorphic function has a local holomorphic square root. The obstruction to taking a square root of $\mathcal O_U(E)$ is therefore a class

$$
\delta(\mathcal O_U(E))\in H^2(U,\mu_2).
$$

Its restriction to $E$ vanishes because $\mathcal O_E(E)=\mathcal O_Q(-2)$ has square root $\mathcal O_Q(-1)$. Proper base change for topological sheaves gives

$$
\varinjlim_{B\ni y}H^2(f^{-1}(B),\mu_2)
\simeq H^2(E,\mu_2).
\tag{2}
$$

Here one may use [Stacks, Lemma 20.18.1, Tag 09V5](https://stacks.math.columbia.edu/tag/09V5), applied to the constant $\mathbf Z/2$ sheaf. Consequently, after shrinking $B$, the obstruction vanishes and there is an actual holomorphic line bundle $M$ with an actual isomorphism

$$
M^{\otimes2}\simeq\mathcal O_U(E).
\tag{3}
$$

Its restriction is $M|_E\simeq\mathcal O_Q(-1)$. For uniqueness of this restriction it is enough that $\operatorname{Pic}(Q)$ has no $2$-torsion: pullback to the minimal resolution $\mathbb F_2\to Q$ is injective, and $\operatorname{Pic}(\mathbb F_2)$ is free abelian.

This proves convergence of the root directly; there is no passage from a formal line bundle to an analytic one.

## Branched cover

Use (3) and the section cutting out $E$ to form

$$
p:V=\operatorname{Spec}_U(\mathcal O_U\oplus M^{-1})\longrightarrow U.
$$

Let $D=(p^{-1}E)_{\mathrm{red}}$. The cover has deck involution $\sigma$, and

$$
D\simeq E,\qquad p^*E=2D,\qquad
\mathcal O_D(D)=\mathcal O_Q(-1).
\tag{4}
$$

The divisor $D$ is Cartier: locally its equation is the root coordinate $s$, with $s^2=e$ for a local equation $e$ of $E$. The deck involution fixes $D$ pointwise and acts by $-1$ on its normal and conormal line bundles.

The space $V$ is smooth except at the point over the vertex of $Q$. At that point the surface $E$ has an $A_1$ hypersurface singularity inside the smooth threefold $U$. The holomorphic Morse lemma makes its equation $a^2+b^2+c^2=0$, so $V$ is locally

$$
s^2=a^2+b^2+c^2.
\tag{5}
$$

Thus $V$ is normal and has exactly one ordinary double point.

Take the Stein factorization of $f\circ p$:

$$
V\xrightarrow{h}W\xrightarrow{q}B.
$$

The space $W$ is normal, $q$ is finite of degree two, and $h$ contracts exactly $D$ to a single point $w$. Outside $w$, the map $q$ is the unramified double cover inherited from $p$, and $h$ is an isomorphism. The involution descends to $W$, and $W/\langle\sigma\rangle=B$ because

$$
((f\circ p)_*\mathcal O_V)^{\sigma}
=f_*\mathcal O_U=\mathcal O_B.
$$

## Contraction ring

Set $A=\mathcal O_{W,w}$, $\mathfrak m=\mathfrak m_{W,w}$ and $J=\mathcal O_V(-D)$. Along $D$,

$$
J^n/J^{n+1}\simeq\mathcal O_Q(n)
\quad(n\ge0),
\qquad
H^1(Q,\mathcal O_Q(n))=0.
\tag{6}
$$

The vanishing follows from the degree-two hypersurface sequence in $\mathbf P^3$. The two ideals $J$ and $\mathfrak m\mathcal O_V$ define the same underlying fiber. As $D$ is compact and the ideals are coherent, for some $N$ near $D$ one has

$$
J^N\subseteq\mathfrak m\mathcal O_V\subseteq J.
\tag{7}
$$

Their powers therefore give cofinal systems of thickenings. The analytic theorem on formal functions gives

$$
\widehat A\simeq\varprojlim_n H^0(V,\mathcal O_V/J^n).
\tag{8}
$$

The primary analytic source is [Grauert, *Ein Theorem der analytischen Garbentheorie und die Modulräume komplexer Strukturen*, §6, Hauptsatz II and II a, printed p. 59](https://www.numdam.org/item/PMIHES_1960__5__5_0.pdf#page=58). The same comparison theorem applied to $J^2$, using its filtration by $\mathcal O_Q(n+2)$, shows

$$
R^1h_*J^2=0
\tag{9}
$$

near $w$.

Let $F^n\widehat A$ be the kernel of restriction to $\mathcal O_V/J^n$. The exact sequences of thickenings and (6) make all transition maps on global sections surjective and identify

$$
\operatorname{gr}_F\widehat A
\simeq\bigoplus_{n\ge0}H^0(Q,\mathcal O_Q(n))
\simeq\mathbf C[X_1,X_2,X_3,T]/(X_1^2+X_2^2+X_3^2).
\tag{10}
$$

For clarity, (10) also identifies the filtration with the maximal-ideal filtration. Choose four elements lifting a basis of $F^1/F^2$. Since the graded ring in (10) is generated in degree one, every element of $F^n$ can be successively approximated by homogeneous polynomials in these four lifts of degrees $n,n+1,\ldots$. Completeness in (8) turns the resulting series into an element of $\widehat A$. It has no monomial of degree below $n$, so it lies in the $n$th power of the ideal generated by the four lifts. The reverse inclusion follows from multiplicativity of $F$. Hence

$$
F^n\widehat A=\widehat{\mathfrak m}^{\,n}.
\tag{11}
$$

In particular, $A$ has embedding dimension four and its tangent cone is the rank-three quadric in (10). A minimal analytic embedding places $(W,w)$ in $(\mathbf C^4,0)$; its prime ideal has height one, hence is principal. Thus

$$
A\simeq\mathbf C\{x_1,x_2,x_3,t\}/(F),
\qquad
F_2=x_1^2+x_2^2+x_3^2.
\tag{12}
$$

Only the embedding dimension and initial equation have been transferred from the completion. The defining equation $F$ in (12) is convergent because it comes from the analytic germ $W$ itself.

## Ordinary blowup

The sequence $0\to J\to\mathcal O_V\to\mathcal O_D\to0$ gives $h_*J=\mathfrak m$. By (9), the sequence $0\to J^2\to J\to\mathcal O_Q(1)\to0$ lifts a basis of $H^0(Q,\mathcal O_Q(1))$ to four elements of $\mathfrak m$. These sections generate $J$ along $D$ by Nakayama's lemma, and hence throughout a smaller neighborhood of $D$. Thus

$$
\mathfrak m\mathcal O_V=J.
\tag{13}
$$

The universal property of the blowup gives a proper map

$$
V\longrightarrow\operatorname{Bl}_{w}W.
\tag{14}
$$

Its restriction to $D$ is the quadric embedding defined by $\mathcal O_Q(1)$, which identifies $D$ with $\operatorname{Proj}\operatorname{gr}_{\mathfrak m}A$. Away from $D$ it is an isomorphism. Therefore (14) is proper with finite fibers, hence finite and birational.

The target of (14) is normal. Indeed the convergent holomorphic splitting lemma applied to (12) puts its equation into the form

$$
x_1^2+x_2^2+x_3^2+g(t)=0,
\qquad \operatorname{ord}_0g\ge3.
\tag{15}
$$

The function $g$ is nonzero because $W$ is smooth away from $w$. The blowup is smooth along the smooth part of its exceptional quadric. Its only remaining chart to inspect, around the vertex, has equation

$$
u_1^2+u_2^2+u_3^2+g(t)/t^2=0.
\tag{16}
$$

For $g=t^k$ times a unit, (16) is smooth if $k=3$ and has an isolated hypersurface singularity if $k\ge4$. It is normal in either case. A finite birational map to a normal analytic space is an isomorphism, so

$$
V\simeq\operatorname{Bl}_w W.
\tag{17}
$$

Its point over the vertex is the ordinary double point (5). The Hessian of (16) has rank four exactly when $k-2=2$. Consequently

$$
\operatorname{ord}_0g=4.
\tag{18}
$$

## Deck action and convergent normal form

Since the deck involution fixes $D$ pointwise and negates $J/J^2$, its action on the degree-one piece of (10), and hence on $\mathfrak m/\mathfrak m^2$, is $-\mathrm{Id}$. Choose analytic generators of $\mathfrak m$ and replace each by its anti-invariant part $(a-\sigma a)/2$. They remain a minimal generating set and give an analytic embedding for which the ambient action is

$$
(x_1,x_2,x_3,t)\longmapsto(-x_1,-x_2,-x_3,-t).
\tag{19}
$$

The defining ideal is invariant. Its generator can also be chosen invariant: if $\sigma F=vF$, comparison of quadratic terms gives $v(0)=1$, so $(F+\sigma F)/2$ is an invariant unit multiple of $F$. Hence $F$ is an even analytic function under simultaneous sign change.

The splitting in (15) can be performed equivariantly. Write $x=(x_1,x_2,x_3)$. The analytic implicit function theorem gives the unique critical point $x=a(t)$ satisfying $\partial_xF(a(t),t)=0$; invariance gives $a(-t)=-a(t)$. Translate by this odd function. Taylor's formula then writes

$$
F=g(t)+x^{\mathsf T}A(x,t)x,
$$

where $A$ is a symmetric analytic matrix, $A(0)=I$, and $A(-x,-t)=A(x,t)$. Its analytic matrix square root is also even. The analytic coordinate change $x\mapsto A(x,t)^{1/2}x$ is odd and transforms the equation to (15), with $g(-t)=g(t)$.

By (18), $g(t)=t^4b(t^2)$ with $b(0)\ne0$. Choosing a local holomorphic fourth root of $b$ and replacing $t$ by $t\,b(t^2)^{1/4}$ is another odd analytic coordinate change. It gives

$$
(W,w,\sigma)\simeq
\left(\{x_1^2+x_2^2+x_3^2+t^4=0\},0,-\mathrm{Id}\right).
$$

Taking the quotient proves (1). All coordinate changes used in the final normalization are convergent and commute with the involution.
