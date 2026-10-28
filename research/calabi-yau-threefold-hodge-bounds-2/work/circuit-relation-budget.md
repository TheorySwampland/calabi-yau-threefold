# Relation budget for circuit coalescence

Date: 2026-10-28. Status: new deductions from the inherited cDV local estimate and the controlled-family setup of [cone-topology.md](cone-topology.md), pending independent review. The unrestricted Hodge bound remains unresolved.

Controlled cDV coalescence converts some global exceptional-curve relations into local Milnor excess. It cannot create a new relation budget. The exact conversion sequence below gives a persistent quotient of the global relation space. It also quantifies the cost of enlarging a nodal contraction before coalescence: for an original circuit of rank $R\ge3$, moving every original node into nonnodal clusters requires at least $\lceil(R+1)/2\rceil$ additional relations. Adding independent curve classes does not pay this cost.

## Inherited input and notation

Retain the full controlled-family hypothesis in [cone-topology.md, Coalescence setup](cone-topology.md#coalescence-setup): the resolved threefolds form a smooth proper family, the contractions are projective and small, central singularities are isolated cDV, and disjoint compact resolved Milnor neighbourhoods form smooth topologically trivial families with boundary. Every nearby node belongs to exactly one neighbourhood, with no unaccounted singularity entering or leaving.

Let a nearby target have $N$ nodes, let $V$ be the span of their exceptional curve classes in $H_2(X,\mathbb Q)$, and put

$$
r=\dim V,\qquad
K=\ker\bigl(\mathbb Q^N\longrightarrow H_2(X,\mathbb Q)\bigr),
\qquad q=\dim K=N-r.
$$

When this nodal target has an actual smoothing $Y$, the conifold formula gives $q=h^{2,1}(Y)-h^{2,1}(X)$. In particular, $q\ge1$ for a nontrivial actual projective nodal transition.

At the $i$th central singularity, let $n_i$ be the number of exceptional curve components, $\mu_i$ the Milnor number, and $N_i$ the number of nearby nodes in its neighbourhood. Define $\delta_i=(\mu_i-n_i)/2$. The inherited [quadratic Milnor theorem](../../calabi-yau-threefold-hodge-bounds/work/cdv-root-milnor-bound.md), [small-transition calculation](../../calabi-yau-threefold-hodge-bounds/work/cdv-small-transition-loss.md), and [nonnodal budget](../../calabi-yau-threefold-hodge-bounds/work/cdv-terminal-nonnodal-budget.md) supply

$$
N_i=n_i+\delta_i,\qquad
\delta_i\in\mathbb Z_{\ge0},\qquad
\delta_i\ge\frac{n_i(n_i-1)}2.
$$

Moreover, $\delta_i=0$ precisely at an ordinary node; at every nonnode,

$$
\delta_i\ge1,\qquad n_i\le2\delta_i.
$$

These local results retain their recorded status as complete derivations pending independent review. The previous unit also proves the abstract bounded-support rank estimate in [small-face-circuit.md](../../calabi-yau-threefold-hodge-bounds/work/small-face-circuit.md). The new point here is to identify which relation subspaces a controlled coalescence can supply, and to measure the charge required to enlarge a circuit.

## Exact conversion sequence

Write $U_i$ for a compact resolved central neighbourhood and identify it with the nearby resolved neighbourhood by the specified smooth local family. Then $H_2(U_i,\mathbb Q)\simeq\mathbb Q^{n_i}$. The nearby node curves define maps

$$
\alpha_i:\mathbb Q^{N_i}\longrightarrow H_2(U_i,\mathbb Q),
\qquad
\beta:\bigoplus_iH_2(U_i,\mathbb Q)\longrightarrow H_2(X,\mathbb Q).
$$

**Lemma.** Each $\alpha_i$ is surjective. With

$$
K_i=\ker\alpha_i,\qquad
K_{\mathrm{loc}}=\bigoplus_iK_i,\qquad
K_{\mathrm{cent}}=\ker\beta,
$$

there is an exact sequence

$$
\boxed{0\longrightarrow K_{\mathrm{loc}}
\longrightarrow K
\longrightarrow K_{\mathrm{cent}}
\longrightarrow0.}
$$

In particular,

$$
\boxed{\dim K_i=\delta_i,\qquad
q=\sum_i\delta_i+\dim K_{\mathrm{cent}}.}
$$

The central exceptional span has the same global rank $r$ as the nearby node span.

**Proof.** Let $W_i$ be the nearby local target, with its $N_i$ nodes. Smoothing these nodes locally gives a Milnor fibre $F_i$ of the original central hypersurface germ. Hence $H_2(F_i,\mathbb Q)=0$.

Use the common exterior of disjoint small node neighbourhoods. In passing from $W_i$ to $F_i$, each cone on a node link is replaced by the node's Milnor fibre. Both pieces have zero second homology, and the link has zero first homology. The two Mayer–Vietoris sequences therefore identify both second homology groups with the same cokernel of the map from the sum of the link $H_2$ groups to the exterior $H_2$. It follows that $H_2(W_i,\mathbb Q)=H_2(F_i,\mathbb Q)=0$.

Contracting the disjoint exceptional node curves in the resolved neighbourhood gives $W_i$. The quotient homology sequence now gives a surjection

$$
\mathbb Q^{N_i}\longrightarrow H_2(U_i,\mathbb Q).
$$

Its kernel has dimension $N_i-n_i=\delta_i$. The composite of $\alpha=\bigoplus_i\alpha_i$ with $\beta$ is the global exceptional-class map defining $K$. Surjectivity of $\alpha$ yields the displayed kernel sequence. It also shows that $\operatorname{im}\beta$ equals the span of the nearby node classes, proving rank invariance. The dimension identity follows.

Thus the nodal smoothing gain $q$ divides into local excess $\sum\delta_i$ and the surviving global relation dimension. This is a statement about the specified family; it does not identify unrelated contractions on different threefolds.

## Persistent relation quotient

For an integer $b\ge1$, define

$$
K_{\le b}
=\operatorname{span}_{\mathbb Q}\{u\in K:\lvert\operatorname{supp}u\rvert\le b\}.
$$

For $q\ge1$, put

$$
F(q)=q+\left\lfloor\frac{1+\sqrt{1+8q}}2\right\rfloor.
$$

**Proposition.** Every controlled coalescence of the marked nodal configuration satisfies

$$
\boxed{K_{\mathrm{loc}}\subseteq K_{\le F(q)}.}
$$

Consequently $K_{\mathrm{cent}}$ has a quotient canonically identified with $K/K_{\le F(q)}$, and

$$
\boxed{\dim K_{\mathrm{cent}}\ge q-\dim K_{\le F(q)},\qquad
\sum_i\delta_i\le\dim K_{\le F(q)}.}
$$

**Proof.** A nonzero $K_i$ is supported on its $N_i$ node coordinates. Since $\delta_i\le q$, the quadratic local estimate gives

$$
n_i\le\left\lfloor\frac{1+\sqrt{1+8\delta_i}}2\right\rfloor,
\qquad
N_i=n_i+\delta_i\le F(\delta_i)\le F(q).
$$

Every vector in a basis of $K_i$ therefore has support at most $F(q)$. This proves the inclusion. The exact conversion sequence identifies $K_{\mathrm{cent}}$ with $K/K_{\mathrm{loc}}$; quotienting further by $K_{\le F(q)}/K_{\mathrm{loc}}$ proves the rest.

In particular, if the smallest circuit support is larger than $F(q)$, then $K_{\le F(q)}=0$. Every central singularity must remain a node. For $q=1$, $F(1)=3$, recovering the rank-at-least-three circuit rigidity theorem from the preceding note.

The quotient is persistent for each controlled coalescence of this fixed marked nodal configuration. It is not claimed to remain canonically identified after arbitrary changes of contraction, additional node creation, or a sequence of operations that changes the marked curve configuration.

## Enlarging a circuit

Suppose a nodal configuration contains a distinguished circuit $C$ of size $L=R+1$, with $R\ge3$. The remaining $m$ node curves are called added curves. Their addition raises the global rank by $a$, so the full nodal configuration has

$$
N=R+1+m,\qquad r=R+a,\qquad
q=N-r=1+m-a.
$$

The old classes and their circuit relation are retained in the same global homology group, or under the specified smooth parallel transport. No assertion is made that such an enlarged projective contraction always exists.

**Theorem.** Suppose a controlled coalescence of the enlarged configuration places every member of $C$ in a cluster whose central point is not a node. Then

$$
\boxed{q\ge1+\left\lceil\frac{R+1}{2}\right\rceil,
\qquad
m-a\ge\left\lceil\frac{R+1}{2}\right\rceil.}
$$

If all members of $C$ lie in one cluster, the stronger bounds are

$$
\boxed{q\ge\frac{R(R-1)}2,
\qquad
m\ge\frac{(R+1)(R-2)}2.}
$$

**Proof.** First suppose $C$ meets at least two clusters. Let $k_i$ count the members of $C$ in the $i$th cluster, ignoring clusters with $k_i=0$. Every such subset is proper and therefore independent. Its classes factor through $H_2(U_i)$, so $k_i\le n_i$. Since the cluster is nonnodal, $n_i\le2\delta_i$, whence

$$
\sum_i\delta_i\ge\sum_i\left\lceil\frac{k_i}{2}\right\rceil
\ge\left\lceil\frac{R+1}{2}\right\rceil.
$$

Let $u_C\in K$ be the unique circuit relation, extended by zero on all added-node coordinates. It does not lie in $K_{\mathrm{loc}}$. Indeed, membership in the direct sum of cluster-supported kernels would make its restriction to each cluster a global relation supported on a proper subset of $C$. Each such subset is independent, whereas each restriction has a nonzero coordinate. Thus $u_C$ has nonzero image in $K_{\mathrm{cent}}$, so $\dim K_{\mathrm{cent}}\ge1$. The exact conversion sequence now gives the first inequality for $q$.

If all of $C$ lies in one cluster, its global rank $R$ implies $n_i\ge R$. The quadratic local estimate gives

$$
\delta_i\ge\frac{n_i(n_i-1)}2\ge\frac{R(R-1)}2.
$$

Since $q\ge\delta_i$, this proves the stronger charge bound. Its local node count satisfies $N_i\ge n_i(n_i+1)/2\ge R(R+1)/2$. Only $R+1$ of those nodes belong to $C$, giving the stated lower bound on $m$. For every $R\ge3$, $R(R-1)/2\ge1+\lceil(R+1)/2\rceil$, so the first bound on $q$ holds in this case too. Finally substitute $q-1=m-a$.

The quantity charged by the theorem is the number of additional independent relations $m-a$, not the number $m$ of added nodes. Adding new independent classes has $m=a$ and leaves $q=1$, so it cannot enable complete conversion of a rank-$R\ge3$ circuit within this setup.

If the enlarged nodal target has an actual smoothing $Y$ with $h^{2,1}(Y)\le H$, then $q\le H$. Complete conversion therefore implies

$$
\boxed{R\le2H-3.}
$$

The one-cluster case further gives $R(R-1)\le2H$. These are bounds on the original circuit rank for the stated production mechanism. No universal ability to produce that mechanism has been established.

## A global generation criterion

The relation quotient also provides a sufficient condition for a Hodge bound using endpoint Hodge numbers alone.

Suppose an actual nodal transition has relation kernel $K$, and suppose there is a collection of controlled coalescences of that same marked nodal contraction such that their local kernels together span $K$. The coalescences need not occur in one family and need not each eliminate every global relation. Each is required to satisfy the controlled-family hypothesis.

The persistent-quotient proposition implies $K=K_{\le F(q)}$. A basis of $K$ can therefore be chosen with support at most $F(q)$. Actual smoothability supplies a full-support relation, so the union of the supports of any basis is all $N$ coordinates. Therefore

$$
N\le F(q)q,\qquad
\boxed{r=N-q\le(F(q)-1)q.}
$$

This uses the inherited bounded-support linear algebra, but obtains its support bound from a precise coalescence-generation hypothesis.

For a finite forward chain of actual nodal transitions satisfying this hypothesis, allow arbitrary smooth deformations and smooth Calabi–Yau flops between stages. If the terminal threefold has $h^{1,1}\le A$ and $h^{2,1}\le H$, where $H\ge1$, then each gain $q_j\le H$ and $F$ is increasing. The potential

$$
h^{1,1}+(F(H)-1)h^{2,1}
$$

is nondecreasing along the chain. Consequently

$$
\boxed{h^{1,1}(X_0)+h^{2,1}(X_0)
\le A+(F(H)-1)H.}
$$

If $H=0$, no nontrivial forward small transition can occur. The generation criterion is stronger than smoothability and is not universal: a gain-one circuit with more than three nodes has no nonzero local coalescence kernel at all. Its global relation cannot be generated by these operations. The inherited bounded-algebraic-endpoint theorem remains stronger when an actual bounded endpoint family is available; the present criterion separates what can be obtained from endpoint Hodge data and controlled local generation.

## Remaining direction

The cost theorem rules out repairing large circuits by adding only independent nodes, and the exact sequence identifies the relation classes untouched by cDV coalescence. These are constraints on a possible construction strategy, not a uniform bound on all actual circuit ranks.

The remaining global task is to produce a bounded endpoint by operations that reach the persistent relation quotient, or to bound that quotient by geometry outside the local cDV neighbourhoods. Changing the contraction, using divisorial geometry, or allowing a singular resolved central fibre may supply such an operation; none is produced here. A proof of the unrestricted Hodge proposition cannot replace this task by formal local nodalization or by the existence of a full-support relation alone.
