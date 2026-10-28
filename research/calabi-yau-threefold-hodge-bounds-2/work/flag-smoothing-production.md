# Projective smoothing constraints for the flag target

Date: 2026-10-28. Starting state: `610b294`. Status: the persistent-component argument, marked-centre obstruction, and transverse second-order constraint below are complete deductions from the displayed constructions and stated primary inputs, pending separate mathematical review. The polygon-completion argument is a separate global obstruction. No smoothing or nonsmoothability theorem for the full residual flag threefold is proved.

The [quadratic target](quadratic-apolar-target.md) supplies a reduced projective Gorenstein scheme with the required Hilbert polynomial. The [large obstruction-space estimate](quadratic-graded-lift.md) does not decide whether it has a smoothing component. This note instead tests specific actual families and specific obstruction classes. The standard stellar-unprojection pencil retains components; some proposed simultaneous transverse directions fail already at second order; and affine polygon smoothings cannot be inserted into a fixed high-degree projective cone completion.

## The prescribed flag target

The residual numerical range is

$$
a\ge70,\qquad 3a-2<b\le4a-24.
$$

Use the exact construction in [quadratic-apolar-target.md](quadratic-apolar-target.md#exact-construction). It starts with

$$
\Delta_0=C_m*C_6,
$$

then subdivides selected cross edges and their descendants. The original centres are among

$$
\{u_0,v_0\},\qquad\{u_1,v_1\},\qquad\{u_3,v_3\}.
\tag{1}
$$

The notation there gives $m=6+p$, where

$$
p=a-8-\left\lceil\frac{4a-14-b}{2}\right\rceil.
$$

Since $4a-14-b\le a-13$,

$$
\boxed{m\ge\left\lfloor\frac{a+9}{2}\right\rfloor\ge39.}
\tag{2}
$$

Two pieces of the original complex survive every specified subdivision:

* The tetrahedron $F=\{u_4,u_5,v_4,v_5\}$ contains none of the centres in (1) or their descendants, so it remains a facet.
* The edge $e=\{v_4,v_5\}$ retains its link $C_m$. No original cross centre spans a simplex together with $e$: that would require three vertices of the $C_6$ factor to form a face. The same remains true of the chosen descendant centres.

These observations allow the following arguments to be applied to the entire displayed target family, rather than to an isolated small example.

## A projective unprojection pencil retains a component

Let $\Gamma$ be a Gorenstein simplicial three-sphere, let $\sigma=\{r,s\}$ be an edge, and set

$$
A=\mathbf C[\Gamma],\qquad J=\operatorname{ann}_A(x_rx_s).
$$

The stellar-unprojection ambient ring is

$$
U=A[z,w]/(wz-x_rx_s,\ wJ),
\qquad \deg z=\deg w=1.
\tag{3}
$$

[Böhm–Papadakis, Theorem 1.1](https://arxiv.org/pdf/0912.2151v2#page=2) gives that $U$ is Gorenstein, $z$ is regular, and $U/(z)\simeq\mathbf C[\operatorname{sd}_\sigma\Gamma]$. The affine substitution $z=t\ne0$ used to reverse subdivision is not homogeneous for this grading. It is therefore not a flat family of projective threefolds with the prescribed polarization.

A genuine projective version uses a linear form $\ell\in A_1\oplus\mathbf Cw$ and the hyperplane pencil

$$
z=t\ell,
\qquad
\mathcal R_t=A[w]/(tw\ell-x_rx_s,\ wJ).
\tag{4}
$$

Near $t=0$, this is an actual flat projective family with the same Hilbert polynomial as the subdivided sphere. Indeed, the nonzerodivisor linear forms on the fixed Cohen–Macaulay ring $U$ form an open set containing $z$; hyperplane sections over that open set are flat and have the fixed Hilbert series $(1-t)\operatorname{Hilb}_U(t)$.

**Proposition.** Every fibre of (4) contains, as an irreducible component, the coordinate $\mathbf P^3$ associated with each facet $F$ of $\Gamma$ which does not contain $\sigma$. In particular, the family does not produce an integral endpoint.

**Proof.** Set $w=0$ and all old variables outside $F$ to zero. Since $F$ omits at least one endpoint of $\sigma$, equation (3) gives the quotient

$$
U\longrightarrow\mathbf C[x_i:i\in F][z].
$$

After imposing $z=t\ell$, this becomes $\mathbf C[x_i:i\in F]$ for every $t$. Thus the same coordinate $\mathbf P^3$ is a closed subscheme of every fibre. The nearby fibres are pure of dimension three, so this closed irreducible threefold is a component.

It is not the entire fibre. Choose a facet containing $\sigma$. The corresponding quotient of (4) is a quadric in the variables of that facet and $w$, and has points with $w\ne0$. Those points lie outside the displayed fixed $\mathbf P^3$. Hence the fibre is reducible. $\square$

For the prescribed residual target, the facet in (2) survives the final stellar step, so the last-step unprojection pencil is already excluded as an integral smoothing. More generally, a simultaneous construction which changes only the stellar binomials and retains the old face relations has the same quotient: set every new unprojection variable to zero and all old variables outside this facet to zero. Whenever such a construction is flat, it still retains this component. No assertion that an arbitrary simultaneous unprojection deformation exists is required for this component test.

### Smoothing the seed while fixing the marked centre also fails

There is a precise obstruction to repairing this pencil by simply smoothing its seed while leaving the centre inside the same marked hyperplane.

Let $v=\deg\operatorname{Proj}A$ and let $k$ be the number of facets containing $\sigma$, equivalently the length of its polygon link. The centre

$$
D_0=\operatorname{Proj}(A/J)\subset\operatorname{Proj}A
$$

is the union of those $k$ coordinate three-planes. Thus $\deg D_0=k<v$; a sphere has a facet not containing $\sigma$.

**Proposition.** There is no flat deformation of this pair, with both Hilbert polynomials fixed, in which the general seed is integral and the three-dimensional centre remains a closed subscheme of that seed.

**Proof.** A three-dimensional closed subscheme of an integral threefold has support the whole threefold. Its defining ideal is zero at the generic point, and, as a subsheaf of the structure sheaf of an integral scheme, is torsion-free. The ideal is therefore zero. The subscheme must be the whole seed and must have degree $v$, contradicting the constant centre degree $k<v$. $\square$

In the ambient cone $\operatorname{Proj}A[z]$, this is the obstruction to keeping the unprojection centre in the hyperplane $z=0$ during an integral seed deformation. A successful unprojection repair must change this marked centre geometry; the stellar formula alone does not construct that change.

## An actual second-order constraint along the long polygon

Let $\Delta$ be a flag three-sphere with an edge $e$ whose link is $C_m$, where $m\ge7$. At the generic point of the corresponding coordinate line, the transverse surface algebra is

$$
Q_m=\mathbf C(s)[x_0,\ldots,x_{m-1}]/I_{C_m},
$$

where $s$ is a rational coordinate on the line. Indices below are taken modulo $m$. Its degree-minus-one tangent classes have representatives

$$
\phi_i:\ x_{i-1}x_{i+1}\longmapsto x_i.
$$

For a global degree-zero tangent class $\xi$, write its transverse degree-minus-one part as

$$
\xi_{-1}=\sum_i p_i(s)\phi_i,
\qquad p_i(s)\in\mathbf C(s).
\tag{5}
$$

For the elementary cross-edge directions, these coefficients are linear combinations of the two endpoint coordinates of $e$; absent cross-edge directions simply give zero coefficients.

**Proposition.** If $\xi$ extends to a deformation over $\mathbf C[t]/(t^3)$, then

$$
\boxed{p_i(s)p_{i+1}(s)=0\quad\text{for every }i.}
\tag{6}
$$

Thus the nonzero positions in (5) form an independent set in the cycle and number at most $\lfloor m/2\rfloor$.

**Proof.** The cup-product computation for the polygon cone gives a nonzero class $\phi_i\smile\phi_{i+1}$ for each adjacent pair. When $m\ge7$, these classes have distinct multidegrees and no cancellation relation; all other pairings of the degree-minus-one basis classes vanish. The exceptional six-cycle has opposite-product relations instead. These are the explicit computations in [Altmann–Christophersen, Example 4.3.2 and Proposition 4.7.4](https://arxiv.org/pdf/math/0006139v2#page=27).

For $m\ge7$ there are no tangent classes of transverse degree at most minus two. Consequently the transverse degree-minus-two part of the quadratic obstruction comes only from (5), and is the sum of these independent classes with coefficients $p_i(s)p_{i+1}(s)$. Second-order liftability forces every coefficient to vanish. Since $\mathbf C(s)$ is a field, adjacent coefficients cannot both be nonzero. $\square$

By (2), the prescribed flag target has such an edge with $m\ge39$. A proposed tangent which turns on adjacent available cross-edge directions generically is therefore genuinely obstructed, not merely accompanied by a nonzero obstruction space. This does not exclude a smoothing arc with a different tangent, vanishing first-order transverse coefficients, or essential higher-order terms.

## Affine smoothability does not give the required projective completion

The affine polygon cone $\operatorname{Spec}\mathbf C[C_m]$ is smoothable for every $m$. It is a degenerate cusp, and [Stevens, §3.4](https://arxiv.org/pdf/alg-geom/9512014#page=15) deforms every degenerate cusp to the smoothable hypersurface $T_{23\infty}$. Thus the long polygon in (2) is not a local nonsmoothability obstruction.

Its standard projective completion behaves differently. Put

$$
P_m=\operatorname{Proj}(\mathbf C[C_m][z])\subset\mathbf P^m.
$$

**Proposition.** If an actual flat embedded deformation of $P_m$ smooths its vertex germ, then $m\le9$.

**Proof.** The central surface is Gorenstein with $\omega_{P_m}\simeq\mathcal O_{P_m}(-1)$ and $H^1(\mathcal O_{P_m})=H^2(\mathcal O_{P_m})=0$. Relative Gorensteinness is open. After shrinking the base, extend the central trivialization of $\omega_{\mathcal P/B}(1)$ by cohomology and base change; its nowhere-vanishing property persists by properness. Thus nearby fibres satisfy $-K=\mathcal O(1)$ and $K^2=m$, and their first two structure-sheaf cohomology groups vanish.

A nonnormal curve on a general fibre would have a dominating irreducible component in the proper relative singular locus. Its closure over the parameter curve is flat, and its special fibre contains a curve in $\operatorname{Sing}(P_m)$. That singular locus is a union of lines, all through the vertex. The closure would therefore contain the vertex and force nearby singular points in its neighbourhood, contradicting smoothing of the vertex germ. The general fibre is consequently normal.

The remaining isolated singularities specialize away from the vertex. There the central surface has the ordinary double-crossing equation $xy=0$. The parameter Morse lemma writes a deformation locally as $xy=f(w,t)$. An isolated singularity on a nearby fibre is therefore of type $A_r$. Its minimal resolution $\widetilde P_t$ is crepant and satisfies

$$
K_{\widetilde P_t}^2=m,\qquad q(\widetilde P_t)=p_g(\widetilde P_t)=0.
$$

Noether's formula and $b_2(\widetilde P_t)\ge1$ give

$$
m=12-e(\widetilde P_t)=10-b_2(\widetilde P_t)\le9.
$$

This proves the proposition. $\square$

Accordingly, the affine smoothings for $m\ge10$ cannot extend to this fixed projective completion. Homogenization of an all-orders compatible nonpositive-weight deformation, including the lifted syzygies, is the relevant compactification mechanism in [Pinkham, §4.4](https://www.numdam.org/item/AST_1974__20__1_0.pdf#page=29). Merely checking that a first-order transverse class has nonpositive weight does not supply such an all-orders compactification. In a deformation of the full flag threefold, higher-order terms or different gluing can leave this restricted setting.

## Remaining production problem

The standard projective stellar-unprojection pencil has now been tested as an actual family and fails integrality because of persistent components. Keeping its centre inside an integrally smoothing seed is also impossible with the fixed centre Hilbert polynomial. The long polygon imposes the actual equations (6) on any second-order lift, while its unrestricted affine smoothing remains possible.

A useful full flag smoothing must therefore use further coupled deformation data: it must remove the persistent seed components, supply the required moved centre if unprojection is retained, and satisfy the local obstruction equations without assuming that independently chosen affine smoothings extend to the prescribed completions. No such coupled family, integral canonical endpoint, or incidence with the original smooth-source component is produced here. The full flag-threefold smoothing question and the unrestricted Hodge-bound proposition remain open.
