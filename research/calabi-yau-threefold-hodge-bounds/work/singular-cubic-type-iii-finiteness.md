# Type-III finiteness with a singular intersection cubic

Date: 2026-10-12. This note extends [smooth-cubic-type-iii-finiteness.md](smooth-cubic-type-iii-finiteness.md). The new input is a direct argument about low-rank Hessians near the singular locus of a cubic. The resulting conditional theorem is a deduction in this research unit, pending independent review.

Scope updated: 2026-10-27. The normal arithmetic proof is retained. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) supplies a separate extension to every primitive type-III divisor, because an infinite family produces a real nef square-zero limit of Hessian rank at most two. No nonnormal finite-discard hypothesis is needed.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold, and put

$$
V=N^1(X)_{\mathbf Q},\qquad n=\dim V,\qquad F(v)=v^3,
\qquad q_v(A,D)=vAD.
$$

All loci below are taken over $\mathbf C$. Define

$$
R_2=\{[v]\in\mathbf P(V_{\mathbf C}):\operatorname{rank}q_v\le2\},
\qquad
\Sigma_2=\operatorname{Sing}(V(F))\cap R_2.
$$

**Conditional finiteness theorem.** If $\Sigma_2=\varnothing$, then $X$ has only finitely many primitive type-III contractions, including those with nonnormal exceptional divisor. No strict Chern positivity or restriction on the base genus is needed for this finiteness statement.

In particular, the conclusion holds when the projective intersection cubic has only ordinary double points and $n\ge4$. At an ordinary double point its homogeneous Hessian has rank $n-1\ge3$, so it is outside $R_2$. More generally, any collection of singularities whose local quadratic terms all have rank at least three is allowed. The singular locus need not be finite under the stated hypothesis.

For smooth normal exceptional conic surfaces, finiteness bounds their numbers of singular fibres on the fixed $X$. The theorem also includes the usual normal Du Val exceptional surfaces.

Equivalently, an infinite family of primitive type-III contractions forces

$$
\boxed{\Sigma_2\ne\varnothing.}
\tag{1}
$$

