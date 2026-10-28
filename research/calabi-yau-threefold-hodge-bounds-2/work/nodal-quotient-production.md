# Quotient production from antipodal nodes and fixed curves

Date: 2026-10-28. Starting state: `bc34ea1`. Status: new global quotient construction and exact source-Hodge comparison, with complete arguments below, pending separate mathematical review. This extends the frozen [nodal cyclic construction](singular-finite-endpoint.md) to fixed curves and an arbitrary residual finite group. The earlier notes are unchanged.

## Result

Let $W$ be a normal connected projective threefold with only ordinary double points and $K_W\simeq\mathcal O_W$. Suppose that

$$
r:X^+\longrightarrow W
$$

is a projective smooth small crepant resolution, where $X^+$ is a flop model of the original smooth strict Calabi–Yau threefold $X$.

Let a finite group $G$ act regularly and faithfully on $W$, preserving a generator $\Omega_W$ of its canonical sheaf. Assume that $G$ contains a normal subgroup $J=\langle j\rangle\simeq C_2$ such that:

* $j$ fixes every node of $W$;
* at each node, $j$ acts as $-\operatorname{id}$ on the four-dimensional Zariski tangent space.

Freeness on $W_{\rm reg}$ is **not** assumed. Write $P=\operatorname{Sing}(W)$, $n=|P|$, and let $C$ be the smooth-locus fixed set of $j$.

**Theorem.** The set $C$ is a disjoint union of smooth projective curves, disjoint from $P$. The actual projective blowup

$$
b:Y=\operatorname{Bl}_{P\sqcup C}W\longrightarrow W
\tag{1}
$$

is smooth and $G$-equivariant. Its quotient

$$
U=Y/J
\tag{2}
$$

is a smooth strict projective Calabi–Yau threefold, and $U\to W/J$ is crepant. The residual group $\overline G=G/J$ acts regularly and preserves its volume form. The distinguished McKay component

$$
Z=\overline G\text{-Hilb}(U)\longrightarrow U/\overline G\longrightarrow W/G
\tag{3}
$$

is a projective smooth crepant resolution of $W/G$, with $Z$ again strict Calabi–Yau.

There is also a regular $J$-action on the **given** small resolution $X^+$. It fixes the strict transforms of $C$, together with one rational exceptional curve over each node. This does not require a regular $G$-action on $X^+$.

If $C=\bigsqcup_{a=1}^c C_a$, put

$$
k=c+n,\qquad \gamma=\sum_{a=1}^c g(C_a),\qquad
b_- =\dim H^{1,1}(X^+)^{-J}.
$$

The source-Hodge relation is exact:

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
=2b_-+2h^{2,1}(U)+k-3\gamma
\le 2b_-+h^{1,1}(U)+2h^{2,1}(U).
}
\tag{4}
$$

The anti-invariant correction comes entirely from Cartier classes on $W$. In particular,

$$
\boxed{
\rho(W)=1\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)
\le h^{1,1}(U)+2h^{2,1}(U).
}
\tag{5}
$$

Here $\rho(W)$ is the Cartier Picard rank; $\rho(X)$ may be larger than one. The comparison is with the actual intermediate smooth $J$-quotient $U$, not with the final quotient field alone.

## The fixed locus and the two blowup types

On $W_{\rm reg}$ a finite-order automorphism is locally linearizable. At a nontrivial fixed point of a volume-preserving involution, the tangent eigenvalues in dimension three must be $(1,-1,-1)$. A divisorial or isolated smooth fixed locus would have determinant $-1$, while identity differential would make the finite-order action locally, hence globally, trivial. Thus the fixed locus in $W_{\rm reg}$ is smooth of dimension one.

At a node, the action $-\operatorname{id}$ on the cotangent space makes the fixed subscheme isolated. Indeed, the differences $f-j^*f$ span the maximal ideal modulo its square; Nakayama's lemma makes the local fixed ideal the maximal ideal. Hence a fixed curve cannot meet a node. The fixed locus is closed in projective $W$, so its one-dimensional components are projective and are disjoint from one another and from $P$. This proves the asserted geometry of $C$.

