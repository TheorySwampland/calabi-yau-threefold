# General theorem bridge and the foliation obstruction

Date: 2026-10-28. Status: a decisive obstruction to two proposed theorem bridges, with an elementary derivation below; this is not a solution of the unrestricted Hodge-bound problem. The new deductions await separate mathematical review. The supplied numerical semiampleness, log abundance, and generalized MMP results are accepted under their stated hypotheses, without an independent audit.

Throughout, $X$ is a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$.

## Foliation obstruction

**Proposition.** If $\pi_1(X)$ is finite, no nonzero proper coherent subsheaf $\mathcal F\subset T_X$ has numerically trivial determinant. In particular, $X$ has no rank-one or rank-two foliation with $K_{\mathcal F}\equiv0$. Involutivity, saturation, regularity, and a hypothesis on foliation singularities are unnecessary for this nonexistence statement.

**Proof.** A subsheaf of the locally free sheaf $T_X$ is torsion-free. Put $r=\operatorname{rank}\mathcal F\in\{1,2\}$ and $L=\det\mathcal F$. Taking determinants on the locus where $\mathcal F$ is locally free, then extending across its complement of codimension at least two, gives a nonzero morphism

$$
L\longrightarrow\bigwedge^rT_X.
$$

Since $L\equiv0$ and $\operatorname{Pic}^0(X)=0$, $L$ is torsion. A finite étale cover $p:Y\to X$ trivializes it; take a connected component if necessary. Its fundamental group is still finite. Hence $b_1(Y)=0$, and Hodge theory gives $H^1(Y,\mathcal O_Y)=0$. Since $K_Y\simeq\mathcal O_Y$, Serre duality also gives $H^2(Y,\mathcal O_Y)=0$. Pulling back the displayed morphism and contracting with a nowhere vanishing three-form on $Y$ produces

$$
0\ne s\in H^0\!\left(Y,\bigwedge^rT_Y\right)
\simeq H^0(Y,\Omega_Y^{3-r}).
$$

For $r=1,2$, these spaces vanish by the preceding structure-sheaf vanishings and Hodge symmetry. This is a contradiction. $\square$

**Bounded complementary sector.** If $\pi_1(X)$ is infinite, the Beauville–Bogomolov decomposition supplies a finite étale cover $Y\to X$ of one of the forms

$$
Y=A\quad(\dim A=3),\qquad Y=S\times E
$$

