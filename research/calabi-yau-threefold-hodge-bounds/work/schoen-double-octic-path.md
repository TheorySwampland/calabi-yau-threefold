# A double-octic branch of the Schoen closure

Research date: 2026-10-14. This synthesizes the new geometric constructions in [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md) and [ci-double-octic-transition.md](ci-double-octic-transition.md). The complete path and its consequences are pending independent review. No identification is inferred from equality of Hodge numbers.

## Result

The closure of the original Schoen smooth projective deformation class under projective flops and forward projective small transitions contains the general smooth double-octic deformation class with Hodge pair $(1,149)$. More precisely, it contains the directed path

\[
\boxed{
(19,19)
\ \xrightarrow{\ 14\text{ flops}\ }\ (19,19)
\ \xrightarrow{\ N=53,\ r=16\ }\ (3,56)
\ \xrightarrow{\ N=7,\ r=1\ }\ (2,62)
\ \xrightarrow{\ N=88,\ r=1\ }\ (1,149).
}
\tag{1}
\]

Each labeled arrow after the flops consists of a projective small contraction with $N$ ordinary double points, followed by a projective smoothing; $r$ is the numerical rank of the exceptional curves. In particular, the first contraction is nonprimitive.

The final deformation class has no rational genus-one fibration on any projective birational model. Thus the entire enlarged Schoen closure cannot be placed inside the birational genus-one-fibered class merely by proving preservation along these transitions. The intermediate genus-one fibrations also exhibit a rise in exact multisection index from one to four.

## Actual geometric identification

Choose two general cubic pencils on two copies of $\mathbf P^2$. Their nine base points on each side are partitioned into sets of sizes seven and two. The first arrow in (1) flops the fourteen curves in one cross rectangle; the next arrow contracts the two diagonal rectangles, of sizes $7\times7$ and $2\times2$.

The key construction proves that a smoothing of this target is a general complete intersection

\[
\widetilde X\subset\operatorname{Bl}_p\mathbf P^3\times\mathbf P^2,
\qquad
[\widetilde X]=(2H-E+V)(2H-E+2V).
\tag{2}
\]

Here $H$ is pulled back from $\mathbf P^3$, $E$ is the exceptional divisor, and $V$ is pulled back from the other $\mathbf P^2$.

For clarity, the decisive family is explicit. The two chosen base points on each plane define a section $\sigma_A$ or $\sigma_B$ of $E_A=E_B=\mathcal O(1)\oplus\mathcal O(2)$. Lift the cubic pencils to sections $\tau_i,\upsilon_i$ satisfying $\sigma_A\wedge\tau_i=f_i$ and $\sigma_B\wedge\upsilon_i=g_i$. Then

\[
\Phi_\epsilon
=\sigma_A\otimes\sigma_B
+\epsilon(\tau_0\otimes\upsilon_1-\tau_1\otimes\upsilon_0)
+\epsilon^2\Chi
\tag{3}
\]

has

\[
\left.\frac{\det\Phi_\epsilon}{\epsilon}\right|_{\epsilon=0}
=f_0g_1-f_1g_0.
\]

For general $\Chi$, this bicubic family smooths precisely the 53 diagonal nodes and retains the 28 cross nodes. Explicit local row and column rescalings give opposite resolution rulings on the two cross rectangles. Gluing those local resolutions to the identity elsewhere gives a flat smoothing of the projective two-block target. The nearby fibers are the global incidence varieties in $\mathbf P(E_A)\times\mathbf P^2$. Since $\mathbf P(E_A)=\operatorname{Bl}_p\mathbf P^3$ and its tautological class is $2H-E$, these are exactly (2).

This local resolution construction is essential: the naive closure of the incidence varieties in a fixed projective bundle can have extra central components. The proof uses the locally rescaled resolutions, and extends an ample line bundle from the central target using $H^2(\mathcal O)=0$. The detailed construction and ruling calculation are in [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md).

## Two further small transitions

