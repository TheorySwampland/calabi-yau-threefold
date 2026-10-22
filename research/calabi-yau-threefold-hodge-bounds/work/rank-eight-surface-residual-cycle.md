# Rank-eight surface residual cycle

Research date: 2026-10-22. Status: new deduction, pending separate mathematical review. The halfspinor construction is accepted from [the preceding note](rank-eight-halfspinor-reduction.md). This note identifies the exact residual zero-cycle in a smooth product surface meeting a curve vertex properly. The vertex defect cancels against the canonical four-section cokernel, but leaves a complete-intersection length that local algebra does not bound.

For a product surface containing the curve vertex, the [clean curve correction](rank-eight-clean-curve-vertex-correction.md) supplies a divisorial formula and bounds the class with a smooth connected base curve $C$, $HC\le2$, and a blowup embedded in $Q^6$. The [thickness extension](rank-eight-complete-base-thickness-bound.md) additionally requires equality with the birational complete system's base, a locally complete intersection base, a smooth product surface, and degree at most two for every reduced component. It removes multiplicities while retaining dependence on the ruling charge $a$; it does not bound the unrestricted residual length studied here.

## Hypothesis

Let $X$ be a smooth projective threefold with the rank-eight halfspinor construction, and let $H$ be ample. Write $E,F$ for its reflexive halfspinor hulls, with

\[
E^*\simeq F(-H),\qquad \det F=2H,\qquad d=H^3.
\]

Choose an isotropic canonical section $s$ of $E$ and a section $t$ of $F$. Assume the nonzero product $\omega=s\cdot t$ defines a smooth surface $S\in|H|$. Put $L=H|_S$. The following additional conditions are required.

* The surface avoids the finite singularities of the hulls, so $F_S=F|_S$ is a vector bundle.
* The four projected coordinate sections $w_1,\ldots,w_4$ associated with $s$ have finite common zero scheme on $S$. In particular, $S$ contains no curve component of the vertex. A product surface containing such a curve is outside this statement.
* The contraction has image $\mathcal I_Z(L)$ for a zero-dimensional scheme $Z\subset S$. Its kernel is denoted by $B$.
* The four canonical kernel sections and $t|_S$ are linearly independent in $H^0(S,B)$.

The last condition follows in the original primitive Picard-rank-one setting from the independence of the canonical sections, $\omega\ne0$, and $H^0(X,F(-H))=0$. The triality calculation in the preceding note makes the four canonical sections generate $B$ away from their finite coordinate base. No reducedness assumption on $Z$ or on that base is made.

The kernel $B$ is a rank-three vector bundle: an ideal of finite colength in a regular surface has projective dimension at most one. Define

\[
\theta=2d-c_2(F)H,\qquad z=\operatorname{length}Z.
\]

The contraction sequence gives

\[
\det B=L,\qquad c_2(B)=c_2(F)H-d-z=d-\theta-z.
\tag{1}
\]

## Residual formula

Let $G\subset B$ be the image of the four canonical kernel sections and put $Q_0=B/G$. Their canonical relation has no divisorial common factor on $S$, so

\[
0\longrightarrow\mathcal O_S(-L)
\xrightarrow{(w_1,w_2,w_3,w_4)}\mathcal O_S^4
\longrightarrow G\longrightarrow0.
\tag{2}
\]

In particular, $c_2(G)=d$. Since $Q_0$ has finite length, comparison with (1) gives the exact cancellation identity

\[
\boxed{\operatorname{length}Q_0=\theta+z.}
\tag{3}
\]

Let $\tau$ be the image of $t|_S$ in $Q_0$, let $B'$ be the five-section image, and put $Q=B/B'$. Then

\[
Q=Q_0/\mathcal O_S\tau.
\tag{4}
\]

The kernel in the five-section evaluation sequence

\[
0\longrightarrow K\longrightarrow\mathcal O_S^5
\longrightarrow B'\longrightarrow0
\tag{5}
\]

is a rank-two vector bundle, because $B'$ is torsion-free on the smooth surface. Projection to the fifth coordinate in (5) has image $\operatorname{Ann}(\tau)$. Consequently, for the finite subscheme $D$ defined by that annihilator,

\[
0\longrightarrow\mathcal O_S(-L)\longrightarrow K
\longrightarrow\mathcal I_D\longrightarrow0,
\qquad \mathcal I_D=\operatorname{Ann}(\tau).
\tag{6}
\]

This proves

\[
\boxed{\det K=-L,\qquad
c_2(K)=\operatorname{length}D
=\operatorname{length}(\mathcal O_S\tau)
=\theta+z-\operatorname{length}Q.}
\tag{7}
\]

The scheme $D$ is a local complete intersection. Indeed, locally (6) presents its ideal as the quotient of a free rank-two module by one relation; equivalently, the section of $K(L)$ supplied by (6) has zero scheme $D$. This includes nonreduced schemes. One must not identify $G$ with $B$: their finite quotient is precisely the term used in (3).

## Local defect

The cancellation can also be seen pointwise. Let $R=\mathcal O_{S,p}$, let $F'_R\subset F_R$ be the canonical eight-section image, and write

