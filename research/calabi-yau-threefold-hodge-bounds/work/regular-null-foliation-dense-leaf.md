# Dense leaf of the remaining regular foliation

Batch-thirty-five closure: [the Atiyah-square obstruction](regular-foliation-atiyah-square-obstruction.md) excludes this regular occupied branch on the smooth zero-radical endpoint. The conditional geometric deductions below remain valid; the new contradiction uses scalar acyclicity and the conormal determinant, without additional leaf or holonomy hypotheses.

Date: 2026-10-16. Status: new exploration deduction, pending separate independent review. The accepted smooth-endpoint reduction is an input. The new result excludes every proper positive-dimensional algebraic invariant subvariety, rather than proving an abundance theorem.

## Setting and result

Let $Y$ be the smooth endpoint with zero Hessian radical from [elliptic zero-twist torsion](elliptic-zero-twist-torsion.md). Suppose its remaining occupied form pattern is $(n_1,n_2)=(0,1)$. The unique twisted vector field defines a regular rank-one foliation

$$
\mathcal F\lhook\joinrel\longrightarrow T_Y,
\qquad \mathcal F\simeq\mathcal O_Y(-B),
\qquad K_{\mathcal F}=B.
\tag{1}
$$

In particular, the quotient $T_Y/\mathcal F$ is locally free. The established endpoint properties needed here are:

* $Y$ is smooth projective with $K_Y\simeq\mathcal O_Y$ and $H^0(Y,\Omega_Y^1)=0$.
* $D$ is nef, $\nu(D)=2$, and $D^2S>0$ for every prime divisor $S\subset Y$.
* There are positive integers $a,b$ with $aB\sim bD$. This is linear equivalence, obtained from the accepted numerical proportionality and numerical injectivity of the Picard group.
* Every integral $D$-null curve is smooth elliptic. On such a curve $C$, $\mathcal O_C(D)$ is nontorsion, and $N_{C/Y}$ is semistable of degree zero with trivial determinant.

The curve statements are the accepted [elliptic separation](elliptic-null-curve-separation.md) and [actual null-curve restrictions](actual-null-curve-constraints.md).

Then:

$$
\boxed{\text{Every leaf of }\mathcal F\text{ is Zariski dense in }Y.}
\tag{2}
$$

More precisely, there is no invariant prime divisor, no algebraic invariant curve, and no compact leaf. For every actual $D$-null curve $C$, the foliation is everywhere transverse to $C$, and

$$
\boxed{
N_{C/Y}\simeq\mathcal O_C(-B)\oplus\mathcal O_C(B),
\qquad \mathcal O_C(B)\text{ is nontorsion}.
}
\tag{3}
$$

These conclusions use the endpoint conditions, not a general assertion that a nef regular foliation is abundant or algebraically integrable.

## The volume form gives a partial connection

Fix a nowhere-vanishing holomorphic volume form $\Omega$ on $Y$. For a local section $v$ of the line bundle $\mathcal F$, define $\operatorname{div}_{\Omega}(v)$ by

$$
\mathcal L_v\Omega=\operatorname{div}_{\Omega}(v)\Omega.
$$

It satisfies

$$
\operatorname{div}_{\Omega}(fv)
=v(f)+f\operatorname{div}_{\Omega}(v).
\tag{4}
$$

Consequently

$$
\nabla_u v=\operatorname{div}_{\Omega}(v)\,u,
\qquad u,v\in\mathcal F,
\tag{5}
$$

defines a holomorphic connection on $\mathcal F$ in directions tangent to $\mathcal F$. It is $\mathcal O_Y$-linear in $u$, and (4) is its Leibniz identity in $v$. This is a partial connection, whose values lie in $\mathcal F^*\otimes\mathcal F\simeq\mathcal O_Y$; it is not a connection in all tangent directions. Its curvature along the foliation is zero because $\bigwedge^2\mathcal F^*=0$.

