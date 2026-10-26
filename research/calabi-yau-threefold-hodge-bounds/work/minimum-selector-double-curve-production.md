# Double-curve production for a minimum selector

Date: 2026-10-25. Status: new actual Cohen–Macaulay curve production and incidence deductions, pending separate mathematical review. Small reduced source curves have a vanishing first cohomology group. A noninvertible conormal quotient then gives an arithmetic-genus bound for small integral lci curves and removes the remaining arithmetic-genus-two source line. A second construction excludes two genus-one lines with the same intrinsic degree-one basepoint, without a transversality or smooth-curve hypothesis. Neither argument assumes that the degree-one curves cover the threefold.

Update, 2026-10-27: the [atomic curve theorem](atomic-selector-curve-effectivity.md) removes the degree cutoff from intrinsic effectivity for integral lci curves and from the genus bound on lci complete-base components. It also extends marked-point exclusion to disjoint intrinsic zero schemes for all integral one-section curves, with no degree or lci restriction. Its general statement retains the required section-count and normal-member hypotheses.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in the actual nonfibred minimum-selector branch. Let $H$ be its integral nef-big minimum positive movable-volume selector, and put

$$
V=H^3\ge730,\qquad r=h^0(X,H).
\tag{1}
$$

The accepted [degree-one curve algebra](minimum-selector-degree-one-curve-algebra.md) gives $p_a(C)\le2$ for every integral curve $C\subset X$ with $HC=1$, together with local planarity, the lci embedding, and the relevant dualizing identities. The accepted general member of $|H|$ is normal Du Val. The [small-Serre theorem](minimum-selector-small-serre-curve.md) excludes an actual rank-two reflexive Serre sequence

$$
0\longrightarrow\mathcal O_X\longrightarrow\mathcal E
\longrightarrow I_D(H)\longrightarrow0,
\qquad h^0(X,\mathcal E)\ge3,
\qquad 4H[D]<V,
\tag{2}
$$

for any nonempty pure Cohen–Macaulay curve $D$.

For any reduced source curve $D$ of total degree $e=H[D]<V/8$, one has

$$
\boxed{H^1(D,H|_D)=0.}
\tag{2a}
$$

No lci or connectedness hypothesis is required in (2a). In particular it applies to each integral component of a positive coordinate base of total carried degree below $V/8$.

For every integral lci source curve of positive degree $e=HC<V/8$, one further has

$$
\boxed{h^0(C,H|_C)\ge1,\qquad p_a(C)\le e.}
\tag{2b}
$$

In particular every integral source curve of degree one actually satisfies

$$
\boxed{HC=1\quad\Longrightarrow\quad p_a(C)\le1.}
\tag{3}
$$

In particular a source degree-one curve is a smooth rational curve, a smooth elliptic curve, or a rational curve with one node or cusp. This includes every component of the complete base, with arbitrary generic base multiplicity.

For every arithmetic-genus-one such curve, the complete intrinsic line bundle $L=H|_C$ has a unique section up to scale. Its divisor is one smooth point, denoted $p(C)$. This point lies in the complete base of $|H|$. Moreover,

$$
\boxed{p(C_1)=p(C_2)\quad\Longrightarrow\quad C_1=C_2}
\tag{4}
$$

for integral arithmetic-genus-one source curves of degree one. The curves may be singular away from their marked point, and distinct curves may have other intersections. A family of these curves is therefore parameterized quasifinitely by its marked points in the complete base; every finite-type family of pairwise distinct integral curves of this kind has dimension at most one.

The source qualification matters. For an integral $A$-line on the possibly singular ample model $Y$, its strict transform can be a nontrivial partial normalization. Statement (3) does not identify the arithmetic genus of that downstairs curve with the source genus.

## A reflexive Serre class on a Cohen–Macaulay curve

We use the following elementary form of the Serre construction. Suppose $D\subset X$ is a pure Cohen–Macaulay curve, generically a local complete intersection. Nef-big vanishing and duality give

$$
H^1(X,-H)=H^2(X,-H)=0.
\tag{5}
$$

