# Canonical charge in a proposed CY transition

Date: 2026-11-01. Ninth-batch continuation. Status: new deductions, pending separate mathematical review. The unrestricted Hodge bound remains unresolved.

The repaired adjoint pair cannot become a polarized CY by smoothing a reduced integral image, even if the image is nonnormal and its canonical divisor is not $\mathbf Q$-Cartier. Its positive canonical intersection appears with the wrong sign in the quadratic Hilbert coefficient, and a conductor surface makes that coefficient more negative. A reducible cap can cancel it. The standard normal-cone cap, however, restores the entire original Hilbert polynomial; moreover, every smooth CY smoothing of that actual capped scheme is a deformation of the original source. A Gorenstein canonical ribbon has a different obstruction: its two global functions cannot specialize from a connected smoothing.

## The actual repaired polynomial

Retain the [repaired smooth pair](low-canonical-adjoint-descent.md), with $T$ birational to a strict smooth projective CY threefold $X$, $V=H^3$, and integral nef-big divisors $A,L=K_T+A$. The known intersection data are

$$
A^3=V-12,\quad K_TA^2=4,\quad K_T^2A=-1,\quad K_T^3=0,
\qquad L^3=V-3,\quad K_TL^2=2.
\tag{1}
$$

Write $c=c_2(X)H$. The earlier calculation gives $(K_T^2+c_2(T))A=c$ and $\chi(\mathcal O_T)=0$. Riemann–Roch therefore gives the exact Euler polynomial

$$
\boxed{\chi(T,mA)=\frac{V-12}{6}m^3-m^2+\frac c{12}m.}
\tag{2}
$$

This is an Euler-characteristic identity for every integer $m$; no nonadjoint vanishing for all $m$ is being assumed. Its deficit from the source polynomial is

$$
\chi(X,mH)-\chi(T,mA)=2m^3+m^2.
\tag{3}
$$

The sign differs from the earlier adjoint-section deficit $2m^3-m^2$. In particular, using the adjoint polynomial as though it were the Hilbert polynomial of the same Cartier polarization would conceal the obstruction below.

## A reduced integral image cannot cancel positive charge

Let $Z$ be a reduced integral projective threefold with ample Cartier divisor $B$. Let $\nu:N\to Z$ be its finite normalization, and let $\pi:T'\to N$ be a smooth projective resolution. Put

$$
P=(\nu\pi)^*B,\qquad Q=\nu_*\mathcal O_N/\mathcal O_Z.
$$

The pullback $P$ is nef-big. Let $[Q]_2$ be the effective two-dimensional cycle of $Q$, with its generic module lengths, and set

$$
d=B^2[Q]_2\ge0.
$$

If $Q$ has dimension at most one, set $d=0$.

**Proposition.** The quadratic coefficient is

