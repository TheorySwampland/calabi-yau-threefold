# A reduced conductor square from the actual linear presentation

Date: 2026-10-28. Starting state: `8620a6a`. Status: new structural deductions from the actual three-generator normalization algebra, pending separate mathematical review. The full divisorial conductor has multiplicity one. A finite intermediate model then makes its entire inverse conductor the original reduced Cartier divisor and produces an integral Cohen–Macaulay conductor surface. The separate [nonnormal-pencil exclusion](nonnormal-ruling-descent.md#the-remaining-three-generator-surface-case-is-excluded) closes the three-generator source sector considered here; the construction below is retained as a structural result, not as a new surviving case.

## Source and result

Retain the ample free actual minimum on a smooth strict projective Calabi–Yau threefold of Picard number one. Write

$$
V=H^3\ge730,\qquad r=h^0(X,H)\ge122,
\qquad R=\bigoplus_{m\ge0}H^0(X,mH),
\qquad A=\mathbf C[R_1],\qquad Q=R/A.
\tag{1}
$$

The actual [linear presentation and degree-three budget](higher-conductor-repair.md#the-actual-degree-three-budget) give

$$
P(-3)^h\xrightarrow{M}P(-2)^3\longrightarrow Q\longrightarrow0,
\qquad P=\operatorname{Sym}R_1,
\qquad h\ge2r-8.
\tag{2}
$$

Use a minimal degree-three presentation, so its columns are linearly independent over $\mathbf C$. Let $\nu:X\to C=\operatorname{Proj}A$ be the finite normalization. In the degree-three/four parameter sector of [the parameter theorem](conductor-parameter-production.md#the-remaining-inverse-prime-is-primitive), the only divisorial inverse defect is one reduced prime

$$
D\equiv H,
\tag{3}
$$

generically of degree two over its image $Z\subset C$. The actual generic defect dimension along $Z$ is one. The divisor $D$ need not be normal. Let $\mathfrak c_X$ be the full conductor ideal, viewed on $X$.

**Theorem.** The actual source algebra forces

$$
\boxed{\mathfrak c_X^{**}=\mathcal O_X(-D).}
\tag{4}
$$

Moreover there is a finite intermediate factorization

$$
X\xrightarrow{\nu^+}C^+\xrightarrow{\alpha}C
\tag{5}
$$

with $C^+$ satisfying $S_2$, whose entire conductor on $X$ is exactly $\mathcal O_X(-D)$. Its conductor square gives a finite generically degree-two morphism

$$
\boxed{D\longrightarrow Z^+,\qquad
Z^+\text{ an integral Cohen–Macaulay surface}.}
\tag{6}
$$

The morphism $Z^+\to Z$ is finite birational. The intermediate model retains the original ample generated Cartier polarization and all its first sections. No normality or flatness assertion is made for (6).

## Generic cyclicity identifies the full conductor order

Write $\mathfrak c_X^{**}=\mathcal O_X(-nD)$, with $n\ge1$. Localize at the generic point of $Z$. The actual one-dimensional residue quotient of $Q$ makes this localized module cyclic by Nakayama's lemma. Therefore

$$
Q_Z\simeq A_Z/\operatorname{Ann}_{A_Z}(Q_Z),
\qquad
\operatorname{Fitt}_0(Q_Z)=\operatorname{Ann}_{A_Z}(Q_Z)=\mathfrak c_Z.
\tag{7}
$$

This uses the true generic module dimension, not merely the reduced inverse cycle or its residue-field degree. The conductor is an ideal of both $A$ and its normalization. Fitting ideals commute with base change, so at the discrete valuation ring of $D$ the pulled-back ideal of maximal minors of $M$ has order exactly $n$.

Every nonzero maximal minor is an actual section of $3H$ vanishing along $nD$. Effectiveness and (3) give $n\le3$. Lower-dimensional components of the original defect do not change this codimension-one calculation.

## A generated determinant excludes higher multiplicity

For a globally generated torsion-free sheaf $\mathcal E$ of rank $q$ on a smooth integral projective variety, put $\mathcal F=\mathcal E^{**}$. Its original sections generate $\mathcal F$ away from codimension at least two. Choose $q-1$ general sections $s_1,\ldots,s_{q-1}$ whose rank-drop locus has no divisor. Such a choice exists because the rank-drop condition has codimension two on the generated locus.

Wedging with these sections gives a map

$$
H^0(X,\mathcal F)\longrightarrow H^0(X,\det\mathcal F)
\tag{8}
$$

with kernel exactly their constant span. Indeed, a section in the kernel is generically $\sum_i f_i s_i$ with rational coefficients. At every codimension-one point, the $s_i$ extend to a local frame, so the coefficients are regular there. Normality and projectivity make them constant. Hence

$$
\boxed{h^0(X,\mathcal E)\le q-1+h^0(X,\det\mathcal F).}
\tag{9}
$$

This permits codimension-two degeneracy and does not assert global generation of the reflexive hull at the omitted points.

Pull (2) to $X$, twist by $3H$, and set

$$
\mathcal E=\operatorname{im}\bigl[
\mathcal O_X^h\xrightarrow{M}\mathcal O_X(H)^{\oplus3}
\bigr],\qquad \mathcal F=\mathcal E^{**}.
\tag{10}
$$

The sheaf $\mathcal E$ is generated and torsion-free of rank three. Its column sections remain linearly independent: equality of their entries on $X$ is equality in $R_1=P_1$. The Fitting calculation gives

$$
\det\mathcal F\simeq\mathcal O_X(3H-nD),
\qquad
2r-8\le h\le h^0(X,\mathcal E).
\tag{11}
$$

If $n=2$, the determinant is ample and numerically equivalent to $H$. Kodaira vanishing and Riemann–Roch give $h^0(X,3H-2D)=r$, including any torsion difference in the Picard group. Equations (9)–(11) imply

$$
\boxed{2r-8\le h\le r+2,\qquad r\le10,}
\tag{12}
$$

contrary to (1). If $n=3$, the determinant is numerically trivial and has a nonzero section. It is therefore trivial, and (9) gives $h\le3$, again impossible. Thus $n=1$, proving (4). This does not yet remove a residual ideal supported on curves or points from the original conductor.

## The finite intermediate model removes the residual ideal

Let $C^+\to C$ be the finite $S_2$-ification inside the fixed normalization $X$. For the integral finite-type rings here, it exists, is an isomorphism in codimension one, and is constructed locally as $\operatorname{End}(\omega_C)$; the construction localizes and glues. See [Hochster–Huneke, *Indecomposable canonical modules and connectedness*, §2](https://sites.lsa.umich.edu/hochster/wp-content/uploads/sites/1337/2024/09/canoncon.pdf). The use is restricted to these equidimensional domains with canonical modules.

Its conductor on $X$ is exactly

$$
\boxed{\mathfrak c_X^+=\mathcal O_X(-D).}
\tag{13}
$$

To prove this, work on an affine open of $C^+$, with its $S_2$ domain denoted by $T$ and its finite normalization algebra by $B$. The $S_2$ Hartogs property inside the common fraction field says

$$
T=\bigcap_{\operatorname{ht}\mathfrak p=1}T_{\mathfrak p}.
\tag{14}
$$

Thus $\{b\in B:bB\subseteq T\}$ is the intersection of its codimension-one conductor conditions. The normalization over each one-dimensional $T_{\mathfrak p}$ is semilocal Dedekind, so each condition is specified by orders at the normalization primes above $\mathfrak p$. Since $\alpha$ changes nothing in codimension one, these are precisely the orders already proved: one along $D$ and zero elsewhere. On smooth $X$ their intersection is $\mathcal O_X(-D)$, proving (13), including equality of ideals in every codimension.

This is an actual change of the intermediate target. It does not assert (13) for the original standard image $C$.

## The conductor surface and its depth

Let $Z^+\subset C^+$ be its conductor subscheme. The rings of the square

$$
\begin{array}{ccc}
D&\hookrightarrow&X\\
\downarrow&&\downarrow\nu^+\\
Z^+&\hookrightarrow&C^+
\end{array}
\tag{15}
$$

form the usual conductor fibre product. In particular $D\to Z^+$ is finite. The inclusion $\mathcal O_{Z^+}\subseteq\nu^+_*\mathcal O_D$ makes $Z^+$ integral and reduced; its generic residue extension has degree two. The map to the original reduced surface $Z$ is finite birational.

The conductor sequence is

$$
0\longrightarrow\nu^+_*\mathcal O_X(-D)
\longrightarrow\mathcal O_{C^+}
\longrightarrow\mathcal O_{Z^+}\longrightarrow0.
\tag{16}
$$

The first term is maximal Cohen–Macaulay over $C^+$. At a point of local dimension $d$, a parameter sequence on $C^+$ is a parameter sequence at every point of the finite normalization above it. Those local rings are regular of dimension $d$, and the sheaf is invertible there, so the sequence is regular on the finite pushforward.

The middle term has depth at least $\min\{2,d\}$. For $1\le d\le3$, the depth lemma now gives

$$
\operatorname{depth}\mathcal O_{Z^+}
\ge\min\{d-1,2\}=d-1,
\tag{17}
$$

which is its local dimension. This proves the Cohen–Macaulay assertion in (6). It does not prove that $C^+$ is Cohen–Macaulay at its closed points or that $Z^+$ is normal.

## The source polarization is unchanged

Put $A^+=\alpha^*\mathcal O_C(1)$. It is ample generated Cartier, and

$$
\boxed{(\nu^+)^*A^+=H,\qquad H^0(C^+,A^+)=R_1.}
\tag{18}
$$

The section equality follows from the inclusions

$$
R_1=H^0(C,\mathcal O_C(1))
\subseteq H^0(C^+,A^+)
\subseteq H^0(X,H)=R_1.
$$

In particular (6) retains the actual descended polarization $H|_D=(D\to Z^+)^*(A^+|_{Z^+})$. The full section ring of $C^+$ is a finite intermediate algebra between $A$ and $R$, but need not be generated in degree one. Its complete first image is still $C$.

After finite pushforward to $C$, the new normalization quotient is a quotient of the old $Q$, with kernel $\alpha_*\mathcal O_{C^+}/\mathcal O_C$. It need not retain the exact linear presentation (2). No new parameter incidence or flat double cover is inferred by transferring that presentation to the intermediate algebra.

The construction gives the original possibly nonnormal $D$ an actual finite generically double map to an integral Cohen–Macaulay surface birational to the ruled image. It does not extend the field involution to $D$ or produce a morphism to the smooth ruled incidence bundle. Those are not asserted consequences of removing the residual conductor ideal. The independent [nonnormal-pencil exclusion](nonnormal-ruling-descent.md#the-remaining-three-generator-surface-case-is-excluded), rather than an unproved property of this square, closes the source sector (1)–(3).
