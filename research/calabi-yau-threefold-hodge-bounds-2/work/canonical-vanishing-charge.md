# A uniform BCOV charge bound for a canonical central fibre

Date: 2026-10-28. Status: new deduction from the general BCOV degeneration formula, perverse vanishing-cycle duality, and the transverse Du Val structure of canonical threefolds. The proof applies to the whole normal canonical central-fibre sector with smooth total space, including arbitrary singular curves and their enhancement points. It does not require a Kulikov model or a conjectural positivity statement. The unrestricted Hodge bound remains unresolved.

Let $f:\mathcal X\to\Delta$ be the germ of a projective flat morphism of complex algebraic varieties with connected fibres, smooth four-dimensional total space, and smooth strict Calabi–Yau threefold fibres over $\Delta^*$. Assume that $Y=f^{-1}(0)$ is normal and canonical. Set

$$
\rho=h^{1,1}(X_t),\qquad h=h^{2,1}(X_t),\qquad
\kappa_f=\lim_{t\to0}\frac{\log\tau_{\mathrm{BCOV}}(X_t)}{\log|t|^2}.
$$

For the global vanishing cohomology write

$$
V^k=\mathbb H^k(Y,\phi_f\mathbb Q_{\mathcal X}),
\qquad v_k=\dim_{\mathbb Q}V^k.
$$

The main result is

$$
\boxed{\kappa_f=\frac{v_2+v_3}{6}-\alpha^{1,2}\ge-\frac{2h}{3}.}
\tag{1}
$$

Here $\alpha^{1,2}$ is the usual finite-monodromy exponent on $\operatorname{Gr}_{F_\infty}^{1}H^3(X_t)$, with the convention of [the period note](persistent-period-geometry.md). In particular, $0\le\alpha^{1,2}\le h$.

The potentially negative Euler contribution is itself bounded:

$$
\boxed{v_4=v_2\le\rho-1,
\qquad e(X_t)-e(Y)=2v_2-v_3\le2(\rho-1).}
\tag{2}
$$

More importantly, its degree-two monodromy correction compensates for it exactly as in (1). There is no additional negative allowance depending on the genera, number, or transverse ADE ranks of the singular curves.

## Perverse support and duality

Normality gives $\dim\operatorname{Sing}Y\le1$. Since $\mathcal X$ is smooth, the shifted vanishing-cycle complex

$$
P=\phi_f[-1]\bigl(\mathbb Q_{\mathcal X}[4]\bigr)
=\phi_f\mathbb Q_{\mathcal X}[3]
$$

is perverse. It is supported on $\operatorname{Sing}Y$, a projective set of dimension at most one. A perverse sheaf on such a set has global hypercohomology only in degrees $-1,0,1$. For example, its ordinary cohomology sheaves occur in degrees $-1,0$, with the degree-zero sheaf supported at finitely many points, so the usual hypercohomology spectral sequence gives this range. Consequently

$$
V^k=0\quad(k\notin\{2,3,4\}).
\tag{3}
$$

