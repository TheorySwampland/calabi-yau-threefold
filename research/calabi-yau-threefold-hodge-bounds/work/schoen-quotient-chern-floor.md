# A Chern floor for a smooth Schoen quotient

Date: 2026-10-12. Status: complete deduction within the stated subclass; no novelty claim. The group classification is cited input. The separate [Heisenberg construction](heisenberg-chern.md) establishes very ample pairing $12$ on a fixed smooth threefold with Hodge pair $(4,0)$ and fundamental group $(\mathbb Z/3)^2$, with primitive polarization cube tending to infinity. The floor proved here is specific to smooth Schoen quotients with the stated actions.

## Result and scope

Let $\beta_i:B_i\to\mathbb P^1$ be relatively minimal rational elliptic surfaces with section. Assume their fiber product

\[
\widetilde X=B_1\times_{\mathbb P^1}B_2
\]

is smooth. Let a finite group $G$ act freely on $\widetilde X$, with every element acting as a pair of compatible automorphisms of $B_1$ and $B_2$. Write $Y=\widetilde X/G$, $N=|G|$, and $r(G)=\max_{g\in G}\operatorname{ord}(g)$, with $r(\{1\})=1$.

**Proposition.** Every very ample line bundle $H$ on $Y$ satisfies

\[
\boxed{c_2(Y)\cdot H\ \ge\ \frac{72r(G)}{|G|}.}
\tag{1}
\]

The classified groups give the following consequence.

| Group $G$ | $r(G)$ | Lower bound for $c_2(Y)\cdot H$ |
| --- | ---: | ---: |
| Cyclic, including the trivial group | $|G|$ | $72$ |
| $\mathbb Z_2\times\mathbb Z_2$ | $2$ | $36$ |
| $\mathbb Z_4\times\mathbb Z_2$ | $4$ | $36$ |
| $\mathbb Z_3\times\mathbb Z_3$ | $3$ | $24$ |

In particular, $c_2(Y)\cdot H=12$ is impossible in this entire subclass. This includes the cases in which $G$ acts nontrivially on the base. The statement does not cover a resolution of a singular Schoen fiber product, or actions that exchange the two factors.

