# Absolute Hodge and crepant-charge bound in the orbifold equality case

Date: 2026-10-28. Starting state: `54d1800`. Status: new quantitative deduction from projective orbifold uniformization, integral lattice arithmetic, and the global cohomological McKay theorem; full argument below, pending separate mathematical review. It bounds the actual source and residual crepant charge when the endpoint has vanishing orbifold second Chern pairing. The positive-pairing case remains unresolved.

## Result

Let $F:X\to Z$ be a projective crepant resolution, with $X$ a smooth strict projective Calabi–Yau threefold and $Z$ normal, projective, canonical and Gorenstein. In particular, $K_Z\simeq\mathcal O_Z$. Let $\widehat c_2(Z)$ denote the second $\mathbf Q$-Chern class of the reflexive tangent sheaf of $Z$.

Suppose that for some ample Cartier divisor $B$ on $Z$,

$$
\boxed{\widehat c_2(Z)B=0.}
\tag{1}
$$

Put

$$
M_6=2^{10}3^4\cdot5\cdot7=2{,}903{,}040,
\qquad C_6=64(M_6-1)=185{,}794{,}496.
\tag{2}
$$

**Theorem.** The target $Z$ is $\mathbf Q$-factorial, and every smooth projective crepant resolution satisfies

$$
\boxed{
\begin{aligned}
\operatorname{def}_{\rm Cl}(Z)&=0,\\
t(F)&\le C_6,\\
R(F)=\operatorname{def}_{\rm Cl}(Z)+t_{\rm pt}+t_0&\le C_6,\\
h^{1,1}(X)+h^{2,1}(X)&\le18+C_6=185{,}794{,}514.
\end{aligned}}
\tag{3}
$$

Here $t(F)$ counts all exceptional prime divisors, $t_{\rm pt}$ counts those centred at points, and $t_0$ counts those with rational Stein base, as in [wilson-contraction-charge.md](wilson-contraction-charge.md). The constants are deliberately coarse. No bound on $\rho(Z)$, polarization volume, or the original minimum pairing is required for this equality sector.

## Primary input

