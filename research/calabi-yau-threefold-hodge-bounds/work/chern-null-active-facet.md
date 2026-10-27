# A Chern-null ray and its active divisorial facet

Date: 2026-10-13. Scope updated: 2026-10-27. Status: a deduction, pending independent review. The Chern localization and repeated-prime count remain unchanged. The [paired-prime normality theorem](paired-prime-normality.md#result) now proves normality using horizontal gluing and the two actual ruling morphisms. This replaces the former exhaustive smooth-centre classification, invalidated by [Brown–Wemyss, Proposition 9.14 and Remark 9.17](https://arxiv.org/html/2610.31073v1#S9.SS4). The conclusion is specific to paired primes and does not establish normality for every type-III divisor. This note does not prove nef abundance or exclude the resulting configuration.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, put $n=\rho(X)$, and suppose its nef cone is rational polyhedral. Let $D$ generate a nonzero rational extremal ray of that cone, with

$$
D^3=0,\qquad c_2(X)D=0.
\tag{1}
$$

Assume every facet containing $D$ is the supporting nef facet of a primitive divisorial contraction. This is the facet setting sought in [the Chern-null polyhedral reduction](chern-null-polyhedral-reduction.md). Let $r=\operatorname{rank}q_D$, where $q_D(A,B)=DAB$.

**Theorem.** Every exceptional prime $E$ belonging to an active facet satisfies

$$
\boxed{D|_E\equiv0.}
\tag{2}
$$

If $D$ is not semiample, the active facet configuration contains exceptional primes supporting two distinct primitive type-III contractions. If $b$ is the number of such primes, then

$$
\boxed{b\ge r\quad\text{when }\nu(D)=1,
\qquad b\ge r-1\quad\text{when }\nu(D)=2.}
\tag{3}
$$

Here $r\ge1$ in numerical dimension one and $r\ge2$ in numerical dimension two, so either case requires at least one such prime. In particular, if every active exceptional prime supports only one primitive divisorial contraction, then $D$ is semiample and defines a proper fibration.

The same count also bounds the Hessian rank:

$$
\boxed{r\le\left\lfloor\frac{n-1}{2}\right\rfloor\quad(\nu(D)=1),
\qquad r\le\left\lfloor\frac{n+1}{2}\right\rfloor\quad(\nu(D)=2).}
\tag{3a}
$$

Every exceptional prime supporting two primitive type-III contractions is a normal rational Gorenstein del Pezzo surface with only Du Val singularities, by [paired-prime normality](paired-prime-normality.md#result). If $k=E^3$, its two whole general fibre classes $f,g$ satisfy

$$
\boxed{k\in\{1,2,4,8\},\qquad
q_E=\frac{k}{8}(f\otimes g+g\otimes f),\qquad
E^2=-\frac{k}{4}(f+g).}
\tag{4}
$$

The two contraction restrictions give a finite morphism $E\to C_f\times C_g$ of degree $8/k$. Paired-prime normality makes both centres smooth, so they are $\mathbf P^1$ and the target is $\mathbf P^1\times\mathbf P^1$; for $k=8$ the map is an isomorphism. The new normality theorem excludes vertical nonnormality by the finite product morphism. It does not identify every nonnormal type-III divisor with the semismooth double-cover conic model.

## Chern localization on a nef pullback

Let $\varphi:X\to Y$ be a primitive type-III contraction with exceptional divisor $E$ and centre curve $C$. Suppose $D$ is nef, $c_2(X)D=0$, and $D$ annihilates the contracted ray. The relative numerical exact sequence gives

$$
D\equiv\varphi^*D_Y
$$

for a nef real numerical divisor class $D_Y$ on $Y$.

The target is projective and canonical, with $K_Y\equiv0$, and $\varphi$ is crepant. At the generic point of $C$, the transverse singularity is an ADE surface singularity. If its rank is $a\ge1$ and its local group is $G$, the codimension-two Chern localization formula is

$$
c_2(X)\varphi^*A
=\widehat c_2(Y)A+\left(a+1-\frac1{|G|}\right)A C.
\tag{5}
$$

The derivation for ample rational Cartier $A$ by a general transverse surface is recorded in [type-iii-chern-budget.md, Orbifold localization](type-iii-chern-budget.md#orbifold-localization). Both sides are linear numerical functionals of $A$, so the identity extends to every real divisor class. In particular it applies to $D_Y$, without assuming it is big or effective. Isolated special points of the target do not contribute to this degree-two formula.

[Graf–Kirschner, Proposition 6.9, pp. 905–906](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=25) gives $\widehat c_2(Y)A\ge0$ for every ample divisor on a projective klt threefold with numerically trivial canonical class. Approximation by ample classes gives the same inequality for the nef class $D_Y$. Therefore (5) yields

$$
0=\widehat c_2(Y)D_Y
+\left(a+1-\frac1{|G|}\right)D_Y C,
$$

with both summands nonnegative and the displayed coefficient strictly positive. Consequently $D_Y C=0$. The restriction of $\varphi^*D_Y$ to $E$ factors through the curve $C$, so it is numerically trivial. This proves (2) for type III, including the nonnormal case.

For a primitive type-II contraction, a class annihilating its ray already restricts numerically trivially to the exceptional surface, because every curve on that surface is contracted. Thus (2) holds for every active divisorial facet.

## Independent exceptional prime

Assume that $D$ is not semiample, and let $E_1,\ldots,E_p$ be the distinct active exceptional primes. Fix an ample integral divisor $H$ and write

$$
Q_H(A,B)=HAB.
$$

By (2), each $E_i$ belongs both to $D^{\perp_{Q_H}}$ and to $\ker q_D$. Intersections of distinct effective primes give

$$
Q_H(E_i,E_j)\ge0\qquad(i\ne j).
\tag{6}
$$

If $\nu(D)=2$, then $Q_H(D,D)=HD^2>0$, so the Lorentzian Hodge index theorem makes $Q_H$ negative definite on $D^{\perp_{Q_H}}$. The classes $E_i$ are linearly independent. Indeed, a rational dependence can be split into effective rational divisors with disjoint support, $A\equiv B$. A nontrivial relation with all coefficients of one sign is impossible after intersecting with $H^2$. Otherwise

$$
A^2H=ABH\ge0,
$$

contradicting negative definiteness. Hence

$$
p\le\dim\ker q_D=n-r.
\tag{7}
$$

If $\nu(D)=1$, then $Q_H$ is negative semidefinite on $D^{\perp_{Q_H}}$, with radical $\mathbf R D$. The stronger statement is that $E_1,\ldots,E_p,D$ are linearly independent. If there were a dependence, rationality would give

$$
A-B\equiv\lambda D
$$

with $A,B$ effective rational divisors of disjoint support. If one side is zero, it supplies a nonzero effective rational divisor proportional to $D$. If both sides are nonzero, then $A^2H=ABH\ge0$ and the equality case of Hodge index forces $A$ to be proportional to $D$, with the same consequence. A nonzero effective divisor cannot have zero numerical class, since its $H^2$-degree is positive.

Numerical effectivity of a rational $D$ gives a rational linearly effective multiple here: $\operatorname{Pic}^0(X)=0$ and numerically trivial line bundles are torsion. Threefold log abundance then makes an effective nef rational divisor semiample. This contradicts the assumption on $D$. Thus the indicated classes are independent. Since $D^2=0$, they all lie in $\ker q_D$, and

$$
p+1\le n-r.
\tag{8}
$$

This is the orthogonal-prime argument of [nef-dimension-one.md](nef-dimension-one.md#orthogonal-surface), sharpened by retaining the kernel of $q_D$.

## Count of repeated primes

An extremal ray of a full-dimensional pointed polyhedral cone in $n$ dimensions lies on at least $n-1$ facets. Write $N$ for the number of facets containing $D$. Thus $N\ge n-1$.

A prime exceptional divisor of a primitive type-II contraction supports no other primitive divisorial contraction, since its ambient curve space is one-dimensional. A prime supporting a type-III contraction has two-dimensional ambient curve space and supports at most two extremal contraction rays. Two distinct rays with the same prime are therefore both type III. This is also [Nikulin–Shokurov, Lemmas 1.2.3–1.2.4, p. 6](https://arxiv.org/pdf/alg-geom/9401010v2#page=6), whose type (II) denotes contraction of a surface to a curve.

Equation (2) ensures that every contraction ray supported by an active prime annihilates $D$, so both rays of any repeated prime are active. Consequently

$$
N=p+b.
$$

Combining this with (7) or (8) proves (3). The lower bounds for $r$ follow from $q_D(H,H)=DH^2>0$ and, in numerical dimension two, the negative determinant of $q_D$ on $\langle D,H\rangle$:

$$
\det\begin{pmatrix}D^3&D^2H\\D^2H&DH^2\end{pmatrix}
=-(D^2H)^2<0.
$$

Finally, $N\le2p$ together with $N\ge n-1$ and the corresponding bound for $p$ proves (3a).

## Double ruling

Let one prime $E$ support two distinct primitive type-III rays, with whole general fibre classes $f,g$ and $Ef=Eg=-2$. Its rank-two form has the factorizations proved in [type-iii-positive-sign-finiteness.md](type-iii-positive-sign-finiteness.md#factorization-without-normality):

$$
q_E=\tfrac14(f\otimes\gamma_f+\gamma_f\otimes f)
=\tfrac14(g\otimes\gamma_g+\gamma_g\otimes g).
$$

Uniqueness of the two independent linear factors of a rank-two split quadratic form gives $\gamma_f=tg$ for some $t>0$, since both covectors lie in the Mori cone. Evaluating on $E$ gives $-k=-2t$, hence $k=E^3>0$ and $t=k/2$. This proves the cubic identities (4). In particular

$$
HE^2=-\frac{k}{4}(Hf+Hg)<0
$$

for every ample $H$.

Let $p_f:E\to C_f$ and $p_g:E\to C_g$ be the restrictions of the two contractions, and let $F,G$ denote their whole general fibre divisors on $E$. Choose the fibres over smooth general points of the integral centre curves, so $F,G$ are Cartier divisors. Each lies numerically in the rational image of ambient divisor restriction, by pulling back an ample divisor from the corresponding threefold target. This construction does not require the entire centre curve to be smooth.

The product morphism

$$
p=(p_f,p_g):E\longrightarrow C_f\times C_g
$$

is finite. A positive-dimensional fibre would contain a curve whose ambient numerical class lay on both distinct contracted extremal rays, which is impossible. A rational component of a general fibre of one ruling maps nontrivially to the other base. It follows that the normalizations of both bases have genus zero and are $\mathbf P^1$; this does not show that the original bases are smooth.

Put $m=F G=\deg p\in\mathbf Z_{>0}$. The ambient restriction image is two-dimensional. Since $F^2=G^2=0$ and $FG=m>0$, it is spanned by $F,G$. Adjunction gives $K_E=E|_E$ and $K_EF=K_EG=-2$. Hence

$$
K_E\equiv-\frac2m(F+G),\qquad
k=K_E^2=\frac8m.
\tag{9}
$$

The divisor $F+G$ is the pullback of an ample divisor under the finite map $p$, so $-K_E$ is ample. Thus $E$ is an integral Gorenstein del Pezzo surface, and (9) gives $k\in\{1,2,4,8\}$.

Normality follows from [the separate paired-prime theorem](paired-prime-normality.md#result). The earlier exclusion of the full semismooth model remains a valid part of that geometry: if a ruling had the full smooth-centre conic geometry specified in [the budget note](nonnormal-type-iii-budget.md#geometric-setup), the calculation in [Uehara, Proposition 2.4 and its proof, p. 11](https://arxiv.org/pdf/math/0312498#page=11) would supply a smooth ruled normalization $\nu:S\to E$, a conductor section $B\subset S$ over a curve of genus $g'$, and

$$
\nu^*K_E=K_S+B,\qquad
E^3=7-3g'-4g,
$$

where the ruling base $C$ has genus $g$ and the normalization's base is a double cover of it. Since $-K_E$ is ample, its pullback has positive degree on $B$. Adjunction on $S$ yields

$$
0<-(K_S+B)B=2-2g'.
$$

Thus $g'=0$, and the double cover forces $g=0$. The formula would give $k=7$, contrary to (9). Therefore this specified nonnormal conic case is impossible. The separate paired-prime theorem supplies the remaining vertical exclusion using the two ruling morphisms.

Since $E$ is normal, the [normal-centre argument](internal-flop-centre-conductor.md#centre-defect-as-a-higher-direct-image) gives smooth centre curves; hence both are $\mathbf P^1$. The usual normal conic setting supplies the rational Gorenstein del Pezzo surface with Du Val singularities. If $k=8$, the finite map $p$ has degree one and normal target $\mathbf P^1\times\mathbf P^1$, so it is an isomorphism. A paired-prime application therefore needs no additional normality hypothesis; its projective-contraction and smoothing hypotheses remain separate.

## Remaining contraction

The repeated-prime obstruction has actual birational meaning. [Nikulin–Shokurov, Lemmas 1.2.5–1.2.6, pp. 6–7](https://arxiv.org/pdf/alg-geom/9401010v2#page=6) states that distinct primes supporting such pairs are disjoint and that each pair spans a two-dimensional Mori face with a big supporting nef face.

The associated contraction sends the entire del Pezzo surface to a point and has relative Picard number two. Its target cannot be $\mathbf Q$-factorial: a divisorial birational morphism between $\mathbf Q$-factorial varieties with only one exceptional prime has relative Picard number one. Factoring through either primitive type-III contraction leaves a small contraction on the intermediate singular threefold. Thus absence of a small contraction on the original smooth $X$ does not exclude this configuration.

The count (3) says that a nonsemiample Chern-null extremal ray must carry enough of these disjoint normal double-ruling primes. Neither the count nor paired-prime normality shows that their simultaneous contraction remains in a class with no small contractions or with $\mathbf Q$-factorial targets, or produces an effective representative of $D$. Those requirements remain separate; no nef-abundance statement is assumed.
