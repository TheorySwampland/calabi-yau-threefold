# A Hessian gap separates divisorial walls

Continuation: [bounded-flop separation](general-bounded-flop-divisorial-separation.md) extends one seed-dependent neighborhood to every one-flop neighbor, and more generally to depth k with k+2 below the minimum full-face Hessian rank. The argument uses cubic rank change and covering curves, independently of the general negative-prime bound.

Date: 2026-10-27. Status: a new geometric separation theorem in the smooth prime-free proportional-square residual, with a bounded-Chern finiteness consequence and a sharper small-wall alternative. The deductions await independent mathematical review. They do not prove rational selection or control infinite small contractions; unrestricted deformation finiteness remains unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold. Fix an integral ample class \(H\), and suppose

\[
\alpha\text{ is nef},\qquad \nu(\alpha)=2,\qquad
\alpha^2=\kappa c_2(X),\quad\kappa>0,\qquad
c_2(X)E>0\quad\text{for every prime divisor }E.
\tag{DS1}
\]

Assume that there is no nonzero rational nef Chern-zero class, as in the surviving selector problem. Put

\[
\begin{aligned}
V&=N^1(X)_{\mathbb R},&
K&=c_2(X)^\perp,\\
F&=\operatorname{Nef}(X)\cap K,&
U&=\operatorname{span}_{\mathbb R}F,\\
q_D(A,B)&=DAB,&
f&=(D\mapsto D^3)|_K.
\end{aligned}
\tag{DS2}
\]

Then every nonzero member of the full face, including its square-zero boundary, satisfies

\[
\boxed{\operatorname{rank}q_v\ge4\qquad(0\ne v\in F).}
\tag{DS3}
\]

Consequently there is a constant \(\delta>0\), depending on the fixed numerical geometry, such that

\[
\boxed{
c_2(X)D\ge\delta H^2D
\quad\text{for every }0\ne D\in\overline{\operatorname{Eff}}(X)
\text{ with }\operatorname{rank}q_D\le3.
}
\tag{DS4}
\]

There is also \(\eta>0\) such that, for every such \(D\) and every nonzero \(\gamma\in\overline{\operatorname{NE}}(X)\),

\[
\boxed{
D\gamma\le0
\quad\Longrightarrow\quad
\alpha\gamma\ge\eta H\gamma.
}
\tag{DS5}
\]

For a primitive divisorial contraction, its exceptional prime has Hessian rank at most two. Equation (DS5) therefore gives a neighborhood of \(\alpha\) meeting **no primitive divisorial contraction wall** of the nef cone. Every big boundary facet in that neighborhood is a small-contraction facet.

Furthermore, for every fixed \(M\), there are only finitely many primitive divisorial exceptional primes satisfying \(c_2(X)E\le M\). These conclusions require neither a normal exceptional divisor nor a conic-bundle description, an lc threshold, or a finite automorphism or birational group.

Combining the wall separation with the existing [full-cubic arithmetic theorem](general-arithmetic-null-cone-selection.md), if \(\rho(X)\ge19\) and \(X\) has no nonzero rational nef cube-zero class, every neighborhood of \(\alpha\) meets infinitely many distinct **small** contraction walls. This strengthens the earlier alternative between small walls and positive-Chern type-III walls at this particular residual.

## The full face and its rational envelope

We use the following completed conclusions of the [square-fiber theorem](general-square-fiber-rationality.md) and [number-field theorem](general-chern-face-number-field.md):

\[
\begin{gathered}
F\text{ is one closed Lorentz cone in }U\text{ for }q_H,\\
uv\in\mathbb R c_2(X)\quad(u,v\in U),\\
\{v\in K:v^2\in\mathbb R c_2(X)\}=U,\\
U\text{ is defined over a finite real algebraic extension of }\mathbb Q.
\end{gathered}
\tag{DS6}
\]

The no-selector assumption says precisely that \(q_H\) is negative definite on

\[
L_{\mathbb Q}=U\cap N^1(X)_{\mathbb Q}.
\tag{DS7}
\]

In particular no rational subspace contained in \(U\) can contain a nonzero nef vector. Otherwise its rational quadratic form would fail to be negative definite, giving a nonzero rational nonnegative-square vector; the orientation in (DS6) would make that vector nef.

Let \(W\) be the smallest rational real subspace containing \(U\). If \(B\) ranges over all algebraic conjugates of \(U_{\mathbb C}\), then

\[
W_{\mathbb C}=\sum_B B,
\qquad B\subset K_{\mathbb C},\qquad
B^2\subset\mathbb Cc_2(X).
\tag{DS8}
\]

For the first equality, take a finite Galois extension over which \(U\) is defined. The sum of its conjugates is Galois-invariant, hence descends to a rational subspace. Every rational space containing \(U\) contains that sum. The other assertions follow from the rational equations in (DS6). The conjugate spaces need not be real or mutually disjoint.

