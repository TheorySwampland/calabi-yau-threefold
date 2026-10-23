# Endpoint finite entry-base volume bound

Date: 2026-10-23. Status: new selection and numerical theorem, pending separate mathematical review. A general four-plane restriction of the completed theta matrix preserves the integral closure of the full entry ideal near its entire original base. If that base is finite on the ample model, its exceptional charge is uniformly bounded, including charge arising through null fibres on the smooth source. The established null-Serre moving-cube theorem then gives $H^3\le3984$ without identifying special-family chirality with whole-component generic evaluation.

## Result

Use the endpoint setting and completed alternating matrix $M$ of [the global Pfaffian completion](endpoint-theta-global-pfaffian-completion.md). Write

$$
f:X\longrightarrow Z\subset\mathbf P(V^*),\qquad
H=f^*\mathcal O_Z(1),\qquad d=H^3,
$$

where $X$ is smooth, $Z$ is the normal cDV ample model, and $H$ is the free birational minimum movable-volume selector. Let $I\subset\mathcal O_Z$ be the full entry ideal of $M$, let $B=V(I)$, and write $N$ for the vector space indexing the matrix. The established entry-space estimate gives

$$
\dim B\le1,\qquad B\subset\mathbf P^m,\qquad m\le4.
\tag{1}
$$

The scheme $B$ is cut out in this linear space by quadrics and cubics, since the endpoint ideal has generators in those degrees.

For a general four-plane $W\subset N$, let $I_W$ be the ideal of the six entries of $M|_W$. Its Pfaffian is a genuine rank-six relation. There is a neighbourhood of $B$ on which

$$
\boxed{\overline{I_W}=\overline I.}
\tag{2}
$$

This statement concerns all points of the original base, not only its generic curve points. On a resolution of the full entry ideal, the two pulled-back ideals actually agree near the entire inverse image of $B$.

Suppose now that $B$ is finite. Put

$$
\mu=\sum_{p\in B}e(I_p,\mathcal O_{Z,p}),
$$

where $e$ is Hilbert–Samuel multiplicity. Then

$$
\boxed{\operatorname{length}B\le81,\qquad \mu\le972.}
\tag{3}
$$

Let $V_W$ denote the moving cube of the six-coordinate system belonging to $q_W$. It is zero for a surface image. The fixed spinor chirality of the completed matrix gives

$$
\boxed{d\le2V_W+4\mu\le2V_W+3888.}
\tag{4}
$$

Consequently, if an irreducible exact-rank-six relation component containing $q_W$ has general moving cube at most $V_0$, then

$$
\boxed{d\le2V_0+3888.}
\tag{5}
$$

