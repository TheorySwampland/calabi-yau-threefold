# Rational abelian cap Mori reduction

Date: 2026-10-27. Status: completed structural reduction, pending separate mathematical review. A rational-type abelian endpoint admits a relative minimal model program consisting entirely of blowdowns of smooth boundary curves. Both the boundary and every pushed-forward ample polarization stay smooth and ample, respectively. The final model is a smooth del Pezzo fibration or a smooth conic bundle over a ruled surface. The resulting integral normal budget, weighted polarization budget, and final-model identities are explicit. They do not by themselves bound the topology: an individual quadric cap can have arbitrarily large discriminant and third Betti number.

## Result

Let $V$ be a smooth projective complex threefold with a smooth anticanonical abelian divisor $A$, with

$$
q(V)=1,\qquad H^2(V,\mathcal O_V)=0.
\tag{1}
$$

Let $f:V\to E=\operatorname{Alb}(V)$ and assume that $\alpha=f|_A$ has connected fibres. The [endpoint fibre dichotomy](abelian-endpoint-fibre-dichotomy.md) says that the general fibre of $f$ is rational. Write $C$ for a fibre of $\alpha$ and $N_V=\mathcal O_A(A)$.

There is a sequence over $E$

$$
V=V_0\xrightarrow{\phi_1}V_1\longrightarrow\cdots
\xrightarrow{\phi_r}V_r=W
\tag{2}
$$

with the following properties.

* Every $V_i$ is smooth. Each $\phi_i$ is the blowdown of the exceptional divisor of the blowup of a smooth connected curve $B_i$ in $V_i$.
* The strict boundary maps isomorphically to a smooth anticanonical abelian divisor at every step. Under these isomorphisms, $B_i$ is an actual smooth curve in the same surface $A$.
* There are no flips or contractions of a divisor to a point.
* The final contraction is either a del Pezzo Mori fibration $W\to E$, or a conic Mori fibration $g:W\to S$, where $S\to E$ is a smooth $\mathbf P^1$-bundle. Both total space and base of the latter contraction are smooth.

In $\operatorname{Pic}(A)$, with additive notation, one has

$$
N_W=N_V+\sum_{i=1}^r[B_i].
\tag{3}
$$

If $P_0$ is an ample rational divisor on $V$, its successive pushforwards $P_i$ are ample. For positive rational numbers $a_i$, their boundary restrictions satisfy

$$
P_{i-1}=\phi_i^*P_i-a_iE_i,
\qquad
H_i=H_{i-1}+a_i[B_i],
\qquad H_i=P_i|_A.
\tag{4}
$$

Thus the same actual curves occur in the unweighted normal correction and the positively weighted polarization correction. Every $B_i$ is nef on $A$; in particular both corrections are nef.

## Smooth contraction

The input is Mori's classification of extremal contractions from a smooth threefold: [Theorems 5 and 7 in the 1980 primary announcement](https://pmc.ncbi.nlm.nih.gov/articles/PMC349565/), with the full proof in [Mori, Annals of Mathematics 116 (1982), 133–176](https://annals.math.princeton.edu/1982/116-1/p04). A birational contraction is divisorial. A curve centre is smooth in a smooth target and the contraction is its ordinary blowup. The point-centre exceptional divisors and their normal bundles are

| Exceptional divisor $D$ | $\mathcal O_D(D)$ | $(-K_V)|_D$ |
| --- | --- | --- |
| $\mathbf P^2$ | $\mathcal O(-1)$ | $\mathcal O(2)$ |
| $\mathbf P^2$ | $\mathcal O(-2)$ | $\mathcal O(1)$ |
| A smooth quadric or a quadric cone | $\mathcal O_D(-1)$ | $\mathcal O_D(1)$ |

An abelian variety contains no rational curve. The divisor $A$ cannot equal any $D$ in the table. Its intersection with $D$ would be an effective conic, line, or hyperplane conic, respectively, and would contain a rational curve. This excludes every point-centre contraction. The last column follows directly from $K_D=(K_V+D)|_D$, including the Gorenstein quadric cone.

Consider a curve-centre contraction $\phi:V\to V'$ with exceptional divisor $D$ and smooth centre $B\subset V'$. Its fibres over $B$ are $\mathbf P^1$'s, and

$$
K_V=\phi^*K_{V'}+D,
\qquad A\cdot\ell=1
\tag{5}
$$

for every such fibre $\ell$. No fibre is contained in $A$. Put $A'=\phi(A)$. Pushing forward $K_V+A\sim0$ gives $K_{V'}+A'\sim0$, and comparison in the blowup Picard group gives

