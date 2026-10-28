# Direct canonical boundary charge and its aggregate limit

Date: 2026-10-28. Status: complete deduction under the stated hypotheses, pending independent review. The local charge estimate applies to all normal canonical central fibres in smooth total space, including non-isolated singularities. Its global consequence below is an actual estimate, but does not by itself give a Hodge bound.

The new result replaces an uncontrolled negative BCOV boundary allowance by a Hodge-theoretic quantity throughout the normal canonical sector. It does not use a semistable Kulikov reduction, which [the preceding obstruction](non-toroidal-completion.md) rules out in general.

## Direct charge theorem

Let $f:\mathcal X\to\Delta$ be the germ of a flat projective morphism of complex algebraic varieties, with connected fibres and smooth four-dimensional total space. Its general fibre is a strict smooth Calabi–Yau threefold. Suppose its central fibre $Y$ is normal and canonical. Write

$$
(\rho,h)=(h^{1,1}(X_t),h^{2,1}(X_t)),\qquad
V^k=\mathbb H^k(Y,\phi_f\mathbb Q_{\mathcal X}),\qquad
v_k=\dim V^k.
$$

Then the BCOV logarithmic slope satisfies

$$
\boxed{\kappa_f=\frac{v_2+v_3}{6}-\alpha^{1,2}
\ge-\frac{2h}{3}.}
\tag{1}
$$

The term $\alpha^{1,2}$ is the finite-monodromy exponent on $\operatorname{Gr}_{F_\infty}^{1}H^3(X_t)$, with angles in $[0,1)$. The full proof and primary-source locations are in [canonical-vanishing-charge.md](canonical-vanishing-charge.md).

The mechanism is precise. The self-dual perverse sheaf $\phi_f\mathbb Q_{\mathcal X}[3]$ has support of dimension at most one, so only $V^2,V^3,V^4$ occur and $v_4=v_2$. At the generic point of every singular curve, the transverse singularity is Du Val. Its Milnor monodromy has no eigenvalue one. The eigenvalue-one perverse summand therefore has finite support and contributes only to $V^3$, including at arbitrary enhancement points. Specialization consequently identifies

$$
V^2_{\mathbb C}\simeq H^2(X_t,\mathbb C)_{\ne1},
\qquad
\alpha^{1,1}=\frac{v_2}{2}.
$$

This degree-two correction turns the Euler term $-(2v_2-v_3)/6$ in the general BCOV formula into $(v_2+v_3)/6$. Thus singular-curve genera and transverse ranks do not introduce a separate negative term.

For the constant in (1), put $W=H^3(X_t,\mathbb C)_{\ne1}$ with its limiting filtration. The limiting $F^2W$ is Lagrangian, while $F^3W=0$ and $F^1W=W$. Hence

$$
a:=\dim\operatorname{Gr}_{F}^{1}W=\frac12\dim W\le h,
\qquad
\alpha^{1,2}\le a,
\qquad
v_3\ge2a.
$$

Substitution in the exact charge identity gives $\kappa_f\ge v_2/6-2a/3\ge-2h/3$. No positivity conjecture for terminal hypersurface singularities is used.

The same theorem also gives $v_2=v_4\le\rho-1$ and $e(X_t)-e(Y)\le2(\rho-1)$. These auxiliary estimates do not require separate bounds on the central singular locus.

## Potential canonical comparison

The lower bound descends through a local finite base change and a birational comparison of smooth Calabi–Yau fibres. Suppose a boundary germ admits, after $t=u^e$, a family satisfying the direct charge theorem whose smooth fibres are birational to those of the base-changed family. Birational invariance of BCOV and Hodge numbers gives

$$
\kappa'=e\kappa,\qquad
h'=h,
$$

and therefore

$$
\boxed{\kappa\ge-\frac{2h}{3e}.}
\tag{2}
$$

This uses an exhibited or otherwise proved comparison family. Semistable reduction alone does not supply one: the normal canonical central-fibre hypothesis and smoothness of the total space must both hold on the comparison family. The ramification degree does not create a larger allowance.

If the comparison family already has unipotent monodromy on $H^3$, its finite-monodromy term is zero and its charge is nonnegative. Killing monodromy by another base change does not automatically preserve the geometric hypotheses, so it is not a way to deduce universal positivity from (1).

## Aggregate node estimate

Consider a non-isotrivial compact family with smooth projective total space as in [persistent-period-geometry.md](persistent-period-geometry.md). Let $C$ be its base, $S$ its singular-value set, and

$$
\ell=2g(C)-2+|S|,
\qquad
P_{\rho,h,\ell}
=\pi\ell(h+2\sqrt h+2)
\bigl(12+\max\{\rho-h,0\}\bigr).
$$

The inherited global estimate is $6\sum_s\kappa_s\le P_{\rho,h,\ell}$. Suppose the selected fibres are nodal with total node count $N$. Each remaining fibre either has a proved nonnegative charge, or admits a comparison as in (2), with ramification degree $e_s$. Then

$$
\boxed{N\le P_{\rho,h,\ell}
+4h\sum_{s\text{ in the canonical sector}}\frac1{e_s}.}
\tag{3}
$$

Indeed, the selected charge is $N/6$, and the sum of all other charges is at least $-(2h/3)\sum_s1/e_s$. Combining this lower bound for the total charge with its global upper bound proves (3).

In particular, if $b$ unselected fibres are themselves arbitrary normal canonical fibres in the original smooth total space, the error is $4bh$. This replaces the unknown negative-boundary quantity by an explicit term, without isolated-singularity, transverse-rank, curve-genus, or enhancement-point assumptions.

If every singular fibre is normal canonical, summing the exact local identity gives the additional inventory estimate

$$
\boxed{\sum_{s\in S}(v_{2,s}+v_{3,s})
\le P_{\rho,h,\ell}+6|S|h.}
\tag{4}
$$

For isolated canonical fibres the inventory is the total Milnor number, so (4) extends the earlier isolated-rational compact-family theorem to this entire normal canonical sector. The coefficient in (4) differs from the coefficient in (3): counting the full vanishing inventory retains all the finite-monodromy exponents, whereas bounding selected nodes only requires the lower bound on unselected charges.

## What the estimate does not force

The new local estimate does not close the Hodge-boundedness argument. Since $b\le|S|\le\ell+2$, (3) only implies

$$
N\le P_{\rho,h,\ell}+4h(\ell+2)
$$

without additional information. Its right side still grows with the unknown smooth-fibre Hodge numbers and with $\ell$. There is no available lower bound relating $N$ to $h$ that would absorb the error; when no fibres are selected, the inequality places no restriction on $h$ at all.

Thus the result controls the non-toroidal charge in a whole canonical sector and broadens the admissible boundary in the existing conditional transition-chain argument. It is not a new independent Hodge bound or a uniform-completion theorem. The unresolved production task is to place the required smoothing germs in compact families with uniformly controlled relevant base complexity and sufficiently controlled remaining boundary. Reducible dlt fibres and singular-total-space models not admitting the stated comparison still carry the unresolved discrepancy contribution. The supplied semiampleness and minimal-model theorems are not used to assert either of these missing steps.
