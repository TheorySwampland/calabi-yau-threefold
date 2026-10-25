# Null-prime decrease with conic and nodal contraction

Date: 2026-10-25. Status: new application of nonsplit transverse factoriality and four-dimensional parafactoriality to the actual conic-plus-node smoothing, pending separate mathematical review. Extra isolated ordinary curves impose no incidence restriction on specialization once their classes lie in the conic span.

## Result

Assume the setting of [conic-isolated-node-free-lifting.md](conic-isolated-node-free-lifting.md). Thus $g:X\to Z$ contracts one smooth rational conic divisor $E$ and $m$ pairwise disjoint ordinary curves $L_j$ disjoint from $E$, with distinct nodal images outside $C=g(E)\simeq\mathbf P^1$. Near $E$, the map is the reduced-centre conic blowup, and the conic bundle has $N\ge4$ simple reducible fibres.

Let

$$
V_E=\operatorname{span}_{\mathbf Q}
\{[\ell]:\ell\text{ is a component of a fibre of }E\to C\}
\subset N_1(X)_{\mathbf Q},
\tag{1}
$$

and assume $[L_j]\in V_E$ for every $j$. The [span-removal theorem](conic-node-span-removal.md) proves that $Z$ has an actual full projective smoothing.

Suppose also that

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,
\qquad H=g^*D,\quad D=h^*A,
\tag{2}
$$

factors the carried full-ring morphism, where $A$ is ample Cartier and the fibres of $X\to Y$ have dimension at most one. Let $e$ be the number of null primes of $H$ on $X$. Then a full projective smoothing can be chosen so that its sufficiently general smooth fibre $T$ satisfies

$$
\boxed{
e_T\le e-1,\qquad
\Delta S=2N-2+m-2\rho(X/Z)\ge m-4\ge-4.
}
\tag{3}
$$

No condition is imposed on how the surviving null primes meet $C$ or the outside nodes. Under the established nonfibred-source transport hypotheses, the carried Hilbert polynomial and actual minimum volume are preserved. Thus this is an actual admissible removal of cost at most four. If $m\ge4$, the Hodge sum does not decrease.

## Choose a full smoothing with the good free tangent

By [the mixed lifting theorem](conic-isolated-node-free-lifting.md), the deformation base $B=\operatorname{Def}(Z)$ is smooth and the free first-order map is onto

$$
H^0\bigl(C,K_C^2(\Delta_C)\bigr),
\qquad \Delta_C=p_1+\cdots+p_N.
\tag{4}
$$

Sections having simple zeros and nonzero values at every $p_i$ form a nonempty open set in this vector space. Their inverse image is therefore a nonempty open subset of $T_0B$.

The span-removal theorem makes the smooth-fibre locus of $B$ nonempty. Properness of the semiuniversal family makes its complementary discriminant a proper closed analytic subset. Choose a nonzero local analytic function vanishing on that discriminant and take its first nonzero homogeneous term. A tangent vector outside the zero locus of this term defines, in local coordinates on $B$, a line not contained in the discriminant. This condition and the good-free-section condition are simultaneous nonempty open conditions.

Choose such a line and shrink its disk. Every nonzero fibre is smooth, and its free first-order section has simple zeros away from $\Delta_C$ and is nonzero on $\Delta_C$. Extend an ample Cartier line bundle to obtain the actual projective smoothing. In particular the chosen full smoothing retains the first-order coefficient needed below; existence of some other smoothing arc would not alone justify that coefficient.

## Cartier multiples along the conic curve