Equivalently, it gives a holomorphic affine structure along the leaves. This construction is the volume-form version of [Deroin–Guillot, *Foliated affine and projective structures*, Lemma 2.9 and Corollary 2.10 in the preprint](https://arxiv.org/pdf/2104.04878#page=9). The proof below only needs the explicit partial connection (5).

## A surface connection forces a zero square

Let $T$ be a smooth projective surface with a regular rank-one foliation $\mathcal G\subset T_T$. Suppose a line bundle $A$ on $T$ has a holomorphic partial connection along $\mathcal G$. Write

$$
0\longrightarrow N_{\mathcal G}^*
\longrightarrow\Omega_T^1
\longrightarrow\mathcal G^*
\longrightarrow0.
\tag{6}
$$

The image of the Atiyah class $c_1(A)\in H^1(T,\Omega_T^1)$ in $H^1(T,\mathcal G^*)$ is the obstruction to that partial connection, so it vanishes. This can also be checked with line-bundle frames: the cocycle $d\log g_{ij}$ becomes a coboundary after evaluation on $\mathcal G$, using the local connection coefficients. Exactness in cohomology therefore lifts $c_1(A)$ to $H^1(T,N_{\mathcal G}^*)$.

Since $N_{\mathcal G}^*$ is a line subbundle of $\Omega_T^1$, the sheaf map

$$
N_{\mathcal G}^*\otimes N_{\mathcal G}^*
\longrightarrow\Omega_T^2,
\qquad \alpha\otimes\beta\longmapsto\alpha\wedge\beta
$$

is zero. Applying cup product and this exterior-product map gives

$$
c_1(A)^2=0\quad\text{in }H^2(T,\Omega_T^2).
\tag{7}
$$

In particular $A^2=0$ numerically. Applied to $A=\mathcal G$, this is the regular-surface affine obstruction. The elementary argument proves exactly the vanishing needed here, without applying a threefold abundance result or a singular-foliation index formula.

## An invariant divisor has a smooth normalization

Suppose a prime divisor $S\subset Y$ is invariant by $\mathcal F$. Its normalization

$$
\nu:T\longrightarrow S\lhook\joinrel\longrightarrow Y
$$

is a smooth projective surface, and the induced foliation $\mathcal G$ on $T$ is regular with

$$
\mathcal G\simeq\nu^*\mathcal F.
\tag{8}
$$

Here regularity of the ambient foliation is essential. To prove these assertions even when $S$ is singular or not normal, take a flow box with coordinates $(t,x,y)$ in which $\mathcal F$ is generated by $\partial_t$. Write a reduced local equation of $S$ as $f=0$. Invariance at the generic point of each branch gives

$$
\partial_t f=h f
$$

for a holomorphic $h$: divisibility holds along each reduced hypersurface branch in the smooth local ring. Solving $\partial_t u=hu$ with $u$ a unit replaces $f$ by $u^{-1}f$, independent of $t$. Thus locally

$$
S=\Delta_t\times\{g(x,y)=0\}.
\tag{9}
$$

The normalization of a reduced plane curve is smooth, branch by branch. The normalization of (9) is its product with $\Delta_t$, hence is smooth. The lifted vector field $\partial_t$ remains nonzero, even at a point where the normalization map in the transverse curve direction has zero derivative. This proves (8) and regularity of $\mathcal G$. Algebraic normalization is finite and projective here, and its analytification is the normalization just described.

The partial connection (5) pulls back to $\mathcal G$. Locally this is immediate from (8): if a frame $v$ of $\mathcal F$ has connection coefficient $\operatorname{div}_{\Omega}(v)$, its lifted frame has the pulled-back holomorphic coefficient. The Leibniz identity is preserved because the lifted vector field is $\nu$-related to $v$. No volume form on $T$ is being assumed.

Apply (7) to $A=\mathcal G$. By (1), (8), and the projection formula,

$$
0=c_1(\mathcal G)^2
=(\nu^*B)^2
=B^2S
=\frac{b^2}{a^2}D^2S>0.
\tag{10}
$$

This contradiction excludes every invariant prime divisor.

## There is no compact leaf

If a leaf $C$ is compact, its inclusion is an embedding: an injective immersion from a compact manifold into a Hausdorff manifold is proper and is an embedding. It is a projective curve by Chow's theorem, and

$$
\mathcal F|_C\simeq T_C,
\qquad \mathcal O_C(B)\simeq K_C.
\tag{11}
$$

The partial connection becomes an ordinary holomorphic connection on $T_C$, since its directions now fill $T_C$. A line bundle on a compact curve admitting such a connection has degree zero. For example, a meromorphic section expresses the connection as a meromorphic differential whose residues are the section's orders; the residue theorem makes their sum zero. Thus $2-2g(C)=0$, and $C$ is elliptic.

It follows from (11) that $\mathcal O_C(B)\simeq\mathcal O_C$ and $D\cdot C=0$. But $aB\sim bD$ then makes $\mathcal O_C(D)$ torsion, contrary to the accepted restriction theorem. Therefore no compact leaf exists.

An invariant reduced algebraic curve is automatically a compact leaf. Indeed, in a flow box it is locally a product of the leaf disc with a zero-dimensional transverse set, so each local irreducible component is a smooth plaque. An irreducible invariant curve has no singular crossing: two distinct plaques through one point would be the same plaque. It is therefore smooth and is a union of open plaques of its one-dimensional tangent foliation, hence is a leaf. This also excludes every algebraic invariant curve.

## Every leaf is Zariski dense

The Zariski closure $Z$ of a leaf is invariant by the foliation. One direct verification is to take a regular function vanishing on $Z$ in a local algebraic frame domain for $\mathcal F$. Its derivative in the leaf direction vanishes on the leaf and hence on its Zariski closure. Thus the local reduced ideal of $Z$ is preserved by the derivation. The closure of a connected leaf is irreducible: a proper finite union of closed analytic subsets cannot cover the Riemann surface leaf unless one of them contains the leaf.

A leaf is not a point. If its closure were proper in the threefold, its dimension would be one or two, giving an invariant algebraic curve or prime divisor. Both have just been excluded. Hence $Z=Y$, proving (2).

The statement concerns every leaf, including a leaf passing through one of the exceptional actual null curves. It asserts Zariski density, not density in the classical topology and not completeness of the affine developing map.

## Exact normal character of a null curve

Let $C$ be any actual $D$-null curve, and set $P=\mathcal O_C(B)$. The linear relation $aB\sim bD$ and nontorsion of $\mathcal O_C(D)$ make $P$ nontorsion. Restrict (1) and project to the normal bundle:

$$
P^{-1}=\mathcal F|_C
\longrightarrow T_Y|_C
\longrightarrow N_{C/Y}.
\tag{12}
$$

This composite cannot be identically zero. Otherwise the first map would factor through $T_C\simeq\mathcal O_C$, whereas

$$
\operatorname{Hom}(P^{-1},\mathcal O_C)=H^0(C,P)=0.
$$

A nonzero map from the degree-zero line bundle $P^{-1}$ to the semistable degree-zero bundle $N_{C/Y}$ has no zero. Indeed, the saturation of its image would have strictly positive degree if a zero occurred, contradicting semistability. Thus (12) is a line subbundle, so $C$ is everywhere transverse to $\mathcal F$.

Adjunction gives $\det N_{C/Y}\simeq K_C\simeq\mathcal O_C$, and hence

$$
0\longrightarrow P^{-1}\longrightarrow N_{C/Y}
\longrightarrow P\longrightarrow0.
\tag{13}
$$

The extension group is

$$
\operatorname{Ext}^1(P,P^{-1})=H^1(C,P^{-2})=0,
$$

because $P$ is nontorsion. This proves (3). Also $H^1(C,P)=H^1(C,P^{-1})=0$, so the tangent restriction sequence splits and gives

$$
T_Y|_C\simeq\mathcal O_C\oplus P^{-1}\oplus P.
\tag{14}
$$

The image of $\mathcal F|_C$ is precisely the $P^{-1}$ summand: its possible components in the other two summands vanish because $H^0(C,P)=H^0(C,P^2)=0$. Thus the foliation identifies a specific nontorsion normal character, rather than merely constraining the degree of the normal bundle.

## Rational integration obstruction

There is no nonconstant rational first integral: its general level divisor would be invariant, or equivalently it would be constant on a Zariski-dense leaf.

There is also no nonzero closed rational one-form $\eta$ annihilating $\mathcal F$. If $v$ is a local generator, Cartan's identity gives

$$
\mathcal L_v\eta=\iota_vd\eta+d(\iota_v\eta)=0.
\tag{15}
$$

The local flow therefore preserves the polar divisor of $\eta$. Every polar prime would be invariant, which is impossible. A rational differential without a polar divisor on a smooth variety is holomorphic, and $H^0(Y,\Omega_Y^1)=0$ then gives $\eta=0$.

Finally, no nonzero rational section of any nonzero tensor power of $\mathcal F$ can be parallel for the induced partial connection. In a local frame, its parallel equation has the form $v(f)+hf=0$ with $h$ holomorphic. At the generic point of a zero or pole of $f$, the nonzero valuation forces $v$ to preserve that divisor. Thus its divisor would consist of invariant primes and must be empty. The section would trivialize that tensor power, contrary to the nonzero class of $B$.

These obstructions distinguish a leafwise affine connection from a global flat connection. Simple connectedness of $Y$ does not turn (5) into parallel transport in arbitrary directions.

## Scope

The remaining smooth, zero-radical occupied branch is now a regular rank-one foliation with every leaf Zariski dense, no compact leaf, no invariant divisor, and the exact transverse splitting (3) along every actual null curve. An algebraic-integrability theorem applicable to this branch would therefore exclude it, rather than merely provide a possible fibration model.

The note does not establish such a theorem. It does not turn nefness of $K_{\mathcal F}$ with numerical dimension two into nonvanishing, force analytic density or parabolicity of the leaves, extend the zero-twist theorem across ADE ambient curves, or eliminate the form-free endpoint. No absolute Picard-rank or Hodge-number bound follows from the new structure alone.
