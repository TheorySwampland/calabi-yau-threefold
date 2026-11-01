# The whole connected elliptic centre

Date: 2026-11-01. Sixth-batch continuation from `bdfb79b`. Blowing up an actual connected configuration of selected smooth elliptic witnesses gives a simultaneous integral nef transform, with its complete ideal and discrepancies retained. The transform has cube $V-m-2$ and canonical intersection two, but its adjoint remains the original pullback. Doubling the whole centre does not repair the canonical-surface gate: a configuration with at least three components forces an exceptional fixed prime, and a two-component configuration has no Du Val doubled-centre member when $V>8$. New deductions await separate mathematical review.

## Actual configuration and scope

Let $X$ be the smooth strict projective CY source, and let $H$ be the actual ample integral minimum selector in the retained finite reduced-base branch. Write

$$
V=H^3,\qquad r=h^0(X,H),\qquad
B_0=\operatorname{Bs}|H|,\qquad\Delta=\ell(B_0).
$$

Assume every original base point has a selected smooth elliptic degree-one witness, with the normal acyclicity used in [the Serre construction](elliptic-serre-operation.md), and retain

$$
r-9\Delta\ge2,\qquad V-\Delta>8\Delta.
$$

Thus the actual normalized first-image fibers have the genus saturation and minimal gluing proved in [elliptic-serre-nef.md](elliptic-serre-nef.md). Their selected components are the supplied smooth elliptic curves; all other components are smooth rational curves. Distinct components meet with minimal constant-term gluing, without additional contact or incidence cycles. The whole reduced graph fiber is an actual source subscheme, and is smooth with one branch at every original base point, as recorded in [elliptic-plane-curve.md](elliptic-plane-curve.md).

Choose an actual connected reduced union

$$
Z=C_1\cup\cdots\cup C_m
$$

of selected witnesses, with $HC_i=1$ and $H|_{C_i}=\mathcal O_{C_i}(p_i)$. Its ideal is the genuine intersection $I_Z=\bigcap_i I_{C_i}$. It need not contain every curve of its first-image fiber, nor every selected curve connected to it through unselected rational components.

The intersection points of these selected curves are away from $B_0$. Connectedness therefore puts them in one actual normalized first-image fiber. Restricting global sections to their degree-one systems shows

$$
\boxed{
U:=H^0(X,HI_Z)=H^0(X,HI_{C_i})\quad\text{for every }i,
\qquad\dim U=r-1.
}
$$

Indeed the rank-one restrictions on adjacent components have proportional nonzero scalar functionals, since their values agree at a nonbase intersection. These proportionalities propagate through the connected configuration.

## The only local centres that occur

At a meeting point of $k$ smooth components, minimal gluing identifies the completed curve ring with tuples of branch power series having a common constant term. Its embedding dimension is $k$. Since it embeds in the smooth threefold, $k\le3$.

For two branches the actual ideal can consequently be written

$$
I_Z=(z,xy)\subset\mathbf C[[x,y,z]].
$$

For three branches it is

$$
I_Z=(xy,xz,yz).
$$

The first is a nodal lci centre. The second is the reduced union of three independent coordinate axes and is not lci. These statements use the full minimal-gluing ring, rather than just pairwise intersection multiplicities.

Let $n_2,n_3$ count these double and triple meeting points within $Z$. The absence of an incidence cycle gives

$$
\boxed{n_2+2n_3=m-1,\qquad p_a(Z)=m.}
$$

The local ideals have integrally closed powers. For $(z,xy)^a$, membership of a monomial $x^u y^v z^w$ is characterized by $u+w\ge a$ and $v+w\ge a$. For $(xy,xz,yz)^a$, the conditions are

$$
u+v\ge a,\quad u+w\ge a,\quad v+w\ge a,\quad u+v+w\ge2a.
$$

For the latter sufficiency, choose exponents at most $a$, bounded by $(u,v,w)$, with total $2a$; their complements in $a$ give the multiplicities of the three quadratic generators. These are the integer points of the respective Newton polyhedra. Thus normalization does not replace the ordinary powers used below by a different source ideal.

## A smooth principalization with the exact canonical divisor

At a node the ordinary blowup has one ordinary double point: its nontrivial chart is $zt=xy$. The other chart is smooth. Its exceptional Cartier divisor has the same coefficients as the relative canonical divisor, so $K=E$.

At a triple-axis point, the chart for the generator $xy$ is

$$
\mathbf C[x,y,u,v]/(yu-xv),\qquad z=yu=xv.
$$

The other two charts have the same form. Hence the blowup is normal and Gorenstein, with three ordinary double points. Its three curve valuations have both ideal order and discrepancy one. Its additional origin valuation has both ideal order and discrepancy two. Again $K=E$ for the complete ideal divisor, including the multiplicity-two origin component.