$$
\phi^*A'=A+D.
\tag{6}
$$

Here is a local verification that $A'$ is smooth, which also rules out a hidden singular boundary model. Near a point of $B$, choose coordinates with $B=(x=y=0)$. An equation for $A'$ has the form

$$
a(z)x+b(z)y+q(x,y,z)=0,
\qquad q\in(x,y)^2.
\tag{7}
$$

If $a(z)$ and $b(z)$ both vanished at that point, the strict transform would contain its whole exceptional $\mathbf P^1$, contrary to the absence of rational curves in $A$. Therefore $A'$ is smooth along $B$, and it is smooth away from $B$ because $\phi$ is an isomorphism there. The restriction $A\to A'$ is a finite birational morphism to a smooth surface, hence an isomorphism. Moreover $A\cap D$ is the section mapping isomorphically to $B$. Restricting (6) proves the one-step form of (3).

All rational curves map constantly to the elliptic curve $E$. Equivalently, the cone of curves relative to $E$ is a face cut out by a nef pullback from $E$, so a relative $K$-negative extremal ray is an absolute extremal ray to which the classification applies. Each birational contraction reduces the Picard number, and its general surface fibre remains rational. Consequently the process cannot stop at a relatively nef canonical divisor. It reaches a fibre-type contraction after finitely many steps. A point base is incompatible with the map to $E$. If the base is a curve, connectedness of the Albanese fibres identifies that base with $E$. The surface-base case is analyzed below.

This argument uses the smooth threefold classification inductively. It needs no assertion about all terminal boundary images being smooth and no classification of contractions from a singular intermediate threefold.

## Ample pushdown

For one step in (2), write an ample rational divisor as

$$
P=\phi^*P'-aD,
\qquad a=P\cdot\ell>0.
\tag{8}
$$

Under $A\simeq A'$, equation (6) gives

$$
P'|_{A'}=P|_A+aB.
\tag{9}
$$

The curve $B$ is nef on the abelian surface. Indeed, intersections with distinct curves are nonnegative, and adjunction gives $B^2=2g(B)-2\ge0$. Thus (9) is ample. In particular $P'\cdot B>0$. If $\Gamma\ne B$ is any other irreducible curve of $V'$, its strict transform $\widetilde\Gamma$ is not contained in $D$, and

$$
P'\cdot\Gamma=P\cdot\widetilde\Gamma+aD\cdot\widetilde\Gamma>0.
\tag{10}
$$

Hence $P'$ is nef. Set $L=\phi^*P'=P+aD$, which is also nef. For the strict transform $T$ of any irreducible surface in $V'$, one has $T\ne D$ and $D\cdot T$ is an effective curve. Therefore

$$
L^2T-P^2T=a(L+P)DT\ge0,
\qquad
L^3-P^3=aD(L^2+LP+P^2)\ge0.
\tag{11}
$$

