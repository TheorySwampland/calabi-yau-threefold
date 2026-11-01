# Elliptic obstruction measured by an actual point jet

Date: 2026-11-01. Continuation from batch `75ab14b`, in the inherited minimum-selector framework. The first finite-type obstruction has an explicit residue in actual fourth-order source jets. A cubic lc boundary near the elliptic fibre does not force this residue to vanish. Moreover, a formal suspension construction preserves a squarefree cubic and the Calabi–Yau volume form while allowing arbitrarily high finite Ueda type. The new deductions await separate mathematical review.

## Actual source setup

Retain the smooth elliptic witness $C\subset X$, reduced complete base point $p$, actual minimum selector $H$, and ordinary graph $G$ from [elliptic-torsion.md](elliptic-torsion.md). In the surviving cubic-lc sector,

$$
L:=H|_C=\mathcal O_C(p),\qquad
N:=N_{C/X}=P\oplus P^{-1},\qquad
\operatorname{ord}(P)=3.
\tag{1}
$$

Let $\sigma\in H^0(C,L)$ be the canonical section with zero divisor $p$, and choose a trivialization of $P^3$. Write the invariant cubic normal form as

$$
F=\alpha x^3+\beta y^3.
\tag{2}
$$

The inherited all-order containment says that an actual section $s\in W_3=H^0(X,H I^4)$ has third normal term $\sigma F$ for some $\alpha,\beta\in\mathbf C$. A residual cubic boundary can be lc along the witness only when $\alpha\beta\ne0$.

The [formal-neighborhood result](elliptic-formal-neighborhood.md) already shows that the high-volume cubic-lc branch, $V=H^3\ge730$, has finite Ueda type. The task here is to identify what the actual section says about the finite obstruction.

## The canonical first-order splitting

Because $P$ is nontrivial of degree zero,

$$
H^0(C,N^*)=H^1(C,N^*)=0.
\tag{3}
$$

Since $T_C=\mathcal O_C$, (3) gives a unique splitting of the first infinitesimal neighborhood of $C$ over $C$, with the normal identification fixed. It also identifies the restriction of $H$ to that neighborhood uniquely with the extension of $L$ from this splitting. Indeed, the obstruction and ambiguity groups for these respective choices are $H^1(T_C\otimes N^*)$, $H^0(T_C\otimes N^*)$, $H^1(N^*)$, and $H^0(N^*)$, all zero.

Consequently one can choose local base coordinates, normal coordinates, and frames of $H$ so that tangential and line-bundle transitions have no term linear in the normal variables. After also removing quadratic normal transition terms in nontrivial torsion summands, the first normal obstruction is represented by

$$
x_i=x_j+a_{ij}y_j^2+O(I_C^3),\qquad
y_i=y_j+b_{ij}x_j^2+O(I_C^3),
\tag{4}
$$

where the constant order-three linear transitions have been transported into the displayed frames. The two cocycles represent

$$
u_1=(a,b)\in H^1(C,\mathcal O_C)^{\oplus2}.
\tag{5}
$$

The normalizations in (4) do not assume that $u_1$ vanishes. Tangential quadratic terms and quadratic transitions of $H$ first affect the fifth normal order of a section beginning in order three, so they do not enter the following calculation.

## A fourth-order residue formula

The exact sequence

$$
0\longrightarrow\mathcal O_C\xrightarrow{\,\sigma\,}L
\longrightarrow L|_p\longrightarrow0
$$

has connecting isomorphism

$$
\delta:L|_p\xrightarrow{\sim}H^1(C,\mathcal O_C).
\tag{6}
$$

Indeed, $h^0(\mathcal O_C)=h^0(L)=1$, the displayed map on $H^0$ is an isomorphism, and $H^1(C,L)=0$.

**Proposition.** Let an actual $s\in W_3$ have third normal term $\sigma F$ as in (2). Let $\gamma(s)\in L|_p$ be the coefficient of $x^2y^2$ in its fourth-order normal term at $p$, using the first-order splitting above. Then

$$
\boxed{\delta(\gamma(s))=-3(\alpha a+\beta b).}
\tag{7}
$$

Here the sign fixes the Čech convention in which the connecting cocycle is the first local lift minus the second local lift, divided by $\sigma$.

**Proof.** The cubic transition in (4) gives

$$
F(x_i,y_i)-F(x_j,y_j)
=3(\alpha a_{ij}+\beta b_{ij})x_j^2y_j^2+O(I_C^5).
\tag{8}
$$