## The rank gap on the square-zero boundary

Take any \(0\ne v\in F\). Since \(\alpha\) is in the positive interior of the Lorentz cone and \(v\) lies in its closed future cone,

\[
H\alpha v>0.
\tag{DS9}
\]

The product statement in (DS6) makes \(\alpha v\) a nonzero positive multiple of \(c_2(X)\). Therefore

\[
q_v(\alpha,\alpha)=0,
\qquad q_v(\alpha,H)>0,
\qquad \alpha^{\perp_{q_v}}=K.
\tag{DS10}
\]

The span of \(\alpha,H\) is a nondegenerate hyperbolic plane for \(q_v\). Splitting off that plane shows

\[
\operatorname{rank}(q_v|_K)=\operatorname{rank}q_v-2.
\tag{DS11}
\]

This formula remains valid when \(v^2=0\); the isotropic vector used to split the plane is \(\alpha\), which is not radical for \(q_v\).

Suppose \(\operatorname{rank}q_v\le3\). Then \(q_v|_K\) has rank zero or one. For every conjugate \(B\) in (DS8),

\[
q_v|_{B\times B}=0,
\tag{DS12}
\]

because \(v\in K\) and \(B^2\) lies on the Chern line. If the restricted form has rank one, its complexification is a nonzero scalar times the square of a linear form. Its vanishing on \(B\times B\) forces that linear form to vanish on \(B\). The rank-zero case is immediate. In both cases,

\[
q_v(W,K)=0.
\tag{DS13}
\]

Let \(W_v\) be the smallest rational subspace containing the individual vector \(v\). No algebraicity of \(v\) is assumed. Since \(v\in U\subset W\), one has \(W_v\subset W\). For rational \(w\in W_v\) and rational \(z\in K\), (DS13) says that the rational linear functional

\[
t\longmapsto twz
\]

vanishes at \(v\). By minimality of its rational envelope, it vanishes on all of \(W_v\). Consequently

\[
W_v^2\subseteq\mathbb R c_2(X).
\tag{DS14}
\]

The space \(W_v\) also lies in \(K\). The entire real square-fiber equality in (DS6) therefore gives \(W_v\subseteq U\). This is a rational subspace containing the nonzero nef vector \(v\), contrary to (DS7). This proves (DS3).

In the relative interior, the previous exact formula gives the stronger specified rank \(\rho+1-\dim U\). The new point of (DS3) is uniformity over the entire closed face, including numerical-dimension-one classes.

## Compactness gives a Chern gap

First recall why the Chern-zero pseudoeffective face equals \(F\) under (DS1). The proportional-square identity makes \(c_2(X)\) nonnegative on every pseudoeffective class. In a divisorial Zariski decomposition of a Chern-zero pseudoeffective class, strict positivity on every prime forces the negative part to vanish. The class is closed movable, and the established smooth movable Chern-zero theorem makes it nef. Hence

\[
\overline{\operatorname{Eff}}(X)\cap K=F.
\tag{DS15}
\]

Consider the normalized low-rank locus

\[
\mathcal R_3=
\{D\in\overline{\operatorname{Eff}}(X):H^2D=1,
\ \operatorname{rank}q_D\le3\}.
\tag{DS16}
\]

The slice of the pseudoeffective cone by \(H^2D=1\) is compact. For example, positive closed divisor currents representing its classes have uniformly bounded mass against the fixed ample Kähler form, and compactness of positive currents bounds their cohomology classes. The Hessian-rank condition is closed, being given by minors of a matrix linear in \(D\). Thus \(\mathcal R_3\) is compact.

Equations (DS3) and (DS15) show that \(c_2(X)D\) is strictly positive on this compact set. Its positive minimum gives \(\delta\) in (DS4). If the set is empty, (DS4) is vacuous and any positive \(\delta\) can be chosen. Homogeneity removes the normalization.

This is a fixed-threefold gap on a specified low-rank algebraic locus. It does not say that \(c_2(X)\) is uniformly positive on the entire pseudoeffective cone, whose zero face is nonempty by hypothesis.

## Uniform separation of negative intersections

The [null Mori-ray theorem](general-null-current-numerical-ray.md) gives

\[
\overline{\operatorname{NE}}(X)\cap\alpha^\perp
=\mathbb R_{\ge0}c_2(X).
\tag{DS17}
\]

Normalize curves by \(H\gamma=1\). Their compact slice contains exactly one point of \(\alpha\)-degree zero,

\[
\gamma_0=\frac{c_2(X)}{Hc_2(X)}.
\tag{DS18}
\]

For every \(D\in\mathcal R_3\),

\[
D\gamma_0\ge\frac{\delta}{Hc_2(X)}>0.
\tag{DS19}
\]

