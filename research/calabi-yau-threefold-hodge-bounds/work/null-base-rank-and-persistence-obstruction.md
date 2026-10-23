# Null base rank and persistence obstruction

Date: 2026-10-23. Status: new general local obstruction and deformation criterion, pending separate independent mathematical review. The current fixed-cycle and base-scheme bounds do not bound null rank, even for a reduced complete-intersection base on a smooth crepant threefold source. A separate global deformation map detects when such a base point disappears. No compact Calabi–Yau counterfamily or realization by a complete minimum-selector system is asserted.

## Result

For every $n\ge1$, there is an isolated Gorenstein terminal threefold hypersurface germ $Y_n$ with a projective small crepant resolution $f_n:X_n\to Y_n$ such that:

* $X_n$ is smooth with trivial canonical bundle, and its exceptional fibre is a chain of $n$ numerically independent smooth rational curves.
* Every component has normal bundle $\mathcal O_{\mathbf P^1}(-1)^{\oplus2}$.
* The pullback of the maximal ideal of the singular point defines exactly the reduced locally complete-intersection chain, with no finite embedded torsion.
* A general section of this ideal is Du Val downstairs and smooth upstairs. Its fixed surface cycle has $Z^2=-2$, relative canonical degree zero, moving intersection $NZ=2$, and no residual point base.
* The local Hilbert–Samuel base charge is two. A Cartier subsystem with this exact base ideal can be chosen birational.

Projectivity here is relative to the affine hypersurface germ. The source is not a proper projective Calabi–Yau threefold.

Thus the local row $(a,b,Q)=(0,2,0)$ from [canonical-fixed-curve-residual-scheme.md](canonical-fixed-curve-residual-scheme.md) accommodates arbitrary null rank. The stronger finite-torsion theorem in [du-val-embedded-base-length.md](du-val-embedded-base-length.md) has zero torsion on this family and therefore supplies no missing rank cost.

The final section gives a global continuation criterion. At an actual complete-system base point with ideal equal to the maximal ideal, persistence is cut out by the hypersurface equation and the excess section evaluations after solving four independent first jets. A nonzero integrable first-order obstruction removes that point. This identifies a global input that is absent from the local rank calculation.

## The hypersurface and its small resolution

Put $N=n+1$, choose distinct complex numbers $\lambda_1,\ldots,\lambda_N$, and set

$$
\ell_i=z-\lambda_i t,\qquad
Y_n=\left\{xy=\prod_{i=1}^{N}\ell_i\right\}\subset\mathbf A^4.
\tag{1}
$$

The only singular point is the origin. Indeed, a nonzero point of a binary squarefree homogeneous curve lies on exactly one of its lines, where its gradient is nonzero. The derivatives with respect to $x,y$ exclude all remaining possible singular points.

Blow up the divisorial ideal $(x,\ell_1)$. One chart is smooth, while the remaining chart has equation

$$
u_1y=\prod_{i=2}^{N}\ell_i,
\qquad x=u_1\ell_1.
$$

Repeat with $(u_1,\ell_2)$ and then with the corresponding residual variable and next factor. After $N-1$ steps every chart is smooth. Each blowup is projective and is an isomorphism off the origin, where its centre is Cartier. The composite has no exceptional divisor; it is therefore small and crepant. Since the hypersurface canonical bundle is trivial, so is $K_{X_n}$. The resulting isolated cDV germ is terminal; equivalently, all divisorial discrepancies can be computed over its smooth small crepant source and are positive.

For explicit calculations, the resolution has charts $U_i\simeq\mathbf A^3$, with coordinates $(u_i,v_i,t)$, given by

$$
\begin{aligned}
z&=u_iv_i+\lambda_it,\\
x&=u_i\prod_{j<i}\bigl(u_iv_i+(\lambda_i-\lambda_j)t\bigr),\\
y&=v_i\prod_{j>i}\bigl(u_iv_i+(\lambda_i-\lambda_j)t\bigr).
\end{aligned}
\tag{2}
$$

Consecutive charts glue where $v_i\ne0$ by

$$
u_{i+1}=v_i^{-1},\qquad
v_{i+1}=u_iv_i^2+(\lambda_i-\lambda_{i+1})tv_i.
\tag{3}
$$

At $t=0$, these are the standard charts of the minimal resolution of $xy=z^N$. The exceptional fibre is a chain $C_1\cup\cdots\cup C_n$, where $C_i$ is parametrized by $v_i$ in one chart and $u_{i+1}=v_i^{-1}$ in the next. Its self-intersections on this surface are minus two.

Along $C_i$, the transverse transition in (3) represents