[Lu–Taji, *A characterization of finite quotients of Abelian varieties*, Theorem 1.2, version 4](https://arxiv.org/pdf/1410.0063v4#page=3), states that a projective klt variety with numerically trivial canonical class and vanishing second $\mathbf Q$-Chern pairing against one ample polarization is a finite quotient of an abelian variety, with the action free in codimension one. It applies directly to (1).

The group-order input is [Serre, *Bounds for the orders of the finite subgroups of $G(k)$*, §1.1, Theorem 1 and its table](https://arxiv.org/pdf/1011.0346#page=3): the order of a finite subgroup of $\operatorname{GL}_6(\mathbf Q)$ divides $M_6$.

For Hodge structures, use [Yasuda, *Twisted jets, motivic measure and orbifold cohomology*, Theorem 1.5, equivalently Corollary 3.16](https://arxiv.org/pdf/math/0110228v5#page=3). Its crepant comparison identifies the cohomology of the smooth complete resolution with the orbifold cohomology of the Gorenstein quotient. The fixed-locus formula is its definition of orbifold cohomology, applied to a global quotient. This is a proved comparison; no conjectural version of the McKay correspondence is used.

The component estimate below is proved directly.

## Removing the translation subgroup

Uniformization gives an abelian threefold $T$ and a finite group $G$ of automorphisms such that

$$
Z\simeq T/G.
\tag{4}
$$

Write every automorphism as a translation followed by a group automorphism. The kernel $K$ of the linear-part representation of $G$ is a finite normal subgroup of translations. The quotient $T_1=T/K$ is an abelian threefold, and

$$
Z\simeq T_1/G_1,\qquad G_1=G/K.
\tag{5}
$$

The action of $G_1$ on $H_1(T_1,\mathbf Z)$ is faithful. Indeed an element acting trivially there has identity derivative, so its lift to $T$ is a translation and belongs to $K$. The induced action on $T_1$ has no further kernel: if an automorphism acts trivially modulo $K$, its difference from the identity takes values in the finite set $K$, hence is a constant translation in $K$.

Renaming $T_1,G_1$ as $T,G$, we obtain

$$
G\lhook\joinrel\longrightarrow\operatorname{GL}(H_1(T,\mathbf Z))
\simeq\operatorname{GL}_6(\mathbf Z),
\qquad |G|\le M_6.
\tag{6}
$$

The action need not have a common fixed point; no common linearization is asserted. Only the linear-part representation is used in (6).

The trivial canonical form on $Z$ pulls back to a nonzero translation-invariant three-form on $T$, because the quotient is étale in codimension one. Thus every linear part has determinant one. This remains true after quotienting by translations.

## The number of fixed components

Let $g\in G$ have a nonempty fixed locus. Translate one fixed point to the origin. Then $g$ becomes a finite-order group automorphism $u$ of $T$, and its fixed locus becomes

$$
K_u=\ker(1-u).
\tag{7}
$$

Let $T_u=K_u^0$ be the connected identity component. It is an abelian subvariety. The induced automorphism $\bar u$ on $T/T_u$ has no eigenvalue one on its tangent space: a finite-order linear transformation is semisimple, and the invariant tangent space was precisely that of $T_u$.

Consequently $1-\bar u$ is an isogeny. The quotient map induces an injection

$$
\pi_0(K_u)=K_u/T_u
\lhook\joinrel\longrightarrow\ker(1-\bar u).
\tag{8}
$$

If $d=\dim(T/T_u)$, the degree of this isogeny is the absolute determinant on its integral first-homology lattice. All eigenvalues of $\bar u$ have modulus one, so

$$
\begin{aligned}
\#\pi_0(T^g)
&\le\deg(1-\bar u)\\
&=\left|\det\bigl(1-\bar u\mid H_1(T/T_u,\mathbf Q)\bigr)\right|\\
&\le2^{2d}.
\end{aligned}
\tag{9}
$$

Thus an isolated fixed locus has at most $64$ points, and a one-dimensional fixed locus has at most $16$ connected components. Every one-dimensional component is a translate of an elliptic curve. Empty fixed loci contribute nothing.

A nonidentity $g$ cannot have a two-dimensional fixed component. Its linear part would then have eigenvalues $1,1,\lambda$, and determinant one would give $\lambda=1$. Finite order would make the linear part the identity. By (6), this would force $g=1$. Therefore the complete list of nonidentity fixed-locus dimensions is

$$
\boxed{\dim T^g\in\{0,1\}\quad\text{when }T^g\ne\varnothing.}
\tag{10}
$$

Each individual $g$ has only one of these dimensions, because its derivative is constant. This dimension exclusivity is used in the Hodge-sum estimate.

## The Hodge count

For $g$ with a fixed point, let $a(g)$ be the sum of the fractional arguments in $[0,1)$ of the three tangent eigenvalues. Its determinant-one action makes this age an integer. For $g\ne1$, it is one or two. When $T^g$ is a curve, its two nontrivial normal eigenvalues are inverse to one another, so $a(g)=1$.

Let $C_G(g)$ be the centralizer. The global orbifold-Hodge formula, followed by Yasuda's crepant comparison, gives

$$
h^{p,q}(X)
=h^{p,q}(T)^G+
\sum_{[g]\ne[1]}
\dim\!\left(H^{p-a(g),q-a(g)}(T^g)^{C_G(g)}\right).
\tag{11}
$$

The sum is over nonidentity conjugacy classes with nonempty fixed locus. The centralizer may permute connected components; taking invariants cannot increase any dimension. If the shift convention is expressed using $g^{-1}$ instead, reindexing the complete conjugacy-class sum gives the same formula.

Only age-one sectors contribute to $(p,q)=(1,1)$ or $(2,1)$. Their contributions are bounded as follows.

* An isolated fixed locus contributes at most $64$ to $h^{1,1}$ and zero to $h^{2,1}$.
* A one-dimensional fixed locus contributes at most $16$ to each of $h^{1,1}$ and $h^{2,1}$, since each component is elliptic.

The two cases do not occur simultaneously for one $g$. Therefore each nonidentity conjugacy class contributes at most $64$ to the sum. An abelian threefold has $h^{1,1}=h^{2,1}=9$, so (6) and (11) prove

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
\le18+64(|G|-1)\le18+C_6.
}
\tag{12}
$$

For reference, the separate estimates obtained by the same argument are

$$
h^{1,1}(X)\le9+C_6,
\qquad
h^{2,1}(X)\le9+16(M_6-1).
\tag{13}
$$

Equation (12) is sharper than adding these separate estimates because a fixed point sector has no $H^{1,0}$ contribution.

## Exceptional charge and the class-group defect

Finite quotient singularities of smooth varieties are $\mathbf Q$-factorial. Locally, pull a Weil divisor to the smooth cover, make it principal there, and take the product of its defining equations over the finite local group. This produces a Cartier multiple downstairs. A finite cover of the projective target by such neighbourhoods gives a common multiple for each global Weil divisor. Hence

$$
\operatorname{def}_{\rm Cl}(Z)=0.
\tag{14}
$$

The untwisted term $h^{1,1}(T)^G$ equals $\rho(Z)$. Indeed finite-quotient cohomology identifies $H^2(Z,\mathbf Q)$ with $H^2(T,\mathbf Q)^G$. Rational singularities and the strict Calabi–Yau resolution give $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$, so the exponential sequence identifies its rational degree-two cohomology with the Cartier Picard space.

Using the already established [exact exceptional-divisor accounting](picard-theorem-bridge.md#exact-divisor-class-accounting),

$$
t(F)=h^{1,1}(X)-\rho(Z).
\tag{15}
$$

Equations (11), (14), and (15) identify this difference with the age-one degree-zero sector count. In particular,

$$
\boxed{R(F)\le t(F)\le64(|G|-1)\le C_6.}
\tag{16}
$$

The Hodge comparison applies to the given complete crepant resolution. There is no choice of a new source whose Hodge numbers must subsequently be transferred, and no need to assume that the given resolution is a particular $G$-Hilbert scheme.

## The exact equality criterion at a Wilson endpoint

For an ample Cartier $B$ on the actual Wilson endpoint, let $C$ run over the one-dimensional singular components, $n_C$ be the generic transverse ADE rank, and $G_C\subset\operatorname{SL}_2(\mathbf C)$ its finite quotient group. The [orbifold Chern comparison](nef-model-hodge-transfer.md#the-exact-second-chern-correction), applied to the actual resolution, reads

$$
c_2(X)F^*B
=\widehat c_2(Z)B+
\sum_C\left(n_C+1-\frac1{|G_C|}\right)(B\cdot C).
\tag{17}
$$

Define the nonnegative excess

$$
\Delta_B=
c_2(X)F^*B-
\sum_C\left(n_C+1-\frac1{|G_C|}\right)(B\cdot C).
\tag{18}
$$

Thus $\Delta_B=0$ is precisely the equality hypothesis (1), and it yields all bounds in (3). This sector is not excluded by preservation of a nonzero resolution second-Chern functional during the Wilson contraction: the curve term in (17) can be positive while $\widehat c_2(Z)B=0$.

The original minimum selector $H$ need not descend through $F$. Neither $c_2(X)H/H^3\to0$ nor the positivity of $c_2(X)F^*B$ proves $\Delta_B=0$. Outside the bounded equality sector, Lu–Taji's theorem implies $\widehat c_2(Z)B>0$ for every ample Cartier $B$. No uniform control of the residual charge in this positive-pairing sector is obtained here.
