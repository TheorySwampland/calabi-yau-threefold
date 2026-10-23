# Generic moduli and the primary negative obstruction

Date: 2026-10-23. Status: new geometric refinement of the primary obstruction, pending separate mathematical review. Constancy of negative tangent cohomology in the polarized deformation family kills mixed primary brackets with weight zero. The section-ring action then places negative primary obstructions in explicit annihilator subspaces. Together with Picard marking, this improves the finite integration budget, including a complete quadratic criterion in pure weight minus two. It does not remove the higher weight-minus-one obstruction maps.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and $H$ a very ample line bundle. Set

$$
R_k=H^0(X,kH),\qquad B_k=H^1(X,\Omega_X^1(kH)),
\qquad V_i=H^1(X,T_X(-iH)),\quad v_i=\dim V_i.
\tag{1}
$$

Suppose $(X,H)$ is a point of its smooth locally complete polarized deformation family at which the cohomology of the weight-minus-one and weight-minus-two Atiyah bundles commutes with first-order base change. A precise sufficient condition is local constancy of all their cohomology dimensions; it holds on a dense open subset of every such family, as explained below.

Define the Picard-marked quotients from [picard-marked-negative-obstruction.md](picard-marked-negative-obstruction.md) by

$$
Q_k=B_k/(R_kB_0),\qquad q_k=\dim Q_k.
\tag{2}
$$

Here and below products denote the image of the cohomology multiplication map; projective normality is not assumed. Put

$$
\begin{aligned}
C_2&=B_2/(R_1B_1+R_2B_0),&\quad c_2'&=\dim C_2,\\
C_4&=B_4/(R_2B_2+R_4B_0),&\quad c_4'&=\dim C_4.
\end{aligned}
\tag{3}
$$

Then either of the inequalities