For the endpoint Pfaffian family considered here, the [null-Serre moving-cube theorem and witness transport](null-serre-curve-numerical-descent.md#witness-transport) supply $V_0\le48$. The endpoint corollary below therefore gives $d\le3984$ and a uniform Hodge-sum bound through the accepted [bounded movable-volume reduction](movable-volume-saturation.md#uniform-birational-bound). Equation (5) remains a separate conditional statement for an arbitrary relation component.

## Restriction avoids the exceptional divisor

Take the blowup of $I$, normalize it, and choose a smooth projective resolution $\pi:Y\to Z$ dominating the smooth source $X$. Write

$$
I\mathcal O_Y=\mathcal O_Y(-D),\qquad
\overline H=\pi^*\mathcal O_Z(1),\qquad L_0=\overline H-D.
\tag{6}
$$

The divided entries of $M$ generate $L_0$ everywhere. Their four-by-four Pfaffians vanish, and at least one divided entry is nonzero at every point. Thus the divided matrix has rank exactly two everywhere and defines

$$
g:Y\longrightarrow\operatorname{Gr}(2,N^*),
\qquad N\otimes\mathcal O_Y\twoheadrightarrow\mathcal E_0,
\qquad \det\mathcal E_0=L_0.
\tag{7}
$$

The support of $D$ is the full inverse image of $B$. It has dimension at most two. At any fixed $y\in Y$, the locus of four-planes for which

$$
W\longrightarrow (\mathcal E_0)_y
$$

has rank at most one has codimension three in $\operatorname{Gr}(4,N)$. This is the usual determinantal codimension $(4-1)(2-1)$; it also follows by choosing the possible one-dimensional image in the two-dimensional quotient.

The incidence of this rank drop over $\operatorname{Supp}D$ therefore has dimension at most $\dim\operatorname{Gr}(4,N)-1$. Since $D$ is proper, its projection to the Grassmannian is closed. A general $W$ avoids it. The six restricted divided entries then generate $L_0$ along all of $D$, so

$$
I_W\mathcal O_Y=I\mathcal O_Y
\quad\text{on a neighbourhood of }D.
\tag{8}
$$

The locus of failure of (8) is closed and has proper image in $Z$ disjoint from $B$. Removing that image gives a neighbourhood on which the equality holds upstairs. Every valuation centred in that neighbourhood lifts to $Y$ by properness. Equality of the extended ideals gives equality of their values for every such valuation, and the valuative criterion for integral closure proves (2).

The same argument works when $B$ has a curve component. It needs neither the order-two cutoff nor a bound on the number of generators of $I$. Those inputs were needed for equality of ideals at generic curve points; preserving integral closure is a weaker assertion with a broader scope.

Rank six is another nonempty open condition on $W$, witnessed by the original theta quadrics. All the conditions above can therefore be imposed together. Away from $B$, the [existing four-plane degeneracy calculation](endpoint-theta-global-pfaffian-completion.md#additional-base-points-and-their-ruling) gives only finitely many additional reduced points, all in $Z_{\mathrm{sm}}$. There are no new base points on the entry resolution over $B$.

## Finite base length and multiplicity

Suppose $B$ is finite. Its ideal sheaf in $\mathbf P^m$ is generated by the restrictions of endpoint quadrics and cubics. The degree-three part has the same sheaf base: multiply each quadratic generator by all homogeneous coordinates. Choose $m$ general members of this degree-three system. Successively avoiding the finitely many positive-dimensional components of the preceding intersections makes them a regular sequence. Their zero-dimensional complete intersection contains $B$ and has length $3^m$. Therefore

$$
\operatorname{length}B\le3^m\le81.
\tag{9}
$$

The case $m=0$ has the same bound directly. Empty bases contribute zero throughout.

At a smooth point of $Z$, the local multiplicity is one. At a singular cDV point it is two: a general hyperplane section is Du Val, and a cDV germ is a hypersurface whose defining equation has order two. Thus $e(\mathcal O_{Z,p})\le2$.

[Lech's inequality, as stated by Ma–Smirnov in *Uniform Lech's inequality*, Theorem 1](https://arxiv.org/pdf/2203.06739#page=1), gives in dimension three

$$
e(I_p)\le3!\,e(\mathcal O_{Z,p})\,
\operatorname{length}(\mathcal O_{Z,p}/I_p)
\le12\operatorname{length}(\mathcal O_{B,p}).
$$

Summing and using (9) proves (3).

## Original exceptional charge

Still assume $B$ finite. Since $D$ maps to finitely many points of $Z$,

$$
\overline H^2D=\overline H D^2=0.
\tag{10}
$$

Moreover

$$
D^3=\mu,
\qquad L_0^2D=\mu,
\qquad L_0^3=d-\mu.
\tag{11}
$$

For the multiplicity identity, the exceptional scheme of the ordinary blowup at $p$ is $\operatorname{Proj}\operatorname{gr}_{I_p}\mathcal O_{Z,p}$. Its tautological degree is $e(I_p)$: the degree-two leading term of $\operatorname{length}(I_p^n/I_p^{n+1})$ is $e(I_p)n^2/2$. The restriction of $\mathcal O_Y(-D)$ is the tautological $\mathcal O(1)$, so in dimension three its squared first Chern class gives the positive sign in $D^3$. Normalization and further resolution preserve this intersection by the projection formula. The remaining identities follow from (10).

Blow up the additional reduced points of the selected Pfaffian on $Y$. They lie away from $D$ and from the exceptional locus over $Z_{\mathrm{sm}}$. On the resulting smooth model, retain $D$ for its pullback, write $P_i\simeq\mathbf P^2$ for the new exceptional divisors, and put

$$
L=\overline H-D-\sum_iP_i,
\qquad V_W=L^3.
\tag{12}
$$

The six divided entries now give a morphism to $Q^4=\operatorname{Gr}(2,W^*)$. Since the $P_i$ are disjoint from $D$,

$$
\boxed{L^2D=\mu\le972.}
\tag{13}
$$

Thus the entire original exceptional charge is bounded. This includes divisors lying over null curves on $X$: the calculation takes place over the finite scheme on $Z$, so it does not count or bound those curves individually.

## One fixed spinor gives the volume inequality

Let $\mathcal A$ be the pullback of the tautological dual $\mathcal S^*$ from $Q^4$, and let $\mathcal B$ be the other spinor. Let $E$ be the reflexive hull on $X$ determined by the completed matrix. This is the fixed chirality associated with $\mathcal A$. Put

$$
a=Hc_2(E).
$$

The Chern identities on the resolved six-coordinate graph are

$$
c_2(\mathcal A)+c_2(\mathcal B)=L^2,
\qquad Lc_2(\mathcal A)=Lc_2(\mathcal B)=V_W/2.
\tag{14}
$$

If the image is a threefold, the second identity follows from its divisor class on $Q^4$. If its dimension is at most two, both sides are zero by the projection formula.

The [one-ruling calculation](endpoint-theta-global-pfaffian-completion.md#additional-base-points-and-their-ruling) gives

$$
\mathcal A|_{P_i}\simeq\mathcal O\oplus\mathcal O(1),
\qquad P_i c_2(\mathcal A)=0.
\tag{15}
$$

On the complement of the base, $\mathcal A$ agrees with the pullback of $E$. The difference between the pushforward of $c_2(\mathcal A)$ and $c_2(E)$ is supported on curves in the original source base. Every such curve maps to a point of the finite scheme $B$, so its $H$-degree is zero. The additional isolated points do not support a codimension-two cycle. Hence

$$
a=\overline Hc_2(\mathcal A)
=V_W/2+Dc_2(\mathcal A).
\tag{16}
$$

Both spinors are globally generated. Their second Chern classes have nonnegative degree on each component of the effective divisor $D$, as seen by the zero scheme of a general section on that component. Equations (13)–(14) therefore give

$$
0\le Dc_2(\mathcal A)\le DL^2=\mu,
\qquad a\le V_W/2+\mu.
\tag{17}
$$

The [minimum-selector stability criterion](minimum-selector-integral-curve-vertex-bound.md#stability-from-movable-quotients) applies to $E$. Its four canonical sections generate outside codimension two. A nonzero dual section would give a fixed vector in the tautological kernel and force the six-coordinate image into a maximal plane of $Q^4$, contradicting independence of its six support sections. Thus $H^0(E^*)=0$, and stability for small ample perturbations of $H$ gives

$$
a\ge d/4.
\tag{18}
$$

Combining (17) and (18) proves (4). In particular a surface image already gives $d\le3888$ in this finite-entry-base branch.

## Moving-cube specialization

Let a selected rank-six relation $q_0$ belong to an irreducible exact-rank-six component $\mathcal R$. Suppose the moving cube at its general point is at most $V_0$. Choose an integral curve through $q_0$ meeting the required generic open, normalize it, and take the local trait at a point over $q_0$. Trivialize the rank-six support bundle on this trait.

The closure of the generic coordinate graph in $X\times\mathbf P^5$ over the trait is integral and projective, and is flat over the discrete valuation ring. Its special fibre is an effective three-cycle. Over the dense open subset of $X$ where the special coordinate system is defined, the total graph is the graph of a morphism, so the special coordinate graph occurs with multiplicity one. Any other three-dimensional components are effective.

The pullback of $\mathcal O_{\mathbf P^5}(1)$ is nef on every special component. Constancy of its cubic degree in the flat family therefore gives

$$
\boxed{V(q_0)\le V(q_{\mathrm{general}})\le V_0.}
\tag{19}
$$

No flatness of the coordinate-base ideals or spinor hulls is needed. Apply (19) to $q_W$ and then (4) to obtain (5).

This last step combines a generic moving-cube bound with a special fixed-spinor calculation through an explicit graph-specialization inequality. It does not assert that the special family's chirality statement and a whole-component statement $\gamma=0$ hold at the same parameter.

## Endpoint corollary

The finite-entry-base branch of the completed endpoint theta family satisfies

$$
\boxed{H^3\le3984.}
\tag{20}
$$

Choose $q_W$ generally as above, imposing also the [generic base-curve ideal equality](endpoint-theta-global-pfaffian-completion.md#generation-by-a-general-four-plane). The original good-pencil theta relation and this general restriction belong to the same irreducible Pfaffian family; choose a whole rank-six relation component containing that family. If $q_W$ has surface image, (4) already gives $d\le3888$. Otherwise it is a three-dimensional-image witness: its positive-degree base curves have order one, and all its base curves, including null curves, have order at most two by the general-pencil cutoff.

The [witness-transport argument](null-serre-curve-numerical-descent.md#witness-transport) therefore gives generically lci positive-degree base curves and $\gamma=0$ at a general point of the chosen whole component. The [null-Serre numerical theorem, equation (8)](null-serre-curve-numerical-descent.md#result) gives $V_{\mathrm{general}}\le48$, allowing arbitrary non-lci null curves. Equation (19) yields $V_W\le48$, and (4) proves (20). A component with general surface image instead has $V_{\mathrm{general}}=0$ and gives the stronger bound $d\le3888$ by the same specialization. The fixed chirality is used only at the selected Pfaffian; generic evaluation is used only to bound the whole-component moving cube.

## Scope

Integral-closure preservation in (2) applies to both finite and curve entry bases. The numerical bound (4) uses finiteness on the ample model in two places: the original source base curves are $H$-null, and the original exceptional charge is the sum of finitely supported Samuel multiplicities. A positive-dimensional entry base on $Z$ has further intersection terms, so the bound $\mu\le972$ and the resulting volume estimate are not extended to it here.
