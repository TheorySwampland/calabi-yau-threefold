# Elliptic line ribbon and normal bundle

Date: 2026-10-25. Status: a new actual ribbon exclusion and normal-bundle restriction, pending separate mathematical review. A nonbase elliptic degree-one curve supplies a Serre class on any ribbon arising from a normal subline of degree at least two, or from the degree-one polarization itself. The resulting rank-two reflexive sheaf contradicts the minimum-selector prime-degree bounds. The only possible unstable normal bundle has a degree-one positive summand different from the polarization; a containing surface smooth along the curve excludes this remaining type. Two such smooth elliptic witnesses cannot meet transversely only at their common basepoint. No moving family or fibration is asserted.

## Result and scope

Let $X$ be a smooth strict projective Calabi–Yau threefold in the actual nonfibred minimum-selector branch. Let $H$ be its nef-big minimum positive integral movable-volume selector, and write

$$
f:X\to Y,\qquad H=f^*A,\qquad
V=H^3\ge730,\qquad r=h^0(X,H),
\qquad 0\le c_2(X)H\le2V+24.
\tag{1}
$$

Here $A$ is the actual ample Cartier bundle on the full-ring model. The accepted source bounds give $r\ge122$. Let $C\subset X$ be a smooth embedded elliptic curve such that

$$
HC=1,\qquad
H^0(X,H)\longrightarrow H^0(C,L)\text{ is nonzero},
\qquad L=H|_C.
\tag{2}
$$

Thus $C$ is not wholly in the degree-one base. The degree-one bundle $L$ has a unique section up to scale, with zero divisor a point $p$, so $L\simeq\mathcal O_C(p)$. Every global section of $H$ vanishes at $p$.

**Ribbon exclusion.** There is no embedded primitive ribbon $D\subset X$ supported on $C$ whose nilpotent ideal on $C$ is $L^{-1}$.

**Normal-degree bound.** Without assuming a containing surface, every positive-degree line subbundle $M\subset N_{C/X}$ satisfies $\deg M=1$ and $M\not\simeq L$. In particular, if $N_{C/X}$ is unstable, then it splits as $M\oplus M^{-1}$ for precisely such a degree-one $M$.

**Normal-bundle consequence.** Suppose, additionally, that some $S\in|H|$ contains $C$ and is smooth along all of $C$. Then

$$
\boxed{
0\longrightarrow L^{-1}\longrightarrow N_{C/X}
\longrightarrow L\longrightarrow0
\text{ is non-split},
\qquad N_{C/X}\text{ is semistable of degree zero}.
}
\tag{3}
$$

The smoothness assumptions are part of the statement. The [degree-one witness theorem](minimum-selector-base-line-criterion.md) does not itself supply a smooth embedded lift or a containing member smooth along that lift. No curve-covering or fibration hypothesis is imposed.

## The actual section removes the ribbon Picard obstruction

Suppose a ribbon as above exists. Its structure sequence is

$$
0\longrightarrow J\longrightarrow\mathcal O_D
\longrightarrow\mathcal O_C\longrightarrow0,
\qquad J\simeq L^{-1},\qquad J^2=0.
\tag{4}
$$

It is locally a complete intersection in $X$. Indeed, a primitive ribbon in the smooth threefold is locally given by $(y,x^2)$ for a regular conormal pair $(x,y)$ of $C$. In particular, it is Gorenstein, and ribbon adjunction gives

$$
\omega_D|_C\simeq\omega_C\otimes J^{-1}\simeq L.
\tag{5}
$$

Its arithmetic genus and the degree of $H_D=\mathcal O_X(H)|_D$ are

$$
p_a(D)=2,\qquad\deg H_D=2.
\tag{6}
$$

Restriction equality in (5) alone would not identify $\omega_D$ with $H_D$: a nilpotent Picard ambiguity can lie in $H^1(C,J)$. The actual nonbase section in (2) removes this ambiguity. Tensoring (4) by $H_D$ gives

$$
0\longrightarrow\mathcal O_C\longrightarrow H_D
\longrightarrow L\longrightarrow0.
\tag{7}
$$

