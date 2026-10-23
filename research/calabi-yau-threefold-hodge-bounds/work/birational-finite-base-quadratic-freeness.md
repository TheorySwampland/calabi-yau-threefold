# Birational finite-base quadratic freeness

Date: 2026-10-23. Status: new strengthening of the finite-base trace argument, pending separate mathematical review. A birational complete system with finite base has a free double under the Calabi–Yau vanishing hypotheses. Quadratic sections separate the entire local parameter reduction at every base point, including when the original base ideal is not a parameter ideal. Under these same hypotheses the section ring is generated in degrees at most three, and the sixth multiple gives a projectively normal embedding. With the additional residual linear general position and degree condition, the number of minimal cubic generators equals the base length. No minimum-volume or atomicity hypothesis is needed.

## Result

Let $Y$ be a connected normal projective Gorenstein threefold over $\mathbf C$, and let $H$ be ample Cartier. Assume

$$
\omega_Y\simeq\mathcal O_Y,\qquad
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0,\qquad
H^i(Y,mH)=0\quad(i>0,\ m>0).
\tag{1}
$$

Suppose the complete system $|H|$ has finite base scheme $B$ and defines a birational rational map onto its three-dimensional image. Choose three sufficiently general sections $s_1,s_2,s_3\in H^0(Y,H)$, and write their finite complete intersection as

$$
Z=Z_{\mathrm{base}}\sqcup\Gamma,
\tag{2}
$$

where $Z_{\mathrm{base}}$ is the union of the connected local components supported on $B$, and $\Gamma$ is the residual scheme. Then

$$
\boxed{
H^0(Y,2H)\longrightarrow H^0(Z_{\mathrm{base}},2H)
\text{ is surjective}.
}
\tag{3}
$$

In particular,

$$
\boxed{
H^0(Y,2H)\longrightarrow H^0(B,2H)
\text{ is surjective},\qquad |2H|\text{ is base point free}.
}
\tag{4}
$$

At a base point $y$, the three chosen sections generate a parameter reduction $Q_y$ of the complete base ideal $I_{B,y}$. Thus the stronger target in (3) has local algebra $\mathcal O_{Y,y}/Q_y$, of length $e(I_{B,y})$. The theorem does not replace this algebra by its reduction or assume $I_{B,y}=Q_y$.

The resulting morphism defined by $|2H|$ is finite and birational onto its image. Its image has degree $8H^3$, and $Y$ is its normalization. Consequently this theorem supplies a generated polarization, but does not lower the original volume or remove the degree-one base scheme.

## A spanning lemma without a normality assumption

Let $T\subset\mathbf P^N$ be an integral nondegenerate projective variety of dimension $a$ over $\mathbf C$. A general complementary linear section

$$
\Lambda\simeq\mathbf P^{N-a},\qquad T\cap\Lambda
$$

