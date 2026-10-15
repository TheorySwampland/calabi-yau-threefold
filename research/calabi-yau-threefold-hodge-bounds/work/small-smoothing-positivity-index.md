# Cartier index after positivity repair

Research date: 2026-10-16. Status: explicit new local construction, pending independent mathematical review. All spaces below are algebraic and the birational contractions are projective over an affine base. They are not compact projective Calabi–Yau threefolds.

The ambient birational map is the known Francia flop described in [Kawamata, *Birational geometry and derived categories*, Example 4.2, p. 300](https://intlpress.com/site/pub/files/_fulltext/journals/sdg/2017/0022/0001/SDG-2017-0022-0001-a011.pdf). The new calculation here is its two-node Calabi–Yau slice and the half-integral pullback of the repaired polarization.

## Result

Cartier extension through the original nodal smoothing, together with crepancy of a subsequent relative minimal-model operation, does **not** force the repaired class to pull back integrally to a smooth crepant model. The construction below proves this numerically on the whole relative model, using a proper curve of degree $1/2$. A half-integral divisor coefficient alone would not suffice for that conclusion.

There is an explicit fourfold flop with these properties:

* The initial total space is smooth with trivial canonical bundle.
* A regular function gives a smoothing whose central threefold has exactly two ordinary nodes and has a projective small resolution.
* A line bundle on the entire initial total space is negative on the central plane and generated on every noncentral fibre.
* Its strict transform is relatively ample as a rational divisor after the fourfold flop, but has Cartier index two.
* The new central threefold is normal, Gorenstein and canonical. On its smooth crepant resolution, the rational pullback has a half-integral exceptional coefficient and degree $1/2$ on a proper rational curve.

Thus an integral positivity argument based on relative fourfold flips needs an additional index bound or a different choice of class. The phenomenon arises after positivity repair; it does not contradict integral Cartier transport to the original nodal central fibre.

## Two quotient chambers

Give the coordinates

\[
(z_0,z_1,z_2,x,y)\in\mathbb A^5
\]

the $\mathbb G_m$ weights

\[
(1,1,1,-1,-2).
\tag{1}
\]

The positive chamber is

\[
M_+=\{z\ne0\}/\mathbb G_m
=\operatorname{Tot}_{\mathbb P^2}
\bigl(\mathcal O(-1)\oplus\mathcal O(-2)\bigr).
\tag{2}
\]

It is a smooth fourfold. If $p:M_+\to\mathbb P^2$ is the projection, the vector-bundle canonical formula gives

\[
K_{M_+}=p^*\bigl(K_{\mathbb P^2}\otimes
\det(\mathcal O(-1)\oplus\mathcal O(-2))^{-1}\bigr)
\simeq\mathcal O_{M_+}.
\tag{3}
\]

The negative chamber is the coarse quotient

\[
M_-=\{(x,y)\ne(0,0)\}/\mathbb G_m.
\tag{4}
\]

Equivalently, it is the total space of three copies of $\mathcal O(-1)$ over the weighted projective stack $\mathbb P(1,2)$, followed by passage to the coarse space. Both chambers map projectively to the affine invariant quotient $M_0=\operatorname{Spec}\mathbb C[z,x,y]^{\mathbb G_m}$. Their exceptional loci are respectively $\mathbb P^2$ and $\mathbb P(1,2)$. The maps are small, and their common open subset identifies all prime divisors.

There are two elementary charts on $M_-$:

* If $x\ne0$, the invariant coordinates are $u_i=xz_i$ and $v=y/x^2$. This chart is $\mathbb A^4$.
* If $y\ne0$, set $y=1$. The remaining ambiguity is $\mu_2$, acting by simultaneous sign change on $(z_0,z_1,z_2,x)$. The chart is $\mathbb A^4/\{\pm1\}$.

The latter has one isolated Gorenstein terminal quotient singularity: the sign action has determinant one, and its nonidentity element has age $4/2=2>1$. Thus the chamber change is a crepant fourfold flop, with a singular endpoint. The equality of canonical classes also follows directly from the zero sum of the weights in (1).

## Nodal central fibre

Use the invariant regular function

\[
t=xz_0+y(z_0^2+z_1z_2).
\tag{5}
\]

Write $Y_{+,c}=\{t=c\}\subset M_+$. The central fibre contains the zero section

\[
E=\mathbb P^2=\{x=y=0\}.
\]

The line $\ell=z_0=0$ and smooth conic $q=z_0^2+z_1z_2=0$ meet transversely at

\[
p_1=[0:1:0],\qquad p_2=[0:0:1].
\tag{6}
\]

Differentiation in the two bundle directions shows that every critical point of $t$ lies over $\ell=q=0$. The two base differentials are independent at these points, so differentiation in the base directions then forces $x=y=0$. Therefore these are the only critical points of $t$ on $M_+$, and both have critical value zero.

Near either point, trivialize the bundles and use $a=\ell$, $b=q$ as base coordinates. Equation (5) becomes

\[
xa+yb=t.
\tag{7}
\]

Thus $Y_{+,0}$ has exactly two ordinary nodes, and every $Y_{+,c}$ for $c\ne0$ is smooth. The total space is smooth. Adjunction from (3) gives trivial canonical bundles on all fibres.

Blow up the ideal of the Weil divisor $E\subset Y_{+,0}$. In (7) this is the ideal $(x,y)$ and gives the usual small resolution. The blowup is an isomorphism away from the two nodes and is projective, so

\[
X\longrightarrow Y_{+,0}
\tag{8}
\]

is a smooth projective-over-$Y_{+,0}$ small resolution. The strict transform $S$ of $E$ is $\operatorname{Bl}_{p_1,p_2}\mathbb P^2$, a degree-seven del Pezzo surface. Indeed, over $E$ the local incidence equation is $ua+vb=0$ with $[u:v]\in\mathbb P^1$, the blowup of its origin.

## The integral class and its repair

Put

\[
H=p^*\mathcal O_{\mathbb P^2}(1),\qquad L_+=-H.
\tag{9}
\]

This is an honest line bundle on the whole smooth total space. Its degree on every line in the central $E$ is $-1$. The coordinate expressions

\[
x,\quad yz_0,\quad yz_1,\quad yz_2
\tag{10}
\]

are global sections of $L_+$, since each has weight $-1$. They have no common zero on $Y_{+,c}$ for $c\ne0$: a common zero would force $x=y=0$, hence $t=0$. Thus $L_+$ is generated on every noncentral fibre. The common contraction is an isomorphism over $t\ne0$, so these fibres are affine; their line bundles are ample in the scheme-theoretic sense. This is not a compact polarization or an absolute volume assertion.

All sections of $L_+|_{Y_{+,0}}$ vanish on $E$, since their restrictions would be sections of $\mathcal O_E(-1)$. Hence $E$ is a fixed divisorial component of the nonempty central system. On the small resolution this fixed divisor is the rational surface $S$.

Let $L_-$ be the strict-transform rational divisor on $M_-$. With the negative-chamber convention, it is the weighted $\mathcal O(1)$ class. It is relatively ample over $M_0$, so the chamber change repairs the relative positivity of $L_+$. It is not Cartier at the point of the $y\ne0$ chart corresponding to the origin of $\mathbb A^4/\{\pm1\}$: its local module has the nontrivial sign character. Its square is Cartier. The next calculation proves that the Cartier index remains exactly two after restriction to the central threefold.

## Canonical central model

On the $y=1$ chart, the new central fibre $Y_{-,0}$ has equation

\[
xz_0+z_0^2+z_1z_2=0
\quad\text{in }\mathbb A^4/\{\pm1\}.
\tag{11}
\]

Replacing $x$ by $x+z_0$ identifies the index cover with the ordinary quadric node

\[
U=\{xz_0+z_1z_2=0\}\subset\mathbb A^4,
\qquad W=U/\{\pm1\}.
\tag{12}
\]

The action is free away from the vertex. On the other chamber chart, the equation is

\[
u_0+v(u_0^2+u_1u_2)=0,
\tag{13}
\]

which is smooth along the remaining exceptional curve. Away from the exceptional loci the two chambers agree, so $Y_{-,0}$ has no other singularities.

Let $Q\simeq\mathbb P^1\times\mathbb P^1$ be the projectivized smooth quadric of (12). The ring of $U$ is its section ring for $\mathcal O_Q(1,1)$. Taking invariants under sign change selects its even-degree part. Therefore $W$ is the affine cone over

\[
(Q,\mathcal O_Q(2,2)).
\]

Blowing up its vertex gives

\[
\rho:V=\operatorname{Tot}_Q\mathcal O_Q(-2,-2)\longrightarrow W.
\tag{14}
\]

Its zero section, also denoted $Q$, has normal bundle $\mathcal O_Q(-2,-2)=K_Q$. Thus $K_V\simeq\mathcal O_V$. The residue canonical form on $U$ is invariant under the sign action: both the ambient determinant and the quadratic equation are invariant. It descends to a trivial Cartier canonical class on $W$. Adjunction, or restriction to $Q$, shows that (14) has discrepancy zero. Hence $W$ is Gorenstein canonical, and (14) is a smooth crepant resolution. Applying this blowup at the single singular point produces a smooth crepant model of the whole $Y_{-,0}$.

## Half-integral pullback

Choose a general linear form $h$ in the four coordinates of $U$, so its zero divisor on $Q$ is a smooth curve of class $(1,1)$. Let $\Delta$ be the corresponding prime Weil divisor on $W$. The function $h$ changes sign, whereas $h^2$ is invariant; consequently

\[
2\Delta=\operatorname{div}_W(h^2).
\tag{15}
\]

Write $\widetilde\Delta$ for its strict transform on $V$. On the line-bundle space (14), the invariant function $h^2$ is the fibre coordinate multiplied by the square of the hyperplane section. Its divisor is therefore

\[
\operatorname{div}_V(h^2)=2\widetilde\Delta+Q.
\]

It follows that

\[
\boxed{\rho^*\Delta=\widetilde\Delta+\tfrac12Q.}
\tag{16}
\]

This proves that $\Delta$ has Cartier index exactly two: a Cartier divisor has integral valuation on the exceptional prime $Q$, whereas the valuation in (16) is $1/2$.

For compatibility with (9), take $h$ to be a general linear form in the $z_i$, which still gives a smooth hyperplane section of $Q$. The positive-chamber divisor $h(z)=0$ represents $H$. Its strict transform represents $\Delta$ on the central negative chart. Thus the repaired class $L_-=-\Delta$ satisfies

\[
\boxed{\rho^*L_-=-\widetilde\Delta-\tfrac12Q.}
\tag{17}
\]

The two formulas differ only by sign. They prove nonintegrality of the rational divisor pullback, despite the original Cartier extension and every canonical-class calculation being crepant. Tensoring by a Cartier class changes the exceptional valuation by an integer. Numerical nonintegrality requires the additional global calculation below.

## Numerical class on the relative model

First isolate a distinction. On the vertex neighborhood $V=\operatorname{Tot}_Q\mathcal O(-2,-2)$ itself, the Picard group is identified with $\operatorname{Pic}(Q)$, and

\[
[\widetilde\Delta]=(1,1),\qquad[Q]=(-2,-2).
\]

Consequently $[\rho^*\Delta]=0$ in $\operatorname{Pic}(V)\otimes\mathbb Q$. Thus the half coefficient in (16), by itself, does not show that the rational numerical class lies outside the integral lattice.

The whole $Y_{-,0}$ contains the proper exceptional curve

\[
C=\{z_0=z_1=z_2=0\}=\mathbb P(1,2).
\]

Its coarse scheme is $\mathbb P^1$. The second Veronese of its coordinate ring is $\mathbb C[x^2,y]$ with both generators of degree one. Therefore

\[
(2L_-)|_C=\mathcal O_{\mathbb P(1,2)}(2)
\cong\mathcal O_{\mathbb P^1}(1).
\tag{18}
\]

Let $\rho:\widehat Y_-\to Y_{-,0}$ now denote the smooth crepant resolution of the whole central fibre, and let $\widetilde C$ be the strict transform of $C$. The map $\widetilde C\to C$ is an isomorphism. Near the vertex, the curve is the quotient of the $x$-axis by sign change, with parameter $u=x^2$; on (14), this is the fibre parameter of the line over the corresponding point of $Q$. Thus $\widetilde C$ meets $Q$ transversely once. In particular, the exceptional divisor is numerically indivisible on the whole relative model.

Put $P=\rho^*L_-$. The divisor $2L_-$ is Cartier, so projection formula and (18) give

\[
\boxed{P\cdot\widetilde C=\tfrac12.}
\tag{19}
\]

An integral Cartier class has integral degree on every proper curve. Hence the rational Picard class of $P$ does not come from an integral Cartier class, even up to numerical equivalence. The proper curve $\widetilde C$ is not contained in the isolated vertex neighborhood $V$, so this is consistent with the vanishing of the class on that neighborhood. This distinction is essential: the obstruction uses the whole projective-over-affine relative model, not just the local quotient singularity.

## Consequence for a backward bound

The local construction explains why the smooth Wilson–Lutz correction cannot simply be applied to the original small resolution. The new fixed surface $S=\operatorname{Bl}_2\mathbb P^2$ is rational. It is not birationally ruled over a curve of positive genus, so it is not one of the divisors generating the big Wilson group in [Lutz, Definition 1.2 and the definition following Theorem 1.3](https://arxiv.org/html/2410.05949v3#S1). Indeed $N_{S/X}=K_S$ and $H^1(S,K_S)=0$, so this embedded surface persists under small smooth deformations of $X$. Its image nevertheless disappears in the nodal smoothing (5). Smoothing the nodes therefore permits a phenomenon outside the smooth-deformation reflection mechanism.

Suppose a compact realization of this local repair has a generic ample cube $d$ and produces a globally nef rational pullback $P$ of the same cube. If the only index obstruction is the index-two behavior above, then $2P$ is an integral nef class and

\[
(2P)^3=8d.
\tag{20}
\]

Thus this particular obstruction can be paid for by a factor eight in volume. The local model does not supply the compact realization or prove that there are no other global index obstructions. It also does not show that $\mu_{\mathrm{mov}}$ increases: another integral class may have the original or a smaller volume.

No unbounded-index claim follows. In the displayed smooth fourfold model, the positive normal degrees sum to three, and the weights $(1,1,1,-1,-2)$ give precisely index two. Singular intermediate models in longer relative minimal-model programs may behave differently; that issue remains unproved here.
