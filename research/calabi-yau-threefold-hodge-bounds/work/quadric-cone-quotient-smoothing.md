# Every smoothing of the quadric-cone quotient

Research date: 2026-10-16. Status: complete local deformation and Milnor-fibre argument, pending separate mathematical review. Together with the [analytic contraction classification](quadric-cone-local-classification.md), it proves gain one for every smoothing of a primitive type-II contraction whose exceptional divisor is the singular degree-eight quadric cone. Thus this exceptional surface cannot produce a zero-gain transition.

## Local theorem

Let

$$
\widetilde Y=\{x^2+y^2+z^2+t^4=0\}\subset(\mathbf C^4,0),
\qquad
Y=\widetilde Y/\langle\iota\rangle,
\qquad
\iota(x,y,z,t)=(-x,-y,-z,-t).
\tag{1}
$$

Then the full analytic semiuniversal deformation base of $Y$ is smooth of dimension two. A semiuniversal family is

$$
\mathcal Y_{s,u}
=\{x^2+y^2+z^2+t^4+st^2+u=0\}/\langle\iota\rangle.
\tag{2}
$$

There is exactly one smoothing component. Every Milnor fibre $F$ of every smoothing of $Y$ satisfies

$$
\boxed{\chi(F)=-1,\qquad
b_1(F)=b_2(F)=0,\qquad b_3(F)=2,}
\tag{3}
$$

where Betti numbers have rational coefficients. In fact $\pi_1(F)\simeq\mathbf Z/2$, so the rational qualification must not be omitted.

## Extension of every infinitesimal deformation

We use the following general fact. Let $A$ be a normal isolated complex singularity of dimension at least three, Cohen–Macaulay, and let a finite group $G$ act freely outside its closed point. Suppose $B=A^G$ is also Cohen–Macaulay. Then

$$
\boxed{\operatorname{Def}(B)\simeq\operatorname{Def}^{G}(A)}
\tag{4}
$$

as deformation functors with the central germ and central group action marked. The group acts trivially on the deformation base. In particular, (4) concerns all ordinary deformations of the quotient; it is not a restriction imposed on the smoothing beforehand.

Here is the extension argument. Put

$$
U=\operatorname{Spec}B\setminus\{\mathfrak m_B\},
\qquad
V=\operatorname{Spec}A\setminus\{\mathfrak m_A\}.
$$