is a reduced finite set spanning $\Lambda$. One primary reference is [Ballico, *Subsets of a projective variety $X\subset\mathbf P^n$ spanning a given $P\in\mathbf P^n$*, proof of Lemma 1, printed p. 5](https://ajms.ksu.edu.sa/sites/ajms.ksu.edu.sa/files/imce_images/subsets-of-a-projective-variety-x-pn-spanni_2012_arab-journal-of-mathematica.pdf#page=5), which uses the stronger linear general position statement. Only spanning is needed here.

Here is a direct argument that does not assume $T$ is normal or Cohen–Macaulay. For $a\ge2$, take the normalization $\nu:\widetilde T\to T$. The pulled-back hyperplane system is free and defines a finite birational morphism onto a variety of dimension at least two. A general member upstairs is irreducible and generically reduced by Bertini. Since $\widetilde T$ is normal, this Cartier member has no embedded component and is reduced. Its reduced image $D=(T\cap\mathcal H)_{\mathrm{red}}$ is therefore integral.

If another ambient linear form $s$ vanishes on $D$, and $l$ defines $\mathcal H$, then $\nu^*s/\nu^*l$ has no divisorial pole: the zero divisor of $\nu^*l$ is precisely the reduced divisor lying above $D$. Normality extends this rational function across codimension two. It is a global regular function on the integral projective $\widetilde T$, hence constant. Thus $s$ is a scalar multiple of $l$ on $T$. Nondegeneracy of $T$ makes the same statement hold for the ambient linear forms. Hence $D$ spans $\mathcal H$.

Repeat on the reduced integral hyperplane section. At the final integral curve, a general hyperplane meets its smooth locus transversely. On its normalization, a linear form vanishing at every point of this section again has quotient by the cutting linear form without poles, so is proportional to it. The finite section therefore spans the final linear space.

The final complementary linear space can also be chosen to avoid any prescribed proper closed subset of $T$ of dimension at most $a-1$. Thus its intersection lies in a chosen dense open smooth locus. Intermediate scheme-theoretic hyperplane sections need not be declared integral; the argument uses their reduced integral supports and the final transverse section.

## The residual linear section detects every linear section

Write

$$
R_m=H^0(Y,mH),\qquad r=\dim R_1,
$$

and let $T\subset\mathbf P^{r-1}$ be the first complete image. It is integral and nondegenerate. Resolve the rational map and choose an open subset $T^\circ\subset T$ over which the resulting birational morphism is an isomorphism and whose preimage avoids the base locus on $Y$.

The three sections correspond to three general hyperplanes with intersection $\Lambda\simeq\mathbf P^{r-4}$. They can be chosen so that $T\cap\Lambda\subset T^\circ$. Consequently the residual scheme $\Gamma$ in (2) is identified with the reduced section $T\cap\Lambda$. By the spanning lemma,

$$
\boxed{\Gamma\text{ spans }\mathbf P^{r-4}.}
\tag{5}
$$

Put

$$
F_m=\operatorname{im}\bigl(R_m\longrightarrow H^0(Z,mH)\bigr).
$$

The degree-one Koszul sequence and (1) identify the kernel of $R_1\to H^0(Z,H)$ with $\langle s_1,s_2,s_3\rangle$. A section of $R_1$ vanishing on $\Gamma$ is an ambient linear form vanishing on its span $\Lambda$, so belongs to this same three-dimensional space. Therefore

$$
\boxed{F_1\longrightarrow H^0(\Gamma,H)\text{ is injective}.}
\tag{6}
$$

Equivalently, no nonzero element of $F_1$ is supported only on $Z_{\mathrm{base}}$. This is the additional global input missing from a trace argument applied only to a local thick base.

## Duality gives the full quadratic restriction

Adjunction gives $\omega_Z\simeq\mathcal O_Z(3H)$. The complete-intersection trace pairing is perfect:

$$
H^0(Z,H)\times H^0(Z,2H)
\longrightarrow H^0(Z,3H)
\xrightarrow{\operatorname{Tr}}\mathbf C.
\tag{7}
$$

The [complementary-degree Koszul calculation](thick-base-flat-persistence-classification.md#the-complete-intersection-trace-pairing) proves

$$
F_2=F_1^\perp.
\tag{8}
$$

For clarity, the product of restrictions in degrees one and two is the restriction of a global cubic, so has trace zero. Also $\dim F_1=r-3$, while the degree-two Koszul sequence and Serre duality give $\operatorname{codim}F_2=r-3$. Perfectness of (7) then gives (8).

The decomposition (2) splits (7) as the direct sum of the perfect local pairings on $Z_{\mathrm{base}}$ and $\Gamma$. The annihilator of the image of the projection

$$
F_2\longrightarrow H^0(Z_{\mathrm{base}},2H)
$$

is consequently

$$
F_2^\perp\cap H^0(Z_{\mathrm{base}},H)
=F_1\cap H^0(Z_{\mathrm{base}},H)=0,
\tag{9}
$$

where the last equality is (6). Finite-dimensional duality makes the projection surjective, proving (3). Restriction from $Z_{\mathrm{base}}$ to its closed subscheme $B$ is surjective, so (4) follows at the base. Outside $B$, the square of a nonvanishing section of $H$ is a nonvanishing section of $2H$.

Unlike the parameter-component separator, a lift in (3) need not vanish on $\Gamma$. Its values there supply the trace orthogonality needed to extend arbitrary data on the larger local schemes $Z_{\mathrm{base}}$.

## The induced finite birational morphism

Since $2H$ is ample and free, its morphism has no positive-dimensional fibre: a positive-dimensional projective fibre would contain a curve of $2H$-degree zero. Properness therefore makes the morphism finite onto its image.

Choose a nonzero section $s_0\in R_1$. On the open where $s_0\ne0$, the degree-two ratios include

$$
\frac{s_i s_0}{s_0^2}=\frac{s_i}{s_0}.
\tag{10}
$$

The degree-one ratios generate $\mathbf C(Y)$ because the first complete map is birational. The degree-two morphism therefore has the same function field and is birational as well. A finite birational morphism from normal $Y$ realizes the normalization of its integral image. Its degree is

$$
\deg\Phi_{|2H|}(Y)=(2H)^3=8H^3.
\tag{11}
$$

For a smooth crepant source $f:X\to Y$ with $L=f^*H$, the complete system $|2L|$ is free and its morphism is the composite of $f$ with this finite birational map. It contracts exactly the fibres already contracted by $f$.

The [transported atomic endpoint](section-atomicity-deformation-transport.md) retains birationality and has finite base on its Cartier ample model, so the theorem applies there whenever the stated global small-model hypotheses hold. Atomicity itself is not used in the proof. The conclusion leaves the original degree-one base, the volume bound and minimum-volume transport as separate issues.

## The exact cubic quotient

Retain (1)–(2), put $d=\deg T=\operatorname{length}\Gamma$, and assume additionally that

$$
d\ge r-2,
\qquad
\Gamma\subset\mathbf P^{r-4}\text{ is in linear general position}.
\tag{12}
$$

The linear general position statement holds for the general complementary section over $\mathbf C$ by the primary result cited above. The degree inequality is retained explicitly. It holds in the high-Chern selector range $d=3r-j-\beta$ with $j+\beta\le5$ and $r\ge244$.

Then restriction gives a canonical isomorphism

$$
\boxed{
\operatorname{coker}\bigl(R_1\otimes R_2\longrightarrow R_3\bigr)
\simeq H^0(B,3H).
}
\tag{13}
$$

Consequently the full section ring has exactly $\operatorname{length}B$ minimal generators of degree three.

To prove (13), let $J=I_{B/Z}$ and use the trace pairing between $H^0(Z,\mathcal O_Z)$ and $H^0(Z,3H)$. The degree-three Koszul sequence identifies

$$
F_3=\ker\operatorname{Tr}.
\tag{14}
$$

Its restriction kernel is $\sum_i s_iR_2\subset R_1R_2$. Hence

$$
R_3/(R_1R_2)\simeq F_3/(F_1F_2),
\tag{15}
$$

where $F_1F_2$ denotes the linear span of the products. The annihilator of this product space is the multiplier algebra

$$
M=\{v\in H^0(Z,\mathcal O_Z):vF_1\subseteq F_1\}.
\tag{16}
$$

Indeed, $\operatorname{Tr}(vab)=0$ for every $a\in F_1$ and $b\in F_2$ is equivalent to $vF_1\subseteq F_2^\perp=F_1$.

Set $k=\dim F_1=r-3$. By (6), evaluation on $\Gamma$ identifies $F_1$ with a $k$-dimensional subspace of $\mathbf C^d$ after choosing trivializations at those reduced points. A multiplier $v$ gives an endomorphism of $F_1$ whose dual has every evaluation vector as an eigenvector, with eigenvalue equal to the corresponding value of $v$.

Choose $k$ evaluation vectors as a basis. By (12), there is an additional evaluation vector and all its coordinates in this basis are nonzero: otherwise it and $k-1$ of the basis vectors would be linearly dependent, contradicting linear general position. Since this additional vector is also an eigenvector, the $k$ basis eigenvalues are equal. The endomorphism is therefore scalar, and $v|_\Gamma=c$ for some $c\in\mathbf C$.

For every $a\in F_1$, the element $(v-c)a$ belongs to $F_1$ and restricts to zero on $\Gamma$. Equation (6) makes it zero on all of $Z$. Since the restrictions of $R_1$ generate $J$, one obtains

$$
\boxed{
M=\mathbf C\cdot1\oplus H^0(Z,\operatorname{Ann}J).
}
\tag{17}
$$

The sum is direct because $J=\mathcal O_\Gamma$ on the nonempty residual component, so every section of $\operatorname{Ann}J$ vanishes there. Finite Gorenstein duality gives

$$
\dim H^0(Z,\operatorname{Ann}J)=\operatorname{length}B.
\tag{18}
$$

The annihilator of $F_3$ in the same trace pairing is $\mathbf C\cdot1$. Thus (15)–(18) give

$$
\dim R_3/(R_1R_2)=\dim M-1=\operatorname{length}B.
\tag{19}
$$

Finally, restriction $F_3\to H^0(B,3H)$ is surjective. Extend any section from $B$ to $Z_{\mathrm{base}}$, and then adjust its trace by a section supported on the nonempty residual $\Gamma$. The resulting section lies in $F_3$. Every product in $F_1F_2$ vanishes on $B$, so this restriction factors through (15). Equality of dimensions in (19) proves the canonical isomorphism (13).

## Generation in degree at most three

Under the original hypotheses (1)–(2) and birationality of the complete map, without the additional condition (12), one has

$$
\boxed{R_m=R_1R_{m-1}+R_2R_{m-2}\quad(m\ge4).}
\tag{20}
$$

The first image has dimension three, so $r\ge4$. If $r=4$ and $B$ is empty, the ample free system $|H|$ gives a finite birational morphism $Y\to\mathbf P^3$. The normality of $\mathbf P^3$ makes this an isomorphism, contradicting $\omega_Y\simeq\mathcal O_Y$. Thus either $B$ is nonempty or $r\ge5$. These are exactly the alternatives in the [finite-base multiplication theorem and fourth-degree refinement](finite-base-multiplication-and-deformation.md#a-fourth-degree-refinement), which identify

$$
R_m/(R_1R_{m-1})\simeq H^0(B,mH)\qquad(m\ge4).
\tag{21}
$$

Restriction to $B$ is surjective in degree two by (4), in degree three by the trace adjustment in the preceding proof, and in every degree at least four by the positive-twist Koszul sequence. The degree-three trace adjustment needs only that $\Gamma$ is nonempty, which follows from the three-dimensional first image; it does not use (12). The products of the degree-two and degree-$(m-2)$ restrictions consequently span $H^0(B,mH)$. Here one uses only that invertible sheaves on a finite scheme have surjective multiplication on global sections; one may choose a section of the degree-two line bundle invertible on every local component. Equation (21) now gives (20).

Induction proves that $R$ is generated by $R_1$, $R_2$ and $R_3$, without (12). Under (12), its number of minimal cubic generators is exactly the base length by (13). Thus in that scope the nonempty finite base is visible as a specific cubic-generation defect, even though the doubled polarization is free. These statements do not bound $r$ or $H^3$ and do not produce a smaller movable divisor.

## The sixth multiple

Under the original birational finite-base hypotheses,

$$
\boxed{|6H|\text{ gives a projectively normal embedding}.}
\tag{22}
$$

Indeed, every monomial in generators of weights $1,2,3$ whose total weight is divisible by six splits into monomials of weight six. Remove blocks of six weight-one factors, three weight-two factors or two weight-three factors whenever possible. The remaining counts are at most $(5,2,1)$, with total weight a multiple of six and at most twelve. Total weight twelve occurs only with counts $(5,2,1)$; it splits into weights $3+2+1$ and $2+1+1+1+1$. The other remaining possibilities have total weight zero or six. Hence generation in degrees at most three makes the sixth Veronese $R^{(6)}$ generated by $R_6$.

The full section ring of an invertible sheaf on normal $Y$ is normal, and so is its Veronese ring. Since $H$ is ample, $\operatorname{Proj}R^{(6)}=Y$. Generation by $R_6$ therefore gives the claimed embedding with homogeneous coordinate ring $R^{(6)}$, which is integrally closed. Its polarization has cube $216H^3$; the embedding supplies no volume descent.