A projective smooth principalization is explicit: first blow up the $n_3$ triple points, then successively blow up the smooth strict transforms of the components. The remaining nodal charts are resolved by the order of these component blowups. The map to the corresponding ordinary ideal blowup is small and crepant. If

$$
\pi:T\to X,\qquad I_Z\mathcal O_T=\mathcal O_T(-E),\qquad P=\pi^*H,
$$

then the actual divisor equality is

$$
\boxed{K_T=E.}
$$

In particular $E$ is not silently replaced by its reduced support.

The intersection calculation can be made before the small resolutions. After the triple-point blowups let $F$ be the sum of their point exceptionals. The strict curve union has $n_2$ nodes, Euler characteristic $-n_2$, canonical intersection $6n_3$, and normal-determinant degree $2n_2-6n_3$. If $G$ is its subsequent curve exceptional divisor, then $E=2F+G$. The ordinary blowup identities give

$$
\boxed{P^2E=0,\qquad PE^2=-m,\qquad E^3=-2n_2-4n_3=-2(m-1).}
$$

For example, the cubic follows from $F^3=n_3$, $F^2G=0$, $FG^2=-3n_3$, and $G^3=-2n_2+6n_3$. Pullback through the small crepant resolutions preserves these Cartier intersections.

## Simultaneous threshold one is actually nef

Set

$$
M=P-E.
$$

**Theorem.** In the stated actual smooth genus-saturated scope, $M$ is nef. If $V>m+2$, it is nef-big, with

$$
\boxed{
M^3=V-m-2,\qquad K_TM^2=2,\qquad
K_T+M=P.
}
$$

Its complete degree-one system is exactly $H^0(X,HI_Z)=U$.

**Proof of nefness on the exceptional locus.** On each $C_i$, the actual first normal map from $U=H^0(HI_{C_i})$ supplies two generically independent normal sections. For a nodal lci centre these belong to

$$
\mathcal V_i=(N_{Z/X}|_{C_i})^*\otimes H|_{C_i}.
$$

They do so because every member of $U$ vanishes on the whole union, including the neighboring branch at each node. The ruled exceptional component has $M$ equal to the tautological divisor of this rank-two bundle. A bundle on a smooth curve that is generated by its global sections at the generic point is nef: any negative-degree line quotient after a finite cover would kill all the pulled-back generating sections, which is impossible. Hence $M$ is nef on these ruled components.

At a triple point, first perform the indicated point blowup. The moving source line bundle becomes $P-2F$. Its normal derivatives along the strict curve union again give two generically independent sections of the corresponding conormal bundle twisted by $P-2F$. The same argument treats every ruled exceptional component. The strict transform of the point exceptional plane is $\operatorname{Bl}_3\mathbf P^2$, with the three coordinate points as centers, and

$$
M|_{\operatorname{Bl}_3\mathbf P^2}=2h-e_1-e_2-e_3.
$$

This is the basepoint-free conic system through those three points, hence is nef. The curves of the subsequent small crepant resolutions have degree zero against the pulled-back Cartier $M$. This treats every exceptional curve.

**Proof away from the exceptional locus.** A curve not contained in the actual base of $U$ can be avoided by an effective member of $|M|$, so it has nonnegative $M$-degree. Every other source curve $D\not\subset Z$ is a component of the raw first-map fiber defined by $U$. The finite normalization map makes it a component of one of finitely many normalized first-image fibers.

If $D$ belongs to the same normalized fiber as $Z$, minimal gluing permits it to meet the connected subconfiguration $Z$ in at most one point. The ideal of $Z$ restricts there to the reduced maximal ideal on the smooth curve $D$, even when $Z$ has two branches at that point. Thus its normalization contact is at most one, while $HD\ge1$.

If it belongs to a different normalized fiber over the same raw point, it can meet $Z$ only at original base points. At each such point the complete fiber is smooth, and its tangent differs from that of the selected component, since the actual exceptional plane embeds in the normalized target. Each contact therefore has order one. The inherited fiber formula

$$
HD=\#(D\cap B_0)
$$

counts all such points and bounds the contact with $Z$. In both cases, let $m_Z(D)$ be the degree of the effective vanishing divisor defined by $I_Z\mathcal O_{\widetilde D}$. The strict transform has

$$
M\widetilde D=HD-m_Z(D)\ge0.
$$

Together with the exceptional calculation this proves whole-space nefness.

The cube and canonical intersection follow from the displayed intersections. Integral closure of the source powers, or the explicit principalization, identifies the complete section space with $U$. $\square$

The adjoint ring is the original one: $K_T+M=\pi^*H$. Thus its volume is still $V$, while the canonical integer of this pair is $2V-2m-2$. This is an actual simultaneous operation, but its adjoint remains neutral.

