# The normalized boundary on the global conic resolution

Date: 2026-10-27. Status: a global projective choice of the local Hilbert resolution, and an exact logarithmic Chern calculation on the normalization of every exceptional prime. Self-incidences of a global singular curve are included. The deductions await independent mathematical review. They do not prove that an arbitrary canonical residual target is a quotient or has the local groups assumed below.

## Result

Let \(Y\) be a projective Gorenstein complex threefold whose singular germs are either a product of an \(A_1\) surface singularity with a smooth curve or the even-sign quotient

\[
\mathbb A^3/V_4\simeq\{uvw=t^2\}\subset\mathbb A^4,
\qquad V_4=C_2\times C_2.
\tag{CB1}
\]

There is a projective smooth crepant resolution

\[
q:X_H\longrightarrow Y
\tag{CB2}
\]

which has the local \(G\)-Hilbert resolution at every point. Its reduced exceptional divisor \(E\) has normal crossings in the étale topology. It need not have simple normal crossings: several local boundary branches may belong to one global prime.

Let \(E_i\) be a global exceptional prime, let \(\nu_i:S_i\to E_i\subset X_H\) be its normalization, and let \(C_i\) be the normalization of its image singular curve. Then \(S_i\) is smooth, and

\[
f_i:S_i\longrightarrow C_i
\tag{CB3}
\]

is a conic bundle with smooth general fiber \(\mathbb P^1\). If \(d_i\) denotes the number of enhancement branches on \(C_i\), each of its \(d_i\) singular fibers is reduced and consists of two rational curves meeting transversely at one point. Distinct branches at the same point of \(Y\) give distinct points of the normalized curve and distinct fibers of \(f_i\).

Define \(D_i\subset S_i\) by all other local branches of \(E\) along the selected normalization branch. This includes the conductor preimages when the other branch belongs to \(E_i\) itself. Then \(D_i\) is exactly the union of those \(d_i\) singular fibers, each taken with coefficient one.

For the intrinsic logarithmic sheaf and residue cycle from the [discriminant construction](general-log-discriminant-compensation.md), put

\[
\mathcal F_E=
\left(\Omega_{X_H}^1+\mathcal O_{X_H}\frac{df}{f}\right)^{**},
\qquad
\Psi_\alpha=c_2(X_H)+\alpha E^2-[Z_E].
\tag{CB4}
\]

Writing \(g_i=g(C_i)\), the exact pairing is

\[
\boxed{
\Psi_\alpha E_i
=(8\alpha-4)(1-g_i)+(3-5\alpha)d_i.
}
\tag{CB5}
\]

In particular,

\[
\boxed{
\Psi_{3/5}E_i=\frac45(1-g_i),
\qquad
\Psi_{1/2}E_i=\frac{d_i}{2}.
}
\tag{CB6}
\]

Thus the second pairing is nonnegative without a genus or valence assumption. The first is \(4/5\) on every rational component, independently of its valence. Both formulas include global self-incidences.

## A global local-Hilbert model

