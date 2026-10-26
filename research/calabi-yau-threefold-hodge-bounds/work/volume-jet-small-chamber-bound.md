# A volume-jet criterion for finite small chambers

Date: 2026-10-22. Scope corrected: 2026-10-27. Status: deductions from the accepted smooth movable termination theorem, the real volume-equality criterion and the smooth flop formula. The quantitative finiteness criterion on a fixed birational class is unchanged. The high-rank nonfibred boundary consequence additionally assumes finiteness of primitive divisorial walls, as in the corrected accumulation theorem. A general rank-two volume profile independently shows that boundary regularity cannot be imposed universally. No uniform Hodge bound is proved.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Identify the divisor lattices of its smooth projective flop models by strict transform, and write

$$
\Gamma=N^1(X)_{\mathbf Z},\qquad V=\Gamma\otimes\mathbf R,
\qquad \mathcal C=\overline{\operatorname{Mov}}^1(X).
$$

Here the lattice is taken modulo torsion. For a marked smooth flop model $X_j$, put

$$
\mathcal N_j=\operatorname{Nef}(X_j),\quad
T_j(A,B,C)=(ABC)_{X_j},\quad
F_j(D)=T_j(D,D,D),\quad
c_j(D)=c_2(X_j)D.
\tag{1}
$$

Fix an integral ample divisor $H$ on the original $X$, an integral basis $e_1,\ldots,e_\rho$ of $\Gamma$, and the tensor size

$$
J_j=\max_{a,b,c}|T_j(e_a,e_b,e_c)|.
\tag{2}
$$

For **any collection** $\mathscr S$ of marked smooth flop models, the following conditions are equivalent.

1. Only finitely many distinct marked nef cones $\mathcal N_j$ occur in $\mathscr S$.
2. The integral cubic tensors have bounded size: $\sup_{j\in\mathscr S}J_j<\infty$.
3. One fixed Chern evaluation is bounded: $\sup_{j\in\mathscr S}c_j(H)<\infty$.

There is an explicit implication from condition 3 to condition 2. Choose an integer $m\ge1$ such that every $mH+e_a$ and $mH-e_a$ is ample on the original $X$. If $c_j(H)\le B$, then

$$
\boxed{
J_j\le J_0+
\left\lfloor\frac{B-c_0(H)}2\right\rfloor(mB)^3.}
\tag{3}
$$

The collection is empty if $B<c_0(H)$. All constants in (3), including the lattice basis and $m$, depend on the fixed original model and polarization; no uniformity over Calabi–Yau threefolds is asserted.

There is also a local analytic characterization. Let $U\subset V$ be an open convex neighbourhood with

$$
\Omega=U\cap\operatorname{int}(\mathcal C)\ne\varnothing,
$$

and take $\mathscr S_U$ to consist of the marked models whose ample cones meet $U$. The equivalent conditions above hold for $\mathscr S_U$ exactly when the Hessian of the volume function is uniformly Lipschitz on $\Omega$. The neighbourhood may meet the nonbig boundary, so this is a condition on approaching that boundary from the big movable cone.

For the following consequence, assume additionally that the fixed $X$ has only finitely many primitive Type III contractions, so the retained Type II finiteness input gives finitely many primitive divisorial walls. A sufficient covering hypothesis is the linear negative-cube growth condition in [the corrected contraction-finiteness theorem](infinite-contraction-fibration.md); it is not established for every vertically nonnormal Type III family. If $X$ is nonfibred, $\rho\ge19$, and $0\ne\alpha\in\operatorname{Nef}(X)$ satisfies $\alpha^3=0$, then under this divisorial-finiteness hypothesis every neighbourhood $U$ of $\alpha$ has

$$
\boxed{
\sup_{j\in\mathscr S_U}J_j=\infty,
\qquad
\sup_{j\in\mathscr S_U}c_j(H)=\infty.}
\tag{4}
$$

In that scope, the volume Hessian cannot be uniformly Lipschitz on $U\cap\operatorname{int}(\mathcal C)$ for any such neighbourhood. Without divisorial finiteness, the accumulation theorem yields infinitely many birational walls without ensuring that infinitely many are small, so (4) does not follow by this argument. The numerical criterion (3) and the equivalence for an arbitrary given collection of smooth flop models require no divisorial-finiteness hypothesis. Neither assertion excludes weaker boundary continuity or a weaker modulus of continuity.

## Accepted input

The argument uses the following results from [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md), with the same smooth projective scope.

