# Accepted semiampleness and closure of the nonabundant branch

Date: 2026-10-22. Status: deduction using the newly authorized October 3 numerical-semiampleness input under its exact hypotheses. The source theorem is accepted, as instructed by [the input register](../input/README.md); its proof is not independently audited. The deductions below remain pending separate review. They do not settle the unrestricted Hodge-sum proposition.

## Result

Let $Y$ be a normal projective klt variety over $\mathbf C$ with

$$
K_Y\equiv0,\qquad H^1(Y,\mathcal O_Y)=0.
$$

Then **every nef $\mathbf Q$-Cartier divisor on $Y$ is semiample**. Neither simple connectedness, $\mathbf Q$-factoriality, a Chern-class condition, nor a restriction on numerical dimension is needed.

In particular, for every target threefold $X$,

$$
\boxed{\text{$X$ has a proper fibration}
\quad\Longleftrightarrow\quad
\text{$X$ has a nonzero rational nef numerical class $D$ with $D^3=0$.}}
\tag{1}
$$

Every such $X$ therefore satisfies the already established uniform bound $s(X)\le B_{\mathrm{fib}}$. This removes the earlier bounded-Picard and Euler-sign restrictions on that subclass. It does not assert the existence of such a divisor on an arbitrary $X$.

The same conclusion applies if $X$ admits a projective crepant birational morphism $g:X\to Y$ and $Y$ carries a nonzero nef $\mathbf Q$-Cartier divisor of numerical dimension one or two: the fibration downstairs composes with $g$ to give a proper fibration of the smooth source.

## Exact source and conversion

The accepted source is OpenAI, *Numerical Semiampleness of Nef Adjoint Divisors*, October 3, 2026, repository version `1581d4cbdd69a0faf34b2089614fe2a814316a6a`. Its [introduction](../input/openai/numerical-semiampleness/sections/introduction.tex), Theorem 1.1 (`thm:main`) and Corollary 1.2 (`cor:cy`), states numerical semiampleness for nef rational Cartier divisors on a projective klt pair with numerically trivial log canonical class. Take the boundary to be zero. For a given nef $D$, this supplies a semiample $\mathbf Q$-Cartier divisor $L$ with

$$
D\equiv L.
\tag{2}
$$

