# Cohomology of the complete base scheme

Date: 2026-10-25. Status: new annihilator-quotient Serre construction and scheme-level vanishing, pending separate mathematical review. The argument retains nonreduced curve structure and embedded points. Two actual ambient sections, rather than an intrinsic section bound on the nonreduced curve, supply the necessary Serre sections. Its application controls the complete degree-one base scheme in the stated Chern range; it does not prove that this scheme is empty.

Update, 2026-10-27: the [section-atomic Serre theorem](section-atomic-serre-cohomology.md) proves $H^1(B,H|_B)=0$ for the complete base at every Chern ratio. More generally, $2h^0(I_Z(H))>h^0(H)+1$ suffices without a degree bound. The small-degree theorem below remains useful when only two vanishing sections are available.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in the actual nonfibred minimum-selector branch, and let $H$ be its integral nef-big minimum positive movable-volume selector. Write

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad r=h^0(X,H).
\tag{1}
$$

Let $Z\subset X$ be any closed subscheme of dimension at most one. Let $[Z]_1$ denote its one-dimensional cycle, with the full generic lengths, and set $f=H[Z]_1$. If

$$
h^0(X,I_Z(H))\ge2,\qquad 4f<V,
\tag{2}
$$

then

$$
\boxed{H^1(Z,\mathcal O_Z(H))=0.}
\tag{3}
$$

There is no reducedness, lci, generic Gorenstein or connectedness hypothesis on $Z$. Isolated and embedded points are allowed. The existence of at least two actual sections vanishing on the scheme is essential to this statement.

Let $B$ be the complete base scheme of $|H|$, and let $\beta$ be the established canonical moving defect. Then

$$
H[B]_1\le\beta,
\qquad
\boxed{\beta<V/4\quad\Longrightarrow\quad
H^1(B,\mathcal O_B(H))=0.}
\tag{4}
$$

Using the accepted all-Chern budget, a sufficient numerical condition is

$$
\boxed{c>V+40\quad\Longrightarrow\quad
H^1(B,\mathcal O_B(H))=0.}
\tag{5}
$$

Unlike the previous reduced-curve theorem, (4)–(5) include every generic base multiplicity and all point structure. They concern the original complete base, not the possibly larger base of a chosen coordinate subsystem.

## Removing point structure

First suppose that $Z$ has a one-dimensional component. Let $T\subset\mathcal O_Z$ be its maximal zero-dimensional subsheaf. It is an ideal, and the quotient defines a closed subscheme $D\subset Z$:

$$
0\longrightarrow T\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_D\longrightarrow0.
\tag{6}
$$

The scheme $D$ is pure Cohen–Macaulay of dimension one: its structure sheaf has no zero-dimensional associated points. It retains the one-dimensional cycle of $Z$. Twisting (6) gives

$$
H^1(Z,\mathcal O_Z(H))\simeq H^1(D,\mathcal O_D(H)),
\qquad [D]=[Z]_1.
\tag{7}
$$

Also $h^0(I_D(H))\ge h^0(I_Z(H))$. If $Z$ has dimension zero, (3) holds immediately. Thus it suffices to prove the theorem for a nonempty pure Cohen–Macaulay curve $D$.

## The annihilator quotient is generically Gorenstein

Suppose $H^1(D,\mathcal O_D(H))\ne0$. Curve duality supplies

$$
0\ne\eta\in H^0(D,\omega_D(-H)).
\tag{8}
$$

Let $\mathfrak a=\operatorname{Ann}_{\mathcal O_D}(\eta)$, and define