Blowing down the first factor of (2) gives a complete intersection in $\mathbf P^3\times\mathbf P^2$ of bidegrees $(2,1)$ and $(2,2)$ containing $\{p\}\times\mathbf P^2$. Its seven nodes are the transverse rank-one points of a $2\times3$ Jacobian matrix with row degrees one and two. The strict transform (2) is their projective small resolution. Varying both equations in their complete linear systems smooths the target to

\[
X=\left[\begin{array}{c|cc}
\mathbf P^3&2&2\\
\mathbf P^2&1&2
\end{array}\right],
\qquad (h^{1,1},h^{2,1})(X)=(2,62).
\tag{4}
\]

Write its equations as $a(v)\cdot u=0$ and $u^{\mathsf T}Q(v)u=0$, where all entries of $a$ and $Q$ are quadrics on $\mathbf P^3$. Projection to $\mathbf P^3$ has Stein factor

\[
W:\quad z^2=-a^{\mathsf T}\operatorname{adj}(Q)a.
\tag{5}
\]

The branch equation has degree eight. The map $X\to W$ is a projective small resolution of 88 ordinary double points: eight arise from smooth conic fibers where $a=0$, and 80 from line fibers where the restricted binary quadratic vanishes identically. The lines and conics span one numerical ray; the conic class is twice the line class. Varying the branch polynomial in the full octic system gives a projective flat smoothing to a general smooth double octic. All singularity counts and morphism identifications are proved in [ci-double-octic-transition.md](ci-double-octic-transition.md).

The numerical checks along the path are

\[
\begin{aligned}
19-(16+1+1)&=1,\\
19+(53-16)+(7-1)+(88-1)&=149,\\
2(53+7+88)&=296=-e(Y).
\end{aligned}
\tag{6}
\]

They check the geometry; they are not used to identify its deformation classes.

## Fibration and endpoint

The projection of (2) to $\mathbf P^2$ has a rational section supplied by $E\cap\widetilde X$. After the seven-node transition, the projection of (4) to $\mathbf P^2$ is still genus-one fibered, but its general fiber is an intersection of two quadrics in $\mathbf P^3$. Since $\operatorname{Pic}(X)=\mathbf ZH\oplus\mathbf ZV$, all divisor degrees on that fiber are divisible by four, and $H$ has degree four. Its exact multisection index is therefore four. Thus the multisection-degree bound of three available for first block successors does not persist through the next small transition.

The final smooth double octic has Picard rank one. A nonzero nef divisor on it is ample, so it has neither a genus-one morphism nor a nontrivial projective small contraction. It also has no rational genus-one fibration: the minimal-model construction of [Grassi–Wen, *Higher dimensional elliptic fibrations and Zariski decompositions*, Theorem 26](https://arxiv.org/pdf/1904.02779) would produce a birational terminal minimal model with such a morphism; [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013) connects that model to the double octic by flops. Picard rank one forbids the first flop. The same argument is detailed in [genus-one-small-transition.md](genus-one-small-transition.md#birational-nonexistence-on-the-quintic).

Every member of the smooth double-octic deformation class has Picard rank one, since $h^{2,0}=0$ and $h^{1,1}=1$ are constant. Hence this entire endpoint class has no further projective flop or nontrivial projective small transition.

## Whole-class scope and remaining question

The smooth parameter spaces used in (2) and (4), and the smooth octic-branch parameter space, are connected open subsets of irreducible coefficient spaces. Thus the three families in (1) are actual smooth deformation classes connected by the stated arrows. This supplies the asserted inclusion in the enlarged closure of the whole Schoen source deformation class. The transport statements in [birational-deformation-transport.md](birational-deformation-transport.md) allow these successor labels to be considered at the level of that entire class; they do not require every member to carry the displayed presentation.

The result provides one complete branch ending outside birational genus-one fiberedness. It does not classify all outgoing contractions from the intermediate classes and does not prove or disprove finiteness of all branches. Its endpoint has $h^{1,1}+h^{2,1}=150$, below the already reached Weierstrass value 274, so the new consequence is geometric reachability outside the fibered class, not a larger attained Hodge sum.