A normal subgroup of order two is central. Therefore the centre $P\sqcup C$ in (1) is $G$-stable, and its Rees algebra gives a regular lifted $G$-action on the projective blowup.

At a node, the blowup has exceptional divisor $\mathbf P^1\times\mathbf P^1$ and is smooth. Its discrepancy is one: in the ambient fourfold the point blowup has discrepancy three, and adjunction subtracts the node's multiplicity two. At a smooth fixed curve, the usual codimension-two blowup is smooth and also has discrepancy one. The centres are disjoint, so these calculations apply simultaneously. If $E$ denotes the reduced union of all exceptional divisors, then

$$
\boxed{\operatorname{div}_Y(b^*\Omega_W)=E.}
\tag{6}
$$

At each exceptional quadric over a node, $j$ fixes the quadric pointwise and acts by $-1$ normally. Over a fixed curve, its normal action before blowing up is $-\operatorname{id}$ on a rank-two normal bundle. Projectivization again makes the exceptional ruled divisor pointwise fixed, with normal eigenvalue $-1$. Outside $E$, the action is free, because all original fixed points have been included in the centre.

Consequently the quotient $Y/J$ is smooth. At its branch locus its completed local model replaces a normal parameter $t$ by $s=t^2$ and leaves two tangential parameters unchanged. Freeness gives an étale quotient on the complementary open set.

## Canonical cancellation and the residual quotient

The $J$-invariant form in (6) has a simple zero along every component of $E$. In the preceding coordinates it is

$$
t\,a_0(t^2,z_2,z_3)\,dt\wedge dz_2\wedge dz_3,
$$

where $a_0$ is a unit. On $U$ it becomes

$$
\frac12a_0(s,z_2,z_3)\,ds\wedge dz_2\wedge dz_3.
\tag{7}
$$

Thus it descends to a nowhere-zero global volume form $\Omega_U$, proving $K_U\simeq\mathcal O_U$. Equivalently, the finite ramification formula subtracts the divisor $E$ from (6). Both the fixed-curve blowup and the antipodal-node blowup have exactly the discrepancy and inertia required for this cancellation.

The map $U\to W/J$ is projective and birational. Its projectivity follows by taking the quotient of the projective equivariant blowup; a positive power of its naturally linearized relatively ample line bundle descends. The quotient $W/J$ has Cartier trivial canonical divisor defined by the descended form, and it is canonical by finite quasi-étale discrepancy comparison. Equation (7) then proves that $U\to W/J$ is crepant.