Since a Cohen–Macaulay codimension-two subscheme of a smooth threefold has a perfect resolution of length two, local duality and the ideal sequence identify

$$
\operatorname{Ext}^1_X(I_D(H),\mathcal O_X)
\simeq H^0(D,\omega_D(-H)).
\tag{6}
$$

A section on the right that generates $\omega_D(-H)$ at every generic point of $D$ produces an extension as in (2) with $\mathcal E$ reflexive. Here is the depth argument, including the possible non-Gorenstein closed points of $D$. The extension is torsion free. At a closed point of $D$, the ideal $I_D$ has depth two, so the extension has depth at least two. At the codimension-two generic points, the generically generating class is the usual locally free Serre class for a complete intersection. Away from $D$, the extension is locally free. Thus the torsion-free sheaf satisfies $S_2$ everywhere and is reflexive.

Its Chern classes and section count are

$$
c_1(\mathcal E)=H,\qquad c_2(\mathcal E)=[D],
\qquad
h^0(X,\mathcal E)=1+h^0(X,I_D(H))
\ge1+r-h^0(D,H|_D).
\tag{7}
$$

The equality of section counts uses $H^1(X,\mathcal O_X)=0$. Thus neither local freeness at every point nor a full isomorphism $\omega_D\simeq H|_D$ is needed.

## Vanishing on a small reduced curve

First, if $D$ is a connected reduced curve and $L=H|_D$, nefness gives nonnegative degree on every component, and

$$
h^0(D,L)\le H[D]+1.
\tag{7a}
$$