Choose a positive integer $a$ making both $aD$ and $aL$ Cartier. The line bundle $\mathcal N=\mathcal O_Y(a(D-L))$ is numerically trivial. A positive power of a numerically trivial line bundle belongs to $\operatorname{Pic}^0(Y)$; this holds for projective varieties, including singular ones, by [Lazarsfeld, *Positivity in Algebraic Geometry I*, Remark 1.1.20 and Corollary 1.4.38](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.PAG.Chapt1.pdf#page=64). Since $H^1(Y,\mathcal O_Y)=0$, the identity component of the Picard scheme is trivial. Thus $\mathcal N$ is torsion, and (2) improves to

$$
D\sim_{\mathbf Q}L.
\tag{3}
$$

Take one common multiple that kills the torsion, clears both denominators and is divisible by a basepoint-free multiple of $L$. The corresponding multiple of $D$ is basepoint-free. This proves actual semiampleness without assuming that the numerical equivalence (2) is an integral linear equivalence or that the Picard group has no torsion.

For comparison, on a smooth projective variety the torsion assertion can also be seen from Hodge index and the exponential sequence: a numerically trivial first Chern class is zero in real cohomology, hence torsion integrally, and $H^1(\mathcal O)=0$ makes the first Chern class map injective. No bound on the torsion order is asserted or needed.

## Fibration and transfer

For a semiample divisor $D$, choose a sufficiently divisible basepoint-free multiple and take Stein factorization. It yields

$$
f_D:Y\longrightarrow T,\qquad f_{D*}\mathcal O_Y=\mathcal O_T,
\qquad \dim T=\nu(D).
\tag{4}
$$

The target is normal projective. On a threefold, a nef nonzero numerical class with zero cube has numerical dimension one or two, so (4) is a proper fibration. Conversely, if $f:X\to T$ is a proper fibration, pullback of an ample Cartier divisor on $T$ is nonzero, nef and has cube zero. This proves (1).

For the crepant application, canonical singularities are rational, so $q(Y)=q(X)=0$. Canonical singularities are klt for the zero boundary, and $K_Y\equiv0$ is part of the crepant Calabi–Yau setting. Apply the preceding result to $Y$. The composite $f_D\circ g$ has connected fibers because $g_*\mathcal O_X=\mathcal O_Y$ and $f_{D*}\mathcal O_Y=\mathcal O_T$. It is consequently a fibration of the already smooth target threefold $X$; no smoothing of $Y$ is required.

The Hodge bound follows from [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1#S8), in the exact form recorded in [the geometric reduction](geometric-reduction.md). Connected smooth deformation and smooth Calabi–Yau birational equivalence preserve the relevant Hodge numbers. Thus the same bound holds whenever one model in that saturation acquires the rational nef class of (1).

## Additional consequence

For every rational nef divisor in this setting,

$$
\kappa(D)=\nu(D)=n(D).
\tag{5}
$$

For $D\equiv0$, the divisor is torsion and all three dimensions are zero. In positive numerical dimension, (5) follows from the morphism (4): an ample class on its base has positive degree on every curve not contracted by the morphism.

Every strictly nef rational Cartier divisor is ample. Indeed, semiampleness gives (4), and a positive-dimensional fiber would contain a curve of $D$-degree zero. Thus the morphism to its image is finite; pullback of an ample divisor by a finite morphism is ample. This consequence still supplies neither a uniform ample degree nor a bound on a basepoint-free multiple.

## Change to the research frontier

The following earlier residual hypotheses are now impossible under the accepted input, rather than remaining research targets:

| Earlier branch | Hypothesis now excluded | Consequence |
| --- | --- | --- |
| Numerical-dimension-one cotangent, current and Kupka analysis | A rational nef nonsemiample divisor on a target threefold | The entire nonabundant branch is closed by (3). |
| Numerical-dimension-two exceptional-surface alternative | A rational nef divisor which is nonsemiample, even when $2\le h^{2,1}\le\rho$ | The semiample alternative always holds. |
| Canonical radical, Lorentz face, Weil-twisted form and vector analysis | A rational nef divisor on a $q=0$ canonical endpoint with $\kappa=-\infty$ | Such an endpoint is impossible, including its form-free case. |
| Collar and nilpotent-residue obstruction inside those endpoints | The preceding nonabundant canonical endpoint | No further collar construction or residue bound is required to exclude that branch. |

The local algebra, analytic models and conditional implications in the old notes remain historical deductions within their stated hypotheses. This update does not discard independent statements about irrational real classes, noncompact models, or geometry without the nonabundance premise.

For future work, let $\mathcal F^*$ be the smooth-deformation and smooth-CY-birational saturation of the fibered class. On every smooth model of any target threefold outside $\mathcal F^*$,

$$
\boxed{\operatorname{Nef}(X)\cap N^1(X)_{\mathbf Q}
\subset \{0\}\cup\operatorname{Big}(X).}
\tag{6}
$$

The same assertion holds for the nef rational Cartier classes on every crepant contraction of such a model. Nonzero real nef cubic-zero classes may still occur; their rays must be irrational. The accepted theorem has rational divisor hypotheses and does not create a rational class inside an irrational face. Picard rank one is an immediate surviving sector: every nonzero nef class is already ample, so the new theorem adds no volume estimate there.

The [cone reduction](accepted-semiampleness-cone-reduction.md), [MMP reduction](accepted-mmp-transition-reduction.md) and [polarization limitation](accepted-semiampleness-polarization-gap.md) separate the remaining geometric questions. The unrestricted proposition needs a uniform bound on this remaining class or an actual sequence in it with unbounded Hodge sum; neither is supplied by (1)–(6).
