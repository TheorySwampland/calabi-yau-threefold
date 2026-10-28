# A low-adjoint-degree family produces a controlled pencil

Date: 2026-10-28. Status: a new moving-surface reduction for the attained adjoint minimum, with complete derivation below; pending separate mathematical review. The result applies to every admissible smooth birational model, not only to a minimizer. No Calabi–Yau section atomicity is asserted on that model.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Let $T$ be smooth projective and birational to $X$, choose the effective canonical divisor $K=K_T^\Omega$ supplied by the source volume form, and suppose

$$
L\text{ is integral, nef and big},\qquad
A=L-K_T\text{ is nef and big}.
$$

Write

$$
a=A^3,\qquad \nu=L^3,\qquad
\theta=\frac{K_TA^2}{A^3}\ge0.
$$

Assume a positive-dimensional family of integral prime divisors moves on $T$, with class $S$ and

$$
d=A^2S,\qquad 1\le d\le35.
$$

**Theorem.** If $a>d^2$, the complete system $|S|$ is a connected rational pencil and every curve in its base locus has $A$-degree zero. On a smooth graph

$$
\pi:W\to T,\qquad g:W\to\mathbf P^1
$$

write $Y$ for the smooth projective generic surface and $A_Y=(\pi^*A)|_Y$. Then

$$
\boxed{A_Y^2=d,\qquad A_YK_Y=k:=AK_TS\ge0.}
\tag{1}
$$

These identities retain all base and resolution corrections: their contribution to the second pairing is zero, rather than being discarded. If $Y$ is of general type, then

$$
\boxed{
\operatorname{vol}(K_Y)
\le\frac{k^2}{d}
\le d(1+2\theta)^2
\le35(1+2\theta)^2.
}
\tag{2}
$$

Consequently, for every fixed $C$, sources admitting such a pair and moving family with $\theta\le C$ form a uniformly Hodge-bounded class. If $k^2<d$, the generic surface cannot be of general type, and the inherited section-field theorem produces a genuine fibration on a smooth Calabi–Yau flop model.

For the moving-surface alternative at an actual [adjoint minimizer](adjoint-minimum-production.md), the threshold $a>1225$ is sufficient. The branch therefore reduces to bounded $A^3\le1225$, or to this actual pencil. A hypothetical unbounded sequence within the pencil branch must have unbounded $\theta$; a bounded normalized canonical contribution is enough to settle that branch.

The theorem neither bounds $\theta$ in general nor handles every covering-curve family with $AC\le2$.

## The moving family is an actual linear system

Birational invariance gives $H^1(T,\mathcal O_T)=0$, so $\operatorname{Pic}^0(T)=0$. After restricting the moving divisor family to a connected parameter component, its Cartier classes are therefore linearly equivalent. The family supplies $h^0(T,\mathcal O_T(S))\ge2$.

The complete system has no fixed prime: a common prime would be a component of every integral member in the given moving family, forcing that family to be constant. A general complete-system member is integral, since geometric integrality is open in the flat universal divisor family and at least one such member exists.

Let $\pi:W\to T$ resolve the full base ideal, with

$$
\pi^*S=M+B,\qquad B\ge0\text{ exceptional},\qquad M\text{ generated}.
$$

Set $P=\pi^*A$. Projection gives

$$
P^3=a,\qquad P^2M=d.
$$

The Hodge-index inequality for the nef-big class $P$ gives

$$
0\le PM^2\le\frac{(P^2M)^2}{P^3}=\frac{d^2}{a}<1.
$$

The intersection is an integer, so $PM^2=0$. If the image of the generated $M$-system had dimension at least two, general complete-intersection curves of that system would move through a general point of $W$ and have positive $P$-degree. This contradicts $PM^2=0$: a nef-big divisor cannot have a covering family of degree-zero curves. Thus the system is composed with a pencil.

Its connected Stein base is a smooth curve whose $H^1(\mathcal O)$ injects into $H^1(W,\mathcal O_W)=0$; hence it is $\mathbf P^1$. The complete system is the pullback of a complete positive-degree system on this curve. Integrality of a general member forces that degree to be one. Consequently

$$
M=g^*\mathcal O_{\mathbf P^1}(1)=F,\qquad
h^0(T,\mathcal O_T(S))=2.
\tag{3}
$$

This produces an actual connected rational pencil. It does not yet make the minimal Calabi–Yau source fibred.

## Every base curve has zero adjoint degree

Two distinct members of the movable system intersect properly in an effective one-cycle. Therefore $AS^2\ge0$. Applying the Hodge-index inequality on $T$ directly to $A$ and $S$ gives

$$
0\le AS^2\le\frac{(A^2S)^2}{A^3}<1.
$$

Hence

$$
\boxed{AS^2=0.}
\tag{4}
$$

Every base curve occurs in the intersection cycle of two distinct members with positive multiplicity. Nefness of $A$ then implies that each such curve has $A$-degree zero. Embedded or isolated points do not affect this one-cycle assertion.

Choose the graph resolution using centres in the base locus and its inverse images. Every exceptional divisor of $\pi$ maps to a base curve or to a point. This remains true after further resolution needed to obtain a smooth generic fibre.

Write

$$
K_W=\pi^*K_T+E,\qquad E\ge0\text{ exceptional}.
$$

The restriction to a fibre gives $K_Y=K_W|_Y$. Since $F=\pi^*S-B$, projection and exceptionality give

$$
P^2F=A^2S=d,\qquad
P\,\pi^*K_T\,F=AK_TS.
$$

