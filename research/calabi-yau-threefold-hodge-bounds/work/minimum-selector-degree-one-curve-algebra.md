# Algebra of a degree-one curve on a minimum selector

Date: 2026-10-25. Status: new arithmetic-genus, local-ideal and residual-contact deductions, pending separate mathematical review. The free double and triple bound the arithmetic genus of every degree-one curve, including a curve wholly in the complete base. A finite flat double cover makes the curve Gorenstein and locally planar. On the smooth source, this gives an lci curve and an exact contact calculation; arithmetic genus two is excluded whenever the complete base is generically reduced along that component.

## Result

Use the actual minimum-selector setup of the [degree-one curve criterion](minimum-selector-base-line-criterion.md):

$$
h:X\longrightarrow Y,\qquad H=h^*A,\qquad
V=H^3\ge730,
\tag{1}
$$

where $X$ is a smooth strict projective Calabi–Yau threefold in the nonfibred minimum-volume branch, $Y$ is normal and projective, and $A$ is ample Cartier. The accepted general-section theorem and Reider argument give free $|2H|,|3H|,|2A|,|3A|$. Every degree-one curve has normalization genus at most one by the preceding criterion.

For every integral curve $C\subset Y$ with $AC=1$, one has

$$
\boxed{0\le p_a(C)\le2,\qquad C\text{ is Gorenstein and locally planar}.}
\tag{2}
$$

Its singularities have analytic equations $z^2=t^m$, with $2\le m\le5$; equivalently, the only singularities are $A_1,A_2,A_3,A_4$. Their total normalization defect satisfies

$$
\boxed{\delta(C)=p_a(C)-g(C^\nu)\le2.}
\tag{3}
$$

Write $L=A|_C$. Then

$$
\boxed{H^0(C,\omega_C\otimes L^{-1})=0,
\qquad h^0(C,L)=2-p_a(C).}
\tag{4}
$$

In particular, an arithmetic-genus-two degree-one curve is wholly contained in $\operatorname{Bs}|A|$.

The same conclusions hold for every integral curve $\Gamma\subset X$ with $H\Gamma=1$. Such a curve is an lci subscheme of the smooth threefold, and

$$
\boxed{\operatorname{Ext}^1_X(I_\Gamma(H),\mathcal O_X)=0.}
\tag{5}
$$

Thus a reduced integral degree-one curve, including a singular one, cannot produce a nontrivial determinant-$H$ Hartshorne–Serre extension.

Suppose now that $\Gamma$ is a component of the complete base of $|H|$ and the complete base is generically reduced along $\Gamma$. For two general members of $|H|$, let $R$ be the curve residual to $\Gamma$ in their complete intersection. Then

$$
\boxed{\operatorname{length}(\Gamma\cap R)=4-2p_a(\Gamma).}
\tag{6}
$$

Connectedness of this complete intersection excludes $p_a(\Gamma)=2$. Consequently

$$
\boxed{
\text{a generically reduced degree-one base component has }p_a\le1;
\quad p_a=2\text{ forces generic nonreducedness of the complete base}.
}
\tag{7}
$$

The last part gives a separate normal-bundle and first-jet bound for a smooth rational component in this generically reduced scope. None of these statements supplies a projective contraction or a fibration.

## Two pencils bound arithmetic genus

The elementary curve argument works more generally. Let $C$ be any integral projective complex curve, and let $L$ be a degree-one line bundle for which $2L$ and $3L$ are globally generated. Choose two generating sections in each system. They define finite maps

$$
f_2:C\longrightarrow\mathbf P^1,\qquad
f_3:C\longrightarrow\mathbf P^1,
\qquad \deg f_2=2,\quad\deg f_3=3.
\tag{8}
$$

The joint map $f=(f_2,f_3)$ is finite and birational onto its integral image $D\subset\mathbf P^1\times\mathbf P^1$. Indeed, the extension degree of function fields for $C\to D$ divides both two and three. The curve $D$ has bidegree $(3,2)$, hence arithmetic genus two.

The finite birational map gives

$$
0\longrightarrow\mathcal O_D\longrightarrow f_*\mathcal O_C
\longrightarrow Q\longrightarrow0,
\qquad \dim\operatorname{Supp}Q=0.
\tag{9}
$$

Taking Euler characteristics yields

$$
p_a(C)=2-\operatorname{length}Q\le2.
\tag{10}
$$

This bounds the arithmetic genus of the original curve, not only that of its normalization. Its lower bound is $p_a(C)=h^1(C,\mathcal O_C)\ge0$.

## The finite flat double cover

