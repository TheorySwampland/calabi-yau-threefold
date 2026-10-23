# Orbifold Chern budget for an ordinary cotangent extension

Date: 2026-10-23. Status: a new comparison argument, pending independent mathematical review. It supplies the Chern-class input needed to apply slope methods to actual deformation classes on the singular ample model. The ordinary cotangent sheaf and its reflexive hull are kept distinct throughout.

## Result

Let $Y$ be a normal projective local complete intersection threefold with canonical singularities and $K_Y\simeq\mathcal O_Y$. Suppose $f:X\to Y$ is a smooth projective crepant resolution. Let $A$ be an ample Cartier divisor, and write

$$
H=f^*A,\qquad V=A^3,\qquad c=c_2(X)H.
\tag{1}
$$

For any extension

$$
0\longrightarrow L:=\mathcal O_Y(-mA)
\longrightarrow E\longrightarrow\Omega_Y^1\longrightarrow0,
\tag{2}
$$

put $\mathcal E=E^{**}$. Its orbifold Chern classes satisfy

$$
\boxed{
\widehat c_1(\mathcal E)=-mA,\qquad
\widehat c_2(\mathcal E)A\le c,
\qquad
\widehat\Delta(\mathcal E)A\le8c-3m^2V.
}
\tag{3}
$$

Here $\widehat\Delta=8\widehat c_2-3\widehat c_1^2$ because $\operatorname{rank}\mathcal E=4$. More precisely, if $S\in|nA|$ is sufficiently general and sufficiently positive, there is a zero-dimensional sheaf $Z$ on the smooth orbifold associated to the Du Val surface $S$ such that

$$
\boxed{
c-\widehat c_2(\mathcal E)A
=\frac1n\operatorname{length}_{\mathrm{orb}}Z\ge0.
}
\tag{4}
$$

The extension in (2) may be locally nontrivial along the singular curve. Thus (3) applies to the full group $\operatorname{Ext}^1_Y(\Omega_Y^1,L)$, including classes outside $H^1(Y,T_Y\otimes L)$. For the full section ring, this is the actual negative cone tangent group identified in the [singular-cone bridge](semismall-cone-tangent-source-injection.md).

The comparison requires no bound on exceptional-surface genera, discriminant length, or special-point contributions. The conclusion in this note is the Chern budget and the exact sheaf structure below; it does not assert a new vanishing threshold.

## Perfect ordinary cotangent sheaf

For a normal local complete intersection in characteristic zero, the conormal map in a local smooth embedding is injective: it is generically injective, and its source is locally free over an integral ring. Hence the cotangent complex is represented by the ordinary sheaf $\Omega_Y^1$, with projective dimension at most one. The depth estimate from this two-term resolution, together with normality, shows that $\Omega_Y^1$ is torsion-free. Consequently $E$ is torsion-free and also has projective dimension at most one.

In the Grothendieck group of perfect complexes,

$$
[E]=[L]+[\Omega_Y^1].
$$

The virtual determinant of $\Omega_Y^1$ is $K_Y$, so

$$
c_1^{\mathrm{vir}}(E)=-mA,
\qquad
c_2^{\mathrm{vir}}(E)=c_2^{\mathrm{vir}}(\Omega_Y^1).
\tag{5}
$$

The superscript distinguishes the Chern classes of these perfect sheaves from the orbifold Chern classes of their reflexive hulls. Formula (5) alone does not justify replacing one by the other.

## Comparison on a Du Val surface

Choose $n$ large and $S\in|nA|$ general. It avoids the finitely many exceptional images of dimension zero, the exceptional points of the codimension-two quotient structure, and the finite locus where restriction of $\mathcal E$ could fail to be reflexive. Thus $S$ is a normal surface with Du Val singularities, $\mathcal E|_S$ is reflexive, and $\widetilde S=f^{-1}(S)$ is smooth. The induced map $\widetilde S\to S$ is the minimal crepant resolution.