$$
\boxed{v_1+v_2>c_2'+q_3+q_4
\quad\text{or}\quad v_2>c_4'}
\tag{4}
$$

produces a normal canonical Gorenstein Fano fourfold containing $X$ as an ample anticanonical Cartier divisor, with normal bundle $H$ or $2H$. Replacing $v_1+v_2$ by $v_1$ in the first inequality produces normal bundle $H$. The second inequality produces normal bundle $2H$.

In particular, if $C_4=0$, every nonzero class in $V_2$ integrates to such a normal-$2H$ extension. This is a weaker vanishing hypothesis than $B_4=0$ or even $Q_4=0$. If $C_2=0$, the primary obstruction of every $V_1$ direction vanishes, but its cubic and quartic obstructions still require control.

These statements use a geometric cohomology condition on the ordinary polarized family. Ordinary Calabi–Yau unobstructedness by itself is not substituted for that condition.

## Cohomology at a general polarized point

Write

$$
\pi:U=\operatorname{Tot}(H^{-1})\setminus X\longrightarrow X,
\qquad (\pi_*\mathcal O_U)_j=\mathcal O_X(jH),
$$

and let $E_H$ be the Atiyah bundle

$$
0\longrightarrow\mathcal O_X\longrightarrow E_H
\longrightarrow T_X\longrightarrow0.
\tag{5}
$$

The fiber-scaling grading identifies $(\pi_*T_U)_j=E_H(jH)$. Scalar intermediate cohomology vanishes in every twist, so

$$
H^1(U,T_U)_{-i}=H^1(X,E_H(-iH))\simeq V_i.
\tag{6}
$$

Also $H^1(U,T_U)_0\simeq H^1(X,T_X)$. The latter is the tangent space of polarized deformations: $H^2(X,\mathcal O_X)=0$ removes the line-bundle lifting obstruction, and $H^1(X,\mathcal O_X)=0$ removes its ambiguity. The ordinary Calabi–Yau deformation base is smooth by BTT. Work locally on a smooth locally complete polarized family $p:(\mathcal X,\mathcal H)\to T$.

The relative Atiyah bundles

$$
\mathcal E_i=E_{\mathcal H/T}\otimes\mathcal H^{-i},
\qquad i=1,2,
$$

are vector bundles on the proper smooth family. Their derived direct images are perfect and commute with derived base change; see [Stacks, Lemma 36.30.1](https://stacks.math.columbia.edu/tag/0A1H). Locally they are represented by bounded complexes of finite free modules. On the open set where the ranks of all differentials are constant, their kernels, images and cohomology are vector bundles, and formation of the cohomology commutes with arbitrary base change. Such an open set is dense on each irreducible base component. Equivalently, one may use a neighborhood where all the relevant fiber cohomology dimensions are constant.

Thus, at a point in this open set, every $\xi\in V_i$ extends to a relative cohomology class after any first-order base change $\operatorname{Spec}\mathbf C[t]/(t^2)\to T$. Taking the finite intersection for $i=1,2$ gives the hypothesis of the result. The same statement holds for any prescribed finite set of negative weights.

This passage keeps $H$ very ample and preserves Hodge numbers after shrinking. No claim that the actual minimum-volume property automatically persists is needed for (4), which has no minimum-volume hypothesis.

There is nevertheless a precise interface with the new [ambient negative-tangent vanishing](ambient-negative-tangent-annihilator.md). The property that no prime divisor has $H^2$-degree one is open in the polarized family. A degree-one integral surface in the very ample embedding is a linear plane, and the locus of fibers containing such a plane is closed by the proper relative Hilbert scheme of planes. Thus the prime-degree condition supplied by an actual very ample minimum selector persists on an open neighborhood, without asserting persistence of the whole minimum property. The numbers $H^3$ and $c_2(X)H$ are constant there. Consequently the established vanishing of $V_i$ for $i\ge3$ when $c_2(X)H<2H^3$, and also of $V_2$ when $c_2(X)H<H^3$, remains available at the general cohomology point in that neighborhood.

## Vanishing of the mixed primary bracket

Let $V_0=H^1(U,T_U)_0$, take $\eta\in V_0$ and $\xi\in V_i$, and represent $\eta$ by a first-order polarized deformation. The preceding base-change statement lifts $\xi$ to a relative class in $H^1(E_{\mathcal H/T}(-i\mathcal H))$ over that first-order base.

This lift gives an actual deformation of its punctured cone over

$$
\mathbf C[t,\epsilon]/(t^2,\epsilon^2),
\tag{7}
$$

with tangent classes $\eta$ and $\xi$ in the two directions. To see the assertion directly, use a relative affine trivializing cover. The lifted relative one-cocycle glues the trivial square-zero $\epsilon$-deformations of the charts of the $t$-deformed punctured cone. Smooth affine charts have no local obstruction, and the cocycle condition is exactly the relative cohomology condition. Give $t$ weight zero and $\epsilon$ weight $i$ to retain equivariance.

The coefficient of $t\epsilon$ in the Maurer–Cartan equation is the mixed primary bracket. Existence of (7) therefore proves

$$
\boxed{[V_0,V_i]=0\quad\text{in }H^2(U,T_U)_{-i}
\qquad(i=1,2).}
\tag{8}
$$

This is stronger than merely knowing that $[V_0,V_0]=0$. It uses extendibility of the negative class along the entire ordinary first-order deformation, which can fail at a cohomology-jumping point.

## The section-ring annihilator

The actual primary bracket on $H^1(U,T_U)$ is $R$-bilinear. Indeed, the extra terms in the local identity

$$
[f\alpha,g\beta]
=fg[\alpha,\beta]+f\alpha(g)\wedge\beta+g\beta(f)\wedge\alpha
$$

are cohomologically zero because $H^1(U,\mathcal O_U)_j=0$ in every weight. This identity and its proof are recorded in [negative-bracket-multiplication-kernel.md](negative-bracket-multiplication-kernel.md#bracket-identity).

For $\xi\in V_i$, $\zeta\in V_j$ and $f\in R_i$, multiplication gives $f\xi\in V_0$. Equations (8) and $R$-bilinearity imply

$$
f[\xi,\zeta]=[f\xi,\zeta]=0.
$$

Interchanging the inputs gives the second annihilation. Thus

$$
\boxed{R_i[V_i,V_j]=R_j[V_i,V_j]=0
\qquad(i,j\in\{1,2\}).}
\tag{9}
$$

Use the exact negative obstruction identification

$$
H^2(U,T_U)_{-k}\simeq B_k^*.
$$

The Serre dual of multiplication $f:B_{i+j}^*\to B_j^*$ is $f:B_j\to B_{i+j}$. Therefore (9) says that the bracket has values in

$$
\left(B_{i+j}/(R_iB_j+R_jB_i)\right)^*.
\tag{10}
$$

In the Picard-marked construction the degree-two cohomology injects into the unmarked one, and the Lie bracket commutes with this injection. Its target already annihilates $R_{i+j}B_0$. Hence the combined primary target is

$$
\boxed{
\left(B_{i+j}/(R_iB_j+R_jB_i+R_{i+j}B_0)\right)^*.
}
\tag{11}
$$

For $i=j=1$ and $i=j=2$, these are exactly $C_2^*$ and $C_4^*$. For the mixed bracket $V_1\otimes V_2$, (11) is the dual of $B_3/(R_1B_2+R_2B_1+R_3B_0)$.

## Finite integration

Use the Picard-marked Kuranishi presentation from [picard-marked-negative-obstruction.md](picard-marked-negative-obstruction.md#polynomial-integration). The jet cutoff kills every obstruction weight at least five. On the tangent slice $V_1\oplus V_2$, with variables $x,y$ of weights one and two, the equations have targets

$$
\begin{array}{c|c|c}
\text{weight}&\text{monomial type}&\text{target sufficient here}\\ \hline
2&x^2&C_2^*\\
3&x^3,xy&Q_3^*\\
4&x^4,x^2y,y^2&Q_4^*.
\end{array}
\tag{12}
$$

Only the first row is wholly primary, so it can be replaced throughout by the smaller target from (11). The system has at most $c_2'+q_3+q_4$ scalar equations, all of positive weighted degree. The height theorem gives a nonzero common zero under the first inequality in (4). Restricting to $y=0$ proves the stated criterion using $v_1$ alone.

On $x=0$, only the quadratic primary term $\tfrac12[y,y]$ remains, and (11) puts it in $C_4^*$. Every operation with three or more inputs has output weight at least six, where the obstruction cohomology is zero. Thus its common zero locus is cut out by at most $c_4'$ quadratic equations. The second inequality in (4) gives a nonzero zero. If $C_4=0$, every $y\in V_2$ is a zero.

The established weight-preserving recursion, positive-grading algebraization and even-weight descent now supply the claimed actual Fano extensions, exactly as in the [dimension criterion](negative-direction-dimension-criterion.md#algebraization-and-the-fano-conclusion). The argument yields formal integrability before invoking algebraization; it does not infer an extension from a primary zero when higher weights can still contribute.

## Scope

Outside the canonical-extension class, a point satisfying the cohomology base-change hypothesis obeys the stronger necessary bounds

$$
v_1+v_2\le c_2'+q_3+q_4,
\qquad v_2\le c_4'.
\tag{13}
$$

In Picard rank one, $R_kB_0=0$, so Picard marking alone had no effect. The new quotients can still improve the primary budget through $R_1B_1\subseteq B_2$ and $R_2B_2\subseteq B_4$. No universal surjectivity or rank estimate for those maps is asserted.

The general-point hypothesis does not erase cubic or quartic operations on $V_1$. Constancy of tangent cohomology controls the mixed primary bracket, not derivatives of its coefficients or all higher transferred operations. Even when $C_2=0$, the groups $Q_3,Q_4$ remain genuine possible targets. The new higher-negative-tangent vanishings likewise do not imply that any $B_k$, $Q_k$ or $C_k$ vanishes.

The result isolates additional geometric constraints on the actual primary equations beyond their abstract dimensions and weights. Existence of a negative direction and uniform control of the remaining multiplication quotients are still required for an absolute volume or Hodge bound.