Normality of $J$ gives the regular residual $\overline G$-action on $U$. It preserves $\Omega_U$ because its pullback to $Y$ is the $G$-invariant form $b^*\Omega_W$. The [Bridgeland–King–Reid theorem, Theorem 1.2](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/BKR.pdf#page=3), applies to the smooth threefold $U$ with its equivariantly trivial canonical bundle. Its distinguished Hilbert-scheme component containing free orbits gives the projective smooth crepant resolution in the first arrow of (3).

The second arrow in (3) is the quotient of (1), hence projective and birational. The same descended rational form has zero canonical divisor on both quotient models, so this arrow is crepant as well. Therefore their composition is a projective smooth crepant resolution of the actual field $\mathbf C(W)^G$.

The field inclusions give generically finite rational maps from the original strict $X$ to $U$ and $Z$. On graph resolutions, pullback of holomorphic one- and two-forms is injective. Their source spaces vanish, proving strictness of both new Calabi–Yau threefolds.

## The central involution lifts to the given small resolution

Choose an $r$-ample Cartier divisor $A_0$ on $X^+$ and put $D=r_*A_0$, a Weil divisor on $W$. At every node the action of $j$ on the exceptional quadric of its blowup is the identity. It consequently acts trivially on the completed local class group

$$
\operatorname{Cl}(\widehat{\mathcal O}_{W,p})
\simeq\operatorname{Pic}(\mathbf P^1\times\mathbf P^1)/\mathbf Z(1,1)
\simeq\mathbf Z.
\tag{8}
$$

Let $A_0'$ be the strict transform on $X^+$ of $j^*D$. Its degree on the exceptional $\mathbf P^1$ over each node is the same positive degree as that of $A_0$. All other fibres of $r$ are points. Fibrewise relative ampleness therefore makes $A_0'$ $r$-ample.

The actual invariant Weil divisor $D+j^*D$ has relatively ample transform $A_0+A_0'$. Because $r$ is small,

$$
r_*\mathcal O_{X^+}\bigl(m(A_0+A_0')\bigr)
=\mathcal O_W\bigl(m(D+j^*D)\bigr).
\tag{9}
$$

The relative Proj of this algebra reconstructs the same $X^+$. Its $J$-action therefore lifts regularly to this given projective small resolution. Only $J$ is used; a full $G$-invariant ample chamber is not assumed.

Let $E_p\simeq\mathbf P^1$ be the exceptional curve of $r$ over a node. Locally, a small resolution is the total space of $\mathcal O_{\mathbf P^1}(-1)\oplus\mathcal O_{\mathbf P^1}(-1)$. The pullback of the vertex ideal is the ideal of its zero section. Blowing up this ideal gives the ordinary node blowup, with exceptional $\mathbf P^1\times\mathbf P^1$. These local identifications agree over the smooth locus and glue canonically. Since the remaining centres are disjoint, they give

$$
\boxed{
\operatorname{Bl}_{C\sqcup\bigsqcup_p E_p}X^+
\simeq\operatorname{Bl}_{C\sqcup P}W=Y.
}
\tag{10}
$$

The identification is $J$-equivariant. The antipodal action fixes each $E_p$ pointwise. Thus the fixed locus on $X^+$ is exactly

$$
F=C\sqcup\bigsqcup_{p\in P}E_p,
\tag{11}
$$

a disjoint union of smooth curves, with one additional rational component per node. The common blowup $Y$ carries the full $G$-action even when $X^+$ does not.

## Exact Hodge and Euler comparison

The blowup decomposition and the quotient map give isomorphisms of rational Hodge structures

$$
\begin{aligned}
H^m(Y,\mathbf Q)
&\simeq H^m(X^+,\mathbf Q)\oplus H^{m-2}(F,\mathbf Q)(-1),\\
H^m(U,\mathbf Q)
&\simeq H^m(Y,\mathbf Q)^J.
\end{aligned}
\tag{12}
$$

The first decomposition is equivariant: its second summand is the exceptional Gysin map from $F$, which $J$ fixes pointwise. The second identity follows from proper base change for a finite quotient and exactness of rational finite-group invariants; pullback respects Hodge structures. Therefore

$$
\boxed{
H^m(U,\mathbf Q)
\simeq H^m(X^+,\mathbf Q)^J\oplus H^{m-2}(F,\mathbf Q)(-1).
}
\tag{13}
$$

In particular,

$$
h^{1,1}(U)=\dim H^{1,1}(X^+)^J+k,
\qquad
h^{2,1}(U)=\dim H^{2,1}(X^+)^J+\gamma.
\tag{14}
$$

For Euler characteristics, $e(Y)=e(X^+)+e(F)$ and the branch divisor is a $\mathbf P^1$-bundle over each component of $F$, so $e(E)=2e(F)$. The branched double-cover formula gives

$$
e(Y)=2e(U)-e(E),
\qquad
\boxed{e(X^+)=2e(U)-6k+6\gamma.}
\tag{15}
$$

Combining (14)–(15) with $e=2(h^{1,1}-h^{2,1})$ for a strict Calabi–Yau threefold proves the equality in (4). Its inequality follows from $k\le h^{1,1}(U)$ and $\gamma\ge0$. Hodge invariance under the original smooth flops identifies the result with $X$.

To locate the remaining correction, smallness and smoothness give

$$
\operatorname{Pic}(X^+)_{\mathbf Q}\simeq\operatorname{Cl}(W)_{\mathbf Q}.
$$

The kernel of localization to the completed node class groups is $\operatorname{Pic}(W)_{\mathbf Q}$: a Weil divisor whose local rational classes vanish becomes Cartier after one common multiple, and local freeness descends from completion. Away from the nodes, $W$ is smooth. Since $J$ acts trivially on every group in (8), every anti-invariant global class belongs to this Cartier kernel. Consequently

$$
\boxed{
b_-=\dim\operatorname{Pic}(W)_{\mathbf Q}^{-J}
\le\rho(W)-1.
}
\tag{16}
$$

Here strictness and the rationality of the nodes give $H^1(W,\mathcal O_W)=0$, while the Lefschetz $(1,1)$ theorem identifies rational divisor classes on $X^+$ with $H^2(X^+,\mathbf Q)$. The invariant ample ray accounts for the last subtraction in (16). In particular $\rho(W)=1$ gives $b_-=0$ and proves (5). More generally,

$$
h^{1,1}(X)+h^{2,1}(X)
\le2(\rho(W)-1)+h^{1,1}(U)+2h^{2,1}(U).
\tag{17}
$$

This is a direct source-Hodge comparison through the intermediate model. It gives no automatic bound for $U$ and makes no assertion that the final $\overline G$ quotient controls $U$ with a universal constant.

## Cartier polarization and integral volume

Let $H_W$ be an actual integral nef-big Cartier divisor on $W$, put $V=H_W^3$, and assume that a subspace

$$
A\subseteq H^0(W,H_W)
$$

has no fixed prime divisor and has ratio field $R=\mathbf C(W)^G$. These are the same explicit polarization and section hypotheses as in the frozen singular-endpoint theorem; Cartier descent of a divisor from a smooth model is not inferred automatically.

For $q:W\to T=W/G$ and $d=|G|$, the finite-model valuation and norm argument produces an effective integral rational Cartier Weil divisor $B$ satisfying

$$
q^*B=\operatorname{div}(a_0),\qquad dB\text{ Cartier},\qquad
B\text{ nef and big},\qquad B^3=V/d.
\tag{18}
$$

The original sections descend to $\mathcal O_T(B)$. On the newly produced resolution $s:Z\to T$, form $D=\lfloor s^*B\rfloor$ and remove the fixed divisor of its complete system. The [exact rounding argument](aligned-source-contraction.md#rounding-an-integral-weil-polarization) then gives an integral big movable divisor $M_Z$ with

$$
\boxed{0<\operatorname{vol}_Z(M_Z)\le V/|G|,\qquad |M_Z|\text{ birational}.}
\tag{19}
$$

Applying the same construction to $W\to W/J$ and its resolution $U$ gives an integral big movable divisor $M_U$ with

$$
\boxed{0<\operatorname{vol}_U(M_U)\le V/2.}
\tag{20}
$$

The given $A$-ratios on $U$ generate the index-$|G/J|$ subfield $R$, so they give a generically finite system and establish bigness. Birationality of that particular system on $U$ is not required for (20). On $Z$ the same ratios generate the entire function field, which gives the stronger assertion in (19).

If the pullback of $H_W$ is the minimum selector on $X^+$, these are genuine integral-volume decreases on new smooth strict Calabi–Yau fields. Equation (5) additionally controls the original Hodge sum from the intermediate field when the Cartier Picard rank of $W$ is one. Neither conclusion supplies a universal construction of such a nodal endpoint.

## Exact scope

The new construction allows every smooth fixed curve of the central involution; freeness on $W_{\rm reg}$ from the preceding batch has been removed. The residual finite group may be arbitrary. The antipodal action at **every** node, normality of $J$, global invariance of the volume form, and the actual Cartier polarization in (18) remain explicit hypotheses.

Full-group lifting to $X^+$ remains unnecessary. For example the volume-preserving order-four ruling swap in [the frozen endpoint note](equivariant-crepant-endpoint.md#an-invariant-volume-node-obstruction) still obstructs a full-group equivariant small resolution, while its central involution satisfies the construction here.

Other node actions need a different local operation or a compatible global ample chamber. Replacing their blowups by the present ones would not retain the discrepancy/inertia cancellation. The general RC-field and unrestricted Hodge-bound problems remain unresolved.
