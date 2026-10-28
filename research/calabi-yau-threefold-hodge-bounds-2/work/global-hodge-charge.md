# Projective control when the orbifold Chern class vanishes

Date: 2026-10-28. Starting state: `54d1800`. Status: new application of projective uniformization and cohomological McKay to the actual canonical endpoint; the application and explicit bounds await separate mathematical review. This proves an absolute bound for the entire residual charge in the stated equality sector. It does not force that equality for every selected source and does not use the unadopted October middle-Hodge rank assertion.

## Result

Let $F:X\to Z$ be a projective crepant resolution of a normal projective canonical Gorenstein threefold, where $X$ is smooth strict Calabi–Yau. In particular this includes the [actual Wilson endpoint](picard-theorem-bridge.md), although the Cartier-rank bound $\rho(Z)\le13$ is not needed in the theorem below.

For every one-dimensional component $C$ of $\operatorname{Sing}Z$, let $n_C$ be the rank of its generic transverse ADE singularity and $G_C\subset\operatorname{SL}_2(\mathbf C)$ its local quotient group. For an ample Cartier divisor $B$ on $Z$, put

$$
\lambda_C=n_C+1-\frac1{|G_C|},
\qquad
\Delta_B=c_2(X)F^*B-\sum_C\lambda_C(B\cdot C).
\tag{1}
$$

The recorded orbifold second-Chern comparison gives

$$
\boxed{\Delta_B=\widehat c_2(Z)B\ge0.}
\tag{2}
$$

Let

$$
R(F)=\operatorname{def}_{\rm Cl}(Z)+t_{\rm pt}+t_0,
\tag{3}
$$

where $t_{\rm pt}$ counts point-centred exceptional primes and $t_0$ counts curve-centred exceptional primes with rational normalized Stein base, as in [wilson-contraction-charge.md](wilson-contraction-charge.md).

**Theorem.** If $\Delta_B=0$ for one ample Cartier $B$, then

$$
\boxed{\operatorname{def}_{\rm Cl}(Z)=0,\qquad
R(F)\le64(M_6-1),}
\tag{4}
$$

and

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le18+64(M_6-1),
\qquad M_6=2^{10}3^4\cdot5\cdot7=2\,903\,040.}
\tag{5}
$$

The exact value of the displayed Hodge-sum bound is

$$
\boxed{185\,794\,514.}
\tag{6}
$$

The constants are deliberately coarse. The significance is that neither polarization volume, source Picard rank, number of singular points, nor an external $h^{2,1}$ bound occurs in them.

The full group and Hodge calculation is in [orbifold-flat-hodge-charge.md](orbifold-flat-hodge-charge.md). The argument is summarized below to explain how its hypotheses arise from the actual contraction and how the charge in (3) is controlled.

## The intrinsic endpoint criterion

