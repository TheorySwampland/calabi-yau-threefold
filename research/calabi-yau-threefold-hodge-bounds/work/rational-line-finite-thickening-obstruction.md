# Finite thickening obstruction for a rational line

Date: 2026-10-25. Status: new finite-order obstruction and Serre-production criterion, pending separate mathematical review. The argument uses an actual smooth containing section and finite algebraic thickenings inside its multiples. A sufficiently long primitive thickening forces a generically generating dualizing section by Riemann–Roch, without first assuming a subcanonical isomorphism. The minimum-selector Serre theorem then bounds how far the positive normal direction can extend.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in the nonfibred minimum-volume branch, and let $H$ be its actual integral nef-big selector, with

$$
V=H^3\ge730,\qquad r=h^0(X,H).
\tag{1}
$$

Let $C\simeq\mathbf P^1$ be a smooth curve with $HC=1$. Assume that an actual member $S\in|H|$ contains $C$ and is smooth on a neighbourhood of the entire curve. Write $s$ for its defining section and put

$$
\alpha=\operatorname{rank}\bigl(H^0(X,H)\longrightarrow
H^0(C,\mathcal O_C(1))\bigr)\in\{0,1,2\}.
\tag{2}
$$

Adjunction gives $C_S^2=-3$, and the normal sequence is

$$
0\longrightarrow\mathcal O_C(-3)
\longrightarrow N_{C/X}
\longrightarrow\mathcal O_C(1)\longrightarrow0.
\tag{3}
$$

A compatible primitive $m$-fold thickening means a curve $D_m\subset mS$ which is a Cartier divisor of $mS$ near $C$, restricts to the Cartier divisor $C\subset S$, and locally has ideal

$$
I_{D_m}=(v,s^m),
\tag{4}
$$

where $v$ modulo $s$ is a local equation for $C$ in $S$. It is an lci curve on $X$, supported on $C$.

**Theorem.** No such thickening exists for

$$
\boxed{m=6-\alpha.}
\tag{5}
$$

An existing longer compatible thickening would restrict to the forbidden order, so it is excluded as well. In particular:

| Restriction rank $\alpha$ | Actual position of $C$ | Forbidden primitive order |
| --- | --- | --- |
| $2$ | No point of $C$ is a complete basepoint | $4$ |
| $1$ | $C$ meets the complete base at its unique restricted zero | $5$ |
| $0$ | $C$ is wholly in the complete base | $6$ |

The compatible extension $D_m\subset mS$ to $D_{m+1}\subset(m+1)S$ has an actual obstruction

$$
\boxed{\kappa_m(D_m)\in H^1(C,\mathcal O_C(-m-3)).}
\tag{6}
$$

It vanishes exactly when the extension exists. The extension is unique when it exists, because $H^0(C,\mathcal O_C(-m-3))=0$.

If $N_{C/X}\simeq\mathcal O_C(1)\oplus\mathcal O_C(-3)$, the first obstruction vanishes and the unique ribbon $D_2$ exists. Some later obstruction must then be nonzero:

$$
\boxed{\kappa_m(D_m)\ne0
\text{ for some defined stage }2\le m\le5-\alpha.}
\tag{7}
$$

The claim concerns an obstruction at a stage reached by the preceding unique lifts. It does not assume that all the groups in (7) already carry a defined class.

## The actual source of the primitive direction

The restriction of $H$ to $C$ is $\mathcal O_C(1)$. Since $S$ is smooth along $C$, adjunction on $S$ gives

$$
-2=K_SC+C_S^2=1+C_S^2,
\tag{8}
$$

proving (3). A splitting of (3) gives a positive normal direction $\mathcal O_C(1)\subset N_{C/X}$ and its conormal quotient

$$
N_{C/X}^*\twoheadrightarrow\mathcal O_C(-1).
\tag{9}
$$

This quotient defines the first primitive ribbon. It does not by itself define a higher thickening.

In the splitting type $(1,-3)$, every primitive thickening with conormal $\mathcal O_C(-1)$ is compatible with this $S$. Indeed, the surjection (9) is unique up to a scalar, since

$$
\operatorname{Hom}(\mathcal O_C(3),\mathcal O_C(-1))=0.
\tag{10}
$$

The first normal coefficient of $s$ in that quotient is a nonzero constant. On any such thickening, $s$ therefore generates the nilpotent ideal of $C$ by Nakayama's lemma. It follows that $s^m=0$, that its intersection with $S$ is $C$, and locally that its ideal has the form (4). Thus (5) excludes all primitive thickenings in this positive direction, not merely a chosen coordinate presentation.

