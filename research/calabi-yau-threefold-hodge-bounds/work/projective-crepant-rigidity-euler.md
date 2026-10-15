# Projective crepant rigidity and the local Euler contribution

Date: 2026-10-16. Status: exploration deduction, pending separate independent review. The deformation argument below is new input beyond the logarithmic vanishing in [the preceding local Hodge calculation](isolated-rigidity-hodge-euler.md). The exceptional fibre is not assumed to have simple normal crossings.

Batch-thirty-two update: [the reflexive Koszul theorem](null-form-koszul-isolated-defect.md) shows that any occupied twisted one-form or two-form branch at the stated square-null-prime-free endpoint excludes every isolated singular point. Thus the sum of local ranks below vanishes in those branches, and positive isolated Euler compensation is confined to the form-free branch.

## Statement

Let $(V,v)$ be an isolated canonical Gorenstein complex threefold germ with $T^1_{V,v}=0$. Suppose that

$$
\pi:M\longrightarrow V
$$

is a projective crepant resolution with $M$ smooth. Take sufficiently small representatives, let $F=\pi^{-1}(v)_{\mathrm{red}}$, and let $r$ be the number of irreducible two-dimensional components of $F$. Then the argument in this note gives

$$
\boxed{H^1(M,T_M)=H^1(M,\Omega_M^2)=0,\qquad H^3(F,\mathbf Q)=0,\qquad e(F)-1=2r\geq0.}
\tag{1}
$$

Here cohomology on $M$ can equivalently be interpreted on the germ of a neighbourhood of $F$. The result concerns projective crepant resolutions, not arbitrary resolutions of a rigid germ. In particular, it does not follow by simply deleting the supported cohomology summand in the earlier logarithmic calculation.

## Deformation argument

We use two primary inputs.

