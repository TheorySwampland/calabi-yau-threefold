# Normalized Chern energy and the rank-one obstruction

Date: 2026-10-12.

Status: the general energy-gap proposal is disproved by an explicit sequence of primitive very ample polarizations on one simply connected Calabi–Yau threefold. Bounded diameter and uniform volume noncollapse do not repair it. An unconditional Picard-rank-one gap remains unresolved. The conditional positive result below follows from smooth metric compactness and already implies Hodge boundedness under its stronger geometric hypotheses.

The subsequent [rank-one energy argument](rank-one-energy.md) uses the additional hypothesis $b_2=1$ to obtain a gap under a diameter bound alone after volume normalization. Its proof is separate from the counterexample and compactness argument recorded here; no universal diameter bound is established.

## Result

For an ample integral divisor $L$ on a smooth projective Calabi–Yau threefold, put

$$
d=L^3,\qquad c=c_2(X)\cdot L,\qquad
\mathcal E(X,L)=\frac{c}{d^{1/3}}.
$$

There is a fixed simply connected projective Calabi–Yau threefold $Z$, with $(h^{1,1},h^{2,1})=(36,0)$, and primitive very ample divisors $L_n$ for every integer $n\ge2$, such that

$$
\boxed{
c_2(Z)\cdot L_n=54,\qquad L_n^3=54n^3-9.
}
$$

Consequently $\mathcal E(Z,L_n)\to0$. The Ricci-flat metrics in the normalized classes $c_1(L_n)/(L_n^3)^{1/3}$ have fixed volume, uniformly bounded diameter, and a uniform positive lower bound for every ball-volume ratio at bounded scales. Thus even this geometric package does not produce a positive lower bound for $\mathcal E$.

The construction uses a big nef nonample class with zero second-Chern intersection. Such a class is impossible when $\rho=1$. The example therefore rules out a general reduction through Chern energy, but does not decide whether a separate rank-one theorem exists.

## Metric normalization

Let $\omega_L$ be the Ricci-flat Kähler form representing $c_1(L)$, and set

$$
\alpha_L=\frac{c_1(L)}{d^{1/3}},\qquad
\widehat\omega_L=\frac{\omega_L}{d^{1/3}}.
$$

Then $\int_X\widehat\omega_L^3=1$, so its Riemannian volume is $1/6$ in the convention $dV=\omega^3/3!$. The Chern–Weil identity for a Ricci-flat Kähler threefold gives

$$
\mathcal E(X,L)
=c_2(X)\cdot\alpha_L
=a_3\int_X|\operatorname{Rm}_{\widehat g_L}|^2\,dV_{\widehat g_L},
\qquad a_3>0,
$$