The global section of $H$ that is nonzero on $C$ lifts the unique nonzero section of $L$ through (7). Hence $h^0(D,H_D)=2$. Riemann–Roch on the genus-two Gorenstein ribbon gives $\chi(H_D)=1$, and duality gives

$$
h^0(D,\omega_D\otimes H_D^{-1})=h^1(D,H_D)=1.
$$

The line bundle $\omega_D\otimes H_D^{-1}$ restricts to $\mathcal O_C$. Since $H^0(C,J)=0$, its nonzero section restricts to a nonzero constant on $C$. It is therefore a unit on the ribbon, proving

$$
\boxed{\omega_D\simeq H_D.}
\tag{8}
$$

This step uses the actual restriction of a global section. It does not apply to an elliptic curve wholly contained in the base locus.

## Serre construction and the degree-two unstable quotient

Nef-big vanishing and Serre duality give $H^1(X,-H)=H^2(X,-H)=0$. The ideal sequence of the lci ribbon and codimension-two duality consequently identify

$$
\operatorname{Ext}^1_X(I_D(H),\mathcal O_X)
\simeq H^0(D,\omega_D(-H)).
\tag{9}
$$

The unit furnished by (8) gives a locally free Serre extension

$$
0\longrightarrow\mathcal O_X
\xrightarrow{s}\mathcal E
\longrightarrow I_D(H)\longrightarrow0,
\qquad
c_1(\mathcal E)=H,\qquad c_2(\mathcal E)=[D]=2[C].
\tag{10}
$$

The distinguished section $s$ has precisely the codimension-two zero scheme $D$. For use below, the same construction works with a dualizing section that is generically nonzero on every component but has finitely many zeros. In that case $\mathcal E$ is reflexive, possibly singular at those finitely many points. Locally, for the complete-intersection ideal $(a,b)$ and extension representative $u$, it has presentation

$$
0\longrightarrow\mathcal O_X
\xrightarrow{(u,a,b)}\mathcal O_X^3
\longrightarrow\mathcal E\longrightarrow0.
$$

The nonfree locus $V(u,a,b)$ is finite. At its points this presentation gives depth two in the regular three-dimensional local ring; elsewhere the sheaf is free. The extension is torsion-free, hence reflexive. Its Chern classes remain those in (10), and $s$ still has no divisorial zero. Along the generic point of every component of $D$, the sheaf is locally free and $s$ vanishes there. In both cases its discriminant satisfies

$$
\bigl(4c_2(\mathcal E)-c_1(\mathcal E)^2\bigr)H=8-V<0.
$$