\[
I=(w_1,\ldots,w_4),\qquad J=s(F_R),\qquad
T=F_R/F'_R,\qquad \delta=\operatorname{length}T.
\]

Thus $I\subset J$, $R/I$ has finite length, and $R/J$ is the local ring of $Z$; the case $J=R$ is allowed. Near $S$ the canonical complex has free terms. Its cokernel on $X$ is Cohen--Macaulay of dimension one wherever nonzero, and $S$ contains none of its curve components. Restriction therefore gives the exact self-dual complex

\[
0\longrightarrow F_R^*\longrightarrow R^8
\longrightarrow F_R\longrightarrow T\longrightarrow0.
\tag{8}
\]

Dualizing (2) locally gives

\[
Q_{0,p}\simeq\omega_{R/I}
=\operatorname{Ext}^2_R(R/I,R).
\tag{9}
\]

For completeness, put $C=B_R\cap F'_R$. Split the orthogonal canonical eight-space as $K_s\oplus K_s^\vee$, with $K_s$ the four-dimensional isotropic kernel. The restriction to $K_s$ is the map in (2). Its dual identifies $B_R^*$ with the syzygies of $w$. The complementary four canonical columns consequently induce a map $B_R^*\to C/G_R$. Orthogonality kills the image of $F_R^*\to B_R^*$; exactness of (8) shows that this is its entire kernel. Dualizing $0\to B_R\to F_R\to J\to0$ now gives

\[
C/G_R\simeq\operatorname{Ext}^1_R(J,R)
\simeq\omega_{R/J}.
\]

The sequence $0\to B_R/C\to T\to J/I\to0$, together with (9), yields

\[
\boxed{\delta=2\operatorname{length}(J/I),\qquad
\operatorname{length}Q_{0,p}
=\operatorname{length}(R/J)+\delta/2.}
\tag{10}
\]

Taking degree-two Chern characters in (8) gives $\sum_p\delta_p=2\theta$, recovering (3). Thus the cancellation is pointwise, not only numerical after summation. The residual local contribution is $\operatorname{length}(R\tau_p)$, or equivalently the length of the Artin Gorenstein quotient $R/\operatorname{Ann}(\tau_p)$.

## Degree consequence

Set $a=\operatorname{length}D$. Independence of the five sections gives $H^0(S,K)=0$. The bundle $V=K^*$ satisfies

\[
\det V=L,\qquad c_2(V)=a,\qquad H^0(S,V(-L))=0,
\]

and is generated by global sections off the finite support of $Q$, by dualizing (5). The [pencil extension surface lemma](rank-eight-ruling-pencil-extension-bound.md#surface-lemma) excludes $a=0$ and gives the following alternative without any Picard-number assumption:

\[
\boxed{d>(a+1)^2\quad\Longrightarrow\quad
X\text{ admits a nonconstant morphism to }\mathbf P^1.}
\]

If $\rho(X)=1$, such a morphism is impossible, so

\[
\boxed{d\le(a+1)^2\le(\theta+z+1)^2.}
\tag{11}
\]

This estimate does not require a Noether--Lefschetz statement or a very general product surface.

If the stronger hypothesis $\operatorname{Pic}(S)=\mathbf Z[L]$ holds, then $V$ is slope stable. A destabilizing line subsheaf would have determinant $kL$, $k\ge1$, and would give a section of $K((1-k)L)$. For $k=1$ this contradicts independence; for $k>1$ it contradicts $K((1-k)L)\subset\mathcal O_S((1-k)L)^5$. Bogomolov's inequality then gives the stronger estimate

\[
\boxed{d\le4a\le4(\theta+z).}
\tag{12}
\]

## Local limit

The residual length in (7) need not be small from local algebra alone. For a parameter ideal $(a_0,b_0)$ in a regular surface ring, take

\[
w=(a_0,b_0,0,0),\qquad
D_0=\begin{pmatrix}-b_0&a_0&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},
\qquad
P=\begin{pmatrix}0&w\\D_0&0\end{pmatrix}:R^8\longrightarrow R^4.
\]

With the hyperbolic form pairing the two four-dimensional summands, $P$ gives an exact self-dual complex of the form (8). Take contraction to the first coordinate of $R^4$. Then

\[
J=R,\qquad T\simeq(R/(a_0,b_0))^{\oplus2},\qquad
Q_{0,p}\simeq R/(a_0,b_0).
\]

A generating element $\tau_p$ makes $Q_p=0$ and leaves the entire positive length $\operatorname{length}R/(a_0,b_0)$. These lengths are unbounded in this family of local module models. Smoothness of the product surface adds no local bound: after adjoining a parameter $z_0$, choose the fifth section $e_2+z_0e_1$, so its contraction is $z_0$ and the product surface is smooth.

This construction is a local algebra obstruction, not a claim of global realization by Calabi--Yau threefolds. It shows that the canonical self-duality, finite coordinate base, and smooth product surface do not by themselves force a bounded residual charge. A global bound on $D$, or on $\theta+z$, remains necessary to turn (11) or (12) into an absolute degree estimate.