Here is an argument that also handles singular components and nontransverse intersections. A torsion-free rank-one sheaf of degree $d$ on an integral curve has no sections if $d<0$ and has at most $d+1$ sections otherwise: evaluate at $d+1$ distinct smooth points. For a reducible connected curve, choose a component $C$ such that the union $D'$ of the remaining components is still connected. Such a vertex exists in the finite connected intersection graph. Its intersection $Z=C\cap D'$ is nonempty and finite. The kernel of restriction $L\to L|_{D'}$ is $I_{Z/C}\otimes L|_C$, a torsion-free rank-one sheaf of degree $HC-\operatorname{length}Z$. It has at most $HC$ sections. Induction on the number of components proves (7a).

Now suppose a reduced curve $D$ of total degree $e<V/8$ has $H^1(D,H|_D)\ne0$. Choose a nonzero section of $\omega_D(-H)$ and retain only the components on which it is generically nonzero. The resulting reduced subcurve $D_0$ is pure Cohen–Macaulay. Since the dualizing sheaf has no finite-length subsheaf, the chosen section is annihilated by the ideal of $D_0$. Finite-map duality identifies it with a section of $\omega_{D_0}(-H)$, generically generating on every component. If necessary, retain one connected component of $D_0$; call it $D_1$.

The Serre construction (6)–(7) applies to $D_1$, because a reduced curve on the smooth threefold is generically lci. Put $e_1=H[D_1]\le e$. Equation (7a) gives

$$
h^0(X,\mathcal E)\ge r-e_1
>V/6-V/8=V/24\ge3,
\qquad Hc_2(\mathcal E)=e_1<V/4.
\tag{7b}
$$

This contradicts (2), proving (2a). This argument explicitly uses reduced support when selecting $D_0$ and applying (7a). No corresponding statement for an arbitrary nonreduced curve is inferred.

## Producing a double from a first normal jet

Let $C\subset X$ be an integral lci curve with $0<e=HC<V/8$, and write $L=H|_C$. The preceding vanishing gives $H^1(C,L)=0$. Suppose, for contradiction, that also $H^0(C,L)=0$. Riemann–Roch gives

$$
C\text{ is lci},\qquad p_a(C)=e+1,
\qquad H^0(C,L)=H^1(C,L)=0.
\tag{8}
$$

In particular every section of $H$ vanishes on $C$. A general $S\in|H|$ is normal, hence is smooth at the generic point of the curve $C\subset S$. Its defining section therefore has a nonzero first normal jet

$$
j:L^{-1}\longrightarrow N^*_{C/X}.
\tag{9}
$$

The map is injective, because $C$ is integral. Saturate its image by removing the zero-dimensional torsion of its quotient. This gives

$$
0\longrightarrow K\longrightarrow N^*_{C/X}
\longrightarrow J\longrightarrow0,
\tag{10}
$$

where $K,J$ are torsion-free rank-one sheaves and $K/L^{-1}$ has finite length. They need not be line bundles at the singular points of $C$.

Use the degree convention $\deg F=\chi(F)-\operatorname{rank}(F)\chi(\mathcal O_C)$ for a torsion-free sheaf on the integral curve. Lci adjunction gives $\det N_{C/X}=\omega_C$, so

$$
\deg N^*_{C/X}=-2e,\qquad
\deg K\ge-e,\qquad
\boxed{\deg J\le-e<0.}
\tag{11}
$$

The actual quotient in (10) constructs an embedded double directly. Define

$$
I_D=\ker\bigl(I_C\longrightarrow I_C/I_C^2
=N^*_{C/X}\longrightarrow J\bigr).
\tag{12}
$$

This is an ideal sheaf, contains $I_C^2$, and gives a structure sequence

$$
0\longrightarrow J\longrightarrow\mathcal O_D
\longrightarrow\mathcal O_C\longrightarrow0,
\qquad J^2=0.
\tag{13}
$$

Both outer terms are Cohen–Macaulay of dimension one, so $D$ is pure Cohen–Macaulay. At the generic point of $C$, its ideal is equivalent to $(y,x^2)$ for a regular conormal pair $(x,y)$. Hence it is generically lci and

$$
[D]=2[C],\qquad H[D]=2e.
\tag{14}
$$

This construction does not extend a first-order ribbon to higher order and does not replace $J$ by an unproved invertible quotient. In particular it retains the possible noninvertibility at the singular points of $C$.

## The double has a generically generating dualizing section

Tensor (13) by $H|_D$. The quotient is $L$, which has no sections by (8), and the kernel is $J\otimes L$, of degree at most zero. A torsion-free rank-one sheaf of nonpositive degree on an integral projective curve has at most one section. Consequently

$$
h^0(D,H|_D)=h^0(C,J\otimes L)\le1.
\tag{15}
$$

Euler characteristic gives the stronger source of a Serre class:

$$
\chi(D,H|_D)
=\chi(C,L)+\chi(C,J\otimes L)
=\deg J\le-e<0.
\tag{16}
$$

Thus duality supplies a nonzero section

$$
0\ne\eta\in H^0(D,\omega_D(-H)).
\tag{17}
$$

It is generically generating. To prove this, at the generic point the double has algebra $\mathbf C(C)[\epsilon]/(\epsilon^2)$ and its dualizing module is free of rank one. A nongenerating section there is annihilated by the nilpotent ideal. If $\eta$ were such a section, $J\eta$ would vanish generically. The dualizing sheaf of the pure Cohen–Macaulay curve has no zero-dimensional subsheaf, so $J\eta=0$ globally. Finite-map duality for $C\hookrightarrow D$ then puts $\eta$ in

$$
H^0\bigl(D,\mathcal Hom_D(\mathcal O_C,\omega_D(-H))\bigr)
=H^0(C,\omega_C\otimes L^{-1})
=H^1(C,L)^*=0,
\tag{18}
$$

a contradiction.

Equations (6)–(7), (14) and (15) therefore give an actual rank-two reflexive Serre sheaf with

$$
Hc_2(\mathcal E)=2e,\qquad h^0(X,\mathcal E)\ge r.
\tag{19}
$$

Since $r\ge V/6\ge3$ and $8e<V$, this contradicts (2). Thus $h^0(C,L)\ge1$. Together with $H^1(C,L)=0$, Riemann–Roch proves (2b).

Every integral degree-one source curve is lci by the accepted curve algebra. Taking $e=1$ proves (3). In particular arithmetic genus two is impossible even for a generically nonreduced complete-base component, the case left open by the preceding linkage calculation. The generalization to arbitrary $e<V/8$ uses the lci hypothesis explicitly; the stronger genus conclusion is not asserted for arbitrary non-lci source curves.

## Two genus-one curves with the same marked point

Let $C_1,C_2\subset X$ be distinct integral arithmetic-genus-one curves of $H$-degree one, and put $L_i=H|_{C_i}$. The intrinsic curve algebra gives

$$
\omega_{C_i}\simeq\mathcal O_{C_i},\qquad
h^0(C_i,L_i)=1,\qquad H^1(C_i,L_i)=0.
\tag{20}
$$

The unique section of $L_i$ cuts out an effective Cartier divisor of length one. Such a divisor is a smooth reduced point $p(C_i)$. Every global section of $H$ restricts to a multiple of that section, so $p(C_i)\in\operatorname{Bs}|H|$.

Suppose $p(C_1)=p(C_2)=p$. Let

$$
D=C_1\cup C_2,\qquad Z=C_1\cap C_2
\tag{21}
$$

with their scheme-theoretic union and intersection. The intersection is a nonempty finite scheme; arbitrary tangency, intersection multiplicity and additional intersection points are allowed. The exact sequence

$$
0\longrightarrow\mathcal O_D
\longrightarrow\mathcal O_{C_1}\oplus\mathcal O_{C_2}
\longrightarrow\mathcal O_Z\longrightarrow0
\tag{22}
$$

makes $D$ pure Cohen–Macaulay by the depth lemma. It is generically lci, with $H[D]=2$.

After twisting (22), both one-dimensional spaces $H^0(C_i,L_i)$ evaluate to zero in the residue field at $p$. Their difference map to $H^0(Z,H|_Z)$ is therefore not surjective. Since the two $H^1(C_i,L_i)$ vanish, the cohomology sequence gives

$$
H^1(D,H|_D)\ne0,\qquad h^0(D,H|_D)\le2.
\tag{23}
$$

Choose a nonzero dualizing section $\eta\in H^0(D,\omega_D(-H))$. It cannot vanish at the generic point of either component. For example, if it vanishes generically on $C_1$, it is annihilated by the ideal of $C_2$: the product vanishes at both generic points and the dualizing sheaf has no finite-length subsheaf. Such a section belongs to

$$
H^0\bigl(D,\mathcal Hom_D(\mathcal O_{C_2},\omega_D(-H))\bigr)
=H^0(C_2,\omega_{C_2}\otimes L_2^{-1})=0.
\tag{24}
$$

The same argument applies to $C_1$. Thus $\eta$ is generically generating on both components. It produces a reflexive Serre sheaf satisfying

$$
Hc_2(\mathcal E)=2,\qquad h^0(X,\mathcal E)\ge r-1\ge3.
\tag{25}
$$

Again (2) is contradicted. This proves the marked-point injectivity (4), with none of the earlier transverse-nodal-union restrictions.

## Family consequence and remaining task

For a flat family of integral arithmetic-genus-one degree-one curves, the identities in (20) make the pushforward of the restricted polarization a line bundle and make its formation commute with base change. Its relative evaluation cuts out a divisor of length one on every fibre. This divisor is a section of the family, giving the algebraic marked-point map to $X$.

Its image lies in the complete base. After removing repeated parameterizations of the same embedded curve, (4) makes this map quasifinite. Since $|H|$ has no fixed divisor, its base has dimension at most one. Thus every such finite-type family has dimension at most one; if the base is finite, such a family has dimension zero. This does not assert that a tangent vector to the Hilbert scheme integrates, or that the number of components is uniformly bounded.

The actual constructions above give vanishing on every reduced curve of total degree below $V/8$, bound the arithmetic genus of every integral lci curve in that range, eliminate arithmetic-genus-two source lines, and exclude repeated genus-one marked points. Rational witnesses, isolated genus-one witnesses, positive-dimensional base of other degrees, and the remaining scheme multiplicities are not excluded. An absolute bound for the canonical moving defect, complete freeness of $H$, or a smaller movable selector still requires another mechanism.