$$
0\longrightarrow\mathcal O_{\mathbf P^1}(-2)
\longrightarrow N_{C_i/X_n}
\longrightarrow\mathcal O_{\mathbf P^1}\longrightarrow0.
$$

The extension coefficient is $\lambda_i-\lambda_{i+1}\ne0$. The unique nontrivial extension has middle term $\mathcal O(-1)\oplus\mathcal O(-1)$, proving the stated normal-bundle assertion.

The curves are numerically independent over $Y_n$. For $1\le k\le n$, the rational map

$$
q_k=\left[x:\prod_{j\le k}\ell_j\right]
\tag{4}
$$

extends to $X_n$. In chart $i\le k$ it is $[1:v_i\prod_{i<j\le k}\ell_j]$, and in chart $i>k$ it is $[u_i\prod_{k<j<i}\ell_j:1]$. Hence

$$
\deg\bigl(q_k^*\mathcal O_{\mathbf P^1}(1)|_{C_i}\bigr)=\delta_{ki}.
\tag{5}
$$

Since these are all curves contracted by $f_n$, its relative numerical rank is exactly $n$.

## The complete local base scheme

Let $\mathfrak m=(x,y,z,t)$ in the local ring of $Y_n$. Formula (2) gives

$$
\mathfrak m\mathcal O_{U_i}=
\begin{cases}
(t,u_1),&i=1,\\
(t,u_iv_i),&1<i<N,\\
(t,v_N),&i=N.
\end{cases}
\tag{6}
$$

These ideals define exactly the reduced chain. They are regular sequences in smooth three-dimensional local rings, including at a crossing where the ideal is $(t,uv)$. Thus there is neither a nonreduced component nor an embedded point.

On the smooth surface $S_n=\{t=0\}\subset X_n$, the restricted base ideal is the invertible ideal of

$$
Z=C_1+\cdots+C_n.
$$

There is no residual finite base scheme. Direct intersection gives

$$
Z^2=-2n+2(n-1)=-2,\qquad K_{S_n}Z=0,
\qquad (-Z)Z=2.
\tag{7}
$$

In a global canonical-section interpretation, the moving class is locally $K_{S_n}-Z$, so (7) is exactly the local fixed-cycle row $a=0,b=2,Q=0$. Both the moving-volume loss and fixed-canonical discrepancy charge supplied by this block are two. They do not grow with $n$.

There is also a direct threefold multiplicity check. The ideal

$$
\mathfrak q=(t,z,x+y)
$$

satisfies $\mathfrak m^2=\mathfrak q\mathfrak m$. The only quadratic monomials not visibly in $\mathfrak q\mathfrak m$ reduce using $xy=\prod\ell_i\in(z,t)^N$ and $x^2=x(x+y)-xy$, with the analogous identity for $y^2$. Moreover

$$
\mathcal O_{Y_n,0}/\mathfrak q\simeq\mathbf C[x]/(x^2).
$$

Consequently

$$
\boxed{e(\mathfrak m)=2\quad\text{for every }n.}
\tag{8}
$$

The section $t=0$ downstairs is $A_n$. A sufficiently general linear section through the origin has the same type: split off the nondegenerate $xy$ quadratic part, and the remaining one-variable term has order $N$ with nonzero leading coefficient. Smoothness upstairs is open near the proper exceptional fibre, since $t=0$ is already smooth there.

Birationality of a Cartier subsystem does not remove this obstruction. Take the sections

$$
W=\langle x,y,z,t,t^2\rangle
$$

of the trivial Cartier line bundle on a neighbourhood of the point. They still generate $\mathfrak m$. Their rational map is birational on $t\ne0$: the ratio of the last two coordinates recovers $t$, and the remaining ratios recover $x,y,z$. This subsystem is not the complete linear system of the local trivial bundle, which also contains $1$.

## The global condition that remains

In the actual selector problem, $L=f^*H$ for the Cartier ample full-ring model. If all base curves are $L$-null, their images are finitely many base points of $|H|$. A divisor mapped entirely to one of these points would be fixed in $|L|$, so that case is excluded. It does not follow that $f$ is small on a whole neighbourhood: an exceptional divisor may instead map onto a curve passing through the base point. The family (1) already satisfies the stronger smallness condition, so this distinction does not weaken its local obstruction.

The family establishes neither a compact completion nor completeness or minimum-volume atomicity of a global section system. Nor does it supply the regular canonical surface with large volume and no free small-genus pencil required in the selector argument. That pencil condition concerns the whole compact surface; it cannot be inferred or contradicted from a neighbourhood of a rational exceptional chain. The local construction has no positive-genus exceptional root, so exclusion of such roots also does not affect it.

For comparison, its local deformation space grows quadratically: the Tjurina algebra is

