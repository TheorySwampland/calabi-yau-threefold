# Hodge comparison with the final quartic quotient

Date: 2026-10-28. Starting state: `54d1800`. Status: new controlled comparison from the final quotient field back to the original source, with complete proof below, pending separate mathematical review. The actual nodal model and quotient construction are the frozen inputs from [nodal-quotient-production.md](nodal-quotient-production.md). No old proof is re-audited, and no common Wilson/group endpoint is asserted to exist automatically.

## Result

Retain an actual projective nodal Cartier-$K=0$ model $W$ with a projective smooth small crepant resolution $X^+\to W$, where $X^+$ is flop-equivalent to the original smooth strict Calabi–Yau threefold $X$.

Let $G$ be a regular faithful volume-preserving group of order four, hence $C_4$ or $V_4$. Choose a normal subgroup $J\simeq C_2$ fixing every node and acting antipodally on its four-dimensional tangent space. Smooth fixed curves of $J$ are allowed. The frozen construction gives

$$
Y=\operatorname{Bl}_{\operatorname{Sing}(W)\,\sqcup\,\operatorname{Fix}(J)\cap W_{\rm reg}}W,
\qquad U=Y/J,
$$

with $U$ smooth strict Calabi–Yau and a regular volume-preserving residual involution $K=G/J$. Resolve its quotient by blowing up its fixed curves and then taking the quotient. Denote the resulting smooth strict projective Calabi–Yau model of $\mathbf C(W)^G$ by $Z$. It is projective and crepant over $W/G$, and has the same Hodge numbers as the McKay model in the frozen construction.

Write

$$
s(V)=h^{1,1}(V)+h^{2,1}(V),\qquad
r=\rho_{\rm Cartier}(W),\qquad
r_G=\dim\operatorname{Pic}(W)_{\mathbf Q}^{G}.
$$

**Theorem.** The final quotient controls the original source:

$$
\boxed{s(X)\le4s(Z)+2(r-r_G)\le4s(Z)+2(r-1).}
\tag{1}
$$

The correction is exactly the Cartier-rank correction from the preceding intermediate comparison. It is not replaced by $\rho(X)$, the number of nodes, or a class-group defect. In particular, if the **same actual endpoint** satisfies $r\le13$, then

$$
\boxed{s(X)\le4s(Z)+24.}
\tag{2}
$$

This closes the intermediate-$U$ Hodge-transfer gap for these order-four groups. Neither full-group regularity on $X^+$ nor an equivariant choice of its small resolution is assumed.

With

$$
b_0=\dim\left(\operatorname{Pic}(W)_{\mathbf Q}^{J}\right)^{-K},
$$

there are also separate bounds

$$
\boxed{
h^{1,1}(U)\le b_0+3h^{1,1}(Z),\qquad
h^{2,1}(U)\le b_0+h^{1,1}(Z)+2h^{2,1}(Z).
}
\tag{3}
$$

The argument does not produce the group action on every residual field, or extend (1) to an arbitrary larger residual group.

## The two equivariant divisor-class sequences

Let $n$ be the number of nodes, let $c$ be the number of smooth fixed-curve components of $J$ on $W_{\rm reg}$, and put

$$
k_1=n+c,\qquad
\gamma_1=\text{the sum of their genera},\qquad
\mathcal P=\operatorname{Pic}(W)_{\mathbf Q}.
$$

The exceptional prime divisors of $b:Y\to W$ span a permutation representation $\mathcal E\simeq\mathbf Q^{k_1}$. Pushforward and localization give $G$-equivariant exact sequences

$$
\begin{aligned}
0&\longrightarrow\mathcal E
\longrightarrow\operatorname{Pic}(Y)_{\mathbf Q}
\longrightarrow\operatorname{Cl}(W)_{\mathbf Q}
\longrightarrow0,\\
0&\longrightarrow\mathcal P
\longrightarrow\operatorname{Cl}(W)_{\mathbf Q}
\longrightarrow\mathcal L
\longrightarrow0,
\qquad
\mathcal L\subseteq
\bigoplus_{p\in\operatorname{Sing}(W)}
\operatorname{Cl}(\widehat{\mathcal O}_{W,p})_{\mathbf Q}.
\end{aligned}
\tag{4}
$$