The weight-zero summand of $\operatorname{Sym}^4N^*$ is precisely the line spanned by $x^2y^2$. Write its local fourth-order coefficient in $s$ as $q_i$. Compatibility of the local expressions for the same actual section, with $g_{ij}$ the transition of $L$, gives

$$
q_i-g_{ij}q_j=-3\sigma_i(\alpha a_{ij}+\beta b_{ij}).
\tag{9}
$$

Modulo $\sigma$, these coefficients give $\gamma(s)\in L|_p$. Equation (9), divided by $\sigma_i$, is exactly (7). Other fourth-order monomials lie in nontrivial torsion summands and do not contribute to this connecting component. Changes of quadratic normal coordinates modify $q_i$ by a multiple of $\sigma_i$, so the value at $p$ is unchanged. $\square$

This is a relation on an actual source section. It is not merely the dimension of a possible obstruction space. Positive degree explains why the obstruction can be absorbed: multiplication by $\sigma$ maps $H^1(\mathcal O_C)$ to $H^1(L)=0$, and the price is the point-jet value $\gamma(s)$.

### An exact two-section criterion

Suppose two actual sections have linearly independent cubic normal forms $F_1,F_2$ and both have $\gamma=0$. Then (7) gives two independent linear equations on $(a,b)$, so

$$
u_1=0.
\tag{10}
$$

This criterion requires the actual vanishing of both invariant fourth-order residues. Existence of two independent leading cubics by itself does not imply (10).

For one cubic, the kernel can be nonzero. If $a$ and $b$ are both nonzero after identifying the one-dimensional space $H^1(\mathcal O_C)$ with $\mathbf C$, then

$$
F_0=b x^3-a y^3
\tag{11}
$$

is squarefree and satisfies $dF_0(u_1)=0$. Thus even a squarefree cubic with zero first residue can coexist with a nonzero quadratic Ueda class. If exactly one of $a,b$ is nonzero, the kernel consists of a pure cubic and contains no squarefree member.

## The general first residue map

The same calculation applies before choosing $j=3$. Put $E_m=\operatorname{Sym}^mN^*$. For an actual $s\in W_j$ with normal term $\sigma F_j$, differentiation against the first Ueda class defines

$$
\mathcal D_{u_1}:H^0(C,E_j)\longrightarrow H^1(C,E_{j+1}),
\qquad F_j\longmapsto[dF_j(u_1)].
\tag{12}
$$

The next point jet is well defined modulo the evaluations of global sections of $L\otimes E_{j+1}$. The exact sequence obtained by tensoring (6) with $E_{j+1}$ identifies that quotient with $H^1(C,E_{j+1})$, because $H^1(C,L\otimes E_{j+1})=0$. In this quotient its value is $-\mathcal D_{u_1}(F_j)$.

Consequently the possible next-jet residues form the graph of a linear map on the leading normal forms; they do not impose an additional vanishing condition on those leading forms. The evaluation kernel is exactly what produces the telescoping improvement in [elliptic-first-integral.md](elliptic-first-integral.md):

$$
\dim\operatorname{im}(\text{point jet at order }j+1)
\le j+2+d_j-d_{j+1},\qquad d_m=h^0(C,E_m).
\tag{13}
$$

This formulation isolates a possible use for actual global multiplication: it would have to constrain the residue side of this graph, not merely increase the space of leading forms.

## Cubic log canonicity does not kill the residue

**Proposition.** Assume an actual residual $G_3$ on the ordinary graph has third normal term along $C'$ given by (2) with $\alpha\beta\ne0$. Then $(G,(2/3)G_3)$ is lc on a neighborhood of $C'$, regardless of the fourth-order residue in (7) and of its higher normal coefficients.

**Proof.** The graph is smooth near $C'$, and