The possible nontrivial groups are $\mathbb Z_n$ for $2\le n\le6$, together with the three noncyclic groups in the table. This is the list in Bouchard–Donagi, Theorem 7.1 and Table 11, [*On a class of non-simply connected Calabi–Yau threefolds*](https://arxiv.org/abs/0704.3096). Karayayla, Theorem 2 and the following remark, establishes its exhaustiveness for the product-form actions used here: [*Non-simply connected Calabi–Yau threefolds constructed as quotients of Schoen threefolds*](https://doi.org/10.1016/j.geomphys.2017.03.015).

## Intersection formula

Let $q:\widetilde X\to Y$ be the quotient and $L=q^*H$. For a general common base point $t$, and points $x\in B_{1,t}$ and $y\in B_{2,t}$, set

\[
a=\deg\bigl(L|_{B_{1,t}\times\{y\}}\bigr),
\qquad
b=\deg\bigl(L|_{\{x\}\times B_{2,t}}\bigr).
\]

These are the degrees on the fibers of the two projections from $\widetilde X$. They are unchanged on special fibers, with their scheme-theoretic multiplicities.

Since the fiber product is smooth, at each point at least one differential $d\beta_i$ is surjective. The tangent sequence is therefore exact:

\[
0\longrightarrow T_{\widetilde X}
\longrightarrow p_1^*T_{B_1}\oplus p_2^*T_{B_2}
\longrightarrow f^*T_{\mathbb P^1}
\longrightarrow0.
\]

Each $c_1(B_i)$ is the elliptic fiber class, $c_2(B_i)=12[\mathrm{pt}]$, and the square of a class pulled back from the common base vanishes. Consequently

\[
c_2(\widetilde X)=12p_1^*[\mathrm{pt}]+12p_2^*[\mathrm{pt}],
\qquad
c_2(\widetilde X)\cdot L=12(a+b).
\]

The covering $q$ is finite étale, so $q^*c_2(Y)=c_2(\widetilde X)$ and

\[
c_2(Y)\cdot H=\frac{12(a+b)}{N}.
\tag{2}
\]

No decomposition of $L$ into line bundles from the rational surfaces is needed.

## Fixed-point curve

**Lemma.** In the setting above, if $g\in G$ has order $r>1$, then $a\ge3r$ and $b\ge3r$.

**Proof.** Write the action of $g$ as $(g_1,g_2)$. A finite-order automorphism of a smooth rational surface has a fixed point: its holomorphic Lefschetz number on the structure sheaf is $\chi(\mathcal O)=1$, whereas an automorphism without a fixed point has Lefschetz number zero. Choose a point $y\in B_2$ fixed by $g_2$, and put

\[
t=\beta_2(y),\qquad F=B_{1,t},\qquad V=F\times\{y\}\subset\widetilde X.
\]

The entire subgroup $\langle g\rangle$ acts freely on $V$: a fixed point on $V$ would be a fixed point of a nonidentity element on $\widetilde X$. In particular, $F$ admits a free cyclic action of order $r$.

A Kodaira fiber with such an action is either a smooth elliptic curve or a reduced multiplicative fiber of type $I_{rk}$ for some $k\ge1$. The additive Kodaira fibers have a fixed point under any finite cyclic action: their component configuration has a preserved component or node, and a preserved rational component has a fixed point. This is also the elementary classification observation in Bouchard–Donagi, Proposition 3.10. Thus no nonreduced fiber enters this argument. See [Bouchard–Donagi, §3.1.1 and Proposition 3.10](https://arxiv.org/abs/0704.3096).

Let

\[
S=\operatorname{Stab}_G(y),
\]

where the stabilizer is taken for the action on $B_2$. It contains $\langle g\rangle$. Different translates of $V$ are disjoint, because they have different second coordinates. Their union is a closed $G$-invariant subscheme, and its quotient is the closed curve

\[
C=V/S\hookrightarrow Y.
\]

The action of $S$ on $V$ is free. Hence $V\to C$ is finite étale of degree $|S|$. If $F$ is smooth, $C$ is a smooth elliptic curve. If $F$ is a nodal cycle, $C$ is again a nodal cycle: a free action has no reflection on the cycle, since a reflection fixes a node or has a fixed point on a preserved rational component. Equivalently, the finite étale quotient preserves nodality, and the induced quotient of the circular component configuration is a circle. In either case $C$ is connected, reduced, has arithmetic genus one, and has trivial dualizing sheaf.

The restriction $M=H|_C$ is very ample. Its degree on every irreducible component is positive. Serre duality and Riemann–Roch therefore give

\[
h^1(C,M)=h^0(C,M^{-1})=0,
\qquad h^0(C,M)=\deg M.
\]

A reduced curve of arithmetic genus one cannot embed into $\mathbb P^1$, so $\deg M\ge3$. Pulling back along $V\to C$ yields

\[
a=\deg(L|_V)=|S|\deg(H|_C)\ge3|S|\ge3r.
\]

Interchanging the two surfaces proves $b\ge3r$. This also explains why passing only to $V/\langle g\rangle$ would be insufficient: that intermediate curve need not embed in $Y$; the full stabilizer quotient does. $\square$

For $G=\{1\}$, the same bounds $a,b\ge3$ follow by restricting $H$ to the two smooth elliptic curves in a general fiber. Taking an element of maximal order and inserting the lemma into (2) proves (1).

## Consequence for a base twist

Adding a divisor pulled back from the base of an abelian-surface fibration can raise the volume while preserving the $c_2$ pairing. It does not change the restriction to any of the curves $C$ used above, since each lies over one base point. Thus a base twist cannot repair the obstruction when the proposed polarization has $c_2\cdot H=12$.

The argument uses very ampleness essentially through $\deg(H|_C)\ge3$. A small positive $c_2$ pairing for an ample line bundle, an invariant divisor class upstairs, or a descended line bundle that is positive on general fibers does not by itself furnish the requested very ample example.

For the unrestricted pairing-twelve class, [fixed-chern.md](fixed-chern.md) gives the degree-independent interval $-70\le e(X)\le178$; uniform Picard and Hodge boundedness remain unresolved. The [sharp threshold $80$](small-chern-extension.md) for simple bidouble-cover hyperplane sections supplies another construction-class restriction. Neither restriction excludes the Heisenberg example.