For the first sequence, every Weil divisor has a Cartier strict transform on smooth $Y$. A divisor with principal pushforward differs from that principal divisor by an exceptional combination. Those exceptional classes are independent: a principal divisor supported on them would push to the zero divisor on normal projective $W$, forcing its rational function to be constant.

For the second sequence, vanishing of the rational completed local classes makes a common multiple Cartier at every node by faithfully flat descent. Away from the nodes $W$ is smooth, so the kernel is exactly the Cartier subgroup. These arguments concern the actual projective models, not formal local divisor choices alone.

The subgroup $J$ acts trivially on $\mathcal E$ and on every local node class group. The first assertion follows from its pointwise fixed exceptional divisors. The second is the antipodal-node calculation in the frozen construction. Taking $J$-invariants in (4) is therefore exact. Rational finite-quotient pullback gives

$$
\operatorname{Pic}(U)_{\mathbf Q}
\simeq\operatorname{Pic}(Y)_{\mathbf Q}^{J}
\tag{5}
$$

as $K$-representations. Strictness and birational invariance give $H^{2,0}(Y)=H^1(Y,\mathcal O_Y)=0$, so these divisor representations compute the required degree-two Hodge spaces.

Set

$$
b_1=\dim\mathcal P^{-J},\qquad
b_2=\dim H^{1,1}(U)^{-K}.
$$

Equations (4)–(5) give the exact dimension identity

$$
b_2=b_0+\dim\mathcal E^{-K}+\dim\mathcal L^{-K}.
\tag{6}
$$

## Pairing the node and exceptional contributions

Each local node class group has rank one. The residual involution permutes these groups, with a sign recording whether it interchanges the two rulings at a fixed node. Its square is the identity because the square of a lift belongs to $J$, which acts trivially on the local class groups.

For an orbit of two nodes, the two exceptional divisor classes contribute one anti-invariant direction. The signed permutation action on the two local class groups contributes exactly one further anti-invariant direction. Their combined contribution is two, the number of nodes in that orbit.

At a fixed node, the exceptional divisor class is invariant, while the local class group contributes at most one anti-invariant direction. Since $\mathcal L$ is a subrepresentation of the full local module, its contribution is no larger. The $c$ curve-exceptional classes form an ordinary permutation representation, whose anti-invariant dimension is at most $\lfloor c/2\rfloor$. Thus

$$
\boxed{b_2\le b_0+n+\lfloor c/2\rfloor\le b_0+k_1.}
\tag{7}
$$

This estimate uses the two sequences together. Bounding the exceptional and local-class terms independently by their total ranks would lose the needed constant.

There is a second useful inequality. The $k_1$ images in $U$ of the first exceptional primes are independent divisor classes: their pullbacks to $Y$ are twice the corresponding independent exceptional classes. The residual involution permutes these images. Their invariant span therefore has dimension at least $k_1/2$. If

$$
a_2=\dim H^{1,1}(U)^K,
$$

then

$$
\boxed{k_1\le2a_2.}
\tag{8}
$$

Both (7) and (8) are proved on the common blowup and its actual smooth quotient. No regular full-$G$ action on $X^+$ is inserted.

## The two involution Hodge identities

Let $k_2$ be the number of fixed curves of $K$ on smooth $U$, and let $\gamma_2$ be their total genus. Put

$$
A=h^{1,1}(Z),\qquad P_2=h^{2,1}(Z).
$$

A volume-preserving involution of a smooth threefold has smooth fixed curves and no isolated smooth fixed points. Blowing up those curves and taking the quotient is the same discrepancy/inertia cancellation used in the frozen construction, now with no nodes. The equivariant blowup and finite-quotient Hodge identities consequently give

$$
\begin{aligned}
a_2&=A-k_2,\\
h^{1,1}(U)&=A-k_2+b_2,\\
h^{2,1}(U)&=b_2+2P_2-A+2k_2-3\gamma_2.
\end{aligned}
\tag{9}
$$

The last equality follows equivalently from the Euler identity

$$
e(U)=2e(Z)-6k_2+6\gamma_2.
$$

