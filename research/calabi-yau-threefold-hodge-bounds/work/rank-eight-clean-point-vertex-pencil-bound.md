# Rank-eight clean point vertex pencil bound

Research date: 2026-10-22. Status: new deduction, pending separate mathematical review. This note extends the [vertex-free pencil bound](rank-eight-ruling-pencil-extension-bound.md) to a rank-eight coordinate system whose entire base scheme consists of reduced isolated points. The local halfspinor singularity contributes one unit to a surface Chern number and exactly one unit to the five-section cokernel, so the number of vertices requires no separate bound.

The separate [clean curve theorem](rank-eight-clean-curve-vertex-correction.md) treats a smooth connected curve base; its class with $HC\le2$ and a blowup embedded in $Q^6$ has a uniform Hodge bound. The [complete-base thickness theorem](rank-eight-complete-base-thickness-bound.md) allows arbitrary curve multiplicities only with additional hypotheses: the coordinate base is the birational complete system's base, it is locally a complete intersection, a smooth product surface exists, and every reduced component has degree at most two. Its bound still depends on the ruling charge $a$. Neither curve theorem asserts an extension to arbitrary nonreduced isolated point bases.

The [finite lci point theorem](rank-eight-finite-lci-vertex-pencil-bound.md) now extends the pencil bound below to arbitrary point-scheme length, provided each local ideal is a regular sequence with a nonzero linear term. It includes the ideals $(x,y,z^m)$ produced by [triality descent](rank-eight-triality-vertex-descent.md), which replaces a clean curve by points of total length at most $HC$ under an additional halfspinor evaluation-escape condition. The [tangent criterion](rank-eight-tangent-base-selection.md) gives a different, conditional selection of the complete base under a generically reduced expected-dimension hypothesis. These mechanisms do not control the new ruling charge, and general fat-point ideals remain unresolved.

## Result

Let $X$ be a smooth connected projective threefold. Suppose eight independent sections of an ample line bundle $H$ satisfy a nondegenerate quadratic relation and have base scheme

\[
Z_0=\{p_1,\ldots,p_N\},\qquad
\mathcal I_{Z_0,p_i}=\mathfrak m_{X,p_i}.
\tag{1}
\]

The case $N=0$ is allowed. Blow up these points, writing $\pi:\widetilde X\to X$ and

\[
\widetilde H=\pi^*H-\sum_i E_i.
\]

The eight sections give a morphism $\widetilde\phi:\widetilde X\to Q^6$ with three-dimensional image. For $N=0$, ampleness makes this morphism finite onto its image. For $N>0$, each exceptional plane maps linearly and injectively to a plane, by the three independent first jets in (1). The irreducible image therefore has dimension at least two; if it had dimension two, it would equal that linear plane, contradicting independence of the eight coordinate sections. Thus $\widetilde\phi$ is generically finite onto its image in all cases. Let $a,b$ be the degrees of the inverse images of general ruling three-planes in the two families. Then

\[
a+b=\widetilde H^3=H^3-N.
\tag{2}
\]

Put $d=H^3$. The conclusion is

\[
\boxed{d\le(\min\{a,b\}+1)^2
\quad\text{or}\quad
X\text{ admits a nonconstant morphism to }\mathbf P^1.}
\tag{3}
\]

In particular, if $\rho(X)=1$, only the degree inequality occurs. Neither a Calabi--Yau assumption nor a bound on $N$ is needed. The statement proved in this note assumes that the coordinate ideal itself is the maximal ideal at every base point; the finite lci extension cited above supplies the specified nonreduced case.

## Local normal form

Work at a point of (1), with regular local ring $R$ of dimension three. Write the isotropic coordinate vector as $v\in R^8$. Its linear part has rank three and spans a totally isotropic three-space: the latter assertion follows by taking the quadratic initial term of $q(v)=0$. A constant orthogonal change of basis puts this space in the first three coordinates of a hyperbolic summand. Those three coordinate functions, denoted $x,y,z$, are a regular system of parameters.

A determinant-one row operation in that summand eliminates its fourth coordinate, since it belongs to $(x,y,z)$. Thus

\[
v=(x,y,z,0;g_1,g_2,g_3,g_4),\qquad xg_1+yg_2+zg_3=0.
\]

A hyperbolic skew shear kills $g_4$, using $g_4\in(x,y,z)$ and the vanishing fourth coordinate. The Koszul description of the syzygies of the regular sequence $x,y,z$ writes $(g_1,g_2,g_3)$ as a skew matrix times $(x,y,z)$. A second skew shear therefore gives

\[
v=(x,y,z,0;0,0,0,0).
\tag{4}
\]

These changes lift to the spinor modules; equivalently the calculation may be made after completion, which preserves the local module and length assertions below.

Write $W=A\oplus Re_4$, where $A=\langle e_1,e_2,e_3\rangle$, and put $w=xe_1+ye_2+ze_3$. Clifford multiplication in (4) is $w\wedge$ on $\bigwedge^\bullet W$. Put

\[
M=\operatorname{coker}\bigl(R\xrightarrow{(x,y,z)}R^3\bigr).
\]