The first expression proves $(P')^2$ is positive on every surface of $V'$, and the second proves $(P')^3>0$. Together with (10) and the positivity on $B$, Nakai–Moishezon proves that $P'$ is ample. Iteration proves (4).

This is stronger than positivity of the boundary restriction alone. It transports the actual ample class to each smooth Mori model, retaining the full ample-cone constraints of its rational surface fibres.

## Del Pezzo output

Suppose the final contraction is $W\to E$. A general fibre $F$ is a smooth del Pezzo surface. Set

$$
d=K_F^2=N_W\cdot C,
\qquad 1\le d\le9.
\tag{12}
$$

The relative Picard number is one. For every ample rational divisor $P_W$ there are $t>0$ and $u\in\mathbf R$ such that, numerically on $A$,

$$
H_W=tN_W+u[C].
\tag{13}
$$

In fact $P_W\equiv t(-K_W)+f^*L$ for a real divisor class $L$ on $E$, and $u>0$. To see the latter assertion, apply the [individual-cap normal obstruction](abelian-interface-albanese-constraint.md#endpoint-normal-obstruction): $N_W$ is not big. If $N_W^2>0$, one of its two signs would be ample on the abelian surface; the inequality $N_W\cdot C=d>0$ selects the positive sign, a contradiction. Hence $N_W^2\le0$. Since $H_W$ is ample, (13) gives $0<H_W^2=t^2N_W^2+2tud$, forcing $u>0$. This uses no opposite endpoint or normal matching. Nefness of $N_W$ is not asserted.

Write $m_i=B_i\cdot C$, a nonnegative integer. A centre with $m_i=0$ is a fibre of $\alpha$, and a centre with $m_i>0$ meets a general fibre in $m_i$ distinct points. On the general surface fibre each blowup lowers the canonical square by $m_i$ and the square of the polarization by $m_i a_i^2$. Consequently

$$
N_V\cdot C=d-\sum_i m_i,
\qquad
(P_0|_{F_V})^2=t^2d-\sum_i m_i a_i^2>0.
\tag{14}
$$

This is an exact weighted quadratic budget. It is a necessary consequence of ampleness, not a replacement for positive intersection with every curve of $F_V$.

## Conic output

Suppose instead that the final contraction is $g:W\to S$, with a map $p:S\to E$ satisfying $f=pg$. Mori's fibre description makes $S$ smooth and every geometric fibre of $g$ a plane conic. All components of those fibres are rational, so none is contained in $A$. The restriction

$$
h=g|_A:A\longrightarrow S
\tag{15}
$$

is therefore finite of degree two. It is flat, since its source and target are smooth surfaces, and has a deck involution $j$ with $\alpha j=\alpha$.

The quotient description $S=A/\langle j\rangle$ commutes with taking fibres over $E$ in characteristic zero. Thus each fibre of $p$ is the quotient of the corresponding smooth elliptic fibre of $\alpha$ by the restriction of $j$. The linear part of an automorphism of an abelian variety is constant; the genus of these quotient fibres is consequently constant. The general fibre of $p$ is rational, because it is dominated by the general rational surface fibre of $f$. Hence every fibre of $p$ is a smooth $\mathbf P^1$, and $S\to E$ is a smooth ruled $\mathbf P^1$-bundle.

Let $R\subset A$ be the ramification divisor of $h$, and let $\Delta\subset S$ be the discriminant divisor of the conic bundle. The fixed locus of $j$ gives a degree-four finite étale divisor over $E$, a disjoint union of elliptic curves. The canonical formula and its fibre restriction give

$$
R\sim-h^*K_S,
\qquad R^2=0,
\qquad R\cdot C=4.
\tag{16}
$$

There is an exact numerical normal identity

$$
\boxed{N_W+j^*N_W\equiv4R-h^*\Delta.}
\tag{17}
$$

Here is a derivation fixing the coefficient and sign. Put $\mathcal E=g_*\omega_{W/S}^{-1}$, a rank-three bundle. With the quotient convention for $\mathbf P_S(\mathcal E)$ and tautological class $\xi$, the relative anticanonical embedding realizes $W$ as a conic divisor of class $2\xi-c_1(\mathcal E)$. Adjunction and the determinant of its quadratic equation give

$$
K_W=-\xi+g^*K_S,
\qquad [\Delta]=-c_1(\mathcal E).
\tag{18}
$$

The projective-bundle intersection formula gives $g_*(\xi)=2$ and $g_*(\xi^2)=c_1(\mathcal E)$, so

$$
g_*(K_W^2)=-4K_S-\Delta.
\tag{19}
$$

Since $A\sim-K_W$ and $N_W=A|_A$, one has $h_*N_W=g_*(A^2)$. Pullback along the double cover gives $h^*h_*N_W=N_W+j^*N_W$. Equations (16) and (19) prove (17).

The relative Picard number of $g$ is one. For every ample $P_W$, there are $t>0$ and a real divisor class $L$ on $S$ such that

$$
P_W\equiv t(-K_W)+g^*L,
\qquad
H_W=tN_W+h^*L.
\tag{20}
$$

In particular,

$$
H_W-j^*H_W=t(N_W-j^*N_W).
\tag{21}
$$

Thus the anti-invariant parts of the actual boundary polarization and normal class have the same positive scalar ratio. Equations (17) and (21) constrain both parts of the normal class.

Let $f_S\simeq\mathbf P^1$ be a fibre of $p$ and put $\delta=\Delta\cdot f_S$. Intersecting (17) with $C$ yields

$$
d:=N_W\cdot C=K_F^2=8-\delta.
\tag{22}
$$

This integer need not be positive. If $\ell=L\cdot f_S$, then on the general rational surface fibre $F$ of $W\to E$, equation (20) gives

$$
P_W|_F\equiv t(-K_F)+\ell f_F,
\qquad
(P_W|_F)^2=t^2d+4t\ell
=2t(H_W\cdot C)-t^2d,
\tag{23}
$$

where $f_F$ is a conic-fibre class on $F$. The corresponding original-cap identities are

$$
N_V\cdot C=d-\sum_i m_i,
\qquad
(P_0|_{F_V})^2=t^2d+4t\ell-\sum_i m_i a_i^2>0.
\tag{24}
$$

## Topological correction

The ordinary smooth-curve blowup formula gives

$$
b_2(V)=b_2(W)+r,
\qquad
b_3(V)=b_3(W)+2\sum_i g(B_i)
=b_3(W)+2r+\sum_i B_i^2.
\tag{25}
$$

Here $g(B_i)=1+B_i^2/2$ follows from adjunction on the unchanged abelian surface. Birational invariance preserves $q=1$ and $h^{2,0}=0$ on $W$. Thus $b_2(W)=\rho(W)$, which is two in the del Pezzo case and three in the conic case, since a ruled surface over an elliptic curve has Picard number two.

The reduction identifies exactly what a global argument must control: the number and self-intersections of the boundary centres, together with the topology of the final Mori fibration. Neither the single inequality $N_V\cdot C\le9$ nor the quadratic fibre budget controls centres with $m_i=0$.

## Individual-cap obstruction

Even an unmodified smooth del Pezzo Mori cap can have unbounded discriminant and $b_3$. This is an obstruction to a local boundedness or étale-product claim about the final Mori models; it is not a sequence of Calabi–Yau threefolds and is not asserted to admit compatible opposite caps or smoothings.

Choose a smooth complete intersection elliptic curve

$$
C_0=\{Q_0=Q_1=0\}\subset\mathbf P^3.
\tag{26}
$$

Its pencil of quadrics has four singular rank-three members. Let $E$ be an elliptic curve and let $g_n:E\to\mathbf P^1$ have degree $n\ge2$, unramified over those four parameters. Such maps exist for arbitrarily large $n$: choose a basepoint-free pencil in a degree-$n$ line bundle on $E$ and move its finitely many branch values away from the four specified points. Write $L_n=g_n^*\mathcal O_{\mathbf P^1}(1)$ and represent the map by sections $u,v$ of $L_n$. Define

$$
W_n=\{u(e)Q_0(x)+v(e)Q_1(x)=0\}
\subset\mathbf P^3\times E.
\tag{27}
$$

The total space is smooth. Along $C_0\times E$ this follows from independence of the gradients of $Q_0,Q_1$; at a cone vertex the parameter derivative is nonzero by the unramifiedness assumption. Elsewhere it follows from smoothness of the corresponding quadric.

Put $A_n=C_0\times E$. The ideal generated by $Q_0,Q_1$ on $W_n$ has relation $(u,v)$, so $A_n$ has divisor class $2H-p_E^*L_n$. Adjunction in $\mathbf P^3\times E$ gives the same class for $-K_{W_n}$. Therefore

$$
A_n\sim-K_{W_n},
\qquad
N_{A_n/W_n}\simeq
\mathcal O_{C_0}(2)\boxtimes L_n^{-1},
\qquad
N_{A_n/W_n}^2=-16n.
\tag{28}
$$

The hypersurface class $2H+p_E^*L_n$ is ample. Weak Lefschetz gives $b_1(W_n)=2$ and $b_2(W_n)=2$, with $q=1$ and $h^{2,0}=0$. Hence $W_n\to E$ has relative Picard number one and is a del Pezzo Mori fibration of degree eight. Its boundary map is the connected projection $C_0\times E\to E$.

There are $4n$ cone fibres. A smooth quadric has Euler number four and a quadric cone has Euler number three. Additivity over $E$ gives

$$
e(W_n)=-4n,
\qquad b_3(W_n)=4n+2.
\tag{29}
$$

In particular, the final normal is not generally nef, and the final fibration need not become a smooth product after finite étale base change. The smooth underlying surface fibres in this example are all $\mathbf P^1\times\mathbf P^1$; the precise obstruction is the unbounded discriminant and transverse normal negativity, not a claim that those smooth surfaces have varying isomorphism type.

## Remaining compatibility

Equations (3)–(4), (13)–(14), and (17)–(24) apply to the actual endpoint and its actual ample polarization. They provide a smooth Mori-model interface for a global gluing argument. A global bound still has to combine the two endpoint normal classes, the effective internal defects, and the ample cones of the rational surface fibres. Numerical positivity of a fibre square alone does not impose all of those ample-cone conditions.

No bound for the both-rational-endpoint branch is proved here. The completed result removes flips, singular intermediate boundary models, and arbitrary normal-index corrections from that branch, while retaining the final discriminant as a genuine geometric quantity that global compatibility must constrain.