$$
\boxed{[m^2]\,\chi(Z,mB)=-\frac{K_{T'}P^2}{4}-\frac d2.}
\tag{4}
$$

Consequently, in any projective flat polarized family having special fibre $(Z,B)$ and smooth general fibre $(G,B_G)$,

$$
\boxed{K_GB_G^2=K_{T'}P^2+2d.}
\tag{5}
$$

**Proof.** Normality makes $\pi_*\mathcal O_{T'}=\mathcal O_N$. The sheaves $R^i\pi_*\mathcal O_{T'}$, $i>0$, are supported in dimension at most one, because a proper birational map onto a normal variety is an isomorphism over its codimension-one generic points. Their Euler polynomials therefore affect neither the cubic nor the quadratic coefficient. Projection formula and Riemann–Roch on $T'$ give the quadratic coefficient $-K_{T'}P^2/4$ for $\chi(N,m\nu^*B)$. The normalization exact sequence subtracts $\chi(Z,Q\otimes B^m)$, whose quadratic coefficient is $d/2$. This proves (4). Constancy of the Hilbert polynomial in a flat polarized family and smooth Riemann–Roch give (5). $\square$

Neither Cohen–Macaulayness nor a $\mathbf Q$-Gorenstein assumption on $Z$ is needed. The existence of the morphism and equality of the actual pulled-back polarization with $P$ are essential. A rational map with unresolved base conditions does not meet this hypothesis.

Applied to any image whose polarization pulls back to $A$, the right side of (5) is at least four; for $L$, it is at least two. More generally, (1) gives

$$
K_T(\alpha A+\beta L)^2
=4\alpha^2+6\alpha\beta+2\beta^2
=2(2\alpha+\beta)(\alpha+\beta)>0
\tag{6}
$$

for nonnegative integers $\alpha,\beta$, not both zero. Thus no such reduced integral polarized image can smooth to a CY while retaining any of these polarizations. Contracting further divisors of zero polarization, followed by finite nonnormal pinching, does not evade the formula.

In particular, on the actual [crepant adjoint target](repaired-adjoint-contraction.md), $D=K_T+2A=L+A$ descends to an ample Cartier divisor and

$$
K_TD^2=12.
\tag{7}
$$

There is no polarized smoothing of that target to a smooth CY, including a smoothing that is not $\mathbf Q$-Gorenstein. For a $\mathbf Q$-Gorenstein deformation this also follows directly from constancy of $K D^2$. Since this target has canonical rational singularities and $H^2(\mathcal O)=0$, the ample $D$ itself extends locally in a projective deformation; dropping a prescribed extension of $A$ does not remove this simpler obstruction.

## What a reducible cap must supply

The preceding proposition is for an integral special fibre. For a simple normal crossing union $Z=\bigcup_i T_i$ of smooth threefolds, let $P_i$ be the restrictions of a polarization and let $D_{ij}=T_i\cap T_j$ denote its double surfaces. Triple and higher intersections have dimension at most one. Inclusion–exclusion and Riemann–Roch give

$$
[m^2]\chi(Z,mB)
=-\frac14\sum_i K_{T_i}P_i^2
-\frac12\sum_{i<j}(B|_{D_{ij}})^2.
$$

Thus a polarized CY smoothing requires

$$
\boxed{\sum_i K_{T_i}P_i^2
+2\sum_{i<j}(B|_{D_{ij}})^2=0.}
\tag{8}
$$

A component birational to a CY contributes a nonnegative canonical intersection. A nontrivial connected union made entirely from such components cannot satisfy (8) for an ample polarization. A cap with negative canonical intersection can satisfy it; one must count that cap's cubic contribution as well.

There is an actual such cap in the present geometry. Before the rational reflection repair, put

$$
W=\operatorname{Bl}_C X,\qquad E=\mathbf P_C(N_{C/X}),\qquad
P_w=\pi^*H-wE.
$$

Use the projective bundle convention for which the hyperplane class below restricts to $\zeta=\mathcal O_E(1)=-E|_E$. Here $C$ is elliptic, $HC=1$, and $\deg N_{C/X}=0$. The deformation to the normal cone has reduced central fibre

$$
Z_0=W\cup_E U,\qquad U=\mathbf P_C(\mathcal O_C\oplus N_{C/X}).
\tag{9}
$$

The compatible line bundle on the cap is

$$
B_w=w\xi+p^*(H|_C),\qquad \xi|_E=\zeta.
$$

These are actual restrictions of a line bundle on the normal-cone deformation. They need not be ample for the small values of $w$ used here; flatness still makes their Euler polynomials constant. Projective-bundle intersection theory gives

$$
\boxed{B_w^3=3w^2,\qquad
K_UB_w^2=-6w,\qquad (B_w|_E)^2=2w.}
\tag{10}
$$

Indeed $\xi^3=0$, $\xi^2p^*(H|_C)=1$, and $K_U\equiv-3\xi$. On $W$ one has $P_w^3=V-3w^2$ and $K_WP_w^2=2w$, so (8) reads $2w-6w+2(2w)=0$.

The complete polynomial cancellation is equally explicit. The rank of the relevant symmetric power of the rank-three bundle on $C$ is $\binom{mw+2}{2}$; its untwisted degree is zero. Elliptic Riemann–Roch yields, for $m\ge0$,

$$
\begin{aligned}
\chi(U,mB_w)&=m\binom{mw+2}{2}
=\frac{w^2}{2}m^3+\frac{3w}{2}m^2+m,\\
\chi(E,mB_w|_E)&=m(mw+1).
\end{aligned}
$$

Hence

$$
\boxed{\chi(U,mB_w)-\chi(E,mB_w|_E)
=\frac{w^2}{2}m^3+\frac w2m^2.}
\tag{11}
$$

For $w=1$, the cap restores cube three. For $w=2$, it restores cube twelve and the exact polynomial $2m^3+m^2$ in (3). The smaller cube on the blowup component is therefore not the cube of the smoothed CY. Equation (9) is an actual gluing for $W$; equality of the repaired $T$ polynomial with that of $(W,P_2)$ does not by itself construct a gluing of $T$ to this cap.

## Every CY smoothing of the standard cap retains the source deformation type

The standard cap has a stronger limitation than its polynomial. This statement needs only a smooth projective strict CY source $X$ and a smooth centre $C$; it does not need the special degree-zero elliptic normal bundle.

**Theorem.** Let $Z_0$ be the actual normal-cone union (9). Every projective one-parameter smoothing of $Z_0$ whose general fibre is a smooth connected CY is, after restricting the parameter germ, a smooth deformation of $X$ on the general fibre. In particular its Hodge numbers equal those of $X$.

**Proof.** The two components have a compatible contraction

$$
f:Z_0\longrightarrow X:
\quad W\longrightarrow X,\qquad
U\longrightarrow C\hookrightarrow X.
$$

Apply derived pushforward to

$$
0\to\mathcal O_{Z_0}\to\mathcal O_W\oplus\mathcal O_U
\to\mathcal O_E\to0.
$$

The ordinary smooth blowup has $R\pi_*\mathcal O_W=\mathcal O_X$, and both projective bundles over $C$ have derived structure-sheaf pushforward $\mathcal O_C$. The map from the cap's copy of $\mathcal O_C$ to the double locus's copy is the identity. Therefore

$$
\boxed{Rf_*\mathcal O_{Z_0}=\mathcal O_X.}
\tag{12}
$$

In particular $H^2(Z_0,\mathcal O_{Z_0})=0$. Choose an ample line bundle $H_0$ on $X$, independently of the original possibly nef $H$, and set $F=f^*H_0$. In any given projective smoothing over a pointed smooth curve, $F$ extends after passing to the local formal or analytic parameter germ: each successive line-bundle obstruction lies in $H^2(\mathcal O_{Z_0})$, and in the complete algebraic setting formal existence algebraizes the compatible line bundles.

By (12), projection formula, and Serre vanishing,

$$
H^{>0}(Z_0,mF)=0\quad(m\gg0),\qquad
R(Z_0,F)=R(X,H_0).
$$

A sufficiently high power of $F$ is generated on $Z_0$. Cohomology and base change lift its sections, and Nakayama's lemma gives generation on a neighborhood of the special fibre. Thus the extended $F$ is relatively semiample. Its full relative section ring has locally free graded pieces in high degree and commutes with special-fibre base change. Its relative Proj is consequently a flat projective family $\mathcal X$ with special fibre

$$
\operatorname{Proj}R(Z_0,F)=X.
$$

The flatness assertion is the graded-flatness criterion in [Stacks Project, Lemma 31.31.6](https://stacks.math.columbia.edu/tag/0D4C). Since $X$ is smooth and the family is proper, $\mathcal X$ is smooth over a sufficiently small parameter germ. Its nearby fibres are strict CY: smooth proper deformation preserves $H^1(\mathcal O)=H^2(\mathcal O)=0$ and the zero integral first Chern class of the canonical line bundle, so the exponential sequence makes that line bundle trivial.

On a smooth general fibre $G$ of the original smoothing, $F_G$ is semiample with $F_G^3=H_0^3>0$. The morphism given by its full section ring is a birational morphism

$$
G\longrightarrow\mathcal X_t.
$$

Here the full ring includes the Stein factor, so the big semiample morphism has connected fibres and degree one. A birational morphism between smooth projective CY threefolds is an isomorphism: its effective relative canonical divisor must vanish, and a nontrivial birational morphism to a smooth target cannot have only a small exceptional locus. Thus $G\simeq\mathcal X_t$, proving the theorem. $\square$

This is a theorem about the actual standard cap. It does not classify arbitrary caps, modifications of their gluing, or nonnormal central schemes. It shows that varying the smoothing of (9), rather than the source of that gluing, cannot change the CY Hodge data.

## A canonical ribbon has the wrong number of global functions

There is a separate possible escape from (4): a generically nonreduced central fibre. The first natural candidate also fails, for a reason not visible in its Hilbert polynomial.

Suppose $Z$ is a Gorenstein ribbon on the actual smooth $T$, with $\omega_Z\simeq\mathcal O_Z$. If $I$ is its invertible square-zero ideal, ribbon adjunction gives

$$
\omega_Z|_T\simeq\omega_T\otimes I^{-1},\qquad I\simeq\omega_T.
$$

Thus

$$
0\longrightarrow\omega_T\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_T\longrightarrow0.
\tag{13}
$$

Birational invariance and Serre duality give $h^0(\omega_T)=1$ and $H^1(\omega_T)=H^2(\omega_T)=0$. The constant section on $T$ lifts to the constant on $Z$, so (13) gives

$$
\boxed{h^0(Z,\mathcal O_Z)=2,\qquad H^1(Z,\mathcal O_Z)=0.}
\tag{14}
$$

In a proper flat deformation, vanishing of $H^1$ forces $H^0$ to commute with base change and have locally constant dimension. Such a $Z$ cannot smooth to a connected smooth projective variety, whose global-function dimension is one.

The doubled Euler polynomial nevertheless has precisely the CY shape:

$$
\chi(Z,mA)
=\chi(T,mA)+\chi(T,K_T+mA)
=\frac{A^3}{3}m^3+\frac{(K_T^2+c_2(T))A}{6}m.
\tag{15}
$$

The quadratic coefficient cancels. This example demonstrates why the reduced-image obstruction cannot simply be asserted for all nonreduced schemes, and why matching a CY-shaped Hilbert polynomial does not establish smoothability.

There is no higher primitive curvilinear replacement on this particular $T$. For a primitive multiplicity-$n$ thickening, the conormal is a line bundle $Q$, and its last nilpotent layer is $Q^{n-1}$. Finite duality for a Gorenstein thickening with trivial dualizing line bundle identifies that layer with $\omega_T$, so

$$
Q^{n-1}\simeq\omega_T.
\tag{16}
$$

But $K_T$ is primitive as an integral divisor class: on a general ruling fibre of the last ordinary curve blowup in the actual tower, $K_T$ has degree $-1$. This also applies to the original elliptic blowup when the reflection sequence is empty. Equation (16) therefore forces $n-1=1$. The only nontrivial primitive curvilinear CY thickening is the already excluded ribbon.

More generally, let $Z$ be a Gorenstein thickening of generic multiplicity greater than one, with smooth reduced support $T$ and $\omega_Z\simeq\mathcal O_Z$. Finite duality identifies $\operatorname{Ann}(I_{T/Z})$ with $\omega_T$. Its nonzero canonical section gives a nonzero nilpotent global function, so $h^0(\mathcal O_Z)\ge2$. For any proper flat degeneration with connected smooth generic fibre, the two cohomology-and-base-change exact sequences over a discrete valuation ring imply

$$
h^0(\mathcal O_Z)-1\le h^1(\mathcal O_Z).
\tag{17}
$$

Indeed the left side counts the torsion generators in the first cohomology module of the total family, and its reduction injects into the special fibre's $H^1$. Any remaining Gorenstein thickening must therefore be genuinely noncurvilinear and carry nonzero intermediate cohomology. The canonical charge alone does not rule out such a scheme.

## Remaining transition gate

The charge-four pair now has three distinct transition obstructions. Its reduced integral images cannot have CY smoothings with the stated actual polarizations; its standard normal-cone cap only produces deformations of the original CY; and its canonical ribbon cannot have a connected smoothing. None of these statements excludes a different reducible cap, a more complicated nonreduced central fibre with nonzero intermediate cohomology, or an operation that genuinely changes the source divisor trace before taking a degeneration. Producing and controlling such an operation remains necessary for this route to yield a new CY field or a uniform Hodge comparison.