where $a_3$ depends only on curvature and norm conventions. See [Tosatti, the discussion following equation (3.8)](https://arxiv.org/pdf/0710.4579). Unit Riemannian volume instead multiplies both $\widehat\omega_L$ and its second-Chern pairing by $6^{1/3}$; it does not alter any gap assertion.

The quotient $\mathcal E(X,L)$ is invariant under replacing $L$ by $mL$. However, unnormalized $L^2$ curvature energy is not scale invariant in real dimension six. Under $g\mapsto tg$,

$$
\operatorname{Vol}\mapsto t^3\operatorname{Vol},\qquad
\int|\operatorname{Rm}|^2\mapsto t\int|\operatorname{Rm}|^2.
$$

The scale-invariant curvature integral is $\int|\operatorname{Rm}|^3$. Thus a statement that rescales a metric to make its unnormalized $L^2$ energy small says nothing about $\mathcal E$. The example below has small energy after its volume has already been fixed.

## Explicit polarization sequence

Let $E=\mathbf C/(\mathbf Z+\mathbf Z\zeta_3)$ and let $\mu_3$ act diagonally on $E^3$. Its quotient $Y=E^3/\mu_3$ has 27 isolated singularities of type $\frac13(1,1,1)$. Let

$$
f:Z\longrightarrow Y
$$

be the crepant resolution, with exceptional planes $B_1,\ldots,B_{27}$. Projectivity and simple connectedness are stated in [Lee–Oguiso, Theorem 2.1](https://arxiv.org/pdf/math/0703315). The Hodge pair, divisor calculations, and projective embeddings used here are given in [Filippini–Garbagnati, §1.3–1.4 and Propositions 3.2 and 3.5](https://arxiv.org/pdf/1102.1854).

In the latter paper's notation, let

$$
F=F_1+F_2+F_3,\qquad
3M=\sum_{j=1}^{27}B_j,
$$

where $F$ and $M$ are integral divisor classes. The inherited class $F$ is globally generated, is the pullback of an ample class on $Y$, and satisfies $F^3=54$. Moreover, $2F-M$ is very ample. For a line $\ell_j\subset B_j$ one has

$$
F|_{B_j}\simeq\mathcal O_{B_j},\qquad
B_j|_{B_j}\simeq\mathcal O_{\mathbf P^2}(-3),\qquad
c_2(Z)=2\sum_{j=1}^{27}[\ell_j].
$$

Define $L_n=nF-M$. Its very ampleness follows from

$$
L_n=(2F-M)+(n-2)F,
$$

because the tensor product of a very ample line bundle and a globally generated line bundle is very ample. Also

$$
M\cdot\ell_j=-1,\qquad L_n\cdot\ell_j=1,
$$

so $L_n$ is primitive in the integral divisor lattice. This avoids a possible explanation by divisibility of the polarization.

The planes are disjoint and $F$ restricts trivially to each of them. Therefore

$$
F^2M=FM^2=0,\qquad
M^3=\frac1{27}\sum_jB_j^3
=\frac{27\cdot9}{27}=9.
$$

It follows directly that

$$
L_n^3=n^3F^3-M^3=54n^3-9,
\qquad
c_2(Z)\cdot L_n=2\sum_jL_n\cdot\ell_j=54.
$$

These deductions turn the published divisor data into the required counterexample. Riemann–Roch and Kodaira vanishing additionally give

$$
h^0(Z,L_n)=\frac{L_n^3}{6}+\frac{c_2(Z)\cdot L_n}{12}
=9n^3+3.
$$

Thus actual primitive very ample divisors, not merely formal rank-one numerical data, can have fixed $c_2\cdot L$ and unbounded degree. Here the ambient Picard rank is 36.

### General mechanism

The same numerical mechanism works whenever a fixed smooth projective Calabi–Yau threefold has a big nef integral divisor $D$ satisfying $c_2\cdot D=0$. For an ample divisor $A$, $nD+A$ is ample and

$$
c_2\cdot(nD+A)=c_2\cdot A,
\qquad
(nD+A)^3\sim n^3D^3.
$$

The explicit construction above supplies primitivity and very ampleness without taking unspecified multiples. Strict positivity of $c_2$ on the ample cone is compatible with this phenomenon: the normalized classes approach a nonample boundary class on which $c_2$ vanishes.

## Diameter and noncollapse

Let $g_n$ be the Ricci-flat metrics whose Kähler classes are

$$
\alpha_n=\frac{nF-M}{(54n^3-9)^{1/3}}.
$$

Their volumes are $1/6$, and

$$
\alpha_n\longrightarrow\alpha_0=\frac{F}{54^{1/3}}.
$$

The class $\alpha_0$ is pulled back from a flat orbifold Kähler class on $Y$. [Ruan–Zhang, Corollary 1.1](https://arxiv.org/pdf/0905.3424) therefore gives Gromov–Hausdorff convergence of $(Z,g_n)$ to that flat orbifold. Its hypothesis is convergence of Kähler classes on a crepant resolution; no smoothing family is required.

In particular there is $D_0<\infty$ with $\operatorname{diam}(Z,g_n)\le D_0$. Alternatively, [Tosatti, Theorem 3.1](https://arxiv.org/pdf/0710.4579) gives the diameter bound from boundedness of $\int_Z\omega_0^2\wedge\widehat\omega_n$ for a fixed reference Ricci-flat form, which follows from class convergence. Bishop–Gromov comparison and $\operatorname{Ric}(g_n)=0$ now imply

$$
\operatorname{Vol}_{g_n}B(x,r)
\ge\frac16\left(\frac r{D_0}\right)^6,
\qquad x\in Z,\quad 0<r\le D_0.
$$

Despite these bounds,

$$
c_2(Z)\cdot\alpha_n
=\frac{54}{(54n^3-9)^{1/3}}\longrightarrow0.
$$

This is not volume collapse. Curvature concentrates near the exceptional locus at shrinking scales. Indeed $e(Z)=72$, and Chern–Gauss–Bonnet gives a dimension-dependent constant $C_6$ such that

$$
72\le C_6\int_Z|\operatorname{Rm}_{g_n}|^3
\le C_6\|\operatorname{Rm}_{g_n}\|_\infty
\int_Z|\operatorname{Rm}_{g_n}|^2.
$$

Hence $\|\operatorname{Rm}_{g_n}\|_\infty$ grows at least linearly in $n$. The nonzero topology is consistent with arbitrarily small subcritical curvature energy. In particular, bounded topology alone cannot imply an energy gap: the underlying smooth threefold here is fixed.

## A sufficient stronger hypothesis

**Derived proposition.** Given $D_0,i_0>0$, there is $\varepsilon(6,D_0,i_0)>0$ such that every closed simply connected Ricci-flat six-manifold with

$$
\operatorname{diam}g\le D_0,\qquad
\operatorname{inj}g\ge i_0
$$

satisfies

$$
\int|\operatorname{Rm}_g|^2\,dV_g\ge\varepsilon.
$$

The same conclusion holds for every nonflat closed Ricci-flat six-manifold under these bounds, without a fundamental-group assumption.

The compactness input is [Anderson, *Convergence and rigidity of manifolds under Ricci curvature bounds*](https://doi.org/10.1007/BF01233434); see also the author's [Theorem 2.2 and Remark 2.4(ii)](https://arxiv.org/pdf/gr-qc/0208079). A bound on Ricci curvature, a lower bound on injectivity radius, and a diameter bound give a uniform harmonic radius and compactness modulo diffeomorphisms in $C^{1,\alpha}$. The Einstein equation upgrades convergence to smooth convergence. Uniform controlled atlases give the corresponding compactness and finite diffeomorphism types when the manifolds vary. No extra full-curvature bound is necessary.

If a counterexample sequence had energies tending to zero, a smoothly converging subsequence would have a flat compact limit on the same underlying manifold. In the simply connected case this is impossible: a complete simply connected flat six-manifold is Euclidean space. In the general nonflat case, Bieberbach gives a finite torus cover of the limit manifold. Pull all the subsequence metrics to this same topological cover. Bochner's formula makes each of its six independent harmonic one-forms parallel for every Ricci-flat metric; they give a parallel coframe, forcing every metric in the subsequence to be flat. This again contradicts the hypotheses.

An alternative sufficient package is unit volume and an everywhere positive lower bound on the $C^{1,\alpha}$ harmonic radius, with fixed ellipticity and chart constants. Fixed-size balls then have uniformly positive volume; packing along a minimizing diameter geodesic gives a diameter bound. The Ricci-flat equation in harmonic coordinates supplies all higher derivative bounds, giving the same smooth compactness argument.

For normalized Calabi–Yau metrics, these statements imply a positive lower bound for $\mathcal E(X,L)$. They also imply finite diffeomorphism types directly, and hence bounded $b_2,b_3$ and the required Hodge numbers. Establishing such uniformly controlled representatives for all threefolds under consideration would itself settle the Hodge problem. The energy-gap deduction does not remove that geometric existence problem.

## Remaining rank-one issue

If $\rho(X)=1$, all Kähler classes are positive multiples of the ample generator, so volume normalization leaves only one Kähler class on a fixed complex threefold. There is no nonzero big nef nonample class on that threefold. Thus the preceding fixed-$Z$ degeneration cannot be performed in rank one.

This excludes the displayed mechanism, not every possible small-energy sequence on varying rank-one threefolds. No implication from rank one to a uniform injectivity radius, harmonic radius, or curvature bound is established here. Diameter and ball-volume bounds by themselves are insufficient in the larger class, as the example proves; a theorem using rank one would need an additional argument excluding singular metric degeneration.

Even a hypothetical rank-one lower bound $\mathcal E\ge\varepsilon$ would give only

$$
L^3\le\left(\frac{c_2(X)\cdot L}{\varepsilon}\right)^3.
$$

It controls primitive degree when $c_2\cdot L$ is also bounded, and would therefore eliminate the particular formal sequence with fixed $c_2\cdot L$ and unbounded degree. With both numerical quantities bounded, only finitely many Hilbert polynomials

$$
\chi(X,mL)=\frac{L^3}{6}m^3+\frac{c_2(X)\cdot L}{12}m
$$

occur, so standard boundedness for smooth polarized varieties with fixed Hilbert polynomial supplies bounded Hodge numbers. A positive energy gap alone does not bound $c_2\cdot L$, $c_3(X)$, or $h^{2,1}(X)$.

The concrete outcome is therefore a sharp obstruction to the proposed general analytic route, together with a valid stronger compactness criterion. The original Hodge-boundedness proposition and the unconditional rank-one energy-gap question remain unresolved. See [rank-one-energy.md](rank-one-energy.md) for the further conditional theorem and the separate bound on $h^{2,1}$ from $c_2\cdot L$.