* Every rational closed movable class reaches a nef model by strictly negative smooth flops. If $qD$ is Cartier, the number of steps is at most $\lfloor q c_j(D)/2\rfloor$.
* Every $c_j$ is nonnegative on the common real cone $\mathcal C$.
* Volume is unchanged by the marking, and for every real $D\in\mathcal C$,

    $$
    \operatorname{vol}(D)\ge F_j(D),\qquad
    \operatorname{vol}(D)=F_j(D)\Longleftrightarrow D\in\mathcal N_j.
    \tag{5}
    $$

* At a primitive smooth flop with oriented primitive integral curve functional $\eta\in\Gamma^*$, there are finitely supported nonnegative integers $n_d$, not all zero, with

    $$
    \Delta c=2N\eta,\qquad
    \Delta T=-K\eta^{\otimes3},\qquad
    N=\sum_{d>0}n_dd,\qquad K=\sum_{d>0}n_dd^3.
    \tag{6}
    $$

    In particular, $1\le K\le N^3$. This last inequality follows by viewing $n_d$ as repetition of the positive integer $d$ and using $\sum x_i^3\le(\sum x_i)^3$.

For the analytic statement, the standard local chamber decomposition in the big movable cone is used in its existing scope: locally there are finitely many nef chambers of small models, and crossing a facet is a small contraction followed by its flop. This is the cone input recorded in [chern-movable-escape.md](chern-movable-escape.md), citing Kawamata's Theorems 1.9, 2.3 and 2.6. No local finiteness at a nonbig boundary point is assumed.

## A cubic tensor determines its marked nef cone

Equation (5) gives the exact description

$$
\mathcal N_j=\{D\in\mathcal C:\operatorname{vol}(D)=F_j(D)\}.
\tag{7}
$$

Thus two equal cubic forms give equal marked nef cones. This is essential: merely proving that finitely many volume polynomials occur would not by itself identify finitely many chambers without (7).

Moreover, equal marked nef cones give the same marked model up to isomorphism. Choose a rational divisor in the common ample interior and clear denominators. The two ample section rings agree under the codimension-one marking, and their projective spectra recover the respective models. In particular, the tensor $T_j$ and Chern functional $c_j$ are determined by the marked nef cone.

The entries of $T_j$ in the fixed integral basis are integers. Consequently a bound $J_j\le R$ leaves only finitely many possible tensors, and (7) gives finitely many marked nef cones. A crude numerical bound is

$$
\#\{\mathcal N_j:J_j\le R\}
\le(2\lfloor R\rfloor+1)^{\binom{\rho+2}{3}}.
\tag{8}
$$

Conversely, finitely many marked cones give finitely many tensors and Chern functionals. This proves the equivalence of conditions 1 and 2 and the implication from condition 1 to condition 3. The remaining direction requires the Chern descent, rather than tensor integrality alone.

## A quantitative Chern-to-cubic bound

Start from a model $X_j$ with $c_j(H)\le B$. The strict transform of $H$ is integral, big and movable there. Run an $H$-negative smooth flop sequence until it is nef, using the accepted termination theorem.

Its final model is the original marked $X$. Indeed, its nef big transform of $H$ is semiample and has the same section ring as the original ample $H$, so it defines a projective birational morphism to $X$. This morphism is small because the marking is an isomorphism in codimension one. A projective small birational morphism to a smooth variety is an isomorphism: the pushforward of a relatively ample Cartier divisor is Cartier on the smooth target, and its pullback equals the original divisor in the absence of exceptional divisors, contradicting positive degree on any contracted curve. Thus the endpoint Chern evaluation is $c_0(H)$.

Write the successive Chern functionals as $c^{(0)},\ldots,c^{(\ell)}$, with $c^{(0)}=c_j$ and $c^{(\ell)}=c_0$. Formula (6) shows that $c^{(i)}(H)$ decreases by a positive even integer at every step. Therefore

$$
0\le c_0(H)\le c^{(i)}(H)\le B,
\qquad
\ell\le\left\lfloor\frac{B-c_0(H)}2\right\rfloor.
\tag{9}
$$

Every intermediate Chern functional is nonnegative on the common movable cone. Since $mH\pm e_a\in\mathcal C$, this gives the simultaneous coordinate bound

$$
|c^{(i)}(e_a)|\le m c^{(i)}(H)\le mB.
\tag{10}
$$

For one return flop, write its data as in (6). Equations (6) and (10) imply

$$
2N|\eta(e_a)|=|\Delta c(e_a)|\le2mB.
$$

Using $K\le N^3$, each cubic-tensor coordinate changes by at most