Let \(\mathcal Y\) be the canonical smooth Deligne–Mumford stack of \(Y\). [Chen–Tseng, *A note on derived McKay correspondence*, Lemma 2.2 and Proposition 2.3](https://arxiv.org/pdf/math/0609737#page=4) construct the normalization of the distinguished component of the Hilbert scheme of \(\mathcal Y\). It is projective over \(Y\), and formation of this normalized component commutes with étale base change on the coarse space. On a quotient chart it is the distinguished \(G\)-Hilbert scheme. Their proof of Theorem 1.1 therefore glues the local Hilbert resolutions into (CB2).

In the present two local models, these resolutions are smooth and crepant and have fibers of dimension at most one. This can be checked directly in the local charts below; it also satisfies the dimension hypothesis used in that theorem. Smoothness, crepancy and the normal-crossings condition for the exceptional boundary descend from the étale charts. No global quotient presentation of \(Y\) by a finite group is required.

If \(Y\) already has a smooth strict Calabi–Yau crepant resolution, then \(X_H\) is strict Calabi–Yau as well. Crepancy preserves the trivial canonical bundle, and rational singularities identify the cohomology of the structure sheaf on either resolution with that on \(Y\).

The construction gives a specified global model, rather than an assertion that every crepant resolution has this boundary geometry. Nor does it separate the global labels of local branches. The normalization calculation below is what removes the need for that separation.

## The conic fiber in the local chart

Use cover coordinates \(x,y,z\), with quotient coordinates

\[
u=x^2,\qquad v=y^2,\qquad w=z^2,
\qquad t=xyz.
\tag{CB7}
\]

The central Hilbert chart has coordinates \(a,b,c\) and map

\[
u=bc,\qquad v=ac,\qquad w=ab,
\qquad t=abc.
\tag{CB8}
\]

It arises from the cluster relations \(yz=ax\), \(zx=by\), \(xy=cz\), with basis \(1,x,y,z\). The exceptional boundary on this chart is \(abc=0\). For example, the branch \(a=0\) maps to the \(u\)-axis by

\[
(b,c)\longmapsto u=bc.
\tag{CB9}
\]

The central fiber is the transverse union \(b=0\) and \(c=0\). Each curve is completed to a \(\mathbb P^1\) by the adjacent corner Hilbert chart. For example, the chart with cluster basis \(1,x,y,xy\) has coordinates \(A=x^2\), \(B=y^2\), \(C=z/(xy)\), and map

\[
u=A,\qquad v=B,\qquad w=ABC^2,
\qquad t=ABC.
\tag{CB10}
\]

Together with its permutations, this gives the four smooth charts of the central triangulation of the junior simplex. The two components of (CB9) are precisely the intersections with the other two exceptional branches. No additional boundary component occurs on the selected surface. Away from enhancement points, the \(A_1\) product model has one smooth exceptional \(\mathbb P^1\)-bundle and no other boundary branch.

The normalization of a normal-crossings divisor is smooth. The morphism from \(S_i\) factors through \(C_i\) by normality. Its Stein factorization has finite factor of degree one, because the generic exceptional \(A_1\) fiber is one connected \(\mathbb P^1\); this finite factor is an isomorphism since \(C_i\) is normal. Hence (CB3) has connected fibers. The local charts prove the claimed description of every special fiber and of \(D_i\), even when two or three local axes at an enhancement belong to the same global singular curve.

## Residue on a selected normalization branch

For a normal-crossings divisor, including one with self-intersections, \(\mathcal F_E\) is the locally free logarithmic differential sheaf. This can be seen in coordinates, or by its agreement with \(\Omega^1(\log E)\) in codimension one and reflexivity of both sheaves.

There is a canonical exact sequence on \(S_i\):

\[
0\longrightarrow\Omega_{S_i}^1(\log D_i)
\longrightarrow\nu_i^*\mathcal F_E
\overset{\operatorname{res}_i}{\longrightarrow}\mathcal O_{S_i}
\longrightarrow0.
\tag{CB11}
\]

Indeed, select the local branch \(x=0\). The logarithmic basis is \(dx/x\) together with the regular or logarithmic differentials in the other coordinates. The residue sends \(dx/x\) to one and the other basis elements to zero. On changing the branch equation to \(ux\), its logarithmic differential changes by \(du/u\), which has residue zero. Thus these maps glue on the normalization, without a global ordering of the remaining branches. Their kernels are exactly the logarithmic differentials of the other-branch divisor \(D_i\). In particular, a self-intersection preimage is retained in the kernel boundary; it is not discarded as part of the same global prime.

Write \(A_i=\nu_i^*\mathcal F_E\). The sequence gives

\[
c_1(A_i)=K_{S_i}+D_i,
\qquad
c_2(A_i)=e(S_i\setminus D_i).
\tag{CB12}
\]

The latter is the logarithmic Chern–Euler identity for the SNC pair \((S_i,D_i)\), which also follows by expanding the residue sequence on this smooth surface.

By (LC13) of the [discriminant construction](general-log-discriminant-compensation.md#the-rank-three-pole-sheaf),

\[
c_1(\mathcal F_E)=E,
\qquad c_2(\mathcal F_E)=c_2(X_H)+E^2-[Z_E].
\tag{CB13}
\]

Projection formula for the finite birational normalization, \(\nu_{i*}[S_i]=[E_i]\), and (CB12)–(CB13) therefore give

\[
\boxed{
\Psi_\alpha E_i
=e(S_i\setminus D_i)
-(1-\alpha)(K_{S_i}+D_i)^2.
}
\tag{CB14}
\]

No adjunction formula for a possibly nonnormal \(E_i\) is inserted here. All Chern classes are pulled back from the locally free sheaf on the smooth threefold and evaluated on its smooth normalization.

## The numerical calculation

Let \(g=g_i\), \(d=d_i\), and let \(f\) be the class of a fiber of (CB3). The conic bundle is smooth except at \(d\) reduced nodal fibers, so

\[
e(S_i)=4(1-g)+d,
\qquad \chi(\mathcal O_{S_i})=1-g,
\qquad K_{S_i}^2=8(1-g)-d.
\tag{CB15}
\]

For the middle equality, every fiber has arithmetic genus zero, so \(R^1f_{i*}\mathcal O_{S_i}=0\), while connectedness gives \(f_{i*}\mathcal O_{S_i}=\mathcal O_{C_i}\). The last equality then follows from the surface Noether formula. Also,

\[
D_i\equiv df,\qquad f^2=0,\qquad K_{S_i}f=-2.
\tag{CB16}
\]

Each removed singular fiber has Euler number three. Consequently

\[
e(S_i\setminus D_i)=4(1-g)-2d,
\qquad (K_{S_i}+D_i)^2=8(1-g)-5d.
\tag{CB17}
\]

Substitution in (CB14) proves (CB5) and (CB6). For any effective real combination \(N=\sum_i n_iE_i\), it gives in particular

\[
\boxed{
\Psi_{1/2}N=\frac12\sum_i n_i d_i\ge0.
}
\tag{CB18}
\]

## An arbitrary selected exceptional support

The nonnegative pairing does not require the selected support to be a union of connected incidence components. Let \(E'\) be any reduced subcollection of the global exceptional primes of (CB2), and fix an included prime \(E_i\). Keep its normalization \(S_i\), its conic bundle and all \(d_i\) singular fibers. Only its selected-branch boundary changes: \(D_i'\) consists of the intersections with the other local branches belonging to \(E'\). A branch belonging to the same global \(E_i\) is automatically retained, so conductor preimages are still counted.

Let \(n_{i,0},n_{i,1},n_{i,2}\) be the numbers of singular fibers containing respectively zero, one or two selected boundary components. Thus

\[
n_{i,0}+n_{i,1}+n_{i,2}=d_i,
\qquad k_i:=n_{i,1}+2n_{i,2}\le2d_i.
\tag{CB19}
\]

Each individual component of a reducible conic fiber is a \((-1)\)-curve \(R\), with \(K_{S_i}R=-1\). Relative to no boundary in that fiber, selecting one component decreases the Euler number of the complement by two and changes \((K_{S_i}+D_i')^2\) by \(-3\). Selecting both components decreases the complement Euler number by three and changes that square by \(-4\). Different fibers are disjoint. Consequently

\[
e(S_i\setminus D_i')=4(1-g_i)+d_i-2n_{i,1}-3n_{i,2},
\]
\[
(K_{S_i}+D_i')^2
=8(1-g_i)-d_i-3n_{i,1}-4n_{i,2}.
\tag{CB20}
\]

The same selected-residue sequence (CB11) holds for \(E'\) and \(D_i'\). If

\[
\Psi_{\alpha,E'}=c_2(X_H)+\alpha(E')^2-[Z_{E'}],
\]

the projection formula therefore gives

\[
\boxed{
\begin{aligned}
\Psi_{\alpha,E'}E_i
&=(8\alpha-4)(1-g_i)+(2-\alpha)d_i\\
&\quad +(1-3\alpha)n_{i,1}+(1-4\alpha)n_{i,2}\\
&=\Psi_{\alpha,E}E_i+(4\alpha-1)n_{i,0}+\alpha n_{i,1}.
\end{aligned}
}
\tag{CB21}
\]

In particular,

\[
\boxed{
\Psi_{1/2,E'}E_i
=\frac{3d_i-k_i}{2}
=\frac{d_i}{2}+n_{i,0}+\frac{n_{i,1}}2
\ge\frac{d_i}{2}\ge0,
}
\tag{CB22}
\]

and

\[
\boxed{
\Psi_{3/5,E'}E_i
=\frac45(1-g_i)+\frac75n_{i,0}+\frac35n_{i,1}.
}
\tag{CB23}
\]

Thus the rank-five pairing is at least \(4/5\) on every included rational component, and the limiting pairing is nonnegative on every included component in every genus. For any effective real divisor \(N=\sum_{E_i\subset E'}n_iE_i\), these conclusions sum with its actual coefficients:

\[
\Psi_{1/2,E'}N\ge\frac12\sum_i n_i d_i\ge0;
\qquad
\Psi_{3/5,E'}N\ge\frac45\sum_i n_i
\quad\text{if every included }g_i=0.
\tag{CB24}
\]

No movability, exact-negative-part property, or support-incidence condition is used in (CB21)–(CB24). Those global properties are needed elsewhere when this local surface calculation is applied to a directed history.

The [rank-adjusted initial-defect construction](general-initial-log-defect-selection.md) uses these pairings with nonnegative local transport and the common endpoint. The present note establishes the global model and its numerical boundary input, including the self-incidence issue; it does not assume a finite cover separating the branches.
