# Bounded-degree production and the scope of the target

Date: 2026-10-28. Status: new general reductions with complete arguments below, pending separate mathematical review. No uniform production theorem for arbitrary members of the specified Calabi–Yau threefold class is established.

Throughout, a Calabi–Yau threefold means a smooth connected complex projective threefold $X$ satisfying

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
$$

Simple connectedness is not assumed. In particular, a theorem whose definition of “strict Calabi–Yau” includes simple connectedness is not automatically a theorem about the whole class in this unit.

The strongest new conclusions are as follows.

* There is an absolute constant $C_3$ such that every smooth complex projective rationally connected threefold $S$ has $\operatorname{irr}(S)\le C_3$. Consequently, for every smooth projective threefold $X$, uniform boundedness of degrees of maps from $X$ to rationally connected threefolds is equivalent, up to the factor $C_3$, to uniform boundedness of $\operatorname{irr}(X)$. The proof uses the Mori fibre structure of the **target**, with no Calabi–Yau volume bound as an input.
* If a Calabi–Yau threefold $X$ has a generically finite dominant rational map to an uniruled threefold which is not rationally connected, then a smooth projective Calabi–Yau flop model of $X$ admits a genus-one fibration over a surface. Thus $X$ belongs to the already bounded fibre sector. This conclusion is independent of the degree and does not require simple connectedness.
* Canonical Cayley–Bacharach imposes exactly the elementary restriction $e\ge2$ here. Every reduced set of at least two points on $X$ automatically has the required canonical Cayley–Bacharach property. It does not produce an upper bound for $e$.

The companion [covering-family production argument](covering-family-production.md) gives a genuinely sufficient low-degree mechanism: an actual rational fibration by hyperelliptic curves of genus at least two produces a degree-two map to a rationally connected conic bundle, hence falls under the non-general-type normal-closure criterion. A covering family of incidence degree greater than one does not automatically give such a rational fibration.

## Comparison with degree of irrationality

For a smooth projective threefold, put

$$
\begin{aligned}
\operatorname{irr}(X)
&=\min\{\deg f:f:X\dashrightarrow\mathbf P^3
\text{ dominant and generically finite}\},\\
\operatorname{RCirr}(X)
&=\min\{\deg f:f:X\dashrightarrow S
\text{ dominant and generically finite},\ S\text{ smooth projective RC}\}.
\end{aligned}
\tag{1}
$$

Both sets are nonempty by a projective embedding and a general linear projection, and the minima exist because the possible degrees are positive integers. The second invariant is already used, in a different geometric setting, by [Voisin, *On fibrations and measures of irrationality of hyper-Kähler manifolds*, §1, p. 168](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/v64n1a10.pdf).

**Theorem.** There is an absolute $C_3\ge1$ such that

$$
\boxed{\operatorname{RCirr}(X)
\le\operatorname{irr}(X)
\le C_3\operatorname{RCirr}(X)}
\tag{2}
$$

for every smooth complex projective threefold $X$.

### A uniform projection of a Fano fibre

For $1\le r\le3$, choose constants $m_r\in\mathbf Z_{>0}$ and $v_r>0$ such that, for every $r$-dimensional terminal Fano variety $F$ over an algebraically closed field of characteristic zero,

$$
|-m_rK_F|\text{ is birational},
\qquad \operatorname{vol}(-K_F)\le v_r.
\tag{3}
$$