## Valence, fixed exceptional primes, and the doubled system

Let $v_i$ be the number of other branches of $Z$ attached to $C_i$, counted at each meeting point. A node contributes one and a triple point contributes two. The rank-two bundle on its normalized ruled exceptional component used in the nefness proof has degree

$$
\deg\mathcal V_i=2-v_i.
$$

For a triple point this formula follows on the point-first model: the normal bundle loses degree two, while the moving line bundle loses degree two, yielding the same contribution of two attachments. Since the two actual normal sections are generically independent, their determinant is nonzero and $v_i\le2$.

Consequently a connected configuration is either an ordinary nodal chain or the isolated configuration of three components meeting at one triple-axis point. In the latter case all three components already have valence two and cannot support another attachment.

Put $Q=P-2E=2M-P$. If $v_i=2$, then $\mathcal V_i$ has degree zero and two generically independent global sections. Their determinant is nowhere zero, so

$$
\mathcal V_i\simeq\mathcal O_{C_i}^{\oplus2}.
$$

The corresponding normalized ruled exceptional component is $C_i\times\mathbf P^1$, with

$$
M|_{E_i}=\operatorname{pr}_2^*\mathcal O_{\mathbf P^1}(1),\qquad
Q|_{E_i}=
\operatorname{pr}_2^*\mathcal O_{\mathbf P^1}(2)
\otimes\operatorname{pr}_1^*(H|_{C_i})^{-1}.
$$

The last bundle has no section because its elliptic factor has degree minus one. This remains true after the birational surface modifications of a small resolution.

**Corollary.** Every valence-two ruled exceptional component is a fixed prime of $|Q|$. In particular, if $m\ge3$, then $|P-2E|$ has no integral member. Its negative locus includes actual elliptic sections $\Gamma$ with

$$
\boxed{M\Gamma=0,\qquad P\Gamma=1,\qquad Q\Gamma=-1,\qquad K_T\Gamma=1.}
$$

The simultaneous operation has moved the elliptic obstruction into its exceptional locus, rather than reducing it to the rational $(-2)$-walls of the one-curve reflection theorem.

For a nodal chain in the nontrivial split-normal scope of [elliptic-plane-curve.md](elliptic-plane-curve.md), adjacent double-curve systems coincide. Since a nodal lci union has $I_Z^2=\bigcap_i I_{C_i}^2$, their common codimension-three system is exactly $H^0(HI_Z^2)$. The fixed-prime conclusion then gives an additional actual source restriction: every section in that common system vanishes to order at least three along each interior component. This assertion is not extended to the ordinary square of the triple-axis ideal, whose symbolic and ordinary squares differ.

## The canonical-surface obstruction for the whole centre

The intersection calculation gives

$$
Q^3=V+4m-16,\qquad Q^2E=8-4m.
$$

Suppose that an actual integral member $S\in|Q|$ is normal with only Du Val singularities. On its crepant surface resolution write $K$ for the canonical class and $B_S$ for the pullback of $E|_S$. Adjunction gives $K=M|_S$, so $K$ is nef, and

$$
\boxed{
K^2=V-m-4,\qquad B_S^2=3m-4,\qquad KB_S=4-m.
}
$$

Here $B_S$ is effective: $S$ is not an exceptional component, since its pushforward has the nonzero class $H$. If $K^2>0$, Hodge index requires

$$
\boxed{(V-m-4)(3m-4)\le(4-m)^2.}
$$

For $m=2$, this requires $V\le8$. For $m=3$, it excludes $V\ge8$ in the positive-square range. For $m=4$, it excludes $V>8$. For $m\ge5$, the negative value $KB_S=4-m$ already contradicts nefness. Thus no connected centre with $m\ge2$ restores the Du Val-member gate in the stated high-volume regime. The fixed-prime theorem gives the stronger absence of any integral member when $m\ge3$.

These statements apply on the actual smooth principalization and retain its complete ideal divisor. They do not apply the one-curve surface reflection after resolving a different surface without recomputing its canonical class.

## Remaining operation

The connected centre is now geometrically explicit: a nodal chain or one triple-axis configuration, with a smooth projective principalization, exact discrepancy divisor, complete source ideal, and a nef threshold-one transform. Its canonical intersection stays equal to two, independently of its length, but its cube and adjoint volume still grow with $V$.

Uniform doubling of this whole centre fails more strongly than the original single-curve gate when there are at least three components. Removing its fixed exceptional primes would change the divisor trace and the adjoint; no nefness or complete CY descent for that altered trace is claimed here. A further operation must address those altered coefficients or replace the connected source configuration, rather than reuse the smooth one-curve reflection theorem on $P-2E$.