The extension actually produces a nonzero real nef representative $\alpha$ with $\alpha^2=0$ and $\operatorname{rank}q_\alpha\le2$. The [Chern-sector accumulation theorem](chern-sector-contraction-finiteness.md#the-null-accumulation-locus) further gives $c_2(X)\alpha=0$. Rationality is not asserted. Merely allowing isolated nodes therefore cannot permit an infinite type-III family.

Under strict positivity of $c_2(X)$ on the nonzero real nef cone, the sector theorem makes all primitive divisorial contractions finite without any cubic hypothesis. If additionally $\rho(X)>40$ and there is no small extremal contraction, the [wall-accumulation criterion](high-rank-cubic-boundary.md) forces a proper fibration. Thus the low-rank singular point is a necessary obstruction for an infinite family, rather than a remaining alternative in that strictly Chern-positive branch.

## A general dimension estimate

The following elementary estimate helps distinguish isolated singularities from smoothness. For a cubic on an $n$-dimensional vector space, let $Z$ be an irreducible component of the projective rank-at-most-$r$ Hessian locus whose generic rank is exactly $r$. Then

$$
\dim Z\le r+\dim\bigl(Z\cap\operatorname{Sing}(V(F))\bigr),
\tag{2}
$$

where the empty set has dimension $-1$.

To prove this, take the closure $I_Z\subset V\times V$ of the pairs $(x,y)$ with $[x]\in Z$ of rank exactly $r$ and $q_x(y,-)=0$. It has dimension

$$
\dim I_Z=\dim Z+1+n-r.
$$

Intersect it with the diagonal, which has codimension $n$. The intersection is nonempty because it contains $(0,0)$, and its dimension is at least $\dim Z+1-r$. Euler's identity identifies the diagonal condition $q_x(x,-)=0$ with $dF_x=0$. Consequently the intersection lies in the affine cone over $Z\cap\operatorname{Sing}(V(F))$, or consists only of the origin if that projective intersection is empty. This proves (2).

In particular, isolated singularities give $\dim R_2\le2$. Every two-dimensional component must contain a rank-at-most-two singular point. Under $\Sigma_2=\varnothing$, all components have dimension at most one. The same argument applied to a component of smaller generic rank gives its corresponding sharper bound.

## Transversality without a smooth cubic

Assume $\Sigma_2=\varnothing$. Let $\alpha\in R_2\cap V(F)$. It is a smooth point of $V(F)$ by hypothesis. Its Hessian has rank exactly two: a rank-one quadratic form vanishing on $\alpha$ would have $q_\alpha(\alpha,-)=0$, contrary to smoothness.

After a projective linear change and a shear, write

$$
\alpha=[1:0:\cdots:0],\qquad
F=x_0^2x_1+G(x_1,z),\qquad G_0(z)=G(0,z).
\tag{3}
$$

The key replacement for ambient smoothness is that $G_0$ is **nonconical**. Suppose otherwise. There would be a nonzero vector $v$ such that $\partial_vG_0$ vanishes identically. Since $G_0$ is cubic,

$$
\operatorname{Hess}G_0(v)=0,
\qquad \nabla G_0(v)=0.
$$

Choose $a\in\mathbf C$ with

$$
a^2+G_{x_1}(0,v)=0.
$$

Then $p=[a:0:v]$ is a singular point of $V(F)$. At $p$, the Hessian blocks indexed by $(x_0,z)$ vanish; only the row and column indexed by $x_1$ can be nonzero. Thus its rank is at most two, giving $p\in\Sigma_2$, a contradiction.

Now the tangent-space calculation from the smooth-cubic proof applies. In the affine chart $x_0=1$, the linearized rank-two condition is

$$
\operatorname{Hess}_zG(\delta x_1,\delta z)=0.
\tag{4}
$$

If a tangent vector also lies in $T_\alpha V(F)$, then $\delta x_1=0$. Equation (4) becomes $\operatorname{Hess}G_0(\delta z)=0$, which implies $\partial_{\delta z}G_0=0$ and hence $\delta z=0$. Therefore

$$
T_\alpha R_2\cap T_\alpha V(F)=0,
\qquad \dim T_\alpha R_2\le1.
\tag{5}
$$

Every curve component $C\subset R_2$ is consequently smooth at its intersection with $V(F)$ and meets it transversely. No such component is contained in $V(F)$, and Bézout gives exactly

$$
3\deg C
\tag{6}
$$

distinct geometric intersection points. These are the points at infinity needed in the arithmetic argument.

## The line case without Thom–Sebastiani

The smooth-cubic proof used a Thom–Sebastiani theorem to treat lines in $R_2$. Here a direct linear-algebra argument replaces that theorem, so its ambient smoothness hypothesis is unnecessary.

Let $C=\mathbf P(U)\subset R_2$ be a line. By (6), the binary cubic $F|_U$ is squarefree. Choose any complement $W$ and write, for $v\in U$,

$$
q_v=
\begin{pmatrix}
A(v)&B(v)\\
B(v)^{\mathsf T}&D(v)
\end{pmatrix}
\quad\text{on }V_{\mathbf C}=U\oplus W.
\tag{7}
$$

The $2\times2$ matrix $A(v)$ is the Hessian of the binary cubic, up to a nonzero fixed scalar. Its determinant is a squarefree binary quadratic: the discriminant of this quadratic is a nonzero scalar multiple of the discriminant of $F|_U$.

At either of the two zeros of $\det A$, the matrix $A$ has rank one. Every column of $B$ must belong to $\operatorname{im}A$. Otherwise, in coordinates diagonalizing $A$ to $\operatorname{diag}(a,0)$, an appropriate $3\times3$ minor of (7) is $-ab^2\ne0$, contradicting $\operatorname{rank}q_v\le2$.

Hence every degree-two entry of $\operatorname{adj}(A)B$ vanishes at both zeros of $\det A$. Division gives a constant matrix $R$ with

$$
B=AR.
$$

For generic $v$, the Schur complement and the rank-two condition then give $D=R^{\mathsf T}AR$. This is a polynomial identity and holds for every $v$. Thus every rank-two member has the same codimension-two kernel

$$
K=\{(-Rw,w):w\in W\}.
\tag{8}
$$

When the line contributes infinitely many rational numerical directions, it is defined over $\mathbf Q$, and $K$ is rational as the kernel of a rational rank-two member. All contracted ruling classes associated with divisors on this line annihilate $K$. They lie in a fixed two-dimensional subspace of $N_1(X)_{\mathbf R}$, whose intersection with the pointed Mori cone has at most two extremal rays. Therefore each line contributes at most two primitive contractions.

## Completion of the finiteness argument

The geometric input for a normal type-III exceptional divisor $E\to B$ is unchanged from [smooth-cubic-type-iii-finiteness.md](smooth-cubic-type-iii-finiteness.md):

$$
\operatorname{rank}q_E=2,\qquad
2F(E)+c_2(X)E=12(1-g(B)),\qquad
g(B)\le h^{2,1}(X).
\tag{9}
$$

The rank statement uses the nondegenerate restriction space spanned by $K_E$ and the conic fibre; it includes normal Du Val surfaces. The genus bound comes from the semismall summand $H^1(B)(-1)\subset H^3(X)$. There is at most one exceptional prime divisor on each positive numerical ray, and each such divisor supports at most two primitive contraction rays.

For clarity, the arithmetic step now applies as follows. There are finitely many components of $R_2$ and finitely many values of the right-hand side $k$ of (9).

* If $k\ne0$, the projective closure of $2F(v)+c(v)=k$ on the cone over an irreducible curve $C\subset R_2$ is a degree-three cover of $C$. It avoids the vertex. By (5), at infinity its local equation is $2u+c(u)t^2=kt^3$. Every point at infinity is smooth and ramified in the projection. A reducible degree-three cover would have a degree-one component, which must meet infinity but cannot ramify there. The cover is therefore irreducible and has $3\deg C\ge3$ distinct points at infinity.
* If $k=0$ and $C$ is nonlinear, either $c|_C=0$, leaving only the finitely many directions $C\cap V(F)$, or the residual degree-two cover has at least $2\deg C\ge4$ distinct ramified points at infinity. Indeed, at most $\deg C$ of the $3\deg C$ points in (6) can also have $c=0$. Generator-line components over common zeros contribute only finitely many fixed numerical directions.
* The line components are finite by (8), and isolated points of $R_2$ contribute finitely many numerical directions.

Siegel's theorem gives finiteness of integral numerical classes on the affine curves in the first two cases. The precise arithmetic input is [Corvaja–Zannier, Theorem 1](https://www.numdam.org/item/10.1016/S1631-073X%2802%2902240-9.pdf). Passing to a fixed finite number field for the components and normalization, and enlarging a fixed finite set of places, does not affect its application to the original integral lattice classes. This proves the normal-divisor case.

For the unrestricted theorem, the [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) verifies (G) for every primitive type-III divisor. The [positive-sign theorem](type-iii-positive-sign-finiteness.md) and independent nef correction $E+2H$ then give, from any infinite sequence, a nonzero nef limit $\alpha$ with

$$
\alpha^2=0,\qquad \operatorname{rank}q_\alpha\le2.
$$

Indeed, after finite discard $HE_i^2\le0$; compactness gives a nef normalized limit, and the resulting $H\alpha^2\le0$ forces $\alpha^2=0$. The rank condition is closed and holds for every type-III form, without normality. This is the [real-nef square-zero criterion](integral-conic-factor.md#extension-to-every-type-iii-divisor). Since $dF_\alpha=3\alpha^2=0$, the point $[\alpha]$ belongs to $\Sigma_2$, contrary to the hypothesis. This proves the theorem without extending the normal genus formula to arbitrary nonnormal surfaces.

## Remaining singularity

The new obstruction is explicit: a nonzero complex class $p$ satisfying

$$
p^2=0,\qquad \operatorname{rank}\bigl(p\cdot-\cdot-\bigr)\le2.
$$

At a singular projective point, the radial direction is in the homogeneous Hessian kernel. Thus the local quadratic term has the same rank as that homogeneous Hessian; for $n=\rho(X)$ its corank is at least $n-3$ in the $n-1$ local variables. In large rank this is much more degenerate than an ordinary double point.

This note does not exclude isolated singularities of that high corank, positive-dimensional low-rank singular loci, or nonlinear Hessian components meeting them. Nor does it claim that every such algebraic cubic is realizable by a Calabi–Yau threefold. It isolates a necessary singular-cubic mechanism for every infinite type-III family. The complete numerical bridge and sector theorem exclude that family under strict Chern positivity; outside that positivity hypothesis, the required real-nef point is Chern-null and need not be rational.

Status: complete conditional extension as written, pending independent review. Only this new work note was created; no existing note, summary, or commit was changed.