The full [entry](../ENTRY.md) was reread. Formula (2) is the existing [orbifold comparison](nef-model-hodge-transfer.md#the-exact-second-chern-correction) applied to $F$. A general sufficiently divisible section of $B$ avoids point-centred fibres and the finitely many enhancement points on the singular curves. Its pullback resolves the resulting ADE surface singularities. The local difference between the resolution Euler number and the orbifold Euler number is exactly $\lambda_C$ per transverse intersection. This explains both the coefficient and the absence of a point-centred term in (1).

Although its expression in (1) uses the resolution, $\Delta_B$ is intrinsic to $Z$. It is not the same as the resolution Chern pairing $c_2(X)F^*B$. In particular, $\Delta_B=0$ is compatible with that pairing being positive: the singular curve terms can account for its entire value.

This distinction matters for the Wilson construction, which preserves nonvanishing of the resolution Chern functional. Its preserved nonvanishing does not exclude the equality sector of the present theorem when singular curves are present.

The equality condition is independent of which ample class detects it. The functional $\widehat c_2(Z)$ is nonnegative on the ample cone by the recorded orbifold positivity theorem. If it vanishes at one ample $B$, then, for every Cartier class $D$, both $B+\varepsilon D$ and $B-\varepsilon D$ are ample for sufficiently small $\varepsilon>0$. Nonnegativity forces $\widehat c_2(Z)D=0$. Thus

$$
\Delta_B=0\text{ for one ample }B
\quad\Longrightarrow\quad
\widehat c_2(Z)\equiv0.
\tag{7}
$$

No choice of another crepant resolution is needed for this conclusion.

## Projective uniformization supplies the global restriction

[Lu–Taji, *A characterization of finite quotients of Abelian varieties*, arXiv:1410.0063v4, Theorem 1.2](https://arxiv.org/pdf/1410.0063v4) applies to a normal projective klt variety with numerically trivial canonical divisor and a vanishing ample pairing of its second orbifold Chern class. The present $Z$ satisfies all these hypotheses. Hence

$$
Z=T/G,
\tag{8}
$$

where $T$ is an abelian threefold and the finite group acts freely in codimension one.

The trivial canonical bundle of $Z$ makes the action preserve the volume form of $T$. Quotient singularities are $\mathbf Q$-factorial. Equivalently, taking the norm of the Cartier pullback of a Weil divisor makes a positive multiple of that divisor Cartier downstairs. Thus

$$
(\operatorname{Cl}(Z)/\operatorname{Pic}(Z))\otimes\mathbf Q=0.
\tag{9}
$$

This disposes of the non-Cartier part of the residual charge, rather than merely bounding the Cartier rank of another model.

Factor out the finite subgroup of translations and replace $T$ by the resulting isogenous abelian threefold. The remaining group acts faithfully on $H_1(T,\mathbf Z)\simeq\mathbf Z^6$. The finite integral-matrix-group bound gives $|G|\le M_6$.

This is the global ingredient missing from a noncompact local quotient construction: a projective abelian threefold has a fixed-rank integral lattice on which the translation-free group must act faithfully.

## Fixed loci bound the entire crepant inventory

For a nonidentity element $g$, a nonempty fixed locus can be translated to the kernel of $1-u$ for its linear part $u$. Let $T_0=\ker(1-u)^0$. The component group of the fixed locus injects into the kernel of $1-\bar u$ on $T/T_0$. Because $u$ has finite order, $\bar u$ has no eigenvalue one. Hence $1-\bar u$ is an isogeny, and

$$
\#\pi_0(T^g)
\le\left|\det_{\mathbf R}(1-\bar u)\right|
\le2^{2\dim(T/T_0)}\le64.
\tag{10}
$$

For a fixed curve the bound improves to $16$. Volume preservation excludes fixed surfaces for a nonidentity element after translations have been removed. Each nonempty fixed locus therefore consists either of points or of elliptic curves.

[Yasuda, *Twisted jets, motivic measure and orbifold cohomology*, arXiv:math/0110228v5, Theorem 1.5](https://arxiv.org/pdf/math/0110228v5) identifies the Hodge structure of the actual smooth crepant resolution with the orbifold Hodge structure of the quotient. In degree two, every nontrivial contribution comes from an age-one sector and contributes at most one class per fixed component. Thus

$$
h^{1,1}(X)-h^{1,1}(T)^G
\le64(M_6-1).
\tag{11}
$$

The untwisted part is $H^2(Z)=H^2(T)^G$, and (9) identifies its $(1,1)$ dimension with $\rho(Z)$. The exact divisor inventory then says

$$
t(F)=h^{1,1}(X)-\rho(Z).
$$

Together with (11), this proves $t(F)\le64(M_6-1)$. Since the defect is zero and $t_{\rm pt}+t_0\le t(F)$, equation (4) follows.

For the Hodge sum, the untwisted abelian contribution is at most $9+9=18$. A point sector contributes at most $64$ to the sum. A curve sector contributes at most two per component, and has at most $16$ components, so contributes at most $32$. These two fixed-locus dimensions do not occur for the same element: all components of the kernel of $1-u$ have the same dimension. Each nonidentity conjugacy sector consequently contributes at most $64$ to $h^{1,1}+h^{2,1}$. There are at most $M_6-1$ such sectors, proving (5).

This counts the actual crepant-resolution Hodge classes. It does not substitute the genus of an image curve for the genus of a finite Stein-base cover, and it does not require smoothability of the quotient.

## The positive-pairing remainder

The theorem proves a projective bound for the entire residual charge whenever the resolution Chern pairing is exactly exhausted by its transverse ADE curve contributions. It includes point-centred crepant divisors as well: their number is bounded by the global quotient group even though they are invisible in the surface-section formula (1).

For a general Wilson endpoint, only $\Delta_B\ge0$ is established. No argument here makes $\Delta_B$ vanish or bounds it by a universal constant. The source estimate $c_2(X)H/V\to0$ concerns its actual minimum class $H$; a nontrivial Wilson contraction does not let that ample class descend unchanged to $Z$. It therefore does not imply equality in (2).

The unresolved endpoint class is the positive-orbifold-Chern case. A successful continuation must bound its residual charge, produce a target change reaching the equality sector, or obtain another global Hodge inequality there. The unadopted October rank assertion plays no role in the completed equality-sector theorem or in this statement of the remaining gap.