The finite étale map $V\to U$ is a $G$-torsor. Restrict any deformation of $B$ over a local Artinian complex algebra $R$ to a deformation $U_R$. The equivalence of étale categories across nilpotent thickenings lifts $V\to U$ uniquely to a finite étale cover $V_R\to U_R$. Full faithfulness lifts the group action and its identities as well. The precise source is [EGA IV, Theorem 18.1.2, as stated in Stacks Project, Tag 039R](https://stacks.math.columbia.edu/tag/039R).

Depth at least three gives

$$
\Gamma(V,\mathcal O_V)=A,
\qquad H^1(V,\mathcal O_V)=0.
\tag{5}
$$

Consequently

$$
A_R:=\Gamma(V_R,\mathcal O_{V_R})
\tag{6}
$$

is a flat deformation of $A$, and it is the unique extension of $V_R$ across the omitted point. This is the punctured-deformation theorem in [Artin, *Lectures on Deformations of Singularities*, Proposition 9.2, printed p. 40](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr54.pdf#page=46), with the construction proved on pp. 39–40.

For clarity, its flatness step works by induction over small extensions of $R$. For a one-dimensional square-zero kernel $I$, flatness on the puncture gives a short exact sequence with first term $I\otimes_\mathbf C\mathcal O_V$. Taking global sections remains exact by (5). The local flatness criterion then proves flatness of (6). The same construction extends morphisms and hence the deck action. It also makes $A_R$ finite over $B_R$: lift a finite set of central $B$-module generators and apply induction over the nilpotent maximal ideal of $R$.

The invariant subring is $B_R$. Indeed, invariants are exact in characteristic zero, and on the puncture their sheaf is $\mathcal O_{U_R}$. Hartogs extension on the depth-three quotient gives

$$
A_R^G
=\Gamma(U_R,\mathcal O_{U_R})=B_R.
$$

Conversely, taking invariants of an equivariant flat deformation of $A$ gives a flat deformation of $B$, since invariants are a direct summand. The action remains free on the puncture. The two constructions are inverse by uniqueness of the étale lift and of extension from the puncture. This proves (4).

For (1), the cover is a three-dimensional isolated hypersurface and hence Cohen–Macaulay. The quotient is normal and Cohen–Macaulay: the averaging projection splits the invariant ring, and the usual parameter-sequence argument for a finite invariant extension preserves the Cohen–Macaulay property. Its action is free off the origin. Thus every hypothesis of (4) holds.

## Full deformation base

Set $f=x^2+y^2+z^2+t^4$. Its Tjurina algebra is

$$
T^1_{\widetilde Y}
=\mathbf C\{x,y,z,t\}/(f,f_x,f_y,f_z,f_t)
\simeq\mathbf C\{t\}/(t^3).
$$

The equation $f$ is invariant, so $\iota$ acts on the displayed algebra by $t\mapsto-t$. Exactness of invariants gives

$$
\boxed{T^1_Y\simeq(T^1_{\widetilde Y})^G
=\langle1,t^2\rangle.}
\tag{7}
$$

The equivariant hypersurface deformation functor is unobstructed. One can check this directly, without assuming that ordinary unobstructedness automatically implies equivariant unobstructedness. In an equivariant deformation over an Artinian base, average lifts of the four central coordinate functions to obtain odd generators. They give an equivariant embedding into the power-series algebra with $G$ acting as $-1$ on all four variables. The relation ideal is principal. Averaging a generator of it gives an invariant generator, because it reduces to the nonzero invariant equation $f$. Across a small extension of the base, lift the coefficients of this even equation. The lifted hypersurface is flat and remains equivariant. Thus every equivariant infinitesimal deformation lifts.

The family in (2), before quotienting, has Kodaira–Spencer classes $t^2$ and $1$. By (4) and (7), its quotient is formally semiuniversal with smooth two-dimensional base. It is an actual analytic family, so formal versality implies analytic versality; see [Greuel, Theorem 1.16](https://arxiv.org/pdf/1903.03661#page=14). Its bijective Kodaira–Spencer map makes it semiuniversal. In particular this identifies the entire base, including every possible smoothing component.

The cover in (2) is singular exactly when

$$
u=0\quad\text{or}\quad4u=s^2.
\tag{8}
$$

Indeed its critical points have $x=y=z=0$ and either $t=0$ or $t^2=-s/2$. If $u\ne0$, the origin does not lie on the fibre, so the involution acts freely. If $4u=s^2\ne0$, its two ordinary double points are exchanged, and the quotient remains singular. If $u=0$, the origin is a fixed singular point and its quotient is singular as well. For $s\ne0$ the cover there is an ordinary double point; its quotient by $-1$ has no invariant linear coordinate and has embedding dimension at least nine, so cannot be smooth. The central point is already singular by (1).

Thus the smooth locus of the quotient family is

$$
\{(s,u):u(4u-s^2)\ne0\}.
\tag{9}
$$

It is connected in a sufficiently small complex representative. In particular there is one smoothing component, and the group acts freely on every smooth fibre.

## Milnor-fibre calculation

The covering hypersurface has Milnor number

$$
\mu(\widetilde Y)
=\dim_\mathbf C\mathbf C\{x,y,z,t\}/(2x,2y,2z,4t^3)=3.
$$

Its Milnor fibre $\widetilde F$ has the homotopy type of three three-spheres joined at a point. The hypersurface Milnor theorem and constancy over the smooth locus of the semiuniversal base are recalled in [Greuel, §2.4, p. 43](https://arxiv.org/pdf/1903.03661#page=43). Hence

$$
\chi(\widetilde F)=1-3=-2,
\qquad H^i(\widetilde F,\mathbf Q)=0\quad(i\notin\{0,3\}).
$$

Choose a group-invariant Milnor representative. For every parameter in (9), the map $\widetilde F\to F$ is a free double cover. Euler multiplicativity and rational transfer give

$$
\chi(F)=\tfrac12\chi(\widetilde F)=-1,
\qquad
H^i(F,\mathbf Q)\simeq H^i(\widetilde F,\mathbf Q)^G.
$$

Thus $b_3(F)=2$ and all other positive rational Betti numbers vanish. Since $\widetilde F$ is simply connected, it is the universal cover and $\pi_1(F)=\mathbf Z/2$. This proves (3). The argument applies to every analytic smoothing by the semiuniversality already proved; no assumption about its construction from a resolved deformation is used.

## Type-II consequence

Suppose a primitive type-II contraction has smooth Calabi–Yau source and exceptional divisor the singular quadric cone $E$. Adjunction gives $\mathcal O_E(E)=K_E=\mathcal O_Q(-2)$. The [analytic contraction classification](quadric-cone-local-classification.md) therefore identifies its contracted germ with (1). Since $b_2(E)=1$ and $b_3(E)=0$, the accepted [type-II transition formula](type-ii-smoothing-depth.md) yields, for every projective smoothing,

$$
\boxed{h^{2,1}(X_t)-h^{2,1}(X)
=\frac{b_2(E)-\chi(F)}2=1.}
\tag{10}
$$

The classification proof constructs an actual analytic square root by the Kummer sequence and proper base change, contracts its branched double cover, identifies the resulting contraction with an ordinary point blowup using formal functions, and uses the unique ordinary double point upstairs to force the quartic term. Odd analytic coordinate changes retain the deck action. Thus both the local-model identification and the all-smoothing quantifier are supplied; the argument does not rely on selecting a smoothing obtained by deforming the exceptional surface.

This conclusion removes the singular quadric-cone degree-eight case from the possible zero-gain residual. It does not settle the distinct singular degree-six or degree-seven cases.