Complete the chosen projective smoothing and algebraize over its parameter discrete valuation ring, retaining the carried divisor, as in [the free-conic specialization argument](free-conic-null-prime-decrease.md#the-free-coefficient-has-odd-valuation). At the algebraic generic point of $C$, put $k=\mathbf C(C)$ and choose a rational differential $\omega$. If $s$ is the selected free section, the normalized transverse equation is

$$
xy-z^2+a(\epsilon)=0,
\qquad
a(\epsilon)=\epsilon a_1+O(\epsilon^2),
\qquad
a_1=\frac{s}{4\omega^2}\in k^*.
\tag{5}
$$

At each $p_i$, the quadratic differential $s$ has a simple pole because it is nonzero as a section of $K_C^2(\Delta_C)$. Dividing by $\omega^2$ changes valuations by even integers, so $a_1$ is nonsquare in $k$.

Make any finite parameter change needed to define the geometric generic null primes, and then a further quadratic parameter change if necessary. We may write

$$
\epsilon=b u^{2r}+O(u^{2r+1}),\qquad b\in\mathbf C^*,\quad r\ge1.
\tag{6}
$$

The leading coefficient $b a_1$ remains nonsquare. The [nonsplit cA class-group argument](degree-five-conic-null-prime-decrease.md#a-nonsplit-transverse-family-is-rationally-factorial) shows that twice every horizontal Weil divisor is Cartier at the algebraic generic point of $C$. It uses the quadratic splitting field of $b a_1$, the sign action on the split class group, and the norm; it does not replace $k$ by the analytic function field of a disk in $C$.

For any finite list of horizontal divisors, the remaining failure of these Cartier multiples along $C$ is confined to finitely many closed points. Near $C$ there are no other central singularities, since the outside nodes are disjoint from it. The four-dimensional local complete-intersection and parafactorial argument used in [the free-conic proof](free-conic-null-prime-decrease.md#cartier-multiples-after-defining-the-generic-divisors) extends the Cartier multiples across those points.

## The isolated central nodes add no obstruction

At an outside node, the chosen full smoothing has an analytic equation

$$
xy-zw=\sigma(\epsilon),\qquad \sigma\not\equiv0.
\tag{7}
$$

After any finite parameter change, the nonzero series on the right is a unit times a positive power of the new parameter. Thus the four-dimensional total space is either regular or has an isolated singularity at this central node. It is normal and a local complete intersection, and its punctured local spectrum is regular.

A rank-one reflexive sheaf is invertible on that punctured spectrum. [Grothendieck parafactoriality, Stacks Project, Proposition 52.27.6](https://stacks.math.columbia.edu/tag/0F2I), makes its punctured Picard class zero; normality then extends the trivialization across the point. Therefore every horizontal Weil divisor is Cartier there. The same conclusion descends from completion by faithful flatness.

Combining this with the preceding section gives, for every horizontal generic null-prime closure $\mathcal F_i$ on the chosen common finite base change,

$$
2\mathcal F_i\text{ is Cartier near the entire central fibre.}
\tag{8}
$$

The isolated points require no new curve-class condition in this specialization argument. The span condition was used earlier to produce the full smoothing itself.

## Specialization and the uniform cost

The birational map $g$ removes exactly the prime $E$. Its other exceptional components are curves. Thus the $h$-exceptional prime divisors on $Z$ are the $e-1$ strict images $P_1,\ldots,P_{e-1}$ of the other central null primes.

Let $F_{1,\bar\eta},\ldots,F_{q,\bar\eta}$ be the null primes on the geometric generic smooth fibre and take their horizontal closures after the finite change above. Effective-cycle specialization and nefness imply

$$
[\mathcal F_{i,0}]=\sum_{j=1}^{e-1}m_{ij}P_j,
\qquad m_{ij}\ge0.
\tag{9}
$$

Indeed the carried square has degree zero on this cycle, whereas every prime mapping to a surface in $Y$ has positive carried square degree. Equation (8) makes twice each cycle in (9) the restriction of a Cartier divisor on the total family.

On the smooth generic fibre the matrix

$$
D_{\bar\eta}F_{i,\bar\eta}F_{j,\bar\eta}
\tag{10}
$$

is negative definite. A general carried surface cuts the exceptional divisors into independent sums of curves in negative-definite transverse configurations; the fibre-dimension bound persists after shrinking. Flat triple intersection specializes four times (10) to the matrix of the central Cartier restrictions. A linear dependence among the coefficient rows in (9) would put a nonzero vector in its kernel. Hence those rows are independent and $q\le e-1$.

Finally, the mixed Hodge equality gives the middle term in (3), and the span assumption gives

$$
\rho(X/Z)=\dim V_E\le N+1.
\tag{11}
$$

This proves the cost estimate in (3). The standard Cartier extension, basepoint-free continuation and reflexive-floor transport apply to this actual canonical smoothing exactly as in the earlier conic removals. A chain of these steps, interspersed with the accepted nonreplenishing smooth deformations and relative flops, still has at most $e_0\le5$ removals and total additive Hodge loss at most $4e_0\le20$.

The remaining geometric requirement is an actual projective contraction with the stated single conic divisor and disjoint ordinary small locus. The theorem does not cover additional exceptional divisors, nonordinary isolated fibres, or singular exceptional conic surfaces.