An integral curve is Cohen–Macaulay. The finite module $(f_2)_*\mathcal O_C$ is torsion free over the smooth curve $\mathbf P^1$, hence locally free of rank two. Thus $f_2$ is finite flat.

In characteristic zero, half the trace splits off the unit summand. Writing $g=p_a(C)$, the Euler characteristic determines the other summand:

$$
(f_2)_*\mathcal O_C
\simeq\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-g-1).
\tag{11}
$$

The trace-zero generator squares into the unit summand. The cover is therefore specified by

$$
b\in H^0(\mathbf P^1,\mathcal O(2g+2)),
\qquad z^2=b(t)
\tag{12}
$$

in a local trivialization. The primary reference for this finite flat double-cover algebra, without normality of the covering variety, is [Fantechi–Franciosi–Pardini, *Deformations of semi-smooth varieties*, §4.1, printed p. 12](https://pagine.dm.unipi.it/franciosi/lavori/surfdef_rev.pdf#page=12). Here flatness and the splitting degree have been established directly for the actual curve.

The equation (12) realizes $C$ as a Cartier divisor in the total space of $\mathcal O_{\mathbf P^1}(g+1)$. Adjunction on this smooth surface gives

$$
\boxed{\omega_C\simeq f_2^*\mathcal O_{\mathbf P^1}(g-1).}
\tag{13}
$$

In particular $C$ is Gorenstein and locally planar. Since $f_2^*\mathcal O(1)=2L$, its dualizing sheaf is $-2L$, $\mathcal O_C$, or $2L$ as $g=0,1,2$, respectively.

At a branch zero of order $m$, a local unit has a square root in the completed complex local ring. Thus the singularity is $z^2=t^m$. Its normalization defect is $\lfloor m/2\rfloor$: for odd $m$ this is the gap count of the cusp semigroup, and for even $m$ it is the intersection multiplicity of the two local branches. The total defect is at most $p_a(C)\le2$, so a singular point has $2\le m\le5$. This proves (2)–(3), with at most two singular points.

## The degree-one section and dualizing section

For $g=0$ or $1$, the line bundle $\omega_C\otimes L^{-1}$ has negative degree, so it has no section.

Suppose $g=2$. Equation (13) gives $\omega_C\simeq2L$. If $L$ had a nonzero section, its degree-one effective Cartier divisor would be a reduced smooth point $p$, and $L\simeq\mathcal O_C(p)$. Riemann–Roch and duality on the Gorenstein curve give

$$
h^0(C,\omega_C(p))=2=h^0(C,\omega_C).
\tag{14}
$$

The natural inclusion identifies these section spaces and makes $p$ a basepoint of $\omega_C(p)=3L$, contrary to global generation. Therefore $h^0(C,L)=0$, and

$$
H^0(C,\omega_C\otimes L^{-1})=H^0(C,L)=0.
\tag{15}
$$

This proves the vanishing in (4) in every case. Serre duality gives $H^1(C,L)=0$, and Riemann–Roch then gives $h^0(C,L)=2-g$. If $L$ is restricted from $A$ or $H$ and $g=2$, every global degree-one section restricts to zero. Hence the curve lies in the complete base.

Applying this argument to $A|_C$ proves the downstairs statement without any assumption on the singularities of $Y$. Applying it directly to $H|_\Gamma$ proves the same intrinsic assertions for every integral source curve of degree one. Alternatively, $\Gamma\to h(\Gamma)$ is finite birational by the degree-one identity, so the source curve is a partial normalization of its downstairs image.

## The source curve is lci and has no Serre extension

The local planarity just proved makes every integral degree-one $\Gamma\subset X$ an lci curve. Here is the local embedded argument. Its completed local ring has embedding dimension at most two. In the completed regular local ring of the smooth threefold, its ideal therefore contains an element with nonzero linear part. Quotienting by that regular parameter leaves a two-dimensional regular local ring. The remaining height-one ideal has Cohen–Macaulay quotient, hence is principal: its ideal module has projective dimension zero by Auslander–Buchsbaum and rank one. Thus the original ideal is generated by a regular sequence of length two. The same property descends from completion.

Codimension-two lci duality and $\omega_X\simeq\mathcal O_X$ identify

$$
\mathcal Ext^2_X(\mathcal O_\Gamma(H),\mathcal O_X)
\simeq\omega_\Gamma(-H),
\tag{16}
$$

with the other local Ext sheaves zero. Nef-big vanishing and Serre duality give

$$
H^1(X,-H)=H^2(X,-H)=0.
\tag{17}
$$

The ideal sequence and (16)–(17) consequently yield

$$
\operatorname{Ext}^1_X(I_\Gamma(H),\mathcal O_X)
\simeq H^0(\Gamma,\omega_\Gamma(-H))=0.
\tag{18}
$$

The lci and global Ext assertions here use the smooth ambient source. The intrinsic Gorenstein and planar assertions apply downstairs as well, but no lci embedding into a singular $Y$ is inferred.

A nonreduced Serre curve would require a separate construction. For example, a primitive $m$-fold thickening of a smooth rational curve with conormal line $\mathcal O_{\mathbf P^1}(-1)$ would have successive structure-sheaf quotients $\mathcal O(-j)$, $0\le j<m$, and therefore

$$
p_a(D)=\frac{(m-1)(m-2)}2,\qquad
H[D]=m,\qquad
\omega_D|_\Gamma\simeq\mathcal O_{\mathbf P^1}(m-3).
\tag{18a}
$$

The determinant-$H$ dualizing condition can first match this filtration at $m=4$, giving arithmetic genus three and degree four. A positive $\mathcal O(1)$ normal summand supplies only the first infinitesimal direction; it does not construct this fourth thickening or identify $\omega_D$ with $\mathcal O_D(H)$ on the full nonreduced curve. Those higher-neighbourhood and dualizing conditions remain additional inputs.

## Residual contact along a reduced base component

Let $\Gamma\subset X$ be an integral degree-one component of the complete base, and suppose its base ideal equals $I_\Gamma$ at the generic point of $\Gamma$. Since $\Gamma$ is lci, the first normal jet is a map

$$
j:H^0(X,H)\longrightarrow
H^0\bigl(\Gamma,N_{\Gamma/X}^*\otimes H|_\Gamma\bigr).
\tag{19}
$$

The generic-reducedness hypothesis says that these sections span the rank-two bundle generically. Two general sections $s_1,s_2$ therefore have a nonzero determinant

$$
\Delta\in H^0\bigl(\Gamma,
\det N_{\Gamma/X}^*\otimes\mathcal O_\Gamma(2H)\bigr)
=H^0\bigl(\Gamma,\omega_\Gamma^{-1}(2H)\bigr).
\tag{20}
$$

Its zero divisor has length

$$
\deg\bigl(\omega_\Gamma^{-1}(2H)\bigr)
=4-2p_a(\Gamma).
\tag{21}
$$

The complete system has no fixed prime divisor, so two general sections form a regular sequence and define a pure complete-intersection curve $Z$. Let $R$ be the scheme linked to $\Gamma$ in $Z$, with ideal $I_R=I_Z:I_\Gamma$. Locally write

$$
I_\Gamma=(u,v),\qquad
\begin{pmatrix}s_1\\s_2\end{pmatrix}
=\begin{pmatrix}a&b\\c&d\end{pmatrix}
\begin{pmatrix}u\\v\end{pmatrix}.
\tag{22}
$$

The two-by-two complete-intersection colon identity is

$$
(s_1,s_2):(u,v)=(s_1,s_2,ad-bc).
\tag{23}
$$

One way to see the reverse inclusion, in addition to the immediate adjugate inclusion, is to compare the two Koszul resolutions: on their last terms the comparison is multiplication by $ad-bc$, and complete-intersection duality identifies its image with the annihilator of $(u,v)/(s_1,s_2)$. Modulo $I_\Gamma$, equation (23) says exactly that $I_R\mathcal O_\Gamma$ is the ideal of the determinant divisor (20). Thus $\Gamma\cap R$ is this effective Cartier divisor, proving (6).

If $p_a(\Gamma)=2$, the determinant has degree zero and is nowhere zero. Equation (23) then makes $\Gamma$ a disjoint connected component of $Z$. This is impossible. Indeed, the Koszul resolution

$$
0\longrightarrow\mathcal O_X(-2H)
\longrightarrow\mathcal O_X(-H)^{\oplus2}
\longrightarrow I_Z\longrightarrow0
\tag{24}
$$

and nef-big vanishing give $H^1(X,I_Z)=0$, using $H^1(X,-H)=H^2(X,-2H)=0$. Therefore

$$
H^0(Z,\mathcal O_Z)=\mathbf C.
\tag{25}
$$

Moreover $H[Z]=V>1=H\Gamma$, so $Z$ has a nonempty residual part. A disjoint component contradicts (25). This proves (7): a genus-two degree-one curve must occur with a generically nonreduced complete base.

## Rational first jet and normal bundle

Assume further that $\Gamma\simeq\mathbf P^1$ is smooth. Adjunction gives $\det N_{\Gamma/X}\simeq\mathcal O_{\mathbf P^1}(-2)$. Write its splitting as

$$
N_{\Gamma/X}\simeq
\mathcal O(a)\oplus\mathcal O(-2-a),\qquad a\ge-1.
\tag{26}
$$

The first-jet bundle is

$$
N_{\Gamma/X}^*\otimes H|_\Gamma
\simeq\mathcal O(1-a)\oplus\mathcal O(3+a).
\tag{27}
$$

If $a>1$, all global first jets lie in the second summand and cannot span rank two generically. Hence generic reducedness forces

$$
\boxed{N_{\Gamma/X}\simeq
\mathcal O(-1)^{\oplus2},\quad
\mathcal O\oplus\mathcal O(-2),\quad\text{or}\quad
\mathcal O(1)\oplus\mathcal O(-3).}
\tag{28}
$$

In each case the bundle (27) has six sections. Its jet kernel is exactly $H^0(X,I_\Gamma^2(H))$, so

$$
\boxed{\operatorname{codim}_{H^0(X,H)}H^0(X,I_\Gamma^2(H))\le6.}
\tag{29}
$$

For a general member of $|H|$, the component of its first jet in $\mathcal O(1-a)$ is nonzero. The common zero divisor of both normal derivatives consequently has length at most $1-a\le2$. These are precisely the points where that member is singular along the smooth curve $\Gamma$, counted by first-jet vanishing. This does not bound the ADE type at an individual point.

If a general member is smooth along all of $\Gamma$, the familiar normal sequence is

$$
0\longrightarrow\mathcal O_{\mathbf P^1}(-3)
\longrightarrow N_{\Gamma/X}
\longrightarrow\mathcal O_{\mathbf P^1}(1)
\longrightarrow0.
\tag{30}
$$

The argument above obtains (28) even when the general member has the allowed isolated singular points on $\Gamma$. The contact length in (6) is four in this rational case.

## The exceptional class in the moving surface

There is a concrete reason that the [moving Noether–Lefschetz theorem](birational-moving-noether-lefschetz.md#actual-minimum-selector) does not by itself turn this curve into a positive-degree divisor on $X$.

Keep the smooth rational curve, and assume that the complete base ideal equals $I_\Gamma$ on a neighbourhood of the entire curve. Blow it up:

$$
\pi:W=\operatorname{Bl}_\Gamma X\longrightarrow X,
\qquad E\text{ exceptional},\qquad
P=\pi^*H,\quad M=P-E.
\tag{31}
$$

The transformed system is free near $E$. A general source member $S$ is smooth along $\Gamma$, and its strict transform $T$ is isomorphic to $S$ there because $\Gamma$ is Cartier on $S$. Thus

$$
E|_T=\Gamma,\qquad
P\cdot\Gamma=1,\qquad
M\cdot\Gamma=K_S\Gamma-\Gamma_S^2=1-(-3)=4.
\tag{32}
$$

The blowup intersection identities are

$$
P^2E=0,\qquad PE^2=-1,\qquad E^3=2.
\tag{33}
$$

Consequently

$$
\boxed{PME=1,\qquad M^2E=4,\qquad M^3=V-5.}
\tag{34}
$$

The degree-one curve on the moving surface is exactly the restriction of the base-resolution exceptional divisor, although $\pi_*E=0$. It therefore need not come from an ambient divisor $D$ with $H^2D=1$. Further blowups away from this neighbourhood do not change this local explanation.

The complete system of $M|_E$ is the rational scroll system associated to the bundles $\mathcal O(2)\oplus\mathcal O(2)$, $\mathcal O(1)\oplus\mathcal O(3)$, or $\mathcal O\oplus\mathcal O(4)$ in (27). If the first-jet map is surjective on global sections, its image is the degree-four scroll $S(2,2)$, $S(1,3)$, or $S(0,4)$, respectively. Without this surjectivity, the actual generated subsystem still has $(M|_E)^2=4$, so its generic degree times its surface-image degree is four.

The equality $M^3=V-5$ is a blowup intersection identity. It is the actual free moving volume only if this blowup resolves the whole base; otherwise further base resolution is still required. The three normal-bundle types in (28) do not supply a projective contraction by themselves, and (34) does not give a smaller movable divisor on the original smooth Calabi–Yau model.

## Scope

Every integral degree-one curve now has arithmetic genus at most two and only the bounded planar singularity types above. On the smooth source it is lci and gives no determinant-$H$ Serre extension. A generically reduced complete-base component has arithmetic genus at most one, with exact residual contact four or two. Arithmetic genus two can survive only in the generically nonreduced base.

The rational normal-bundle and first-jet bounds are conditional on generic reducedness of the complete base along that curve. The final exceptional-divisor calculation uses the stronger local equality of the full base ideal with the curve ideal. No deformation family, projective flop, or competing minimum-volume polarization has been produced, and no restriction map from ambient divisor sections is assumed surjective.