with $A$ abelian, $S$ a K3 surface, and $E$ elliptic. Indeed, an infinite fundamental group requires a positive-dimensional torus factor; the remaining simply connected factor has dimension zero or two. This is the dimension-three specialization of [Beauville, *Variétés kählériennes dont la première classe de Chern est nulle*, Journal of Differential Geometry 18 (1983), decomposition theorem](https://math.univ-cotedazur.fr/~beauvill/pubs/jdg.pdf).

Finite étale pullback is injective on rational cohomology, respects Hodge type, and has a trace left inverse after division by the cover degree. Künneth therefore gives

$$
(h^{1,1}(Y),h^{2,1}(Y))=
\begin{cases}
(9,9),&Y=A,\\
(21,21),&Y=S\times E.
\end{cases}
$$

Consequently

$$
\boxed{\pi_1(X)\text{ infinite}\quad\Longrightarrow\quad h^{1,1}(X)+h^{2,1}(X)\le42.}
$$

The bound is deliberately coarse and does not use the classification of free finite quotients. Combining it with the proposition shows that the existence of a proper numerically trivial canonical foliation already places $X$ in a sector with Hodge sum at most $42$.

### Exact comparison with structure theorems

[Druel–Ou, arXiv:1912.07727v1, Theorem 1.1 and Corollary 1.2](https://arxiv.org/html/1912.07727v1) assume a codimension-one foliation with canonical singularities and $K_{\mathcal F}\equiv0$ on a projective klt variety. They then obtain a product description after a quasi-étale cover and torsion of $K_{\mathcal F}$. The nonexistence proposition shows that their input foliation cannot occur on the finite-$\pi_1$ part of the present smooth source class. Taking $\mathcal F=T_X$ avoids the contradiction but has rank three and yields only the whole variety as a leaf.

[Höring–Peternell, *Algebraic integrability of foliations with numerically trivial canonical bundle*, December 15, 2018 version, Corollary 1.2](https://math.univ-cotedazur.fr/u/hoering/articles/a33-algebraic-integrability.pdf), requires an involutive saturated subsheaf, stability of every reflexive symmetric power for one ample class, $c_1(\mathcal F)=0$, and $c_2(\mathcal F)\ne0$. It proves algebraicity of its leaves; it does not construct the subsheaf.

The same paper's Theorem 1.6 gives another precise restriction: for a projective klt $K$-numerically-trivial variety smooth in codimension two, pseudo-effectivity of the tangent or reflexive cotangent sheaf forces a quasi-étale cover with positive irregularity. For the present smooth $X$, that cover is étale, so $\pi_1(X)$ is infinite. Thus

$$
\boxed{T_X\text{ or }\Omega_X^1\text{ pseudo-effective}\quad\Longrightarrow\quad h^{1,1}(X)+h^{2,1}(X)\le42.}
$$

These statements rule out using numerically trivial proper foliations or pseudo-effective tangent/cotangent bundles as a universal source of fibrations in the unresolved finite-$\pi_1$ class. They do not rule out foliations with nontrivial canonical class, or a route through auxiliary varieties and birational models.

## October Stein-degree theorem

The post-review primary result [Birkar–Qu, *Stein degree over fields of characteristic zero*, arXiv:2610.16205v1, October 12, 2026, Theorem 1.1](https://arxiv.org/html/2610.16205v1) gives a uniform bound for the Stein degree of a horizontal boundary component of coefficient at least $t>0$ in a generalized log Calabi–Yau fibration of fixed relative dimension. Its Theorem 1.2 treats vertical components over a base divisor and additionally assumes Fano type over the base. Neither theorem supplies a boundary component.

There is an elementary obstruction to applying these theorems directly to $X$. Suppose $f:X\to Z$ is a contraction of positive relative dimension and

$$
K_X+B+\mathbf M_X\sim_{\mathbf R,Z}0,
\qquad B\ge0,
$$

where $\mathbf M$ is a nef b-divisor over the relevant base. Take a smooth general fiber $F$ of $f$ and a model on which the nef part descends. Its restriction to the corresponding fiber is nef, so its pushforward $\mathbf M_X|_F$ is pseudo-effective. Since $K_F\simeq\mathcal O_F$, one has

$$
B|_F+\mathbf M_X|_F\equiv0.
$$

Intersecting with an ample $(\dim F-1)$-fold product shows $B|_F=0$: a nonzero effective divisor has strictly positive such intersection, while a pseudo-effective divisor has nonnegative intersection. Hence $B$ has no horizontal component. In particular, for $Z$ a point, $B=0$ and the horizontal theorem has no component to which it can apply.

Similarly, $X$ cannot be of Fano type over $Z$ with positive relative dimension. Such a structure would restrict to a big effective boundary $\Gamma_F$ with $K_F+\Gamma_F\sim_{\mathbf R}0$, impossible because $K_F\sim0$.

Thus the October theorem cannot create a controlled-degree subvariety directly on a smooth $K$-trivial source by adding an effective boundary and a nef part. Applying it to a different quotient or auxiliary fibration requires additional geometry; no such universally controlled construction was obtained here.

## Other candidate and scope

The polarization-normalization obstruction and Zhu's October 9, 2026 theorem were already recorded in [global-boundedness.md](global-boundedness.md); the present search found no way around their integral upper-volume input. [Jiao, arXiv:2508.05082v1, Theorems 1.1–1.2](https://arxiv.org/html/2508.05082v1), likewise gives volume discreteness and boundedness under an ample integral upper-volume assumption, not an upper bound for the minimum positive volume.

[Chen–Zhu, arXiv:2607.28586v1, Theorem 1.2](https://arxiv.org/html/2607.28586v1), concerns adjoint foliated **surfaces**, with a fixed positive singularity threshold, a finite rational adjoint-coefficient set, a nef adjoint divisor, a nef and big integral polarization, and an upper bound for the volume of their sum. Its Corollary 1.6 is a discreteness/lower-gap result. It supplies neither a proper foliation on $X$ nor an absolute surface-volume bound obtained by cutting $X$.

The [October 14, 2026 Serebrennikov seminar announcement](https://math.rutgers.edu/subscribe-to-events/eventdetail/23525/-/finiteness-and-boundedness-for-calabi-yau-varieties?tmpl=component) concerns finiteness within a fixed birational class. Even universal finiteness of this kind would not bound Hodge numbers across different birational classes: smooth birational Calabi–Yau varieties already have identical Hodge numbers. No global bridge follows from that quantifier order.

The remaining task is still a construction or invariant estimate that reaches finite-$\pi_1$ sources without assuming a polarization upper bound. The foliation and Stein-degree obstructions above identify two precise ways in which existing general structure theorems fail to supply it; they make no assertion that the original Hodge bound is false.
