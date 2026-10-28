# Compact smoothing curves and persistent relation geometry

Date: 2026-10-28. Status: a new global conditional Hodge bound and a completion obstruction, pending independent review. The unrestricted Hodge bound remains unresolved. The compact-family node estimate is derived from primary results in the companion [period note](persistent-period-geometry.md); no polarization degree or monodromy determinant ceiling is assumed here.

The persistent relation quotient is controlled if the relevant smoothings admit compact completions of bounded logarithmic base complexity. All singular fibres of a completion may have isolated rational singularities; no unipotence assumption is needed. This gives a bound for entire forward small-transition chains from terminal Hodge numbers alone. The missing input is geometric: produce such completions uniformly, or control their additional boundary contribution when rationality fails. Finite base changes do not supply that bound.

## Global family input

An admissible nodal completion of an actual transition

$$
X\longrightarrow Z\rightsquigarrow Y
$$

is a surjective flat projective morphism $f:\mathcal Y\to C$ from a smooth projective fourfold to a smooth projective connected curve, whose smooth fibres are strict Calabi–Yau threefolds, with the following properties.

* One fibre is the nodal target $Z$, and the local family gives a smoothing in the specified component. Its parameter is transverse to each node, as required by smoothness of the total space at that fibre.
* Every singular fibre has only ordinary double points.
* The Hodge numbers of the smooth fibres are those of $Y$.

Let $S\subset C$ be the set of singular-fibre parameters and put

$$
\ell=2g(C)-2+|S|,\qquad
P(h)=h+2\sqrt h+2.
$$