$$
\begin{aligned}
|\Delta T(e_a,e_b,e_c)|
&=K|\eta(e_a)\eta(e_b)\eta(e_c)|\\
&\le\frac{K}{N^3}(mB)^3
\le(mB)^3.
\end{aligned}
\tag{11}
$$

Summing (11) over (9) proves (3). Combining (3) with (8) proves condition 3 implies condition 1 and completes the equivalence.

The use of one interior movable class is decisive. A bound on $c_j$ at a boundary class need not bound its other coordinates, so (10) would fail there. The entire return sequence is used only to compare the original and final cubic tensors; its intermediate nef cones need not meet the selected neighbourhood $U$.

## The volume Hessian

Use the basis coordinates on $V$, the $\ell^1$ norm on vectors, and the maximum-entry norm on Hessian matrices. Inside the ample cone of $X_j$,

$$
\operatorname{vol}(D)=F_j(D),\qquad
\partial_a\partial_b\partial_c\operatorname{vol}=6T_j(e_a,e_b,e_c).
\tag{12}
$$

Thus the third derivative is a constant tensor in the discrete lattice $6\operatorname{Sym}^3(\Gamma^*)$ on each chamber interior.

The big movable volume function is $C^2$. Locally this follows from the finite chamber description and (6): across a wall $\eta(D)=0$, the polynomial change is $-K\eta(D)^3$, whose value and first two derivatives vanish on the wall. The finite local pieces therefore glue through their Hessians. Lower-dimensional intersections are handled by the same finite local decomposition and continuity from its chambers.

Suppose the Hessian is Lipschitz on $\Omega$ with constant $L$. Pick an interior point of any chamber in $\mathscr S_U$, and vary it by a sufficiently small multiple of $e_c$ while staying in that chamber and in $\Omega$. Equation (12) and the Lipschitz inequality give

$$
6|T_j(e_a,e_b,e_c)|\le L.
\tag{13}
$$

Hence $J_j\le L/6$ for every such chamber. Tensor integrality and (7) now give finitely many marked nef cones.

Conversely, suppose only finitely many marked nef cones meet $U$, and let $J$ be the maximum of their tensor sizes. Their closed cones cover $\Omega$: chamber interiors are dense there, and only finitely many cones occur. On any segment contained in the convex set $\Omega$, each convex chamber contributes an interval, so there are finitely many polynomial pieces. On each piece,

$$
\|D^2F_j(x)-D^2F_j(y)\|_{\max}
\le6J\|x-y\|_1.
\tag{14}
$$

The Hessians agree at the crossings. Summing (14) along the segment proves the same inequality for $D^2\operatorname{vol}$ on all of $\Omega$. A segment lying in a wall follows by approximation and Hessian continuity. This proves the analytic characterization.

The conclusion concerns a **uniform** Lipschitz constant as the nonbig boundary is approached. Ordinary local $C^{2,1}$ regularity at each point of the big movable cone already follows from its local finite chamber description and supplies no uniform constant near that boundary.

## High-rank boundary consequence

Assume $X$ is nonfibred, $\rho\ge19$, and the fixed $X$ satisfies the divisorial-finiteness hypothesis stated before (4). The corrected local accumulation theorem in [accepted-semiampleness-cone-reduction.md](accepted-semiampleness-cone-reduction.md) then says that every neighbourhood of a nonzero nef null ray meets infinitely many distinct primitive small walls of the original $X$. Without that hypothesis, only birational-wall accumulation is supplied, which may include the uncovered vertical-nonnormal divisorial branch.

Each such wall has big points in its relative interior, and its adjacent flopped ample cone approaches those points. Therefore every open neighbourhood $U$ meeting that wall also meets the adjacent ample cone after choosing a relative-interior wall point sufficiently close to the point of intersection. Distinct primitive small walls give distinct adjacent cubic forms: by (6) the change from $F_0$ is a nonzero multiple of the cube of the wall functional, and equality of two such changes would give the same wall hyperplane. Thus $\mathscr S_U$ contains infinitely many distinct marked nef cones.

The equivalence already proved gives both divergences in (4) and the failure of a uniform Lipschitz bound for the volume Hessian. The divergence can occur in arbitrarily thin chambers; the conclusion is about their full cubic tensors, not about a lower bound for their angular size or volume.

Equivalently, under the accepted inputs and the stated divisorial-finiteness hypothesis, a smooth strict Calabi–Yau threefold with $\rho\ge19$, a nonzero nef null class $\alpha$, and a uniformly Lipschitz volume Hessian on the big movable side of some neighbourhood of $\alpha$ must admit a proper algebraic fibration. Such a fibration supplies a nonzero integral nef null class by pullback of an ample divisor from its base. These conditions are sufficient, but neither the required boundary regularity nor the missing coverage of every vertical-nonnormal divisorial family is established automatically here.