These are [Birkar, *Anti-pluricanonical systems on Fano varieties*, Annals of Mathematics 190 (2019), Theorems 1.2 and 1.6](https://annals.math.princeton.edu/wp-content/uploads/annals-v190-n2-p01-s.pdf), with $\epsilon=1$. Terminal varieties are $1$-lc. The volume theorem there assumes BAB one dimension lower; that hypothesis is known in the dimensions used here, and also follows from [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1, arXiv:1609.05543v2](https://arxiv.org/pdf/1609.05543v2).

Let $Y$ be the image of the map in (3). Resolve its linear system to obtain $a:\widetilde F\to F$, a basepoint-free Cartier moving part $M$, and an effective rational fixed part $G$ with

$$
a^*(-m_rK_F)\sim_{\mathbf Q}M+G.
$$

The map to $Y$ is birational. Therefore

$$
\deg Y=M^r
\le\operatorname{vol}(a^*(-m_rK_F))
=m_r^r\operatorname{vol}(-K_F)
\le m_r^rv_r.
\tag{4}
$$

The inequality follows from monotonicity of volume under adding the effective divisor $G$. General linear projection of $Y$ to $\mathbf P^r$ has degree $\deg Y$. Indeed, a general projection centre is disjoint from $Y$, so it gives a morphism whose pullback of $\mathcal O(1)$ is ample; hence the morphism is finite, and the intersection formula gives its degree.

For $r\le2$ we will use this argument over a field $k=\mathbf C(B)$, where the generic fibre $F$ is smooth and geometrically integral. Its anticanonical line bundle and all its spaces of sections are defined over $k$; these section spaces commute with extension to $\overline k$. Thus the map given by $|-m_rK_F|$ is birational already over $k$, because it becomes birational over $\overline k$. A suitable projection centre can also be chosen over $k$: the good centres form a nonempty open subset of a Grassmannian, and $k$ is infinite. We obtain a $k$-rational map

$$
F\dashrightarrow\mathbf P^r_k
\quad\text{of degree at most}\quad
c_r:=\lceil m_r^rv_r\rceil.
\tag{5}
$$

No rational point of $F$ and no splitting of a conic or del Pezzo surface is required. In particular, this step does not replace a nontrivial generic conic by $\mathbf P^1_k$ birationally.

### Apply the construction to the target

Let $S$ be a smooth projective rationally connected threefold. Its canonical divisor is not pseudoeffective. A terminal threefold Mori programme gives

$$
S\dashrightarrow V\xrightarrow{\pi}B,
$$

where $V$ is terminal, $\pi$ has connected fibres, $-K_V$ is $\pi$-ample, and $b:=\dim B\in\{0,1,2\}$. The base is rationally connected because it is dominated by a rationally connected variety. A smooth projective model of $B$ is therefore rational: a rationally connected curve is $\mathbf P^1$, and a rationally connected complex surface is a rational surface. We may replace the base birationally when discussing function fields.

Put $r=3-b$. If $b>0$, the geometric generic fibre is smooth Fano of dimension $r\le2$: the singular locus of a terminal threefold is finite, and generic smoothness applies over the smooth open part of the base. If $b=0$, $V$ itself is terminal Fano of dimension three. Applying (4)–(5) gives a rational map over $B$

$$
V\dashrightarrow B\times\mathbf P^r
\tag{6}
$$

of degree at most $c_r$. A rational map on the generic fibre spreads to a rational map (6); the degree is unchanged because the corresponding extension of function fields is the same. The target in (6) is rational of dimension three. Consequently

$$
\boxed{\operatorname{irr}(S)\le C_3:=\max\{c_1,c_2,c_3\}.}
\tag{7}
$$

Now choose a degree-$\operatorname{RCirr}(X)$ map $X\dashrightarrow S$ and compose it with the map in (7). Degrees multiply in the tower of function fields, proving the second inequality in (2). The first follows by taking $S=\mathbf P^3$. $\square$

### What the comparison does not preserve

The theorem concerns degrees only. If $L=\mathbf C(X)\supset K=\mathbf C(S)\supset K_0\simeq\mathbf C(t_1,t_2,t_3)$ is the resulting tower, it does **not** prove

$$
\kappa_{\rm exc}(X/K_0)\le\kappa_{\rm exc}(X/K).
\tag{8}
$$

The second map changes the subfield, rather than merely the smooth model of a fixed subfield. Divisorial valuations introduced by its rational map can have extensions exceptional over $X$, and the first map's nonbig extraction support does not control their images. The minimization theorem in [extraction-production.md](extraction-production.md) applies within a fixed subfield and therefore cannot supply (8).

Thus allowing a higher-rank rationally connected target remains useful for the extraction-support condition, even though it does not remove the independent difficulty of producing bounded degree. A universal bound for $\operatorname{RCirr}$ is equivalent to a universal bound for $\operatorname{irr}$; neither has been produced for the unrestricted source class here.

## Uniruled target alternative

**Theorem.** Suppose $X$ is a Calabi–Yau threefold as specified above and

$$
f:X\dashrightarrow S
$$

is dominant and generically finite, where $S$ is a smooth projective uniruled threefold. Then either $S$ is rationally connected, or a smooth projective Calabi–Yau flop model of $X$ admits a genus-one fibration onto a surface. In the second case, the minimal model of the connected generic-fibre base is an Enriques surface.

**Proof.** Suppose $S$ is not rationally connected. Take its maximal rationally connected quotient $S\dashrightarrow B$ and a smooth projective model of $B$. Its base is not uniruled by [Graber–Harris–Starr, *Families of rationally connected varieties*, Corollary 1.4](https://www.math.stonybrook.edu/~jstarr/papers/kmmjams.pdf), and has dimension one or two. If $\dim B=1$, its genus is positive; the dominant rational composite $X\dashrightarrow B$ would pull a nonzero holomorphic one-form back to $X$, contradicting $H^1(X,\mathcal O_X)=0$.

Thus $\dim B=2$. Resolve the composite map and take Stein factorization. After resolving the Stein base and its total space, obtain a connected curve fibration

$$
q:W\longrightarrow B',\qquad a:W\longrightarrow X,
\tag{9}
$$

where $W,B'$ are smooth projective and $B'\to B$ is generically finite. The surface $B'$ is not uniruled: a covering family of rational curves on $B'$ would map to one on $B$, since a generically finite map cannot contract its general member. Hence $\kappa(B')\ge0$ by surface classification.

The general fibre $C$ of $q$ is not rational, since otherwise $W$, and hence $X$, would be uniruled. Subadditivity for curve fibrations gives

$$
0=\kappa(W)\ge\kappa(B')+\kappa(C)\ge0.
\tag{10}
$$

The precise classical input is [Viehweg, *Canonical divisors and the additivity of the Kodaira dimension for morphisms of relative dimension one*, Compositio Mathematica 35 (1977), §8 together with Theorem 1.7](https://www.numdam.org/item/CM_1977__35_2_197_0.pdf). It follows that $C$ has genus one and $\kappa(B')=0$. Pullback of holomorphic forms gives $q(B')=p_g(B')=0$, so the minimal surface underlying $B'$ is Enriques.

For completeness, the conversion of (9) to an actual Calabi–Yau fibration is recorded here. Pull the nowhere-zero three-form on $X$ back to $W$, giving

$$
K_W^\Omega=\sum_i a_iE_i,
\qquad a_i\in\mathbf Z_{>0},
\tag{11}
$$

with support exactly the prime divisors exceptional for $a$. Restriction to a general smooth fibre of $q$ gives

$$
0=2g(C)-2=\deg(K_W|_C)=\sum_i a_i(E_i\cdot C).
\tag{12}
$$

Each horizontal exceptional divisor has strictly positive intersection with $C$, while vertical ones have intersection zero. Consequently every $E_i$ is vertical over $B'$.

Choose a very ample divisor $A$ on $B'$ and let $D=a_*q^*A$. The trace is an integral movable divisor on $X$, and pullback of base sections gives $\kappa(X,D)\ge2$. Conversely, a section of $mD$ viewed as a rational function has no poles at any horizontal prime of $W$: all such primes are represented on $X$, and the traced divisor has coefficient zero there. Its restriction is therefore a regular function on the proper connected generic curve of $q$. Such functions lie in $\mathbf C(B')$. Ratios of all sections of all multiples of $D$ lie in a field of transcendence degree two, proving

$$
\kappa(X,D)=2.
\tag{13}
$$

The accepted movable-divisor MMP and supplied abundance theorem make $D$ nef and semiample after smooth Calabi–Yau flops. This gives the required surface fibration. Its generic fibre is genus one because the map is induced by the same two-dimensional Iitaka field. This is also an instance of the [horizontal extraction argument](horizontal-extraction-tolerance.md). $\square$

The [boundedness of fibre-type Calabi–Yau threefolds](https://arxiv.org/html/2507.00973v1), as accepted in the input, now applies. Neither the covering degree, the Enriques base's chosen polarization, nor any discriminant degree is an extra input to this conclusion.

The weaker bounded-Hodge alternative for non-RC uniruled targets was already available from the inherited finite-fundamental-group rational-image reduction and the bound in the infinite-fundamental-group class, as used in [selector-extraction-bridge.md](selector-extraction-bridge.md#atomicity-gives-the-geometric-condition). The proof here supplies the explicit genus-one/Enriques geometry and its movable divisor. It is a geometric refinement of that alternative, not a newly bounded unrestricted source sector.

Let $\mathcal F$ denote the deformation-and-birational saturation of that bounded fibre sector. For $X\notin\mathcal F$, the theorem gives the useful residual statement

$$
\boxed{\text{every uniruled generically finite rational image of }X
\text{ is rationally connected}.}
\tag{14}
$$

Thus broadening the three-dimensional target from rationally connected to uniruled does not add an uncontrolled residual source class. This argument also shows why the absence of holomorphic one- and two-forms alone must not be used to declare every lower-dimensional image rationally connected: the genus-one/Enriques possibility is allowed, and is handled by a bounded alternative.

## Canonical Cayley–Bacharach has no upper-bound content here

For a generically finite rational map $f:X\dashrightarrow S$ with $H^0(S,K_S)=0$, the trace on top forms is zero. Its reduced general fibre therefore has the Cayley–Bacharach property with respect to $|K_X|$. This is the null-trace argument in [Bastianelli–De Poi–Ein–Lazarsfeld–Ullery, *Measures of irrationality for hypersurfaces of large degree*, arXiv:1511.01359v2, Remark 3.2](https://arxiv.org/pdf/1511.01359v2).

Here is its exact strength when $K_X\simeq\mathcal O_X$. Every section of $K_X$ is $c\Omega$ for a constant $c$, and a nonzero such section vanishes nowhere. If a set $Z=\{x_1,\ldots,x_e\}$ has $e\ge2$, a section vanishing at $e-1$ of its points vanishes at at least one point, hence is the zero section, and therefore also vanishes at the remaining point. Thus **every** such set is canonical Cayley–Bacharach. If $e=1$, the property fails because a nonzero section satisfies the empty vanishing condition and does not vanish at its point.

Consequently this canonical condition is exactly

$$
e\ge2.
\tag{15}
$$

Likewise, $\mathcal O_X$ satisfies birational $0$-very ampleness and fails birational $1$-very ampleness: a one-dimensional section space cannot surject onto the values at two distinct points outside any prescribed proper exceptional subset. The canonical positivity bound in the cited paper therefore also stops at (15). Taking any pluricanonical power does not help, since all those bundles are still trivial.

The zero trace of the actual volume form contains a differential relation between local inverse branches. The argument above does not say that this entire relation is vacuous; it says that its **canonical Cayley–Bacharach consequence** cannot distinguish degree two from arbitrarily large degree and supplies no construction or upper bound. Replacing $K_X$ by an arbitrary polarization would require a new theorem: the trace argument does not give Cayley–Bacharach for that polarization.

## Low degree and specialization

A degree-two rational map to a rationally connected threefold is stronger than the formal lower bound (15). In characteristic zero its function-field extension is Galois, so its normal closure is $\mathbf C(X)$ itself. The [normal-closure criterion](non-general-type-normal-closure.md) therefore supplies $\kappa_{\rm exc}<3$ and the extraction-support theorem bounds the whole class admitting such a map. The companion [covering-family note](covering-family-production.md) produces this situation from hyperelliptic rational curve fibrations, without a bound on their genera. No universal birational involution or hyperelliptic rational fibration has been established for arbitrary $X$.

[Chen–Stapleton, *Fano hypersurfaces with arbitrarily large degrees of irrationality*, arXiv:1908.02803v1, Theorem 1.1 and Proposition C](https://arxiv.org/pdf/1908.02803v1) prove specialization of the minimal degree of a map to a ruled variety. Their degree-of-irrationality statement for Calabi–Yau threefolds assumes simple connectedness explicitly.

There is a useful version within the full class considered here. Suppose a smooth projective family over a pointed smooth curve has very general fibre of degree of irrationality at most $M$, and its special fibre $X_0$ satisfies the specified Calabi–Yau hypotheses. Their Theorem 1.1 and Lemma 1.3 produce a degree-at-most-$M$ map

$$
X_0\dashrightarrow Z\times\mathbf P^1
\tag{16}
$$

for a smooth projective surface $Z$. If the target is not rationally connected, the preceding theorem puts $X_0$ in $\mathcal F$. If it is rationally connected, then $Z$ is a rational surface, so the target is rational and $\operatorname{irr}(X_0)\le M$. Thus

$$
\boxed{X_0\in\mathcal F\quad\text{or}\quad\operatorname{irr}(X_0)\le M.}
\tag{17}
$$

This is a one-way specialization statement with a bounded alternative. It does not produce a uniform bound on the very general members of arbitrary deformation families, and it does not preserve the extraction invariant of a chosen map. In particular, a low-degree map on a special member cannot be propagated to a general member by reversing the cited theorem.

## Remaining production requirement

The current map route asks for an absolute $M$ and, for each $X$ outside the already bounded alternative, a subfield

$$
K\subset\mathbf C(X),\qquad
[\mathbf C(X):K]\le M,
$$

whose smooth projective model is rationally connected and for which $\kappa_{\rm exc}(X/K)<3$.

This note clarifies three separate issues.

1. **Producing the degree bound.** Allowing an arbitrary rationally connected threefold target is equivalent, up to an absolute factor, to bounding the ordinary degree of irrationality. Projective projection gives finite degree for each $X$, but its embedding degree is uncontrolled. Neither the canonical trace condition nor a merely covering family of low-gonality curves supplies the missing uniform bound.
2. **Producing nonbig extraction.** A change from a rationally connected target to $\mathbf P^3$ can change this condition. The target flexibility therefore remains relevant, and the degree comparison must not be used as an extraction-support theorem.
3. **Producing a bounded alternative.** A non-RC uniruled target already yields a genus-one fibration. An actual hyperelliptic rational curve fibration yields a degree-two Galois map and is also sufficient. Producing one of these structures uniformly is a new geometric input, not a consequence of the supplied MMP and abundance statements alone.

No unrestricted degree bound, bounded-family reachability theorem, or alternative absolute Hodge bound follows from the literature mechanisms used here. The original uniform Hodge-sum proposition remains unresolved.