The family containing a nontrivial projective nodal transition is nonisotrivial, and $\ell>0$. The companion [period note](persistent-period-geometry.md) derives from [Liu–Xia, Corollary 0.3 and Theorem 0.6](https://arxiv.org/pdf/1801.06281v2) the estimate

$$
\boxed{N_{\mathrm{total}}
\le\pi\ell P(h)\bigl(12+\max\{a-h,0\}\bigr),}
\tag{1}
$$

where $(a,h)=(h^{1,1}(Y),h^{2,1}(Y))$. This counts all nodes on all singular fibres of the compact family. In particular it bounds the node count $N$ of the selected target $Z$.

The total space need not have trivial canonical bundle. Relative minimality is not an extra hypothesis of the two cited Liu–Xia statements. The existence of this particular compact completion is an additional assumption; an arbitrary algebraic compactification of a smoothing curve may introduce other degeneration types.

## A bound for the whole transition chain

**Theorem.** Fix integers $A\ge1$, $H\ge0$, and $\ell_0\ge1$. Consider finite forward chains of actual nontrivial projective nodal transitions between smooth projective strict Calabi–Yau threefolds, with arbitrary smooth projective deformations and smooth Calabi–Yau flops between transitions. Assume that every transition admits an admissible nodal completion with $\ell\le\ell_0$, and that the terminal threefold has

$$
h^{1,1}\le A,\qquad h^{2,1}\le H.
$$

Set

$$
\alpha=\pi\ell_0P(H),\qquad \beta=1+\alpha.
$$

Then every initial threefold satisfies

$$
\boxed{h^{1,1}(X_0)+h^{2,1}(X_0)
\le\beta^H(A+12)-12.}
\tag{2}
$$

The right side may be rounded up to obtain an integer bound. No bound on the original Picard number, transition relative rank, circuit support, polarization degree, or number of flop chambers is assumed.

**Proof.** For one transition write

$$
(\rho,h)=(h^{1,1}(X),h^{2,1}(X)),\qquad
(\rho',h')=(h^{1,1}(Y),h^{2,1}(Y)),
$$

$$
q=h'-h\ge1,\qquad r=\rho-\rho'=N-q.
$$

These are the conifold formulas and the positive deformation cost recorded in the inherited [small-transition note](../../calabi-yau-threefold-hodge-bounds/work/cdv-small-transition-loss.md). Along the chain $h'\le H$. Therefore (1) implies

$$
N\le\alpha\bigl(12+\max\{\rho'-h',0\}\bigr)
\le\alpha(12+\rho').
$$

It follows that

$$
\rho+12=\rho'+12+N-q
\le\beta(\rho'+12)-q
\le\beta(\rho'+12).
\tag{3}
$$

Since $q\ge1$,

$$
\beta^h(\rho+12)
\le\beta^{h+1}(\rho'+12)
\le\beta^{h'}(\rho'+12).
$$

Thus the potential $\beta^{h^{2,1}}(h^{1,1}+12)$ is nondecreasing. Intervening flops and smooth deformations preserve its value. At the endpoint it is at most $\beta^H(A+12)$.

Here $\beta\ge1+2\pi>2$. For every integer $h\ge0$ and $\rho\ge1$,

$$
\rho+h\le\beta^h(\rho+12)-12,
$$

because $(\beta^h-1)(\rho+12)\ge h$. Applying this to the initial vertex proves (2). If $H=0$, the positive cost excludes every nontrivial transition and the same formula reduces to $h^{1,1}(X_0)\le A$.

This argument uses endpoint Hodge numbers rather than bounded algebraic endpoint models. The inherited [backward boundedness theorem](../../calabi-yau-threefold-hodge-bounds/work/backward-small-transition-bound.md) remains stronger when an actually bounded endpoint collection is given; it does not require these compact nodal completions.

## Isolated rational boundary

There is a useful weakening of the all-nodal hypothesis that requires no additional uniform parameter. Keep a smooth projective total space, and suppose every singular fibre has isolated rational singularities. A fibre is locally a hypersurface in the smooth fourfold. Rationality therefore makes these Gorenstein singularities canonical. No unipotence hypothesis is imposed on the original family.

The companion [period note](persistent-period-geometry.md) combines the BCOV asymptotic formula of Eriksson–Freixas i Montplet–Mourougane with Liu–Xia's inequality. The result is a bound on the total Milnor number $M$ of all singular fibres:

$$
\boxed{M\le\pi\ell P(h)\bigl(12+\max\{a-h,0\}\bigr)+6|S|h
\le\pi\ell P(h)\bigl(12+\max\{a-h,0\}\bigr)+6(\ell+2)h.}
\tag{4}
$$

The monodromy cover used in its proof has degree $d$, but both the global BCOV sum and the logarithmic base degree scale by $d$. Dividing the inequality removes the cover degree. Resolution of the base-changed total space is permitted because it leaves the smooth fibres and their BCOV invariants unchanged. This argument does not assert that the resolved special fibres remain isolated or rational; the isolated-rational asymptotic formula is applied to the original family.

This version also applies to chains of arbitrary actual projective small transitions with isolated cDV targets and smooth strict Calabi–Yau sources and smoothings, provided each selected smoothing admits a non-isotrivial compact completion satisfying the stated smooth-total-space and isolated-rational-boundary hypotheses. Such a completion of a given nonnodal smoothing is an additional requirement; the total space of an arbitrary one-parameter smoothing need not be smooth.

For a chain with terminal Hodge bounds $(A,H)$, assume each transition has such a completion with $\ell\le\ell_0$. Let $\mu_Z$ be the total Milnor number of its selected cDV target and $n_Z$ its total number of exceptional curve components. The inherited local estimate gives $r\le n_Z\le\mu_Z\le M$. Set

$$
c_0=12+6(\ell_0+2)H.
$$

With the same $\alpha=\pi\ell_0P(H)>1$ and $\beta=1+\alpha$, (4) implies

$$
r\le\mu_Z\le\alpha(\rho'+12)+6(\ell_0+2)H
\le\alpha(\rho'+c_0).
$$

Thus $\rho+c_0\le\beta(\rho'+c_0)$. Every nontrivial actual small transition has $h^{2,1}(Y)-h^{2,1}(X)\ge1$, by the inherited small-transition theorem. Repeating the potential argument proves

$$
\boxed{h^{1,1}(X_0)+h^{2,1}(X_0)
\le\beta^H(A+c_0)-c_0.}
\tag{5}
$$

Thus bounded logarithmic complexity of compact smooth-total-space completions with isolated rational boundary suffices for the entire small-transition chain, including nonnodal targets. The bound does not require the boundary monodromy orders to be uniformly bounded.

## General boundary fibre

The compact-family argument also has an extension to other singular fibres. Keep a smooth projective total space, and let $a_s$ denote the BCOV logarithmic slopes in the normalization used by Liu–Xia. Define

$$
E_-=\sum_{s\text{ outside the nodal fibres}}\max\{-a_s,0\}.
$$

The companion note proves the estimate

$$
N_{\mathrm{nodal}}
\le\pi\ell P(h)\bigl(12+\max\{a-h,0\}\bigr)+6E_-.
\tag{6}
$$

No sign assertion for general BCOV boundary slopes is made. Finite-cover descent, as in the isolated-rational case, removes any original unipotence hypothesis. Suppose every completion in a transition chain has $\ell\le\ell_0$ and $E_-\le E_0$, with $E_0\ge0$. Keep $\alpha$ and $\beta$ as above and put $c_1=12+6E_0$. Since $\alpha>1$, (6) gives

$$
N\le\alpha(\rho'+c_1).
$$

The preceding proof, with $12$ replaced by $c_1$, yields

$$
\boxed{h^{1,1}(X_0)+h^{2,1}(X_0)
\le\beta^H(A+c_1)-c_1.}
\tag{7}
$$

This weaker completion requirement allows general boundary fibres only at the price of a uniform bound on their total negative BCOV contribution. An arbitrary compactification does not provide that bound automatically.

## Potential Kulikov boundary

The subsequent [Kulikov boundary theorem](kulikov-boundary-charge.md) removes the negative allowance for a concrete additional class. A projective semistable Kulikov germ with smooth total space and reduced SNC central fibre satisfies

$$
12a_s=\sum_{i<j}e(D_{ij}\setminus B_{ij})\ge0.
$$

The sign also holds if such a model exists after a finite base change and agrees with the original family on smooth fibres. The reduction degree is unrestricted. Thus the nodal chain theorem (2) remains valid when the unselected singular fibres of each completion are nodal or admit such Kulikov reductions; the completion need not be entirely nodal.

For an arbitrary selected small cDV transition, assume its completion has smooth total space at the selected fibre and every other singular germ is nodal or admits the indicated Kulikov reduction. The same theorem gives

$$
\mu_Z\le\pi\ell P(h')\bigl(12+\max\{\rho'-h',0\}\bigr)+6h'.
$$

Consequently the small-transition chain bound (5) holds with the smaller shift $c_0=12+6H$. This extension allows reducible unselected boundary fibres with triple curves and quadruple points, without an extra negative BCOV budget.

There is an explicit recognition criterion on a smooth projective semistable germ. For one relatively ample divisor $A$, the finitely many inequalities $K_{\mathcal Y/C}D_iA^2\ge0$ on all central components force its relative canonical evaluation divisor to vanish, by the weighted graph-Laplacian argument in the linked proof. In particular a smooth semistable relative minimal model is Kulikov. The supplied MMP results do not guarantee that a produced minimal model retains smooth total space and an SNC fibre, so this criterion does not assert universal Kulikov reduction.

## Relation quotient and circuit consequence

For the selected nodal target, $K\subset\mathbb Q^N$ is the exceptional-curve relation space, $q=\dim K$, and

$$
F(q)=q+\left\lfloor\frac{1+\sqrt{1+8q}}2\right\rfloor.
$$

The quotient $K/K_{\le F(q)}$ from [circuit-relation-budget.md](circuit-relation-budget.md) survives controlled local cDV coalescence. Bound (1) controls its ambient number of node coordinates through a global family invariant instead. Thus it reaches the support obstruction that the local coalescence sequence leaves untouched.

In particular, if the selected target is one circuit of rank $R$, then $N=R+1$, and any admissible nodal completion obeys

$$
\boxed{\ell\ge
\frac{R+1}{\pi P(h)\bigl(12+\max\{a-h,0\}\bigr)}.}
\tag{8}
$$

For isolated rational boundary, (4) gives the bound depending only on the logarithmic complexity:

$$
\boxed{\ell\ge
\frac{\max\{R+1-12h,0\}}
{\pi P(h)\bigl(12+\max\{a-h,0\}\bigr)+6h}.}
\tag{9}
$$

For general boundary fibres, the lower bound (8) holds with $R+1$ replaced by $\max\{R+1-6E_-,0\}$. Consequently a sequence of increasing circuit ranks with bounded smoothing Hodge numbers would force unbounded logarithmic base complexity for isolated-rational completions, or unbounded negative boundary contribution in the general case. This is a necessary global geometric escape, not a construction of such a sequence.

## Why finite base change does not bound the complexity

Let $\pi:C'\to C$ be a finite morphism of smooth projective curves of degree $d$, and use the reduced marked set $S'=\pi^{-1}(S)$. The logarithmic Riemann–Hurwitz formula is

$$
K_{C'}+S'
=\pi^*(K_C+S)+R_{\mathrm{outside}},
$$

where $R_{\mathrm{outside}}$ is the ramification divisor over $C\setminus S$. Taking degrees gives

$$
\boxed{2g(C')-2+|S'|
=d\ell+\deg R_{\mathrm{outside}}\ge d\ell.}
\tag{10}
$$

Thus a cover used to alter monodromy cannot make the logarithmic complexity uniformly smaller. Additional marked fibres only increase the left side. Ramification over a nodal fibre also changes the local equation from a transverse parameter to a higher power; the resulting total space need not remain smooth and its resolved fibre need not remain nodal. Such a cover cannot be silently treated as an admissible nodal completion.

The same issue prevents a map of the base curve to $\mathbb P^1$ with few branch values from solving the problem: a family over the covering curve does not thereby descend to a family over $\mathbb P^1$.

## Why the scalar canonical discriminant misses the charge

Near the selected nodal fibre, the total space is smooth and the fibre is a reduced normal Gorenstein variety with canonical, hence klt, singularities. Inversion of adjunction makes the pair consisting of the total space and that fibre plt. Therefore the log canonical threshold of the fibre is exactly one: it is at least one by plt and at most one at the generic point of its reduced component.

The discriminant coefficient of the canonical bundle formula at this base point is consequently

$$
1-\operatorname{lct}(\mathcal Y;f^*s)=0,
$$

independently of the number of nodes. Numerical semiampleness or abundance applied to that scalar discriminant does not supply (1). The BCOV formula supplies a different invariant whose nodal contribution is $N/6$, and its global Hodge-bundle estimate is what gives the node bound.

## Remaining production requirement

The new sufficient condition is a uniform compact-smoothing complexity bound with isolated rational boundary or with the stated potential Kulikov boundary, or a uniform complexity and negative BCOV budget for general boundary. It is not supplied by the existence of a local smoothing, semistable reduction, or the numerical semiampleness theorem. A universal Hodge argument along this route still needs a bounded endpoint class that every target can reach and a way to construct the required compact completions, or an independent estimate for their complexity.

This is a genuine global condition on families containing the transitions. It controls all nodes, including the coordinates supporting the persistent relation quotient, without assuming those relations can be made local. No universal completion theorem or unrestricted Hodge bound is claimed.