$$
T^1_{Y_n,0}\simeq
\mathbf C[[z,t]]/(\partial_z\prod\ell_i,\partial_t\prod\ell_i),
\qquad \dim T^1_{Y_n,0}=n^2.
\tag{9}
$$

The two derivatives form a regular sequence of degree $n$. Thus the constant local smoothing direction is available, but nothing here places it in the image of a compact variety's global deformation space. The local-to-global map to $\bigoplus T^1_y$ and its obstruction in $H^2(T_Y)$ remain substantive global data.

## A measurable base-point persistence map

Let $(Y,H)$ now be an actual projective polarized threefold, let $y$ be an isolated hypersurface singularity, and assume that the complete base ideal of $|H|$ is exactly $\mathfrak m_y$ near $y$. Suppose that a deformation germ of the pair has a locally free bundle of sections specializing to $H^0(Y,H)$. Write $r=h^0(Y,H)$.

Locally represent the deformation by

$$
F(x_1,x_2,x_3,x_4;b)=0
$$

and trivialize $H$. Choose a lifted basis $S_1,\ldots,S_r$ of its sections. Four central section germs have independent linear parts because they generate $\mathfrak m_y$. The analytic implicit-function theorem therefore solves

$$
S_1(x;b)=\cdots=S_4(x;b)=0
$$

uniquely as $x=\gamma(b)$ near $(y,0)$. The original base point persists near $y$ precisely on the analytic locus

$$
\boxed{
F(\gamma(b);b)=0,\qquad
S_i(\gamma(b);b)=0\quad(5\le i\le r).
}
\tag{10}
$$

This is an actual local elimination statement, not only a dimension count. In particular, a ramified motion of a base point cannot evade it: the first four equations already give its unique holomorphic candidate.

Its tangent map has an invariant description. A first-order deformation writes the equation as $F_0+\epsilon G$ and the sections as $s_i+\epsilon g_i$. Let

$$
d\mathrm{ev}:T_yY\longrightarrow H^0(Y,H)^*\otimes H_y,
\qquad v\longmapsto(ds_i(v))_i.
$$

This map is injective of rank four. After fixing the local equation's one-dimensional target, the obstruction is

$$
\boxed{
\mathfrak p_y(\theta)=
\left(G(0),\ [(g_i(0))_i]\bmod\operatorname{Im}(d\mathrm{ev})\right).
}
\tag{11}
$$

Its vanishing is independent of the coordinate, section-basis and line-bundle trivializations. Coordinate changes add $d\mathrm{ev}(v)$ to the second component, basis changes add combinations of central section values which vanish, and $dF_0(y)=0$ makes the first component independent of first-order point motion. A lift of $y$ as a common zero over the dual numbers exists exactly when (11) vanishes.

If an integrable global tangent direction has $\mathfrak p_y(\theta)\ne0$, equation (10) shows that its deformation removes every base point sufficiently near $y$. A direction with $G(0)\ne0$ is already sufficient; otherwise the excess section-evaluation component can still remove the point while the singularity remains.

For a projective Calabi–Yau $Y$ with only isolated rational lci singularities and $H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0$, global deformations are unobstructed by [Friedman, *Unobstructed deformations for singular Calabi–Yau varieties*, arXiv:2506.09857v3, Theorem 1.3](https://arxiv.org/html/2506.09857v3#S1). The line bundle extends, and ampleness and vanishing extend its complete section space. In that scope every global tangent direction in (11) is integrable. The theorem does not assert surjectivity onto the local smoothing space or nonvanishing of $\mathfrak p_y$.

An unrestricted null-rank argument therefore needs a genuinely global input: force a direction outside $\ker\mathfrak p_y$, control the corresponding persistent locus, or produce a different minimum selector. The constant local base charge, finite torsion bound and smooth crepant source do not supply that input, even when the entire base is reduced and every contracted curve is ordinary.

## Global multiplication follow-up

The [finite-base multiplication theorem](finite-base-multiplication-and-deformation.md) now identifies the entire finite complete base of the canonical ample model with the cokernel of $R_1\otimes R_4\to R_5$. In the pure-null high-Chern selector branch, this cokernel has dimension at most $5-j\le5$. A tangent derivative of rank $a$ lowers the nearby base length by at least $a$ along an integrable deformation; surjectivity removes it. This is a sufficient global criterion, not a nonvanishing theorem.

For a maximal-ideal base point as above, the [Atiyah-class description](base-persistence-atiyah-class.md) identifies the dual of the locally trivial excess-evaluation part of (11) with explicit Yoneda classes. It separately records the local-to-global test for availability of the constant smoothing direction. Neither test is forced to be nonzero by the current input, so the arbitrary-rank local family and its global limitation remain relevant.