The restriction and orbifold Chern-class assertions used here are furnished by [Greb–Kebekus–Peternell–Taji, Theorem 3.13 and Lemma 3.19](https://arxiv.org/pdf/1511.08822#page=13). In particular,

$$
\widehat c_2(\mathcal E|_S)=n\widehat c_2(\mathcal E)A.
\tag{6}
$$

Let $\pi:\mathfrak S\to S$ denote the smooth orbifold with coarse space $S$. Equivalently, use the compatible smooth local quotient covers of the Du Val points and their equivariant sheaves. Put

$$
E_S=E|_S,\qquad \mathfrak E=\pi^*E_S.
$$

Since $E$ is torsion-free, restriction by the general Cartier equation has no Tor in degree one. Therefore $E_S$ has a locally free resolution of length one. Pull that resolution back to a smooth quotient chart $U\to S$. Its left map remains injective: it is generically injective and its source is locally free over the integral smooth surface $U$. The pulled-back resolution therefore computes the ordinary pullback, without a higher Tor term.

On $U$, the resulting sheaf has projective dimension at most one and hence depth at least one. It is locally free away from the isolated inverse images of the Du Val points. Any torsion would consequently be zero-dimensional, contrary to the depth estimate. Thus $\mathfrak E$ is torsion-free on the smooth orbifold surface.

Its double dual is a vector bundle, and there is an exact sequence

$$
0\longrightarrow\mathfrak E\longrightarrow\mathfrak E^{**}
\longrightarrow Z\longrightarrow0,
\qquad \dim\operatorname{Supp}Z=0.
\tag{7}
$$

Both $\mathfrak E^{**}$ and the orbifold bundle associated to $\mathcal E|_S$ extend the same bundle from the complement of the finitely many quotient points. They are therefore isomorphic. Additivity of the Chern character on $\mathfrak S$ gives

$$
\widehat c_2(\mathcal E|_S)
=c_2^{\mathrm{vir}}(E_S)
-\operatorname{length}_{\mathrm{orb}}Z.
\tag{8}
$$

Orbifold length is positive: on a chart with local group $G$, a finite-length equivariant module contributes its ordinary length divided by $|G|$. The pullbacks of the vector bundles in the resolution have their usual Chern classes, and integration of their pulled-back classes agrees with integration on the coarse surface. Thus the virtual term in (8) is exactly the ordinary virtual Chern number downstairs, with no sign or additional singularity correction.

This proves the comparison

$$
\widehat c_2(\mathcal E)A
\le c_2^{\mathrm{vir}}(\Omega_Y^1)A.
\tag{9}
$$

## Comparison with the smooth crepant resolution

The remaining equality is

$$
\boxed{c_2^{\mathrm{vir}}(\Omega_Y^1)A=c_2(X)H.}
\tag{10}
$$

It is enough to prove it after multiplication by $n$ and restriction to $S$. The conormal sequence of this general Cartier section gives in perfect $K$-theory

$$
[\Omega_Y^1|_S]=[\Omega_S^1]+[\mathcal O_S(-S)].
$$

Since $K_S=S|_S$, the degree-two Chern identity is

$$
n\,c_2^{\mathrm{vir}}(\Omega_Y^1)A
=c_2^{\mathrm{vir}}(\Omega_S^1)-S^3.
\tag{11}
$$

The local complete intersection Riemann–Roch formula is

$$
c_2^{\mathrm{vir}}(\Omega_S^1)
=12\chi(\mathcal O_S)-K_S^2.
\tag{12}
$$

This is the degree-two Todd-class formula for the perfect tangent complex; it is the local complete intersection form of Grothendieck–Riemann–Roch, as in Fulton, *Intersection Theory*, Corollary 18.3.1(c). Du Val singularities are rational and their minimal resolution is crepant, so

$$
\chi(\mathcal O_S)=\chi(\mathcal O_{\widetilde S}),
\qquad K_S^2=K_{\widetilde S}^2.
$$

Equation (12) and smooth Noether Riemann–Roch imply

$$
c_2^{\mathrm{vir}}(\Omega_S^1)=c_2(\widetilde S).
\tag{13}
$$

Smooth adjunction on $X$ gives

$$
c_2(\widetilde S)=n\,c_2(X)H+n^3H^3,
\qquad S^3=n^3A^3=n^3H^3.
\tag{14}
$$

Combining (11)–(14) proves (10). Equations (5)–(10) prove the exact defect formula (4), and therefore all of (3).

## A transverse local calculation

The orbifold defect is not the length of $\Omega_Y^{[1]}/\Omega_Y^1$ on the coarse space. At a transverse $A_1$ point, use

$$
\mathbf C^2_{u,v}\longrightarrow
\operatorname{Spec}\mathbf C[x,y,z]/(xy-z^2),
\qquad x=u^2,\quad y=v^2,\quad z=uv.
$$

The pullback of ordinary differentials is the submodule

$$
M=\langle 2u\,du,\ 2v\,dv,\ v\,du+u\,dv\rangle
\subset\mathbf C[u,v],du\oplus\mathbf C[u,v],dv.
\tag{15}
$$

The quotient by $M$ has basis represented by $du,dv,v\,du=-u\,dv$, hence length three. Its orbifold length is $3/2$. For the split extension by a line bundle, the line contributes no defect. For a locally free middle extension, the defect is zero. These are transverse module calculations illustrating (4); they do not introduce an isolated Calabi–Yau example.

## Structure of the reflexive extension

Let $F=\Omega_Y^{[1]}$. The map $E\to\Omega_Y^1\to F$ extends uniquely to

$$
\mathcal E\longrightarrow F.
$$

Its kernel is exactly $L$. Indeed, this kernel is reflexive: it is the kernel of a map between reflexive sheaves with torsion-free image. It agrees with $L$ in codimension one, and a reflexive rank-one sheaf is determined on such a big open set. Consequently there is an exact sequence

$$
0\longrightarrow L\longrightarrow\mathcal E
\longrightarrow F'\longrightarrow0,
\qquad \Omega_Y^1\subseteq F'\subseteq F,
\tag{16}
$$

where both inclusions have cokernel supported in codimension at least two. In particular $c_1(F')=0$. The tangent polystability theorem for klt varieties with numerically trivial canonical class implies that $F$ is slope semistable for $A$; hence so is $F'$, with slope zero. The input is [Guenancia, Theorem A](https://arxiv.org/pdf/1502.03711#page=3).

The original extension is recovered as the inverse image of $\Omega_Y^1$ under $\mathcal E\to F$. To see this, compare kernels and quotient in (2) and (16): both inverse-image sequences have kernel $L$ and quotient $\Omega_Y^1$, and their evident injection is an isomorphism.

It follows in particular that a splitting $F\to\mathcal E$ of the map to $F$ forces (2) to split. This resolves the zero-determinant endpoint of a possible HN argument: if a saturated reflexive rank-three prefix of $\mathcal E$ maps isomorphically to $F$ in codimension one, it maps isomorphically everywhere and the actual ordinary-cotangent deformation class is zero.

## Slope application

The inputs for the singular-model HN argument are the exact sequence (16), slope semistability of its rank-three image, the Chern budget (3), and the zero-determinant splitting statement. The ordinary-cotangent Chern class does not have to be identified with the orbifold class; their inequality has the favorable direction.

The subsequent [full negative tangent vanishing argument](cdv-full-cone-negative-tangent-vanishing.md) handles the HN factors and their codimension-two corrections explicitly. It refines the HN filtration by Jordan–Hölder filtrations, applies [GKPT, Theorem 6.1](https://arxiv.org/pdf/1511.08822#page=32) only to stable reflexive hulls, and retains the positive finite-length correction for each torsion-free quotient. Thus it does not invoke an unstated semistable version of that theorem. The resulting degree budget applies to the original ordinary-cotangent extension.
