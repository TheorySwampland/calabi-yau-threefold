# Elliptic line Cohen–Macaulay triple production

Date: 2026-10-25. Status: a new actual thickening construction and first-jet restriction, pending separate mathematical review. Two independent actual first jets along the remaining unstable elliptic witness produce a pure Cohen–Macaulay triple, even when the primitive triple obstruction is nonzero. Its dualizing section gives a forbidden small Serre curve. Consequently that unstable normal type has at most one independent actual first jet. A square pairing gives a second actual triple construction excluding degree-two positive normal sublines for elliptic curves wholly in the base. Both constructions retain the non-Gorenstein points and do not assume that a ribbon extends primitively.

## Result

Use the actual nonfibred minimum selector $H$ on the smooth strict Calabi–Yau threefold $X$, and put $V=H^3\ge730$ and $r=h^0(X,H)$. Let $C\subset X$ be a smooth elliptic curve with

$$
HC=1,\qquad L=H|_C,
\qquad H^0(X,H)\longrightarrow H^0(C,L)\text{ nonzero}.
\tag{1}
$$

The preceding [normal-bundle theorem](elliptic-line-ribbon-normal-bundle.md#positive-normal-degree-without-a-containing-surface) leaves only the following possible unstable type:

$$
N_{C/X}=M\oplus M^{-1},\qquad
\deg M=1,\qquad M\not\simeq L.
\tag{2}
$$

Let $\mathcal J$ be the image of the actual first-jet restriction

$$
H^0(X,I_C(H))\longrightarrow
H^0(C,N_{C/X}^*\otimes L)
=H^0(C,LM).
\tag{3}
$$

The equality follows because $LM^{-1}$ is a nontrivial degree-zero bundle. The target has dimension two.

**Theorem.** Under (1)–(2),

$$
\boxed{\dim\mathcal J\le1.}
\tag{4}
$$

This bounds the dimension of actual global first jets. The normal derivatives already take values in one line subbundle, so (4) is stronger than their pointwise rank-one statement. No containing surface smooth along $C$ is assumed.

## The actual ribbon and its second conormal module

The quotient $N_{C/X}^*\twoheadrightarrow M^{-1}$ defines an actual Ferrand ribbon $D_2\subset X$. Write $I=I_C$ and $I_2=I_{D_2}$. Its nilpotent ideal is

$$
J=I/I_2=M^{-1},\qquad
0\to M^{-1}\to\mathcal O_{D_2}\to\mathcal O_C\to0.
\tag{5}
$$

Locally, for conormal coordinates $(x,y)$ with $x$ mapping to $J$, one has $I_2=(y,x^2)$. The actual locally free rank-two module

$$
W=I_2/(I I_2)
\tag{6}
$$

therefore has an exact sequence

$$
0\longrightarrow M^{-2}\longrightarrow W
\longrightarrow M\longrightarrow0,
\qquad
\eta\in H^1(C,M^{-3}).
\tag{7}
$$

The subline is generated locally by $x^2$ and the quotient by $y$. Thus $\eta$ belongs to an actual finite conormal module; it is not an independently prescribed formal-neighborhood class.

The nonbase section in (1), together with $H^0(LM^{-1})=H^1(LM^{-1})=0$, gives

$$
h^0(D_2,H|_{D_2})=1,\qquad
\chi(H|_{D_2})=1,\qquad
H^0(D_2,\omega_{D_2}(-H))=0.
\tag{8}
$$

Every global section of $I_C(H)$ actually vanishes on $D_2$: its restriction lies in the zero space $H^0(C,LM^{-1})$. Hence

$$
H^0(X,I_C(H))=H^0(X,I_2(H)).
\tag{9}
$$

Its first jet in (3) consequently lifts through $W\otimes L$.

## Two jets permit a one-point modification

Suppose, contrary to (4), that the actual jets span $H^0(LM)$. Tensoring (7) by $L$ shows that its connecting map

$$
H^0(LM)\xrightarrow{\ \eta\ }H^1(LM^{-2})
\tag{10}
$$

is zero. Let $q\in C$ be the unique divisor of the degree-one bundle $M^2L^{-1}$, and let $g$ be its section. Serre duality identifies (10) with the restriction of the functional $\eta$ on $H^0(M^3)$ to

$$
gH^0(LM)=H^0(M^3(-q)).
$$

Equivalently,

$$
\eta\longmapsto0
\quad\text{in }H^1(M^{-3}(q)).
\tag{11}
$$

Set $K=M^{-2}(q)\simeq L^{-1}$. The pushout of (7) under the canonical inclusion $M^{-2}\hookrightarrow K$ splits by (11). It supplies an actual morphism

$$
\varphi:W\longrightarrow K
\tag{12}
$$

whose restriction to $M^{-2}$ is that inclusion. Away from $q$ it is surjective. There are exactly two possibilities:

* If $\varphi$ is surjective at $q$, its image is $K=L^{-1}$.
* Otherwise both local coefficients vanish at $q$. Since its restriction to $M^{-2}$ has exactly a simple zero, its image is $K(-q)=M^{-2}$, and the induced map to that image is surjective. This latter case splits (7).

Write $K'$ for the image, so $K'=L^{-1}$ or $M^{-2}$. Composing $I_2\to W$ with the surjection onto $K'$ and taking its kernel defines an actual coherent ideal $I_3\subset I_2$. It gives a global curve $D_3\subset X$ with

$$
0\longrightarrow K'\longrightarrow\mathcal O_{D_3}
\longrightarrow\mathcal O_{D_2}\longrightarrow0,
\qquad H[D_3]=3.
\tag{13}
$$

If $K'=M^{-2}$, the curve is a primitive triple, locally given by $(y-a x^2,x^3)$. If $K'=L^{-1}$, it is primitive away from $q$. At $q$, choose a parameter $t$ on $C$ and normalize the surjection so that $y\mapsto1$ and $x^2\mapsto t$. Then

$$
\boxed{
I_3=(x^2-t y,\ xy,\ y^2).
}
\tag{14}
$$

Its local algebra is free over the curve parameter ring with basis $1,x,y$. It is therefore pure Cohen–Macaulay of multiplicity three. The special fibre at $q$ has square-zero radical of dimension two, so the triple is not Gorenstein there. This is the required modification, rather than an inference that the primitive obstruction vanishes.

## The triple has a generically nonzero Serre class

The actual section of $H$ nonzero on $C$ restricts to the generator of the one-dimensional space in (8), and lifts that generator to $D_3$. Tensoring (13) by $H$ therefore gives the exact counts

$$
\begin{array}{c|c|c|c}
K'&\chi(H|_{D_3})&h^0(H|_{D_3})&h^1(H|_{D_3})\\ \hline
M^{-2}&0&1&1\\
L^{-1}&1&2&1.
\end{array}
\tag{15}
$$

Here $LM^{-2}$ has degree minus one, while $LL^{-1}$ is trivial. Duality on the Cohen–Macaulay curve gives a nonzero section of $\omega_{D_3}(-H)$.

It is generically a unit in the dualizing module. Indeed, dualizing (13) gives

$$
0\longrightarrow\omega_{D_2}(-H)
\longrightarrow\omega_{D_3}(-H)
\longrightarrow\omega_C\otimes(K')^{-1}\otimes L^{-1}
\longrightarrow0.
\tag{16}
$$

The left term has no global section by (8). Therefore the nonzero section has a nonzero image in the right term. At the generic point of $C$, the triple algebra is $\mathbf C(C)[x]/(x^3)$ and $K'$ is its socle $(x^2)$. A dualizing section whose restriction to this socle is nonzero generates the generic dualizing module. Its failure to generate can occur only at finitely many points.

Nef-big vanishing gives $H^1(X,-H)=H^2(X,-H)=0$, so the class lifts to an actual Serre extension

$$
0\longrightarrow\mathcal O_X\longrightarrow\mathcal E
\longrightarrow I_{D_3}(H)\longrightarrow0.
\tag{17}
$$

The sheaf $\mathcal E$ is reflexive. The ideal of a pure Cohen–Macaulay curve has depth two at closed points of the smooth threefold; the depth lemma gives depth at least two for $\mathcal E$. The extension is torsion-free and is locally free in codimension two, because its class generates the generic dualizing module. These facts give reflexivity even at the non-Gorenstein point of (14).

Finally, $H^1(X,\mathcal O_X)=0$ and (15) imply

$$
h^0(X,\mathcal E)
=1+h^0(X,I_{D_3}(H))\ge r-1\ge3.
$$

The [small-Serre-curve theorem](minimum-selector-small-serre-curve.md#result) applies to (17) and gives $V\le4H[D_3]=12$, contradicting the actual source range. This proves (4).

## A full-base normal-degree bound

Now let $C$ be a smooth elliptic degree-one curve wholly contained in the base. We prove

$$
\boxed{
M\subset N_{C/X},\quad\deg M>0
\quad\Longrightarrow\quad\deg M=1.
}
\tag{18}
$$

If a positive normal subline has degree $d\ge3$, its Ferrand double has conormal $M^{-1}$ and

$$
\chi(H|_{D_2})=2-d<0,\qquad h^0(H|_{D_2})\le1.
$$

Hence it has a nonzero dualizing section after twisting by $-H$. The kernel of restriction of $\omega_{D_2}(-H)$ to $C$ is $L^{-1}$, which has no sections, so every nonzero such section is generically nonzero. Its reflexive Serre sheaf has at least $r$ sections and degree two, again impossible.

It remains to exclude $\deg M=2$. The normal sequence $0\to M\to N_{C/X}\to M^{-1}\to0$ splits because $H^1(M^2)=0$. Its Ferrand double satisfies $\chi(H|_{D_2})=0$ and $h^0(H|_{D_2})\le1$. A nonzero section would again give a generically nonzero Serre class, so the small-Serre theorem forces

$$
H^0(D_2,H|_{D_2})=H^1(D_2,H|_{D_2})=0.
\tag{19}
$$

Every global section of $H$ therefore vanishes on $D_2$. The module $W$ and its extension (7) are defined exactly as before. At least one actual first jet is nonzero: otherwise every member of $|H|$ would be singular at the generic point of $C$, contradicting the accepted normal Du Val general-section theorem. This actual jet lifts through $W\otimes L$.

The extension class now defines a square bilinear pairing

$$
H^0(LM)\times H^0(M^2L^{-1})\longrightarrow\mathbf C,
\qquad (u,v)\longmapsto\langle\eta,uv\rangle,
\tag{20}
$$

whose two factors both have dimension three. The nonzero actual jet lies in its left kernel, so the right kernel also contains a nonzero section $g$. Let $Z_g$ be its degree-three zero divisor. Pushout along

$$
M^{-2}\xrightarrow{\ g\ }L^{-1}
$$

therefore splits (7), and yields a map $W\to L^{-1}$ with this prescribed restriction. Its image is

$$
K'=L^{-1}(-T),\qquad 0\le T\le Z_g,
\tag{21}
$$

and the map to its image is surjective. Taking the kernel in $I_2$ produces a triple with the structure sequence (13). It is pure Cohen–Macaulay: at a zero of order $m$ of the restricted map after removing the common divisor $T$, its local ideal is

$$
(x^2-t^m y,\ xy,\ y^2),
$$

which is free of rank three over the curve parameter ring; where that restricted map is a unit, it is primitive.

Because $K'\otimes L=\mathcal O_C(-T)$ and (19) is acyclic, the structure sequence gives

$$
H^1(D_3,H|_{D_3})\simeq H^1(C,\mathcal O_C(-T))\ne0,
\qquad h^0(D_3,H|_{D_3})\le1.
\tag{22}
$$

The first group is nonzero even when $T=0$, since $C$ is elliptic. Equation (19) also gives $H^0(\omega_{D_2}(-H))=0$. The dual structure sequence (16) therefore makes every nonzero resulting dualizing section generically a unit on the triple. Its reflexive Serre sheaf has $h^0\ge r$ and $H$-degree three, contrary to the small-Serre theorem. This excludes degree two and proves (18).

The two production results leave degree-one positive normal sublines and semistable normal bundles for a full-base elliptic curve. For the nonbase mismatched unstable type, the actual jet image is now at most one-dimensional. No general movement or fibration assertion is made in those residual cases.