$$
N_{C'/G}=N(-p),\qquad
\mathcal O_G(G_3)|_{C'}=\mathcal O_C(-3p).
$$

Hence the third normal term is the global invariant cubic $F$ in

$$
\mathcal O_C(-3p)\otimes\operatorname{Sym}^3(N^*(p))
=\operatorname{Sym}^3N^*.
$$

After the degree-three étale cover trivializing $P$, its three transverse roots are distinct and constant along the entire elliptic curve. Blow up $C'$. The exceptional divisor has boundary coefficient $(2/3)\cdot3-1=1$. The strict transform of $G_3$ is smooth along its intersection with this exceptional divisor: the derivative in the transverse projective-line direction at each root is nonzero. Those intersections are disjoint sections after the étale cover, so locally the resulting pair is simple normal crossings with coefficients $1$ and $2/3$. It is therefore lc near the exceptional divisor. Descend through the étale cover and the blowup. $\square$

This is a local statement along $C'$. The same actual residual boundary may fail to be lc elsewhere. In particular, global existence of an lc boundary still has the separate consequences and gaps recorded in the inherited source-recovery argument.

## Arbitrarily late formal obstruction preserving a cubic

The following construction is a test of the information carried by the local hypotheses. It is not a construction of projective Calabi–Yau threefolds or an unbounded-Hodge family.

**Proposition.** For every integer $q\ge0$, there is a formal neighborhood of an elliptic curve with normal bundle $P\oplus P^{-1}$, $P$ of exact order three, satisfying all of the following:

* it carries a nowhere-vanishing formal three-form;
* the invariant squarefree cubic $F=x^3+y^3$ is a global formal function;
* its first nonzero Ueda index is $3q+1$.

**Construction and proof.** Use flat order-three transition matrices on $N$ with determinant one, and choose a nonzero additive cocycle $[c]\in H^1(C,\mathcal O_C)$. Let

$$
X_F=\frac{\partial F}{\partial y}\frac{\partial}{\partial x}
-\frac{\partial F}{\partial x}\frac{\partial}{\partial y},\qquad
V_q=F^qX_F.
\tag{14}
$$

This vertical vector field is invariant under the order-three normal holonomy. It is homogeneous of degree $3q+2$, satisfies $V_q(F)=0$, and has zero divergence with respect to $dx\wedge dy$. The latter follows from the Hamiltonian identity and $X_F(F)=0$.

Glue the formal normal disks by the original flat linear transitions composed with

$$
\exp(c_{ij}V_q).
\tag{15}
$$

These exponential series are well defined in the normal-ideal topology, because $V_q$ increases normal order. The vector field acts trivially on the base, so the additive cocycle identity for $c_{ij}$ gives the full cocycle identity for (15); the flat linear transitions commute with $V_q$. Thus the gluing defines a formal neighborhood over $C$.

Equation (14) preserves $F$ and transverse volume. With a nowhere-vanishing one-form $dz$ on $C$, the total form $dz\wedge dx\wedge dy$ is preserved as well. Dependence of $c_{ij}$ on $z$ adds only terms containing another $dz$, which vanish in this wedge product.

There are no nonlinear normal transitions below degree $3q+2$. At that degree their class is

$$
[c]V_q\in H^1\bigl(C,N\otimes\operatorname{Sym}^{3q+2}N^*\bigr).
\tag{16}
$$

It is nonzero: all the invariant monomial summands involved are trivial line bundles, and $V_q$ is a nonzero constant vector in their direct sum. Thus (16) contains a nonzero multiple of $[c]$, and a coordinate correction cannot remove the first nonlinear class. The first Ueda index is therefore $3q+1$. $\square$

For $q=0$, this is precisely a Hamiltonian line in the two-dimensional quadratic shear space. Higher $q$ show that preservation of one squarefree cubic and of the Calabi–Yau volume form does not bound the first nonzero index. The construction retains a formal projection to $C$; it does not have the finite-holonomy transverse foliation required by the infinite-type theorem.

One can also pull $L=\mathcal O_C(p)$ back to this formal neighborhood. The formal section $\sigma F$ has the same third normal term and fourth-order point multiplicity as the actual cubic section under study. This records compatibility of the formal obstruction with that local jet pattern; it does not promote the formal section or neighborhood to the required global projective minimum-selector geometry.

## Remaining global constraint

The concrete new target is the residue map (7), or its higher-order replacement retaining all additional tangential and line-bundle data. An actual quadratic multiplication theorem that forces two independent cubic residues to vanish would eliminate the first shear obstruction. Eliminating all orders, or controlling the first surviving order, needs further global information: the formal construction shows that a cubic first integral and volume preservation alone are insufficient.

The independent telescoping jet argument gives a source-curve budget of $12\Delta$ in its explicit reduced smooth-elliptic range. Neither that curve budget nor the residue calculation produces a smaller complete movable source volume, and the unrestricted Hodge bound remains unresolved.