The constant complex $\mathbb Q_{\mathcal X}[4]$ is Verdier self-dual. Shifted vanishing cycles commute with Verdier duality; see [Massey, Theorem 3.1, *Natural commuting of vanishing cycles and the Verdier dual*, Pacific Journal of Mathematics 284 (2016)](https://msp.org/pjm/2016/284-2/pjm-v284-n2-p09-s.pdf). Hence $P$ is self-dual. Its support is proper, so global Verdier duality pairs $\mathbb H^{-1}(Y,P)$ perfectly with $\mathbb H^1(Y,P)$. Thus

$$
v_2=v_4.
\tag{4}
$$

Taking Euler characteristics in the specialization triangle now gives

$$
e(X_t)-e(Y)=\sum_k(-1)^kv_k=2v_2-v_3.
\tag{5}
$$

Curve-supported vanishing cycles therefore cannot be treated as only a degree-three Milnor-number contribution. Both even degrees are present in (5), and their equality is essential.

## The eigenvalue-one part has point support

Let $P_1$ be the generalized-eigenvalue-one summand for the monodromy acting on $P$. At a general point of each one-dimensional singular component, a canonical threefold has a transverse Du Val surface singularity. This is the codimension-two canonical-singularity statement in [Reid, *Young person's guide to canonical singularities*, §3(A)](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf). After removing finitely many points, the relevant vanishing-cycle local system is the transverse ADE Milnor cohomology in degree two.

The transverse ADE surface monodromy has no eigenvalue one. Equivalently, its Coxeter exponents lie strictly between zero and its Coxeter number. This also follows directly from the dimension-two specialization of the ADE spectra in [Eriksson–Freixas i Montplet, arXiv:2609.12849v1, §7.2](https://arxiv.org/html/2609.12849v1#S7.SS2): all spectral numbers lie strictly between one and two. This is monodromy around the degeneration parameter. Transport along the singular curve preserves this operator and does not introduce an eigenvalue absent from its stalks.

It follows that $P_1$ vanishes on a dense open subset of every curve component of its support. Thus $P_1$ is supported on finitely many points. A perverse sheaf with finite support is concentrated in ordinary degree zero, so

$$
V^2_1=V^4_1=0.
\tag{6}
$$

This step includes arbitrary enhancement points. Such points may contribute an eigenvalue-one skyscraper summand to $P$, but that summand contributes only to $V^3$, whose coefficient in (1) is positive. No classification or bound on the enhancement points is used.

## Identification with the moving part of degree-two cohomology

The specialization sequence is monodromy equivariant:

$$
\cdots\longrightarrow H^k(Y,\mathbb Q)
\longrightarrow H^k(X_t,\mathbb Q)
\longrightarrow V^k
\longrightarrow H^{k+1}(Y,\mathbb Q)
\longrightarrow\cdots .
\tag{7}
$$

Monodromy acts trivially on $H^k(Y,\mathbb Q)$. Taking the sum of all generalized eigenspaces with eigenvalue different from one in (7) gives an isomorphism

$$
H^k(X_t,\mathbb C)_{\ne1}\simeq V^k_{\ne1}.
\tag{8}
$$

Combining (6) and (8) in degree two gives

$$
V^2\otimes\mathbb C\simeq H^2(X_t,\mathbb C)_{\ne1}.
\tag{9}
$$

A relatively ample class is nonzero and monodromy invariant. Since the smooth fibre is strict Calabi–Yau, $b_2(X_t)=\rho$. Therefore (9) proves $v_2\le\rho-1$, establishing (2) together with (4) and (5).

Strictness also implies that the entire limiting degree-two Hodge filtration has type $(1,1)$: $F^1H^2=H^2$ and $F^2H^2=0$. Write the eigenvalues of the semisimple monodromy as $\exp(-2\pi i\theta)$ with $0\le\theta<1$, using the lower-branch convention in the BCOV formula. Eigenvalue one contributes zero. The remaining eigenvalues of a real monodromy representation occur in complex-conjugate pairs, whose exponents add to one; the eigenvalue $-1$ contributes $1/2$ on each occurrence. Hence

$$
\boxed{\alpha^{1,1}=\frac12\dim H^2(X_t,\mathbb C)_{\ne1}
=\frac{v_2}{2}.}
\tag{10}
$$

The proof does not need a bound on monodromy orders, nor a separate vanishing theorem for $H^5(Y)$.

## BCOV lower bound

The general formula of [Eriksson–Freixas i Montplet–Mourougane, Theorem 7.6(1), arXiv:1809.05452v2](https://arxiv.org/pdf/1809.05452v2), also reproduced as equation (7.6) in [Eriksson–Freixas i Montplet, arXiv:2609.12849v1](https://arxiv.org/html/2609.12849v1#S7.SS3), specializes here to

$$
\kappa_f=-\frac{e(X_t)-e(Y)}6+\alpha^{1,1}-\alpha^{1,2}.
\tag{11}
$$

Indeed, connectedness and normality make the reduced central fibre irreducible, so its canonical evaluation divisor is zero. Canonical singularities are rational, giving $\chi(\mathcal O_{\widetilde Y})=\chi(\mathcal O_Y)=\chi(\mathcal O_{X_t})=0$, and the top Hodge finite-monodromy exponent is zero. These are precisely the vanishing terms needed in the general formula; no isolated-singularity hypothesis is imposed.

Substitution of (5) and (10) into (11) gives

$$
\kappa_f=-\frac{2v_2-v_3}{6}+\frac{v_2}{2}-\alpha^{1,2}
=\frac{v_2+v_3}{6}-\alpha^{1,2}.
$$

Since $\operatorname{Gr}_{F_\infty}^{1}H^3(X_t)$ has dimension $h$, and every finite-monodromy exponent belongs to $[0,1)$, this already proves the universal bound $\kappa_f\ge-h$. The limiting polarization gives the sharper constant in (1), as follows.

Write $H=H^3(X_t,\mathbb C)$ with its limiting Hodge filtration, and put $W=H_{\ne1}$ for the sum of the nonidentity generalized monodromy eigenspaces. The semisimple monodromy preserves the limiting filtration and the nondegenerate alternating cup-product pairing. Therefore

$$
H=H_1\mathbin{\perp}W
$$

is an orthogonal decomposition into symplectic spaces. The limiting $F^2H$ is Lagrangian and splits according to this decomposition. Each summand is isotropic, so dimension equality forces $F^2W$ to be Lagrangian in $W$.

Canonical singularities give trivial semisimple monodromy on the top Hodge line, so $F^3H\subset H_1$. Thus $F^3W=0$, and the bilinear relation $F^1H=(F^3H)^\perp$ gives $F^1W=W$. Consequently

$$
a:=\dim\operatorname{Gr}_{F}^{1}W
=\frac12\dim W\le h.
\tag{12}
$$

All exponents contributing to $\alpha^{1,2}$ occur on this $a$-dimensional graded piece, so $\alpha^{1,2}\le a$, strictly if $a>0$. Equation (8) in degree three gives $V^3_{\ne1}\simeq W$, hence $v_3\ge2a$. Therefore

$$
\kappa_f\ge\frac{v_2+2a}{6}-a
=\frac{v_2}{6}-\frac{2a}{3}
\ge-\frac{2h}{3},
$$

which proves (1). No purity assertion about the entire limiting mixed Hodge structure is needed for this symplectic argument.

If monodromy on $H^3(X_t)$ is unipotent, the same identity gives $\kappa_f\ge0$. This corollary applies to a germ already satisfying the smooth-total-space and normal-canonical-fibre assumptions. Arbitrary ramified base change and resolution do not automatically preserve those assumptions, so it is not used to infer unconditional positivity for the original germ.

For an isolated canonical central singularity, $v_2=0$ and $v_3$ is the total Milnor number, recovering the previously used isolated-rational formula. For a singular curve, the nonnegative integer $v_2+v_3$ replaces that Milnor number in the charge identity.

## Compact-family consequence

Consider a non-isotrivial compact family as in [persistent-period-geometry.md](persistent-period-geometry.md), with smooth projective total space and smooth-fibre Hodge numbers $(\rho,h)$. Let $S$ be its singular-value set, $s=|S|$, $g$ the base genus, and $\ell=2g-2+s$. Put

$$
P_{\rho,h,\ell}
=\pi\ell\bigl(h+2\sqrt h+2\bigr)
\bigl(12+\max\{\rho-h,0\}\bigr).
$$

The established global period estimate is $6\sum_{s\in S}\kappa_s\le P_{\rho,h,\ell}$.

Suppose $b$ uncounted singular fibres are arbitrary normal canonical threefolds. Other uncounted fibres may belong to any already proved nonnegative-slope class. If the counted fibres are nodal, with total node count $N$, then (1) gives

$$
\boxed{N\le P_{\rho,h,\ell}+4bh.}
\tag{13}
$$

In particular, when every singular fibre is normal canonical, let $v_{k,s}$ be its global vanishing-cohomology dimensions. Summing the exact identity (1) yields

$$
\boxed{\sum_{s\in S}(v_{2,s}+v_{3,s})
\le P_{\rho,h,\ell}+6sh
\le P_{\rho,h,\ell}+6h(\ell+2).}
\tag{14}
$$

The last inequality uses $s=\ell-2g+2\le\ell+2$. Thus the previous compact-completion bounds extend from isolated rational fibres to all normal canonical fibres in smooth total space, without an independent negative-boundary parameter. The singular curves and enhancement points add no new uncontrolled term.

For general dlt completions with singular total space, the semistable discrepancy correction isolated in [dlt-period-correction.md](dlt-period-correction.md) still requires treatment. Likewise, this theorem does not construct compact completions with uniformly bounded $\ell$. It removes the local charge-control gap for the stated whole canonical sector, while keeping those two production and extension problems separate.
