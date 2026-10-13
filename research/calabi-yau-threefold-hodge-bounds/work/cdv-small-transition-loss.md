# Cumulative Hodge-sum loss for arbitrary small transition

Status: complete derivation, pending independent review. Batch 23, 2026-10-14. This note extends the nodal cumulative estimate in [semistable-fiber-product-cumulative-loss.md](semistable-fiber-product-cumulative-loss.md) to every actual projective small transition between smooth strict Calabi–Yau threefolds. It does not assert that an arbitrary contraction smooths, or that a local deformation to nodes globalizes.

The complementary note [cdv-root-milnor-bound.md](cdv-root-milnor-bound.md) subsequently strengthens the local estimate to $\mu\ge n^2$ for all cDV germs with smooth small resolutions, and extends this note’s cA loss-localization theorem to all small targets. The monodromy proof here remains an independent route to the cumulative estimate.

## Statement

Let

\[
X\xrightarrow{f}Y\rightsquigarrow X'
\]

be an actual nontrivial small geometric transition: $X$ and $X'$ are smooth projective strict Calabi–Yau threefolds, $f$ is a projective small crepant resolution, and $X'$ is a smooth fiber of a deformation smoothing all of $Y$. Write

\[
r=\rho(X)-\rho(X'),\qquad
g=h^{2,1}(X')-h^{2,1}(X),\qquad
S(X)=h^{1,1}(X)+h^{2,1}(X).
\]

Then

\[
\boxed{g\ge1,\qquad S(X)-S(X')=r-g\le r-1.}
\tag{1}
\]

Consequently, consider any finite forward sequence of such small transitions, permitting arbitrary smooth projective deformations and smooth Calabi–Yau flops between transitions. If the initial Picard number is $R$, the sum of the positive Hodge-sum losses satisfies

\[
\boxed{
\sum_j\max\{S(X_{j-1})-S(X_j),0\}
\le\max\{R-2,0\}.
}
\tag{2}
\]

No restriction on later cDV singularity types, exceptional curve configurations, or smooth deformation classes is imposed. In particular, a source bound $R\le84$, or $R\le83$ in the nonisogenous case, from the earlier semistable fiber-product note gives total positive loss at most $82$, respectively $81$, even if later transitions have nonnodal targets and leave the fiber-product class.

For cA targets a stronger conclusion holds: unless the target contains a node or the suspension of an ordinary plane triple point, the Hodge sum is nondecreasing. This follows from the additional estimate $\mu\ge n^2$ proved below.

The general local input is stronger than positivity: if a singular point has $n$ exceptional components and Milnor number $\mu$, then

\[
\boxed{
\mu-n\in2\mathbf Z_{\ge0},\quad
\mu=n\Longleftrightarrow\text{the point is a node},\quad
\mu-n\ge n-1.
}
\tag{3}
\]

Thus every nonnode contributes a strictly positive local term to the increase of $h^{2,1}$.

## Local topology

Let $(Y,p)$ be an isolated three-dimensional hypersurface singularity admitting a smooth small resolution, with exceptional fiber $E$. In the small Calabi–Yau transition setting the singularities are cDV and $E$ has the homology of a wedge of $n$ two-spheres, where $n$ is its number of irreducible rational components. This statement includes configurations with several branches meeting at one point; no particular drawing of a dual graph is needed. A sufficiently small resolved neighborhood retracts onto $E$. These facts are recorded in [Rossi, *Homological type of geometric transitions*, Proposition 2.7 and Theorem 4.1](https://arxiv.org/pdf/1001.0457#page=9).

Let $U$ be a compact resolved Milnor neighborhood, $L=\partial U$ its link, and $F$ the Milnor fiber. All homology in the proof has rational coefficients. The retraction gives

\[
H_2(U)=\mathbf Q^n,\qquad H_i(U)=0\quad(i>0,\ i\ne2).
\]

Poincaré–Lefschetz duality gives $H_3(U,L)=H^3(U)=0$ and $H_2(U,L)=H^4(U)=0$, so the pair sequence identifies

\[
H_2(L)\simeq H_2(U),\qquad b_2(L)=n.
\tag{4}
\]

Poincaré duality on the closed oriented five-manifold $L$ also gives $b_3(L)=n$.

The Milnor fiber is homotopy equivalent to a bouquet of $\mu$ three-spheres. Its pair sequence, followed by Poincaré–Lefschetz duality, therefore contains

\[
0\longrightarrow H_3(L)
\longrightarrow H_3(F)
\xrightarrow{I}H_3(F,L)
\longrightarrow H_2(L)
\longrightarrow0.
\tag{5}
\]

Here $I$ represents the skew-symmetric middle-dimensional intersection form. Hence

\[
\operatorname{rank}I=\mu-n\in2\mathbf Z_{\ge0}.
\tag{6}
\]

This proves both the local nonnegativity and the parity; neither is inferred from a global Hodge-number identity.

## Monodromy estimate

Choose a local hypersurface equation $h:(\mathbf C^4,0)\to(\mathbf C,0)$ and let $T$ be its Milnor monodromy on $H_3(F)$. The Milnor fibration has total space $S^7\setminus L$. Its Wang sequence, since $H_4(F)=0$, identifies

\[
H_4(S^7\setminus L)\simeq\ker(T-I).
\]

Alexander duality and (4) give

\[
\boxed{\dim\ker(T-I)=b_2(L)=n.}
\tag{7}
\]

Because the origin is a singular point, $h\in\mathfrak m^2$. A’Campo’s theorem says that the Lefschetz number of this local monodromy is zero. One primary analytic proof with exactly this hypothesis is [Giménez Conejero–Lê–Nuño-Ballesteros, *Thom condition and monodromy*, Theorem 0.2 and its implication Theorem 0.1](https://link.springer.com/article/10.1007/s13398-022-01353-y). As only $H_0(F)$ and $H_3(F)$ are nonzero, it gives

\[
0=1-\operatorname{Tr}T,\qquad\operatorname{Tr}T=1.
\tag{8}
\]

If $\mu=n$, (7) implies $T=I$. Equation (8) then forces $\mu=n=1$. The Jacobian algebra has dimension one, so its Jacobian ideal is the maximal ideal. The linear parts of the partial derivatives span $\mathfrak m/\mathfrak m^2$, making the Hessian invertible. The holomorphic Morse lemma identifies the germ with an ordinary double point. Conversely, a node has $\mu=n=1$. Thus

\[
\delta_p:=\frac{\mu-n}{2}
=0\text{ precisely for a node},\qquad
\delta_p\ge1\text{ for every nonnode}.
\tag{9}
\]

For the stronger estimate, all eigenvalues of $T$ are roots of unity; this is the monodromy theorem proved in [Brieskorn, *Die Monodromie der isolierten Singularitäten von Hyperflächen*, Manuscripta Math. 2 (1970), 103–161](https://link.springer.com/article/10.1007/BF01155695). If $m$ is the algebraic multiplicity of the eigenvalue $1$, then $m\ge\dim\ker(T-I)=n$. Taking real parts of the trace and bounding every other eigenvalue below by $-1$ gives

\[
1=\operatorname{Re}\operatorname{Tr}T
\ge m-(\mu-m)
\ge2n-\mu.
\]

No semisimplicity of $T$ is assumed. Consequently

\[
\delta_p\ge\left\lceil\frac{n-1}{2}\right\rceil,
\qquad
\delta_p\ge
\max\left\{1,\left\lceil\frac{n-1}{2}\right\rceil\right\}
\quad\text{if $p$ is a nonnode}.
\tag{10}
\]

All monodromy in this argument is the intrinsic Milnor monodromy of the hypersurface equation. It is not the monodromy of the chosen global smoothing. The local smooth fibers have Milnor topology regardless of how the actual global smoothing passes through the local deformation base.

## Global loss

Let $P=\operatorname{Sing}Y$, and write $n_p$ and $\mu_p$ for the local component count and Milnor number. Set

\[
n=\sum_{p\in P}n_p,\qquad
\mu=\sum_{p\in P}\mu_p.
\]

The rank $r$ of the exceptional curve classes is the relative Picard rank. The homology computation in [Rossi, Theorem 4.3](https://arxiv.org/pdf/1001.0457#page=14) gives

\[
h^{1,1}(X')=h^{1,1}(X)-r,
\qquad
g=\frac{n+\mu}{2}-r.
\tag{11}
\]

Equivalently,

\[
\boxed{
g=(n-r)+\sum_{p\in P}\delta_p,
\qquad
S(X)-S(X')=2r-n-\sum_{p\in P}\delta_p.
}
\tag{12}
\]

Here $n-r$ is the dimension of the relation space among the original exceptional components. If there is a nonnode, (9) and $n-r\ge0$ immediately give $g\ge1$; more precisely $g\ge\#\{p:\ p\text{ is a nonnode}\}$.

If every point is a node, the existence of the actual smoothing of every singularity supplies a relation with every exceptional coefficient nonzero. This is the necessary full-support direction of the Friedman criterion, with the deformation-theoretic passage stated in [Rollenske–Thomas, *Smoothing nodal Calabi–Yau n-folds*, Theorems 1.2–1.3](https://arxiv.org/pdf/0810.0141#page=2). Thus $n-r\ge1$, and (12) again gives $g\ge1$. This establishes (1). A relation supported on only a proper subset of the exceptional locus would not justify this step.

The strengthened local bound also gives

\[
S(X)-S(X')
\le2r-n-\sum_{p\in P}
\left\lceil\frac{n_p-1}{2}\right\rceil.
\tag{13}
\]

If $s=|P|$, then $\mu\ge2n-s$, so

\[
S(X)-S(X')
\le\min\left\{r-1,\left\lfloor\frac{r+s}{2}\right\rfloor\right\}.
\tag{14}
\]

Indeed the unrounded bound is $2r-(3n-s)/2\le(r+s)/2$, using $n\ge r$. In particular, contraction to a single singular point has loss at most

\[
\min\left\{r-1,\left\lfloor\frac{r+1}{2}\right\rfloor\right\}.
\tag{15}
\]

The extra Milnor contribution therefore lowers the possible loss; it cannot create loss beyond the nodal rank budget. The integer $(n+\mu)/2$ behaves numerically like a node count, but nothing here identifies it with the number of nodes in an actual global projective refinement.

## Cumulative estimate

For each transition in a forward chain write $r_j\ge1$ for its Picard-rank decrease and $g_j\ge1$ for its increase of $h^{2,1}$. Smooth projective deformation preserves the Hodge numbers. Smooth Calabi–Yau flops also preserve them: the Picard rank is unchanged by the codimension-one isomorphism, while either small resolution has the same local component count $b_2(L)$ and hence the same local Euler characteristic. Thus neither allowed intermediate operation replenishes the Picard rank.

If the terminal Picard number is $R_{\mathrm{end}}\ge1$, then

\[
\sum_jr_j=R-R_{\mathrm{end}}\le R-1.
\tag{16}
\]

Let $J_+$ be the set of indices with positive Hodge-sum loss. When it is nonempty,

\[
\begin{aligned}
\sum_j\max\{r_j-g_j,0\}
&=\sum_{j\in J_+}(r_j-g_j)\\
&\le\sum_{j\in J_+}r_j-|J_+|\\
&\le R-R_{\mathrm{end}}-1\\
&\le R-2.
\end{aligned}
\tag{17}
\]

If $J_+$ is empty the left side is zero. If $R=1$ there are no nontrivial projective small transitions in this direction. This proves (2). A chain with $m$ transitions additionally satisfies

\[
m\le R-1,
\qquad
S(X_0)-S(X_m)
\le R-R_{\mathrm{end}}-m.
\tag{18}
\]

The bounds are on the sum of positive losses, not merely on net loss. Large increases of the Hodge sum at other steps cannot hide additional positive losses from (17).

## Quadratic estimate for cA singularity

Suppose a point has a local cA equation

\[
uv-f(z,t)=0,
\]

where the plane curve $f=0$ is reduced and has $b$ analytic branches. Then

\[
\boxed{n=b-1,\qquad\mu\ge n^2.}
\tag{19}
\]

Here $n$ is the number of components of any smooth small resolution. The first identity does not assume a particular sequence of blowups or a local class-group presentation.

To prove it, let $K_f\subset S^3$ be the plane-curve link and $T_f$ the monodromy on the first homology of its connected Milnor fiber. Alexander duality gives $H_1(S^3\setminus K_f)=\mathbf Q^b$. The Wang sequence gives

\[
0\longrightarrow\operatorname{coker}(T_f-I)
\longrightarrow\mathbf Q^b
\longrightarrow\mathbf Q
\longrightarrow0.
\]

Thus $\dim\ker(T_f-I)=\dim\operatorname{coker}(T_f-I)=b-1$. The Milnor fiber of $uv$ is an annulus, with identity monodromy on its rank-one first homology. The monodromy-compatible Sebastiani–Thom theorem identifies the middle monodromy of $uv-f$ with $T_f$. An accessible primary proof is [Massey, *The Sebastiani–Thom Isomorphism in the Derived Category*, the theorem on PDF pp. 1–2 and §2](https://arxiv.org/pdf/math/9908101). Combining this identification with (7) proves $n=b-1$.

The equality of Milnor numbers $\mu(uv-f)=\mu(f)$ also follows directly from the Jacobian quotient

\[
\frac{\mathbf C\{u,v,z,t\}}{(v,u,f_z,f_t)}
\simeq
\frac{\mathbf C\{z,t\}}{(f_z,f_t)}.
\]

Factor $f=f_1\cdots f_b$ into distinct irreducible branches, absorbing a unit. The plane-curve product formula is

\[
\mu(f)+b-1
=\sum_i\mu(f_i)+2\sum_{i<j}I(f_i,f_j).
\tag{20}
\]

For a primary proof, see [Cassou-Noguès–Płoski, *Invariants of plane curve singularities and Newton diagrams*, Property 2.4(ii), PDF pp. 4–5](https://arxiv.org/pdf/1207.1600#page=4): it follows by applying Teissier’s polar intersection identity to the product and its factors. Each $\mu(f_i)\ge0$ and each pairwise intersection multiplicity is at least one. Hence

\[
\mu(f)\ge2\binom b2-b+1=(b-1)^2=n^2.
\]

Equality holds precisely when all branches are smooth and their tangent directions are pairwise distinct, namely when the plane curve is an ordinary $b$-fold point.

For an actual small transition all of whose singularities are cA, (19) and (11) give

\[
\begin{aligned}
S(X)-S(X')
&\le 2r-\sum_p\frac{n_p(n_p+1)}2\\
&= -2(n-r)+\sum_p\frac{n_p(3-n_p)}2.
\end{aligned}
\tag{21}
\]

In particular, if every fiber has at least three exceptional components, then $S(X')\ge S(X)$. The inequality is strict if any fiber has at least four components, any plane curve fails to be ordinary, or $r<n$.

There is a sharper formulation that also handles the fibers with fewer components. Among cA germs admitting a smooth small resolution, the only possibilities for $\mu<3n$ are

* a node: $n=1$, $\mu=1$;
* the suspension of an ordinary plane triple point: $n=2$, $\mu=4$.

Indeed for $n\ge3$, (19) gives $\mu\ge n^2\ge3n$. For $n=1$ a nonnode has $\mu\ge3$ by (9). For $n=2$ the minimum $\mu=4$ characterizes the ordinary triple point; every larger value is at least $6$, by the parity in (6).

Let $q_1$ and $q_2$ count these two exceptional types, and let $P_0$ be the set of remaining points. Then the exact identity is

\[
\boxed{
S(X)-S(X')
=q_1+q_2-2(n-r)
-\sum_{p\in P_0}\frac{\mu_p-3n_p}{2},
}
\tag{22}
\]

where every summand in the last sum is a nonnegative integer. Therefore

\[
\boxed{S(X)-S(X')\le q_1+q_2-2(n-r).}
\tag{23}
\]

This gives a geometric localization of possible loss: an actual small cA transition with neither nodes nor ordinary-triple suspensions has nondecreasing Hodge sum. No relation assumption is needed for that conclusion, beyond the stipulated existence of the transition itself. More generally $q_1+q_2\le2(n-r)$ suffices for monotonicity.

For a target with a single cA singular point, positive loss is possible only in the ordinary-triple case with $n=r=2$, and it is exactly one. A single node cannot smooth in the projective Calabi–Yau setting because its nonzero curve class admits no full-support relation. This statement identifies the only possible numerical case; it does not claim to construct a compact transition realizing it.

## Scope

This note is conditional only on the transitions in the chain actually existing. It does not manufacture a smoothing from a partial exceptional relation, infer a simultaneous smoothing from primitive factors, or infer a projective global deformation from an analytic local deformation to nodes.

The result supplies a uniform loss estimate for any collection of initial sources with uniformly bounded Picard number. It does not bound the Picard number of arbitrary initial Calabi–Yau threefolds, bound the size of circuits across all sources, or resolve the entirely-nonbig noneffective Chern-null case with an unrelated degree-nine star. Reverse transitions and divisorial transitions are outside (2), since they can alter the available Picard-rank budget.