* [Gross, *Deforming Calabi–Yau threefolds*, §3.1 and Proposition 3.4](https://arxiv.org/pdf/alg-geom/9506022v2#page=23) gives a morphism of analytic deformation germs $\operatorname{Def}(M)\to\operatorname{Def}(V)$ and unobstructedness of $\operatorname{Def}(M)$. The proposition applies to a crepant resolution of an isolated rational Gorenstein threefold singularity; it does not impose a normal-crossing condition. The tangent space is $H^1(M,T_M)$. The analytic blowdown statement in §3.1 refers to Kollár–Mori, Proposition 11.4, and Wahl, Theorem 1.4(c).
* [Kaplan–Schedler, *Crepant resolutions of stratified varieties via gluing*, Proposition 3.5](https://arxiv.org/pdf/2311.07539v4#page=8) says that a projective terminal crepant resolution of a product $V\times\Delta$ is a product with a crepant model of $V$, provided $V$ has a projective terminal, analytically $\mathbf Q$-factorial crepant model $M_0$ with $H^1(M_0,\mathcal O_{M_0})=0$. A smooth projective crepant resolution over our Stein representative supplies precisely such a model, by rationality. This result is analytic and does not require an algebraization of the germ.

Fix $\xi\in H^1(M,T_M)$. Gross's unobstructedness theorem and the analytic deformation germ integrate $\xi$ to a deformation over a disc. After shrinking the representatives, its blowdown is a proper morphism

$$
\Pi:\mathcal M\longrightarrow\mathcal V
$$

over $\Delta$, with smooth total space $\mathcal M$, central fibre $M$, and central morphism $\pi$. Since $T^1_{V,v}=0$, the analytic deformation germ of $V$ is a reduced point: its local maximal ideal satisfies $\mathfrak m/\mathfrak m^2=0$, hence is zero by Nakayama. Thus identify $\mathcal V$ with $V\times\Delta$.

Two persistence facts are necessary before applying the product theorem.

**Projectivity.** A $\pi$-ample line bundle extends to the small deformation. One can use the usual obstruction group $H^2(M,\mathcal O_M)=0$ and the local relative Picard construction. Here is also a topological explanation of the analytic extension. Take a compact neighbourhood with smooth boundary transverse to the deformation, and shrink the disc. The smooth family is differentiably trivial on this neighbourhood, so the first Chern class extends. The proper blowdown $\Pi$ resolves the rational singularities of the Stein space $V\times\Delta$, whence $H^i(\mathcal M,\mathcal O_{\mathcal M})=0$ for $i>0$. The exponential sequence therefore realizes the extended class by a holomorphic line bundle. Its restriction to the central compact exceptional fibre is ample. Openness of relative ampleness for a proper analytic morphism then makes $\Pi$ projective after shrinking around $(v,0)$. This argument concerns the germ of the resolution and permits shrinking its neighbourhood.

**Crepancy.** The target $V\times\Delta$ is canonical and Gorenstein. Accordingly write its discrepancy divisor on the smooth source as

$$
K_{\mathcal M}=\Pi^*K_{V\times\Delta}+D,\qquad D\geq0.
$$

There is no vertical exceptional prime: over a disc such a prime would be a whole three-dimensional fibre of $\mathcal M\to\Delta$, and each fibre maps birationally to $V$. Relevant horizontal exceptional primes meet the central fibre, after shrinking around the proper exceptional locus. Adjunction to $M$ gives $D|_M=K_M-\pi^*K_V=0$. Effectivity then forces $D=0$ near $M$. Thus $\Pi$ is crepant.

The total source is smooth, hence terminal. Kaplan–Schedler's proposition now identifies $\Pi$ with a product resolution over $V\times\Delta$. Consequently the deformation of $M$ is trivial and its Kodaira–Spencer class $\xi$ is zero. Since every tangent vector integrates, $H^1(M,T_M)=0$. Finally $K_M\simeq\mathcal O_M$, and contraction with a nowhere-vanishing three-form identifies $T_M$ with $\Omega_M^2$.

Unobstructedness matters in this reasoning: a result about actual product families alone would not eliminate an isolated nonreduced deformation germ. Projectivity also matters because it is a hypothesis of the product theorem.

## Passage to an arbitrary exceptional fibre

The following comparison avoids any assumption that $F$ itself is a divisor with normal crossings.

**Comparison lemma.** For the smooth projective crepant resolution $M\to V$ in the statement,

$$
b_3(M)\leq 2h^1(M,\Omega_M^2).
\tag{2}
$$

Choose an embedded principalization of the exceptional fibre, giving a good resolution $W\to V$ through a sequence of blowups of smooth compact curves and points in $M$ and its successive transforms. Let the curve centres be $C_j$, and put $G=\sum_j g(C_j)$. Choose the principalization functorially. Equivariance of the crepant morphism $M\to V$ is [Friedman–Laza, *Deformations of some local Calabi–Yau manifolds*, Proposition 2.2](https://epiga.episciences.org/14673/pdf#page=6), so this produces a good equivariant resolution as in the next cited theorem.

Write $E=(W\to V)^{-1}(v)_{\mathrm{red}}$. [Friedman–Laza, *Deformations of singular Fano and Calabi–Yau varieties*, Theorem 2.1(iii), especially its proof on pp. 15–16](https://arxiv.org/pdf/2203.04823v7#page=13), gives an injection

$$
H^1_E(W,\Omega_W^2)\hookrightarrow H^1(W,\Omega_W^2),
\qquad
H^1_E(W,\Omega_W^2)\simeq\operatorname{Gr}_F^2H^3(E,\mathbf C).
$$

No crepancy is imposed on $W$ here. Semipurity makes $H^3(E)$ pure of weight three. Since $E$ is a proper normal-crossing surface, its only possible Hodge types in degree three are $(2,1)$ and $(1,2)$. Thus

$$
b_3(W)=b_3(E)\leq2h^1(W,\Omega_W^2).
\tag{3}
$$

The ordinary cohomology blowup formula and [Meng, *Leray–Hirsch theorem and blow-up formula for Dolbeault cohomology*, Theorem 1.2](https://arxiv.org/pdf/1806.11435v6#page=2) give

$$
\begin{aligned}
b_3(W)&=b_3(M)+2G,\\
h^1(W,\Omega_W^2)&=h^1(M,\Omega_M^2)+G.
\end{aligned}
\tag{4}
$$

Meng's theorem explicitly permits noncompact complex manifolds. For a curve centre, the added Dolbeault group is $H^0(C_j,\Omega_{C_j}^1)$; a point adds nothing in bidegree $(2,1)$ or total degree three. Substituting (4) into (3) proves (2). In our crepant rigid situation, $H^1(M,\Omega_M^2)=0$, hence $b_3(M)=b_3(F)=0$.

The cancellation in (4) is essential. Blowing up to a good resolution changes the Euler characteristic, so the Euler contribution of $E$ itself cannot simply be substituted for that of $F$.

## Topological calculation

Use the earlier local conclusion that the link $L$ of an isolated canonical Gorenstein threefold germ with $T^1=0$ is a rational homology five-sphere. A small compact neighbourhood $N$ of $F$ in $M$ retracts onto $F$ and has boundary $L$. The link exact sequence and Poincaré–Lefschetz duality give

$$
b_1(F)=0,\qquad b_2(F)=b_4(F).
$$

The fibre is connected, has complex dimension at most two, and its top homology is generated by the irreducible surface components. Therefore $b_0(F)=1$, $b_4(F)=r$, and $b_i(F)=0$ for $i>4$. This proves, without a normal-crossing hypothesis,

$$
e(F)-1=2r-b_3(F).
\tag{5}
$$

Combining (5) with the deformation and Hodge arguments proves (1).

## Endpoint consequence

Under the endpoint assumptions already established in the research unit, let $g:X\to Y$ be the smooth projective crepant source. The previous calculation gives $e(Y)=0$; the positive-dimensional singular strata are the established ADE products over elliptic curves, whose resolution contribution is zero. Apply (1) at each isolated singular point $p$, writing $r_p$ for the number of exceptional surface components over $p$. Additivity of Euler characteristic gives

$$
\boxed{e(X)=2\sum_p r_p\geq0.}
\tag{6}
$$

For the smooth Calabi–Yau source, $e(X)=2(h^{1,1}(X)-h^{2,1}(X))$ and $h^{1,1}(X)=\rho(X)$, so

$$
\boxed{h^{2,1}(X)=\rho(X)-\sum_p r_p.}
\tag{7}
$$

This supplies the missing Euler sign at that endpoint. It does not give a uniform local bound on $r_p$: the rigid cyclic quotient family recorded in the preceding note already has local contribution $2n$.

## Nonrigid comparison

Rigidity cannot be replaced by the rational-homology-sphere condition on the link. Consider the isolated hypersurface germ

$$
V_5=\{x^2=y^5+z^5+w^5\}\subset\mathbf C^4.
$$

There is a smooth projective crepant resolution whose fibre consists of $\mathbf P^2$ and a ruled surface over a smooth plane quintic, meeting along that quintic. The following chart construction verifies this assertion.

Blow up the origin in the base $\mathbf A^3_{y,z,w}$ and normalize the pulled-back double cover. In the chart $y=t$, $z=ta$, $w=tb$, put $x=t^2u$. The normalized cover has equation

$$
u^2=t f(a,b),\qquad f(a,b)=1+a^5+b^5.
$$

Its reduced exceptional divisor is $\mathbf P^2$. It is smooth away from the smooth quintic $C=\{y^5+z^5+w^5=0\}\subset\mathbf P^2$, and has a transverse $A_1$ singularity along $C$. The blowup of the coherent ideal $(u,t)$, equivalently the ideal of this reduced exceptional divisor, resolves it projectively. Near $C$, choose $s=f$ as a local coordinate. The two charts are

$$
u=tv,\ s=tv^2;
\qquad
u=vs,\ t=v^2s.
$$

They are smooth, and the reduced exceptional fibre is

$$
F=\mathbf P^2\cup_C R,
$$

where $R\to C$ is a $\mathbf P^1$-bundle and the intersection is a section. The two components meet transversely. The canonical form

$$
\frac{dy\wedge dz\wedge dw}{2x}
=\frac{dt\wedge da\wedge db}{2u}
$$

extends without a zero or pole in both resolution charts: up to units it becomes $dt\wedge dv\wedge db$ in the first chart and $dv\wedge ds\wedge db$ in the second. Hence the resolution is crepant, proving in particular that $V_5$ is canonical and Gorenstein.

The genus of $C$ is six. Consequently

$$
e(F)=3+2e(C)-e(C)=3-10=-7,
\qquad e(F)-1=-8.
$$

Mayer–Vietoris gives $b_2(F)=b_4(F)=2$ and $b_3(F)=12$, consistent with (5). The link is nevertheless a rational homology sphere: its Brieskorn–Pham Milnor monodromy has eigenvalues

$$
\exp\!\left(2\pi i\left(\frac12+\frac{i+j+k}{5}\right)\right),
\qquad 1\leq i,j,k\leq4,
$$

and none is $1$, since $5+2(i+j+k)$ is odd. Equivalently, [Friedman–Laza, Proposition 3.1(v)](https://epiga.episciences.org/14673/pdf#page=10), applied to this good resolution of a rational singularity, gives $b_2(L)=b_2(F)-r=0$. This example is not rigid:

$$
T^1_{V_5,0}\simeq\mathbf C\{y,z,w\}/(y^4,z^4,w^4),
\qquad\dim T^1_{V_5,0}=64.
$$

Thus crepancy and the link condition alone allow a negative local Euler contribution and exceptional ruled surfaces of genus greater than one. The deformation argument is the step that excludes this behaviour in the rigid case.