Furthermore, every component of the one-cycle $E\cdot F$ maps into a base curve or a point. Its degree against $P$ is zero by (4). Thus $PEF=0$, proving (1).

This argument does not assume that the original members are normal, that their base scheme is a smooth complete intersection, or that only first blowups occur. The vanishing of the correction follows from its image and the exact equality (4).

## Canonical volume of the resolved generic surface

The restricted divisor $A_Y$ is integral nef and has square $d>0$, hence is big. A resolution of the map from $W$ to the original Calabi–Yau source supplies a nonzero canonical form on the geometric generic surface. Its Kodaira dimension is therefore nonnegative.

Suppose it is of general type, and pass to an algebraic closure of the pencil field. Let $\rho:Y\to Y_{\min}$ be its smooth minimal model. With

$$
Q=\rho^*K_{Y_{\min}}\text{ nef},\qquad
K_Y=Q+E_\rho,\qquad E_\rho\ge0,
$$

nefness gives

$$
0\le A_YQ\le A_YK_Y=k.
$$

The surface Hodge-index inequality now implies

$$
d\,\operatorname{vol}(K_Y)
=A_Y^2Q^2\le(A_YQ)^2\le k^2.
\tag{5}
$$

This bounds the intrinsic canonical volume; it does not substitute $K_Y^2$ on a nonminimal resolution for that volume.

For fixed $k^2/d$, the inherited [bounded rational-pencil theorem](generic-fibre-support-production.md#result) bounds the source birationally and in Hodge numbers. Its nongeneral-type branch uses [the exact section-field theorem](horizontal-surface-production.md#result) to produce a fibration on a smooth Calabi–Yau flop model. In particular $k^2<d$ excludes positive integral canonical volume and gives that latter outcome.

## The normalized canonical contribution controls the pairing

Retain $P=\pi^*A$, put $Q_L=\pi^*L$, and use the nef fibre $F$. Set

$$
b=P^2Q_L=A^2L,\qquad
c=PQ_L^2=AL^2,\qquad
e=PQ_LF=ALS.
$$

Since $PF^2=0$, the Hodge-index form $D_1D_2P$ gives the reverse mixed-intersection inequality

$$
e\le\frac d a\left(b+\sqrt{b^2-ac}\right)
\le\frac{2bd}{a}.
\tag{6}
$$

For completeness, subtract $(b/a)P$ from $Q_L$ and $(d/a)P$ from $F$. Both resulting classes are orthogonal to $P$ for this form. Cauchy–Schwarz for its negative semidefinite restriction gives the first inequality. The second uses $c\ge0$. The statement for nef-big $P$ follows by the usual ample limiting argument.

Projection gives $e=d+k$, while

$$
\frac ba=\frac{A^2(A+K_T)}{A^3}=1+\theta.
$$

Therefore

$$
\boxed{k\le d(1+2\theta).}
\tag{7}
$$

Combining (5) and (7) proves (2). One may replace $\theta$ by the weaker bound $\nu/a-1$, because effectivity of $K_T=L-A$ and nefness give $A^2L\le L^3$. The mixed canonical ratio in (7) is the more precise quantity.

## The degree-two covering-curve alternative

There is a separate conditional field consequence in the curve branch. Suppose a covering family of integral curves has $AC\le2$, and suppose the first system $|A|$ is generically finite. A general curve is not contracted by this map. Its normalization has genus at least one, since otherwise the family would make the nonuniruled $T$ uniruled.

Restrict the section space of $A$ to that normalization and remove its base divisor. The resulting nonconstant series has degree at most two. If its map were birational onto its image, that image would be a line or conic, hence rational, a contradiction. The only possibility is therefore

$$
\boxed{AC=2,\qquad\text{no restricted base divisor},\qquad
\widetilde C\longrightarrow\mathbf P^1\text{ of degree two}.}
\tag{8}
$$

The corresponding images are projective lines covering the actual $|A|$-image. Thus this image is uniruled and the generically finite map is not birational. For $AC=1$, the first $|A|$-map cannot be generically finite at all.

This does not bound the total degree of the threefold map or show that the covering curves form an order-one family. Nor is generically finite behavior of $|A|$ supplied by the section bound for $|L|$. The canonical contribution remains $LC=AC+KC$. For a smooth general curve with generically generated normal bundle, adjunction gives $2g(C)-2=KC+\deg N_{C/T}$ with $\deg N_{C/T}\ge0$; this yields no upper bound for either $g(C)$ or $KC$. An admissible curve blowup still requires the separate whole-curve nef thresholds recorded in the adjoint-minimum theorem.

## Scope at the attained minimum

The moving-surface alternative in the attained adjoint-minimum theorem requires $A^2S\le35$, without imposing any transferred atomicity on $T$. The argument above uses exactly that moving family, the two nef assumptions, and birational strictness. If $A^3>1225$, it produces the pencil with (1)–(2). The complementary condition $A^3\le1225$ belongs to the small-adjoint-volume branch and is not bounded by this note.

The canonical term remains explicit: the source-relevant pairing is $k=AK_TS$, not merely the small polarization degree $d$. The proof supplies no uniform upper bound for $\theta=K_TA^2/A^3$. It also does not prove that an $A$-null base curve is contractible by a projective crepant morphism. Those additional assertions are unnecessary for the produced rational pencil, but cannot be inferred from (4).

Thus the moving-surface branch is now controlled whenever its normalized canonical contribution is controlled. An unbounded residual sequence in this branch must escape through that contribution, rather than through an unrecorded base-resolution term. No unrestricted bound for the attained adjoint minimum or for all Calabi–Yau Hodge numbers follows yet.