Compactness of \(\mathcal R_3\) makes this positivity uniform for all normalized curve classes in some neighborhood of \(\gamma_0\). Compactness of the curve slice and uniqueness in (DS18) then give \(\eta>0\) such that \(\alpha\gamma<\eta\) places a normalized curve in that neighborhood. Such a curve has positive intersection with every member of \(\mathcal R_3\). The contrapositive, followed by rescaling both variables, proves (DS5).

Equivalently, if \(D_j\) are normalized low-rank pseudoeffective classes and \(\gamma_j\) normalized effective curve classes with \(D_j\gamma_j\le0\), their \(\alpha\)-degrees cannot tend to zero. The argument uses actual closed cones and a compactness limit; it introduces no formal wall lattice or assumed rate of convergence.

## Primitive divisorial contractions

Let \(\varphi:X\to Y\) be a primitive divisorial contraction, with exceptional prime \(E\). Relative Picard number one gives

\[
N^1(X)_{\mathbb R}
=\varphi^*N^1(Y)_{\mathbb R}+\mathbb R[E].
\tag{DS20}
\]

If \(\varphi(E)\) is a point, every pulled-back divisor restricts numerically trivially to \(E\). If its image is a curve, their restrictions factor through divisor classes on that curve, whose numerical space has dimension one. Thus the image of restriction to \(E\) has dimension at most one or two respectively. Since

\[
q_E(A,B)=(A|_E)(B|_E),
\]

one obtains

\[
\boxed{
\operatorname{rank}q_E\le1\text{ in type II},
\qquad
\operatorname{rank}q_E\le2\text{ in type III}.
}
\tag{DS21}
\]

This argument is numerical and works on the possibly singular integral Cartier surface \(E\). It uses neither normality nor smoothness of its image curve. In particular it does not use a classification of singular conic bundles or a coefficient-one log-canonicity assertion.

The divisor \(-E\) is relatively ample for this primitive contraction. Choose a nonzero contracted curve class \(\gamma\), so \(E\gamma<0\). Equations (DS5) and (DS21) give

\[
\alpha\gamma\ge\eta H\gamma.
\tag{DS22}
\]

The same \(\eta\) works for every primitive divisorial contraction of this fixed \(X\). Fix any norm on \(V\). The normalized curve slice is compact, so \(|A\gamma|\le C\|A\|H\gamma\). If \(\|A-\alpha\|<\eta/(2C)\), then (DS22) implies \(A\gamma>0\) on every such contracted ray. This neighborhood cannot meet any of their supporting hyperplanes, proving the stated wall separation.

There is also a global degree consequence for the exceptional primes:

\[
H^2E\le\delta^{-1}c_2(X)E.
\tag{DS23}
\]

For \(c_2(X)E\le M\), their degrees in a fixed projective embedding are bounded. Bounded-degree divisor cycles belong to a finite-type Chow scheme. An exceptional prime is isolated in its numerical class: a different effective divisor numerically equivalent to \(E\) would have negative intersection with general contracted curves covering \(E\), so would have to contain \(E\); its remaining effective part would have zero ample degree and hence vanish. Thus an exceptional prime cannot belong to a positive-dimensional Chow family. A finite-type Chow scheme has only finitely many isolated components, proving the finiteness assertion.

The constants and finite collection depend on \(X\). This is not a uniform bound across different threefolds or different cubic forms.

## The remaining small-wall alternative

For a Calabi–Yau threefold, the big nef cone is locally rational polyhedral and its boundary facets correspond to primitive birational contractions, as used in [the arithmetic null-boundary theorem](general-arithmetic-null-cone-selection.md#consequence-for-the-nonfibered-residual). The preceding separation removes every divisorial facet near \(\alpha\). Thus only small facets can remain there.

If \(\rho(X)\ge19\), the same arithmetic theorem says that finitely many big supporting walls near a nonbig nef ray produce a nonzero rational nef cube-zero class. Consequently, for a nonfibered threefold satisfying (DS1),

\[
\boxed{
\text{every neighborhood of }\alpha
\text{ meets infinitely many distinct small-contraction walls.}
}
\tag{DS24}
\]

The [new automorphism theorem](general-chern-face-automorphism.md) makes \(\operatorname{Aut}(X)\) finite when \(U\) has only one direction modulo its rational part, in particular in both the transverse-rank-two and rank-three norm branches. In that additional sector, the infinitely many walls in (DS24) also give infinitely many automorphism orbits. This observation is not a proof of any cone conjecture or a contradiction to a proved finiteness theorem.

The separation is at one attained smooth nef class on one fixed threefold. It does not transfer algebraicity or this Hessian gap to an unattained movable class on a changing sequence of models. It also does not bound the number of small walls, their curve degrees, or the minimum volume of an ample integral class. Those are precisely the remaining geometric issues for this route.