Combining (7), (8), and (9) proves the individual bounds (3). Explicitly,

$$
\begin{aligned}
h^{1,1}(U)
&\le b_0+3A-3k_2\le b_0+3A,\\
h^{2,1}(U)
&\le b_0+A+2P_2-3\gamma_2\le b_0+A+2P_2.
\end{aligned}
$$

For the original source, retain the exact first-stage formula from [nodal-quotient-production.md](nodal-quotient-production.md#exact-hodge-and-euler-comparison):

$$
s(X)=2b_1+2h^{2,1}(U)+k_1-3\gamma_1.
\tag{10}
$$

Substitute (9), then (7), and only then use (8). This yields

$$
\begin{aligned}
s(X)
&\le2(b_1+b_0)+3k_1+4P_2-2A+4k_2
-6\gamma_2-3\gamma_1\\
&\le4(A+P_2)+2(b_1+b_0)
-2k_2-6\gamma_2-3\gamma_1\\
&\le4s(Z)+2(b_1+b_0).
\end{aligned}
\tag{11}
$$

Finally, rational representation theory decomposes the original Cartier space as

$$
\mathcal P
=\mathcal P^{-J}
\oplus(\mathcal P^J)^{-K}
\oplus\mathcal P^G.
$$

Hence $b_1+b_0=r-r_G$. An averaged ample Cartier class on $W$ is a nonzero invariant class, so $r_G\ge1$. This proves (1) with the exact correction and then (2).

## An actual finite-field application

Suppose [proper-noether-field.md](proper-noether-field.md) supplies an actual field $K\subset F=\mathbf C(X)$ for which $F/K$ is Galois of degree four, with group $C_4$ or $V_4$, and $X$ is the stated smooth Picard-one source. The field is already produced under that note's stated frame-symmetry condition; its occurrence is not inferred from degree alone.

Its regular polarized action preserves the source volume form. Take $W=X$, with no nodes and $r=1$. The construction and comparison above apply without a Wilson contraction. For the actual Cartier polarization of volume $V$, the existing finite descent and crepant rounding give a smooth strict quotient field $Z$ with

$$
\boxed{\mu_{\rm mov}(Z)\le\lfloor V/4\rfloor,
\qquad s(X)\le4s(Z).}
\tag{12}
$$

Thus a produced quartic symmetry gives both an integral-volume decrease and a controlled reverse Hodge comparison. The corresponding statement for a supplied nodal endpoint keeps the correction in (1). Repeated descent still requires production of each next field and control of the terminal class; (12) alone is not an unrestricted induction proof.

## Alignment with the Wilson endpoint

The [Heath–Brown–Wilson application](picard-theorem-bridge.md) produces an actual canonical endpoint with Cartier Picard rank at most thirteen. It does not state that this is the same $W$ carrying the nodal group action above. The conditional use of that number in (2) requires such a common endpoint.

One tempting averaging operation does not supply it. If a semiample nef Cartier divisor $D$ defines a contraction on a regular $G$-model, its averaged divisor is semiample and invariant, but its contracted curve classes satisfy

$$
\left(\sum_{g\in G}g^*D\right)\cdot C=0
\quad\Longleftrightarrow\quad
(g^*D)\cdot C=0\text{ for every }g.
\tag{13}
$$

All summands are nonnegative. Thus the averaged contraction uses the intersection of the orbit's null faces; it need not contract the orbit of a chosen Wilson ray and can lose the rank decrease entirely.

The Wilson theorem also permits divisorial contractions and more general canonical or cDV singularities. The nodal and antipodal hypotheses of the present construction are not preserved by that statement. Moreover, as recorded in [the polarization comparison](picard-theorem-bridge.md#the-selected-polarization), the original ample Cartier polarization cannot remain a pullback through a nontrivial further contraction. An actual compatible polarization is required if one also uses the volume decrease; the Hodge inequality (1) itself does not need that polarization.

No common Wilson/symmetry endpoint is produced here. The new completed step is the final-quotient comparison (1)–(3), and its application (12) when the finite field already supplies a suitable action. Producing the required action and common nodal endpoint in the remaining general class, or treating larger residual groups, remains open.
