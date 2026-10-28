# Rigidity of normal five-section images and their flat limit

Date: 2026-10-28. Status: new deductions from the actual normal-image theorem, with proofs below, pending separate mathematical review. On a fixed polarized source there are only finitely many eligible normal five-section subspaces. A normal quintic image of covering degree $e>1$ can nevertheless be approached by actual birational five-section images: their flat limit is the nonreduced $e$-fold quintic, rather than the reduced normal image.

## Actual source and eligible subspace

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be very ample, and assume its full section ring

$$
R=\bigoplus_{n\ge0}H^0(X,nH)
$$

is standard graded. Put $V=H^3$ and $r=h^0(X,H)$. A five-dimensional subspace $W\subset R_1$ is called eligible here if it has a frame

$$
W=\langle x_0,x_1,x_2,x_3,u\rangle
$$

such that $S=\mathbf C[x_0,x_1,x_2,x_3]\subset R$ is a linear Noether normalization and the image of $u$ in the Artinian reduction $R/S_+R$ has nonzero fourth power. This is exactly the normal-image scope of [quadratic-graded-lift.md](quadratic-graded-lift.md#a-normal-five-section-image-bounds-the-source).

The four normalization sections already have no common zero on $X$, so the five sections define a finite morphism

$$
f_W:X\longrightarrow Y_W\subset\mathbf P(W^*).
$$

The cited theorem proves that, if the raw hypersurface image $Y_W$ is normal, then it is a canonical Gorenstein quintic and $f_W$ is quasi-étale. Consequently

$$
\boxed{\deg f_W=e=V/5\in\mathbf Z_{>0},\qquad
f_W^*\mathcal O_{Y_W}(1)=H.}
\tag{1}
$$

Only these established conclusions are used below. The minimum-selector property and Picard number one are unnecessary for the finiteness and flat-limit statements.

## Finitely many normal subspaces on a fixed source

**Theorem.** The set

$$
\mathcal N_H=
\{W\in\operatorname{Gr}(5,R_1):W\text{ is eligible and }Y_W\text{ is normal}\}
$$

is finite. If $5\nmid V$, it is empty.

The broader finite-polarized-overgroup mechanism is recorded in [proper-noether-field.md](proper-noether-field.md#finite-polarized-overgroup-criterion). For normal five-section images, the fixed degree in (1) gives the following bounded-degree argument, which does not require the fundamental group of $X$ to be finite.

Take the normal closure of $\mathbf C(X)/\mathbf C(Y_W)$. As in the actual normal-image theorem, its normalization $\widehat X\to X$ is finite étale, and $\widehat X$ is smooth projective with trivial canonical bundle. If $G$ is the full normal-closure group and $J$ the subgroup fixing $\mathbf C(X)$, then

$$
[G:J]=e,
\qquad |G|\le e!,
\qquad \deg(\widehat X/X)=|J|\le(e-1)!.
\tag{2}
$$

There are only finitely many connected finite étale covers of $X$ of degree at most $(e-1)!$, up to isomorphism over $X$. Indeed, the topological fundamental group of the compact smooth variety is finitely generated, so it has only finitely many permutation representations of any fixed bounded degree. The complex covering correspondence gives the étale assertion.

For each such cover $\pi:\widehat X\to X$, put $P=\pi^*H$. The group $\operatorname{Aut}(\widehat X,P)$ is finite. To see this without imposing irregularity zero on $\widehat X$, embed it by a sufficiently high power of $P$. Its polarized automorphism group is a linear algebraic group. A positive-dimensional identity component would contain a nontrivially acting one-parameter linear subgroup, whose general orbits give rational curves covering $\widehat X$. This contradicts the nowhere-zero top form on the smooth $K$-trivial variety. Thus the polarized automorphism group is zero-dimensional and finite.

Every normal-image group $G$ acts inside this finite group, because $P$ is pulled back from $\mathcal O_{Y_W}(1)$. Hence only finitely many subgroups and quotient presentations can occur. For a fixed finite subgroup, possible linearizations of $P$ differ by characters, and there are finitely many such characters. Restrict to linearizations compatible with the natural descent to $H$ on $X$ and with Cartier descent on the quotient.

Finally, a quintic hypersurface has

$$
h^0(Y_W,\mathcal O_{Y_W}(1))=5.
\tag{3}
$$

Thus its five coordinate sections are its entire degree-one section space. Their pullback to $H^0(X,H)$ is uniquely determined by the quotient presentation and descended polarization. In the covering description, it is the corresponding invariant subspace of $H^0(\widehat X,P)$, viewed inside the $J$-invariant space $H^0(X,H)$. Finitely many covers, groups and compatible linearizations therefore give finitely many subspaces $W$. This proves the theorem.

This is finiteness of the actual subspaces, not merely finiteness of abstract target isomorphism classes. Conversely, an overgroup or quotient presentation need not satisfy the required eligible-frame condition; only the presentations that actually occur have been counted.

The statement concerns closed points. It does not assert that a separately constructed scheme parametrizing the normality condition is reduced or that every infinitesimal deformation of an image functor is trivial.

## Changing the normalization frame inside one subspace

Fix $W\in\mathcal N_H$. Changing the ordered basis of $W$, choosing another four-dimensional Noether subspace inside it, or choosing another complementary socle-nonzero section does not change

$$
\mathbf C[W]\subset R
\quad\text{or}\quad
K_W=\mathbf C(Y_W)\subset\mathbf C(X).
\tag{4}
$$

Such choices can vary in a positive-dimensional open family of frames. They only change coordinates or the finite projection of the same quintic to $\mathbf P^3$. They do not produce a new intermediate source field.

Together with finiteness, this shows that every connected reduced algebraic family of eligible normal five-section subspaces on the fixed $(X,H)$ is constant as a family of subspaces. Any apparent variation of normal frames in such a family lies over a fixed $W$.

## An explicit fixed-normalization degeneration

Suppose now that $W_0\in\mathcal N_H$ and $e=V/5>1$. Fix one eligible frame

$$
W_0=\langle x_0,x_1,x_2,x_3,u_0\rangle,
\qquad S=\mathbf C[x_0,x_1,x_2,x_3].
$$

The finite free graded $S$-module $R$ has rank $V$. Write $K_0=\operatorname{Frac}S$ and $F=\operatorname{Frac}R$. Since $R$ is standard graded, $F$ is generated over $K_0$ by $R_1$.

Choose $v\in R_1$ primitive for the finite separable extension $F/K_0$. Such a choice exists: for every two distinct $K_0$-embeddings of $F$ in a normal closure, some degree-one generator separates them. The equality of their values on a linear combination cuts out a proper complex-linear subspace of $R_1$. Avoiding the finite union of those subspaces makes the combination primitive.

Set

$$
u_t=u_0+t v,
\qquad W_t=\langle x_0,x_1,x_2,x_3,u_t\rangle.
\tag{5}
$$

Since $e>1$, a primitive $v$ cannot belong to $W_0$. Hence every $W_t$ has dimension five. The same four normalization parameters are retained, so every resulting morphism $f_t:X\to Y_t$ is finite. The fourth-power condition is also retained near $t=0$: $\bar u_t^4$ is a polynomial in $t$ in the one-dimensional degree-four socle, with nonzero constant term.

For all but finitely many constants $t$, $u_t$ is primitive for $F/K_0$. Indeed, distinct embeddings can agree on $u_0+t v$ for at most one value of $t$, since they disagree on $v$. There are finitely many embedding pairs. Thus, for general $t$,

$$
\boxed{\deg Y_t=V,\qquad f_t\text{ is birational}.}
\tag{6}
$$

The same degree statement holds for the projective function fields: the affine cone fields are obtained from them by adjoining the common degree-one parameter $x_0$, so the finite degrees agree.

## Characteristic polynomial and the scheme fibre

Multiplication by $u_t$ on the free $S[t]$-module $R[t]$ has characteristic polynomial

$$
\chi_t(z)=\det\bigl(z\operatorname{id}-m_{u_t}\bigr)\in S[t,z].
\tag{7}
$$

It is monic of degree $V$ in $z$. Giving the $x_i$ and $z$ degree one and $t$ degree zero, it is homogeneous of degree $V$: the multiplication endomorphism has graded degree one, so its $j$th characteristic coefficient lies in $S_j[t]$.

For general $t$, primitivity makes $\chi_t$ the minimal polynomial of $u_t$. It therefore gives the actual hypersurface equation of $Y_t$. The relative subalgebra has the exact presentation

$$
\boxed{S[t,u_t]\simeq S[t,z]/(\chi_t(z)).}
\tag{8}
$$

For completeness, the kernel contains $\chi_t$ by Cayley–Hamilton. Over $K_0(t)$ the latter is the irreducible minimal polynomial, so it generates the height-one kernel there. Its monicity and Gauss's lemma give the same kernel over $S[t]$; equivalently, the target is a torsion-free integral subalgebra of $R[t]$ with that fraction field.

Let $Q_0(z)\in S[z]$ be the monic quintic equation of the normal raw image $Y_0$. On the $V$-dimensional $K_0$-vector space $F$, multiplication by $u_0$ is the direct sum of $e=[F:K_0(u_0)]$ copies of multiplication on the degree-five subfield $K_0(u_0)$. Consequently

$$
\boxed{\chi_0(z)=Q_0(z)^e.}
\tag{9}
$$

Define

$$
\mathcal Y=\operatorname{Proj}_{\mathbf A^1}
S[t,z]/(\chi_t(z))\subset\mathbf P^4\times\mathbf A^1.
$$

The defining equation is nonzero on every fibre, since it is monic in $z$. This relative hypersurface is flat over $\mathbf A^1$ and has constant degree $V$. Its fibre at zero is exactly

$$
\boxed{\mathcal Y_0=V(Q_0^e)=eY_0,}
\tag{10}
$$

the $e$-fold quintic as a nonreduced hypersurface scheme.

The total finite map from $X\times\mathbf A^1$ has $\mathcal Y$ as its scheme-theoretic image, by (8). In contrast, the scheme-theoretic image of the individual central map $f_0:X\to\mathbf P^4$ is the reduced quintic $V(Q_0)$. Thus taking the scheme-theoretic image and taking the special fibre do not commute in this actual family.

## The normality gate

The degeneration explains precisely why normality of one raw image does not imply normality of nearby raw images by an openness argument. Openness of normality requires the relevant flat family. The flat family here has special fibre $eY_0$, which is not reduced when $e>1$. Its reduced support happens to be normal, but that support is not the flat scheme fibre.

The generic raw images in (6) are nonnormal when $e>1$. If one were normal, the finite birational morphism $X\to Y_t$ would be an isomorphism. Adjunction for its degree-$V$ hypersurface embedding would give

$$
K_X\simeq(V-5)H,
$$

forcing $V=5$, contrary to $V=5e>5$. This argument also identifies the geometric conductor issue without confusing it with the normalization of the total family.

If $e=1$, the central finite birational map to a normal quintic is an isomorphism, so $h^0(X,H)=5$ and the Grassmannian of five-dimensional subspaces has one point. There is no nontrivial deformation of the kind (5) in that case.

These conclusions concern a fixed source and its actual section ring. They do not produce a normal five-section image when none exists, nor do they supply a proper intermediate field by varying a frame inside a fixed normal subspace. The finite normal locus and the nonreduced flat limit are the two concrete restrictions on that proposed production route.

The separate [finite-flat gate](normal-noether-image.md#the-finite-flat-gate) shows that a finite flat normal five-section presentation forces $V=5$. Thus the degree-$e>1$ normal presentations considered in (5)–(10) are necessarily nonflat over their quintic target, even though the retained map to the four-parameter $\mathbf P^3$ remains finite flat.