For an actual smooth rational complete-base component which is generically reduced in the full base and has normal type $(1,-3)$, the containing-section hypothesis is automatic. The [rational first-jet calculation](minimum-selector-degree-one-curve-algebra.md#rational-first-jet-and-normal-bundle) identifies its first-jet bundle with $\mathcal O_C\oplus\mathcal O_C(4)$. Generic rank two forces a nonzero constant component. A general source member consequently has nonvanishing normal derivative at every point of $C$ and is smooth along it.

For a nonbase curve, or a generically thick base curve, the existence of a containing $H$-member smooth along the entire curve remains an explicit hypothesis of this note.

## Filtration of an actual thickening

Assume a compatible $D_m$ exists, and let $J\subset\mathcal O_{D_m}$ be the nilpotent ideal of $C$. The section $s$ generates this ideal with its line-bundle twist, giving

$$
J^j/J^{j+1}\simeq\mathcal O_C(-jH)
\simeq\mathcal O_{\mathbf P^1}(-j),
\qquad0\le j<m.
\tag{11}
$$

It follows directly that

$$
h^0(D_m,\mathcal O_{D_m})=1,
\qquad
H[D_m]=m,
\qquad
p_a(D_m)=\frac{(m-1)(m-2)}2.
\tag{12}
$$

The last identity follows by summing $\chi(\mathcal O_C(-j))=1-j$; the first follows because all the positive nilpotent layers have no global sections.

Let $H_m=\mathcal O_{D_m}(H)$. Twisting (11) gives successive quotients $\mathcal O_C(1-j)$. Therefore

$$
h^0(D_m,H_m)\le2+1=3
\qquad(m\ge2).
\tag{13}
$$

There is also a lower bound supplied by actual ambient sections. Choose $\alpha$ sections whose restrictions to $C$ are independent. Their restrictions to $D_m$, together with $s|_{D_m}$, are independent: the first $\alpha$ are independent modulo $J$, while $s$ is a nonzero section in the first nilpotent layer. Thus

$$
\boxed{\alpha+1\le h^0(D_m,H_m)\le3.}
\tag{14}
$$

The lower bound is the extra input that distinguishes a nonbase witness from a curve entirely in the base.

## A dualizing section forced by finite order

The lci conormal determinant along $C$ has factors $\mathcal O_C(3)$ from $v$ and $\mathcal O_C(-m)$ from $s^m$. Since $K_X=0$,

$$
\omega_{D_m}|_C\simeq\mathcal O_C(m-3).
\tag{15}
$$

Put $F_m=\omega_{D_m}\otimes H_m^{-1}$. Then

$$
F_m|_C\simeq\mathcal O_C(m-4),\qquad
\chi(F_m)=\frac{m(m-5)}2.
\tag{16}
$$

Riemann–Roch and Serre duality on the Gorenstein curve, followed by (14), give

$$
h^0(D_m,F_m)
=\frac{m(m-5)}2+h^0(D_m,H_m)
\ge\frac{m(m-5)}2+\alpha+1.
\tag{17}
$$

The sections whose restriction to $C$ is zero are exactly $H^0(D_m,JF_m)$. Its filtration has quotients $\mathcal O_C(m-4-j)$ for $1\le j<m$. For $m\ge4$, summing their section dimensions yields

$$
h^0(D_m,JF_m)\le\frac{(m-4)(m-3)}2.
\tag{18}
$$

Consequently

$$
\boxed{
\dim\operatorname{im}\bigl(H^0(D_m,F_m)\to H^0(C,F_m|_C)\bigr)
\ge m+\alpha-5.
}
\tag{19}
$$

At $m=6-\alpha$, the right side is one. There is therefore a dualizing section whose restriction to the reduced curve is nonzero. It generates $F_m$ at the generic point of $D_m$; any failure to generate is confined to finitely many closed points. This is stronger than producing a section supported only in a nilpotent layer, which would not give the required reflexive Serre sheaf.

At order four and rank $\alpha=2$, the restriction has degree zero and is a nonzero constant. It is then a unit on all of $D_4$, so $\omega_{D_4}\simeq H_4$. At orders five and six, no such isomorphism is assumed: the generically generating section suffices. Its zero scheme, if nonempty, has length

$$
\deg F_m=m(m-4),
\tag{20}
$$

equal to five and twelve, respectively.

## The actual Serre contradiction

Nef-big vanishing and Serre duality give $H^2(X,-H)=0$. The generically generating section in (19) therefore lifts through the Hartshorne–Serre extension map to an actual exact sequence

$$
0\longrightarrow\mathcal O_X\longrightarrow\mathcal E
\longrightarrow I_{D_m}(H)\longrightarrow0.
\tag{21}
$$

The middle sheaf is reflexive of rank two: the extension has depth at least two, and the dualizing section makes it locally free at the generic point of the curve. Its possible failure to be locally free is finite. It has determinant $H$ and $c_2(\mathcal E)=[D_m]$.

Since $H^1(X,\mathcal O_X)=0$, equations (13) and (21) give

$$
h^0(X,\mathcal E)
=1+h^0(X,I_{D_m}(H))
\ge1+r-h^0(D_m,H_m)\ge r-2.
\tag{22}
$$

Miyaoka nonnegativity and Riemann–Roch give $r\ge V/6$, so this is at least three in the range (1). The accepted [small-Serre theorem for a minimum selector](minimum-selector-small-serre-curve.md#result) now forces

$$
V\le4H[D_m]=4m.
\tag{23}
$$

But $m=6-\alpha\le6$ and $V\ge730$, a contradiction. This proves (5). The proof uses the actual dualizing section obtained from (19); it does not replace agreement of line bundles on $C$ by agreement on the nonreduced thickening.

## The embedded lifting obstruction

We now describe (6) directly. Suppose $D_m\subset mS$ has been constructed. Cover a neighbourhood of $C$ by open sets on which $H$ and the Cartier ideal of $C$ in $S$ are trivial. Let $s_i$ define $S$, and let $v_i$ define $D_m$ in $\mathcal O_{mS}$, so

$$
v_i=a_{ij}v_j\quad\text{on overlaps in }mS,
\tag{24}
$$

with $a_{ij}$ a unit. Lift $v_i$ and $a_{ij}$ arbitrarily to $(m+1)S$. Their discrepancies are multiples of $s_i^m$. Reducing the coefficients modulo the ideal of $C$ gives a Čech cocycle with values in

$$
\mathcal Hom_C\bigl(I_{C/S}/I_{C/S}^2,
\mathcal O_C(-mH)\bigr)
\simeq N_{C/S}\otimes\mathcal O_C(-mH)
\simeq\mathcal O_C(-m-3).
\tag{25}
$$

On triple overlaps the unit-transition discrepancy is multiplied by $v_i$ and vanishes after restriction to $C$, so the coefficients are a cocycle. Changing the local lifts changes it by a coboundary. Its cohomology class is $\kappa_m(D_m)$.

If this class is zero, correct the $v_i$ by multiples of $s_i^m$ to kill the cocycle. The remaining overlap discrepancy is divisible by both $s_i^m$ and $v_j$ and is absorbed by changing the unit $a_{ij}$. The corrected principal ideals consequently glue to a Cartier divisor of $(m+1)S$, with local ambient ideal $(v_i,s_i^{m+1})$. It is the required $D_{m+1}$. Conversely, a global lift gives corrections killing the class. This proves the asserted equivalence between vanishing and existence.

Differences between two such lifts are global sections of the sheaf in (25). This space is zero. Thus each compatible embedded lift is unique when it exists. Every stage here is a finite algebraic thickening inside the actual closed subscheme $(m+1)S$; no formal algebraization assumption is used.

At $m=1$, the cocycle is the extension class of the normal sequence (3), in

$$
\operatorname{Ext}^1_C(\mathcal O_C(1),\mathcal O_C(-3))
=H^1(C,\mathcal O_C(-4)).
\tag{26}
$$

Its vanishing is equivalent to the splitting type $(1,-3)$ and gives the unique $D_2$. Combining the unique lifting process with the forbidden order (5) proves (7). The successive obstruction spaces have dimensions

$$
h^1(C,\mathcal O_C(-m-3))=m+2.
\tag{27}
$$

Thus the split-normal case has a nonzero actual obstruction among the spaces of dimensions four and five when $\alpha=2$, among dimensions four through six when $\alpha=1$, and among dimensions four through seven when $\alpha=0$.

## Scope

The result bounds the order to which an actual positive normal direction can extend, using the minimum-selector exclusion of small Serre curves. It does not construct a higher thickening from normal splitting. In particular, a nonbase witness with restriction rank one may admit a fourth thickening without a subcanonical trivialization; the fifth order is the unconditional forbidden stage proved here. For an entire base curve, the sixth order is forbidden.

The hypothesis of an actual containing $H$-member smooth along the whole rational curve is retained. It holds automatically in the generically reduced complete-base case of normal type $(1,-3)$ described above, but has not been proved for every rational witness. The nonzero obstruction in (7) does not by itself supply a projective flop, a smoothing, or a competing movable polarization.
