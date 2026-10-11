# Integral polarization through a small transition

Date: 2026-10-12.

Status: proved deduction from integral cohomology, the exponential sequence, and an effective very-ampleness theorem. This note removes the Cartier descent index from the bounded-source, Picard-rank-two small-transition argument. No assertion that all Picard-rank-two sources are bounded is made.

## Statement

Let $f:X\to Y$ be a primitive small contraction from a smooth projective strict Calabi–Yau threefold with $\rho(X)=2$. Let $L$ be the primitive positive generator of the rank-one lattice

\[
\ker\left(H^2(X,\mathbf Z)/\mathrm{tors}
\longrightarrow\bigoplus_{p\in\operatorname{Sing}Y}H^2(E_p,\mathbf Z)\right),
\qquad E_p=f^{-1}(p).
\]

Here positive means that a positive multiple of $L$ is the pullback of an ample class on $Y$. Then $L$ is the first Chern class, modulo torsion, of the pullback of an ample line bundle $A$ on $Y$, and

\[
A^3=L^3.
\]

For every projective smoothing $Y_t$ of $Y$, the bundle $A$ extends after restricting the parameter disk; its restriction $A_t$ is ample and satisfies

\[
A_t^3=L^3.
\]

Consequently, a uniform upper bound on these primitive source cubes gives a bounded family of all the smooth successors. Primitivity of $A_t$ is unnecessary.

## Integral descent

The target has isolated cDV singularities. Each exceptional fiber has the topology of a connected configuration of rational curves with

\[
H^1(E_p,\mathbf Z)=0,
\qquad H^2(E_p,\mathbf Z)=\mathbf Z^{n_p},
\]

where $n_p$ is the number of irreducible components. The configurations are described in [Rossi, *Homological Type of Geometric Transitions*, Theorem 4.1](https://arxiv.org/pdf/1001.0457). A diagrammatic triangle coming from three curves meeting at one point does not create topological $H^1$.

Proper base change in the analytic topology gives

\[
f_*\mathbf Z=\mathbf Z,
\qquad R^1f_*\mathbf Z=0,
\qquad R^2f_*\mathbf Z=
\bigoplus_p(i_p)_*\mathbf Z^{n_p}.
\]

The integral Leray spectral sequence therefore gives the exact sequence

\[
0\longrightarrow H^2(Y,\mathbf Z)
\xrightarrow{f^*}H^2(X,\mathbf Z)
\xrightarrow{\mathrm{res}}
\bigoplus_pH^2(E_p,\mathbf Z).
\tag{1}
\]

The restriction map sends the first Chern class of a line bundle to its degrees on the individual exceptional curves. Its target is free abelian, so its kernel is saturated, contains every torsion class of $H^2(X,\mathbf Z)$, and remains saturated after quotienting by torsion. Surjectivity of the restriction map is not required. See [Stacks, proper base change in topology, Lemma 20.18.1](https://stacks.math.columbia.edu/tag/09V5), and [the Leray spectral sequence](https://stacks.math.columbia.edu/tag/01EY).

Canonical singularities are rational, hence

\[
H^i(Y,\mathcal O_Y)=H^i(X,\mathcal O_X)=0
\qquad(i=1,2).
\]

The analytic exponential sequence and GAGA identify $\operatorname{Pic}(Y)\cong H^2(Y,\mathbf Z)$ and $\operatorname{Pic}(X)\cong H^2(X,\mathbf Z)$. Thus (1) proves the integral identity

\[
f^*\operatorname{Pic}(Y)
=\{M\in\operatorname{Pic}(X):\deg(M|_C)=0
\text{ for every exceptional component }C\}.
\tag{2}
\]

There is no unspecified Cartier descent index in (2).

Choose an integral lift of $L$. Equation (2) gives a line bundle $A$ on $Y$ whose pullback has that class. Since $\rho(Y)=1$, a known ample bundle $B$ on $Y$ satisfies $B\cong A^{\otimes m}\otimes T$ for some $m>0$ and torsion bundle $T$. Taking a power that kills $T$ proves that $A$ is ample. The projection formula gives $A^3=(f^*A)^3=L^3$; torsion does not affect this degree.

## Smoothing

For a proper one-parameter smoothing, the obstruction to extending a line bundle lies in $H^2(Y,\mathcal O_Y)=0$. Equivalently, the relative Picard space is smooth at $[A]$, and in this case is étale because $H^1(Y,\mathcal O_Y)=0$. Hence $A$ extends over a sufficiently small analytic disk. See [Kleiman, *The Picard Scheme*, Theorem 5.11 and Proposition 5.19](https://arxiv.org/pdf/math/0504020).

Ampleness is open, so the extensions $A_t$ are ample after shrinking the disk. Degree is constant in the resulting flat polarized family, giving $A_t^3=L^3$. This argument applies to an arc through any smoothing component. It does not require a separate integral comparison between $H^2(Y,\mathbf Z)$ and $H^2(Y_t,\mathbf Z)$.

## Bounded cube

[Gallego–Purnaprajna, Part 2, Corollary 1.10, PDF page 38](https://arxiv.org/pdf/alg-geom/9703036), proves that $8A$ is very ample for every ample line bundle $A$ on a smooth Calabi–Yau threefold. Their definition is smooth projective, trivial canonical bundle, and $H^1(\mathcal O)=0$; there is no additional hypothesis on $A$. Their property $N_0$ includes very ampleness and projective normality.

Suppose $v=A^3\le V$, and put $c=c_2\cdot A$. The embedding by $H=8A$ has degree $512v$, and the elementary degree bound for a nondegenerate threefold gives

\[
h^0(8A)\le512v+3.
\]

Riemann–Roch and Kodaira vanishing give

\[
h^0(8A)=\frac{256v}{3}+\frac{2c}{3},
\qquad h^0(A)=\frac v6+\frac c{12}\ge0.
\]

Consequently

\[
-2v\le c\le640v+\frac92.
\]

Only finitely many integral pairs $(v,c)$, and hence finitely many Hilbert polynomials

\[
P_{8A}(m)=\frac{256v}{3}m^3+\frac{2c}{3}m,
\]

occur. The embedding dimension is at most $512V+2$. A finite union of Hilbert schemes in a fixed projective space therefore contains all these smooth threefolds.

## Application to a bounded source family

The source-family reduction is proved in [Small source](small-source.md); the direct effective-base-point-free boundedness argument is recorded in [Bounded small target](bounded-small-target.md). In a smooth projective source family, the marked integral cup product is constant. A very general Picard-rank-two fiber has at most two nef boundary rays. The small-contraction persistence argument carries every special small wall, together with its degree-zero lattice, to one of those generic walls. Thus on each of finitely many base strata there are at most two relevant primitive classes $L$, and their cubes form a finite set.

Apply the statement with $V$ the maximum of this finite set. All projective smoothings of all primitive small-contraction targets from the bounded Picard-rank-two source family are bounded as smooth projective varieties. This strengthens the numerical successor bound to an actual bounded-family statement. The small-wall persistence input is [Lutz, *The Morrison Cone Conjecture under Deformation*, §3.2 and the type-A discussion in §4](https://arxiv.org/pdf/2410.05949).