The nef Bogomolov inequality in the accepted [minimum-selector pencil argument](minimum-selector-linear-pencil-transfer.md#the-ambient-pencil-kernel) therefore implies that $\mathcal E$ is not $H^2$-slope-semistable. Take a saturated destabilizing line bundle $\mathcal O_X(M)$, with torsion-free quotient $I_Z(B)$, where

$$
B=H-M,\qquad H^2M>V/2,
\qquad c_2(\mathcal E)=MB+[Z].
\tag{11}
$$

The projection of $s$ to this quotient is nonzero. Otherwise $s$ would factor through a section of $\mathcal O_X(M)$. Since $H^2M>0$, that section has a nonempty divisorial zero, contrary to the preceding description of $s$. The quotient projection thus gives an effective nonzero divisor $B_0\in|B|$ containing every curve component of $D$. In the locally free unit-class case it contains the full ribbon scheme as well.

Put $b=H^2B_0=H^2B$. Then $0\le b<V/2$. The codimension-two cycle $[Z]$ is effective, and the nef-big Hodge index inequality gives

$$
2=Hc_2(\mathcal E)
\ge HMB=b-HB^2
\ge b-\frac{b^2}{V}.
\tag{12}
$$

The function $x-x^2/V$ is increasing on $[0,V/2]$. Since $V\ge10$ and $3-9/V>2$, integrality yields

$$
\boxed{0\le H^2B_0\le2.}
\tag{13}
$$

This conclusion does not assume that $B_0$ is movable.

## Both prime-degree bounds exclude the quotient

The actual [positive-prime degree bound](minimum-selector-positive-prime-degree.md#result) gives

$$
H^2T>0\quad\Longrightarrow\quad H^2T\ge r-3
\tag{14}
$$

for every prime divisor $T$. Since $r-3>2$, equations (13)–(14) make every component of $B_0$ $H$-null. Some such component $T$ contains the irreducible curve $C$.

There is also an actual minimum-selector bound on every null-prime centre, recorded in [the exceptional curve-rank theorem](minimum-selector-exceptional-curve-rank.md#minimum-volume-supplies-the-degree-on-each-centre): no prime maps to a point, and if $f(T)=\Gamma$ is a curve, then

$$
A\Gamma\ge r-2.
\tag{15}
$$

Because $HC=1$, the curve $C$ is not contracted. If $C\subset T$, it must dominate $\Gamma$, and projection formula gives

$$
1=HC=\deg(C\to\Gamma)\,A\Gamma\ge r-2,
$$

a contradiction. This proves the ribbon exclusion. The same proof excludes the generically nonzero Serre classes just described, including the case of two degree-one curve components. It removes the null-prime alternative without requiring a generic-period choice or rationality of the centre normalization.

## Positive normal degree without a containing surface

Let $M\subset N_{C/X}$ be a positive-degree line subbundle, with $\deg M=d$. Its dual quotient defines a primitive embedded ribbon with $J=M^{-1}$, locally by the same ideal $(y,x^2)$. Adjunction and Euler characteristic give

$$
\omega_D|_C\simeq M,\qquad p_a(D)=d+1,
\qquad\deg H_D=2,\qquad\chi(H_D)=2-d.
$$

Suppose $d\ge2$. In the exact sequence

$$
0\longrightarrow LM^{-1}\longrightarrow H_D
\longrightarrow L\longrightarrow0,
$$

the left-hand bundle has negative degree, and the actual section of $H$ lifts the unique section of $L$. Thus $h^0(H_D)=1$. Duality gives

$$
h^0(\omega_D\otimes H_D^{-1})=d-1>0.
$$

The kernel of restriction of this last line bundle to $C$ is $L^{-1}$, which has no sections. Every nonzero dualizing section therefore restricts to a nonzero section of $ML^{-1}$ and is generically a unit along the ribbon. It has only finitely many zeros. The preceding reflexive Serre construction and prime-degree contradiction apply, excluding $d\ge2$.

For $d=1$ and $M=L$, the earlier unit-class argument already gives the contradiction. For $d=1$ and $M\ne L$, the degree-zero bundle $LM^{-1}$ is nontrivial, so $h^0(H_D)=1$ and $\chi(H_D)=1$. In this remaining case

$$
H^0(\omega_D\otimes H_D^{-1})=0.
$$

Thus the absence of a Serre class is exact, rather than an omitted lifting argument. We obtain

$$
\boxed{
M\subset N_{C/X},\ \deg M>0
\quad\Longrightarrow\quad \deg M=1,\ M\not\simeq L.
}
$$

Since $\det N_{C/X}=\mathcal O_C$, an unstable normal bundle has an extension $0\to M\to N_{C/X}\to M^{-1}\to0$ with $\deg M>0$. It splits because $H^1(M^2)=0$. Hence the only possible unstable type is $M\oplus M^{-1}$ with $\deg M=1$ and $M\ne L$. In this case

$$
N_{C/X}^*\otimes L=(LM^{-1})\oplus(LM),
$$

and all its global sections lie in the degree-two summand $LM$. Every nonzero first jet therefore has a zero divisor of degree two. A member of $|H|$ containing $C$ with such a jet is singular at those points; a zero jet is singular along $C$. Consequently this remaining unstable type admits no containing member smooth along all of $C$.

## Consequence for the actual normal sequence

Under the additional smooth-containing-surface hypothesis, adjunction on $S$ gives

$$
N_{C/S}=\mathcal O_C(C)\simeq L^{-1},
\qquad \det N_{C/X}\simeq\mathcal O_C,
$$

and hence the exact sequence in (3). If it split, the subbundle $L\subset N_{C/X}$ would dualize to a surjection

$$
I_C/I_C^2=N_{C/X}^*\twoheadrightarrow L^{-1}.
\tag{16}
$$

Taking its kernel in $I_C$ defines an actual embedded primitive ribbon: locally its ideal is $(y,x^2)$. This contradicts the exclusion already proved. Thus its extension class

$$
e\in H^1(C,L^{-2}),\qquad \dim H^1(C,L^{-2})=2,
\tag{17}
$$

is nonzero.

Finally, a positive-degree saturated line subbundle of $N_{C/X}$ cannot map nontrivially into $L^{-1}$. Its map to $L$ is therefore nonzero, so its degree is at most one. If its degree is one, that map is an isomorphism and splits (3). No positive-degree subbundle exists, proving semistability.

## The first-jet alternative remains genuine

The non-split case has a precise first-order description. Put $\mathcal V=N_{C/X}^*\otimes L$. Dualizing (3) and twisting gives

$$
0\longrightarrow\mathcal O_C\longrightarrow\mathcal V
\longrightarrow L^2\longrightarrow0,
\qquad h^0(\mathcal V)=2.
\tag{18}
$$

The connecting map is the nonzero functional on $H^0(L^2)$ corresponding to $e$ under duality. Its one-dimensional kernel determines an effective divisor $\Delta_e\in|L^2|=|2p|$. Equivalently, $\Delta_e$ is the determinant divisor of the two global sections of $\mathcal V$.

The normal sequence itself gives

$$
\boxed{
h^0(N_{C/X})=
\begin{cases}
1,&\Delta_e=2p,\\
0,&\Delta_e\ne2p.
\end{cases}}
\tag{19}
$$

Indeed its connecting map $H^0(L)\to H^1(L^{-1})$ is zero precisely when $e$ annihilates the square of the unique section of $L$. That is exactly the first case in (19). In that case a nonzero normal section is nowhere vanishing by semistability, so $N_{C/X}$ is an extension of $\mathcal O_C$ by $\mathcal O_C$. This extension cannot split: $\mathcal O_C^2$ cannot surject onto $L$, since every section of $L$ vanishes at $p$. Nothing here proves unobstructedness.

For an actual base-ideal interpretation, suppose that first jets of $H^0(X,I_C(H))$ span $H^0(C,\mathcal V)$. If $\Delta_e$ avoids $p$, their two normal derivatives at $p$ are independent. A section of $H$ nonzero on $C$ has a simple tangential zero at $p$. These three derivatives span the cotangent space of the smooth threefold at $p$, so the complete base ideal is the reduced maximal ideal there. In this case (19) says that the elliptic witness is infinitesimally rigid.

If $\Delta_e$ contains $p$, the degree-two linear equivalence forces $\Delta_e=2p$. The normal jet rank at $p$ drops to one, and (19) supplies one infinitesimal curve deformation. The base may have further structure, and that tangent may be obstructed. If the actual first-jet image has dimension only one, even this determinant interpretation of the complete base requires further input.

## Two transverse elliptic witnesses

Suppose two distinct smooth nonbase elliptic degree-one curves $C_1,C_2$ meet transversely only at their common basepoint $p$. Their union $D=C_1\cup C_2$ is a nodal lci curve of arithmetic genus two and $H$-degree two. On each component,

$$
\omega_D|_{C_i}=\omega_{C_i}(p)
\simeq\mathcal O_{C_i}(p)\simeq H|_{C_i}.
$$

The dual graph is a tree with one edge, so a line bundle trivial on both components is trivial on the union: the single nonzero gluing scalar is removed by rescaling one component's trivialization. Therefore $\omega_D\simeq H|_D$. Its unit Serre class gives the same degree-two contradiction. Such a pair of elliptic witnesses cannot occur. No assertion is made here for tangential intersection or an additional intersection point.

The minimum therefore excludes all normal sublines of degree at least two, the polarized degree-one subline, and the stated transverse pair. The remaining semistable normal bundle, or the precise unstable degree-one type above, does not by itself produce a moving family, remove every basepoint, or bound the number of elliptic witnesses.