This is a reflexive rank-two module, by the Koszul complex. The even-to-odd image splits into $Rw$, the ideal $\mathfrak m\subset\bigwedge^3A$, and the module $\operatorname{im}(w\wedge A)\wedge e_4\simeq M$. The opposite parity gives the same module types. Consequently the two halfspinor hulls and their canonical images satisfy

\[
E\simeq F\simeq R^2\oplus M,
\qquad E'\simeq F'\simeq R\oplus\mathfrak m\oplus M.
\tag{5}
\]

For either parity the hull quotient is $k_p$, and it has no one-dimensional contribution.

## Surface calculation

Choose a general pure canonical section $s$ of one halfspinor. In the exterior model write its even representative as

\[
s=a_0+A_2+a_4e_{1234}.
\]

The condition $a_0(p)\ne0$ is a nonempty open condition on the pure-spinor quadric. It can be imposed simultaneously at all $N$ points. In the model where $F'$ contains $\mathfrak m e_{1234}$ and $F$ contains $Re_{1234}$, contraction by $s$ sends $e_{1234}$ to the unit $a_0$. Its image on $F'$ is exactly $\mathfrak m$.

On the blowup, each exceptional plane maps linearly to a plane in $Q^6$, by the rank-three linear part of the coordinates. A general ruling three-plane avoids these finitely many planes. Generic transversality therefore makes the moving zero scheme $Z_s\subset X\setminus Z_0$ consist of $a$ reduced points, after labeling the ruling family. The four canonical products have base ideal $\mathfrak m$ at each point of $Z_0$ and at each point of $Z_s$, and have no other base point. Bertini and these first-order generation statements give a smooth surface

\[
S=(s\cdot t=0)\in|H|
\tag{6}
\]

for a general canonical section $t$ of the opposite halfspinor. Thus $S$ contains $Z_0\cup Z_s$ and is smooth at all of them.

On any smooth surface through a clean vertex, row reduction sends the restriction of $(x,y,z)$ to $(u,v,0)$, where $u,v$ are surface parameters. Consequently

\[
F|_S\simeq\mathcal O_S^3\oplus\mathcal I_p,
\qquad \widehat F=(F|_S)^{**}\simeq\mathcal O_S^4
\quad\text{locally at }p.
\tag{7}
\]

The hull quotient has length one, while the canonical image in $\widehat F$ is locally $\mathcal O_S^2\oplus\mathcal I_p^2$. Its fibre has dimension two. Contraction by $s$ extends to $\widehat F$ and remains surjective at the vertex because of its unit coefficient.

The canonical threefold sequences and the finite hull quotients in (5) give $c_2(F)=2H^2$. Taking the surface hull in (7) then gives

\[
\det\widehat F=2H|_S,\qquad c_2(\widehat F)=2d-N.
\tag{8}
\]

Define the rank-three bundle

\[
B=\ker\bigl(\widehat F\xrightarrow{s}\mathcal I_{Z_s/S}(H|_S)\bigr).
\]

Its Chern classes are

\[
\det B=H|_S,\qquad c_2(B)=d-N-a.
\tag{9}
\]

The four canonical kernel sections and $t|_S$ are independent sections of $B$. Indeed $s\cdot t\ne0$ excludes $t$ from the four-dimensional canonical kernel, and nondegeneracy gives $H^0(X,F(-H))=0$, so restriction is injective. Their image $B'\subset B$ has finite cokernel $Q$, and its evaluation kernel is a rank-two vector bundle $K$:

\[
0\longrightarrow K\longrightarrow\mathcal O_S^5
\longrightarrow B'\longrightarrow0.
\]

At every clean vertex, all five sections are canonical. Their values in $B_p$ span at most the two-dimensional canonical image of (7), whereas $B_p$ has dimension three. Thus $\operatorname{length}Q_p\ge1$. In fact it equals one: the four-section cokernel has local length one because its relation vector generates $(u,v)$, and adding the fifth section cannot eliminate it by the preceding fibre-rank observation.

Chern classes therefore give the cancellation

\[
\det K=-H|_S,\qquad
c_2(K)=N+a-\operatorname{length}Q\le a.
\tag{10}
\]

The unit contribution of every clean vertex has disappeared from this upper bound.

## Pencil consequence

Set $V=K^*$. Independence gives $H^0(K)=0$, hence $H^0(V(-H|_S))=0$. Dualizing the evaluation sequence makes $V$ generated by global sections off finitely many points. It has determinant $H|_S$ and $c_2(V)\le a$. The [surface pencil extension lemma](rank-eight-ruling-pencil-extension-bound.md#surface-lemma) excludes $a=0$ and shows that

\[
d>(a+1)^2\quad\Longrightarrow\quad X\longrightarrow\mathbf P^1
\text{ is nonconstant}.
\]

Exchanging the halfspinors gives the same implication with $b$. This proves (3). The conclusion leaves the moving ruling degrees uncontrolled in general; it supplies no unrestricted Hodge bound by itself. The subsequent finite lci theorem preserves this same pencil bound for arbitrary point thickness with a nonzero linear term, but does not treat arbitrary non-lci bases or remove the linear-term hypothesis.