$$
\mathcal O_{D'}=\mathcal O_D/\mathfrak a.
\tag{9}
$$

Multiplication by $\eta$ embeds $\mathcal O_{D'}$ into $\omega_D(-H)$. The latter is a pure Cohen–Macaulay sheaf of dimension one. Hence $D'$ is a nonempty pure Cohen–Macaulay curve, with no additional zero-dimensional support. It is a closed subscheme of $D$, so

$$
0\le H[D']\le H[D]=f,
\qquad
h^0(X,I_{D'}(H))\ge h^0(X,I_D(H))\ge2.
\tag{10}
$$

The generic local algebra of $D'$ is Gorenstein, even if that of $D$ is not. To see this, fix a retained generic point and let $A$ be the corresponding Artin local algebra over its residue field $K$. Its dualizing module is $\operatorname{Hom}_K(A,K)$, up to a one-dimensional factor. Write $\lambda$ for the functional corresponding to $\eta$. Then

$$
\operatorname{Ann}_A(\eta)
=\{a\in A:\lambda(ab)=0\text{ for every }b\in A\}.
\tag{11}
$$

The functional descends to $A'=A/\operatorname{Ann}_A(\eta)$, and the associative pairing

$$
A'\times A'\longrightarrow K,\qquad
(a,b)\longmapsto\lambda(ab)
\tag{12}
$$

is nondegenerate by construction. Thus $A'$ is an Artin Gorenstein algebra, and the descended functional generates its dualizing module. A coefficient field can be chosen after completion; the Artin calculation and its conclusions are unchanged by that faithfully flat passage.

At a codimension-two point of the smooth threefold, a zero-dimensional Gorenstein quotient of the regular local ring of dimension two is a complete intersection. For instance, the Hilbert–Burch resolution says that its type is one less than the minimal number of generators of its defining ideal; type one gives two generators. Thus $D'$ is generically lci.

Finite-map duality identifies

$$
\omega_{D'}\simeq
\mathcal Hom_D(\mathcal O_{D'},\omega_D).
\tag{13}
$$

The section $\eta$ is a section of $\omega_{D'}(-H)$ under (13), and (12) shows that it generates this sheaf at every generic point. This is the reason a class initially supported in nilpotent layers is sufficient: the actual annihilator quotient retains exactly the corresponding Gorenstein curve structure.

## The actual Serre contradiction

Nef-big vanishing and duality give $H^1(X,-H)=H^2(X,-H)=0$. Since $D'$ is a Cohen–Macaulay codimension-two subscheme of the smooth threefold, local duality and the ideal sequence give

$$
\operatorname{Ext}^1_X(I_{D'}(H),\mathcal O_X)
\simeq H^0(D',\omega_{D'}(-H)).
\tag{14}
$$

The actual section above therefore gives

$$
0\longrightarrow\mathcal O_X\longrightarrow\mathcal E
\longrightarrow I_{D'}(H)\longrightarrow0.
\tag{15}
$$

The sheaf $\mathcal E$ is torsion free. At closed points, the ideal of the Cohen–Macaulay curve has depth two, so the depth lemma gives depth at least two for $\mathcal E$. At the generic curve points, (12) is the locally free Serre class for the complete intersection. Away from the curve, the extension is locally free. Therefore $\mathcal E$ is reflexive of rank two, with determinant $H$ and $c_2(\mathcal E)=[D']$.

Strictness of $X$ gives $H^1(X,\mathcal O_X)=0$. Crucially, the actual vanishing sections in (10) now give

$$
h^0(X,\mathcal E)=1+h^0(X,I_{D'}(H))\ge3.
\tag{16}
$$

The [small-Serre theorem](minimum-selector-small-serre-curve.md#result) forces $V\le4H[D']\le4f$, contradicting (2). This proves (3). No bound for $h^0(D',\mathcal O_{D'}(H))$ was used, and no nilpotent layer was discarded before constructing the annihilator quotient.

## The degree of the complete base

We justify the comparison with the canonical moving defect while retaining the generic scheme length. Take a general normal Du Val member $S\in|H|$. The restriction map

$$
H^0(X,H)/\mathbf C s\simeq H^0(S,K_S)
\tag{17}
$$

is an isomorphism because $H^1(X,\mathcal O_X)=0$. Here $s$ defines $S$.

Let $C$ be a curve component of the complete base. At its generic point, $R=\mathcal O_{X,\eta_C}$ is regular of dimension two. Normality of $S$ implies that its equation $s\in I_B R$ is a regular parameter. The quotient $R/(s)$ is a discrete valuation ring, and the image of the complete base ideal has the form $(t^{m_C})$. Consequently

$$
\operatorname{length}(R/I_B R)=m_C.
\tag{18}
$$

By (17), this same $m_C$ is the multiplicity of $C$ in the fixed canonical part. On the minimal resolution of $S$, write $|K|=|M|+Z_S$ and $a=KZ_S$. Exceptional curves added by the Du Val resolution have canonical degree zero. Thus the entire one-dimensional base cycle satisfies

$$
H[B]_1=a.
\tag{19}
$$

The accepted [canonical defect identity and all-Chern budget](low-chern-quartic-ring-interface.md#the-defect-and-fixed-degree-estimate) give

$$
\beta=a+MZ_S+Q\ge a,
\qquad
\beta\le10-\frac{c-2V}{4},
\tag{20}
$$

where $Q$ is the sum of the squared isolated canonical base multiplicities. The moving part is nef and $Z_S$ is effective, so $MZ_S\ge0$.

Every section of $H$ vanishes on the complete base scheme, so $h^0(I_B(H))=r\ge2$. Equations (19)–(20) and the theorem prove (4). Finally, $c>V+40$ makes the right side of (20) strictly smaller than $V/4$, proving (5).

## A rational thickening consequence

The scheme-level theorem also strengthens the [finite rational thickening obstruction](rational-line-finite-thickening-obstruction.md). In its precise scope, let $C\simeq\mathbf P^1$ be an $H$-line, let an actual containing $S\in|H|$ be smooth along all of $C$, and suppose a compatible primitive $D_5\subset5S$ exists. Its accepted filtration gives

$$
H[D_5]=5,\qquad
\chi(D_5,\mathcal O_{D_5}(H))=0,
\qquad h^0(D_5,\mathcal O_{D_5}(H))\le3.
\tag{21}
$$

The actual defining section of $S$ restricts nontrivially to $D_5$, so its first cohomology is nonzero. But $h^0(I_{D_5}(H))\ge r-3\ge2$ and $20<V$, contradicting (3). Thus the fifth primitive order is forbidden even for a curve wholly in the base. Together with the preceding rank-two restriction case, the forbidden orders are four when the restriction rank is two and five when it is zero or one.

This does not force the first unresolved rational lift to exist. At that stage the actual conormal extension is $0\to\mathcal O(-2)\to W\to\mathcal O(3)\to0$. After twisting by $H|_C=\mathcal O(1)$, its connecting target is $H^1(\mathcal O(-1))=0$. Full first-jet lifting through this sequence therefore imposes no vanishing condition on that extension class. A first-stage quotient modification replaces the added layer by $\mathcal O(-2+T)$ with $T\ge0$; its $H$-twist still has zero first cohomology on $\mathbf P^1$. The elliptic one-point construction does not supply a rational contradiction at this stage.

The new theorem controls the indicated cohomology of the full small base scheme. It does not remove that base, bound its length uniformly, force the later rational lifting obstructions to vanish, or construct a smaller movable selector.