## The rank-two boundary profile

The regularity condition is not a universal property awaiting a general proof. On smooth Calabi–Yau threefolds with Picard number two and infinite birational automorphism group, the two movable boundary rays are irrational eigenrays of a numerical action with reciprocal eigenvalues $\lambda,\lambda^{-1}$, where $\lambda>1$. The movable interior is big. These group and cone facts are [Hoff–Stenger, version 2, Remark 2.2 and Theorem 2.4](https://arxiv.org/html/2111.13521v2#S2); their main theorem establishes the corresponding numerical-dimension phenomenon for this entire class. No new isolated example or Hodge computation is needed here.

There is a direct volume calculation that explains the consequence for the present criterion. Choose generators $\alpha,\beta$ of the two eigenrays, with

$$
T\alpha=\lambda\alpha,\qquad T\beta=\lambda^{-1}\beta,
$$

and define

$$
P(s)=\operatorname{vol}(\lambda^s\alpha+\lambda^{-s}\beta).
\tag{15}
$$

Birational invariance makes $P$ one-periodic. Continuity and bigness make it positive and bounded above and below on a period. Homogeneity gives the exact formula

$$
\boxed{
\operatorname{vol}(x\alpha+y\beta)
=(xy)^{3/2}P\!\left(\frac{\log(x/y)}{2\log\lambda}\right)
\qquad(x,y>0).}
\tag{16}
$$

Indeed $x\alpha+y\beta=\sqrt{xy}(\lambda^s\alpha+\lambda^{-s}\beta)$ for the displayed $s$. In particular there are constants $0<A\le B$ on this fixed class such that

$$
A t^{3/2}\le\operatorname{vol}(\alpha+t\beta)
\le B t^{3/2}\qquad(t>0).
\tag{17}
$$

The volume at $\alpha$ is zero, since invariance under $T$ would otherwise contradict degree-three homogeneity. Equation (17) also gives the one-sided first derivative zero at $t=0$. If the second derivative along this line were bounded near zero, integrating twice would give $\operatorname{vol}(\alpha+t\beta)=O(t^2)$, contrary to its lower bound in (17). Thus the volume Hessian is unbounded near the boundary; in particular it cannot have the uniform Lipschitz regularity used above.

This happens on each fixed member of the stated rank-two class. It is not evidence that the Hodge numbers vary without bound. A proposed Hodge argument must allow this boundary behaviour or provide a separate boundedness mechanism for the class in which it occurs; universal boundary regularity cannot be substituted for that mechanism.

## Remaining production issue

The [independent big-divisor boundary theorem](big-divisor-boundary-rationality.md) restores the common coefficient denominator and the qualitative fan in [uniform-sigma-lattice-fan.md](uniform-sigma-lattice-fan.md) without a prime Chern floor. It controls the divisorial negative part on rational polyhedral test cones; its Chern-based numerical program budget remains conditional. The present criterion controls small nef chambers through integral cubic tensors and one Chern evaluation. It therefore distinguishes the two kinds of wall information without assuming that finite divisorial data make the small chamber decomposition finite.

The follow-up [chern-envelope-rational-fan.md](chern-envelope-rational-fan.md) strengthens this to the scalar envelope $\kappa=\inf_jc_j$: its equality locus with $c_j$ is exactly the marked nef cone, and its local Lipschitz condition is equivalent to the chamber criterion here. It gives a finite actual nef-trace cover of every rational polyhedral movable subcone, including nonbig real points, with no absolute complexity bound. [hyperbolic-chern-envelope.md](hyperbolic-chern-envelope.md) further shows that actual rank-two dynamics supplies negative-cube classes but cannot reduce their intrinsic Chern scale; imposing $F_j(D)\le0$ costs at least $c_j(D)\ge\kappa(D)+2\lceil\operatorname{vol}(D)^{1/3}\rceil$. These are results within a fixed birational class, not an absolute integral selection theorem.

What remains is a geometric reason that one of the equivalent boundedness conditions holds on a useful neighbourhood in an appropriate residual class, or another mechanism that produces an integral movable class with bounded Chern degree and nonpositive original cube as in [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md). Neither common lattice denominators, finite termination for each rational direction, nor local $C^2$ regularity within the big cone provides that missing uniform control. The rank-two calculation rules out an unrestricted regularity assertion. In the high-rank nonfibred null-ray case satisfying divisorial finiteness, (4) shows exactly which quantities a more selective regularity argument would have to bound; outside that scope, divisorial accumulation remains another possible obstruction.
