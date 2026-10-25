# Top cone obstruction and a common linear annihilator

Date: 2026-10-23. Status: a new full-cone obstruction vanishing theorem, pending separate mathematical review. Supported primitive cubic lifts remove the top degree-nine obstruction, even when the degree-nine first syzygy space is nonzero. In the recorded high-volume finite-base branch, a weight-minus-three primary quadratic zero therefore integrates without a further cubic obstruction.

## Result

Use the Calabi–Yau, birational finite-base and residual general-position setting of [finite-base multiplicity vanishing](finite-base-multiplicity-sextic-vanishing.md). Write

$$
a=h^0(Y,A)-3,\qquad
\beta=\operatorname{length}B>0,\qquad
M=\sum_{p\in B}e(I_p)-\beta.
$$

Suppose the residual reduced section $\Gamma$ has length $d$ and

$$
a\ge M+2,\qquad d\ge2a-1.
\tag{1}
$$

For the full normal section ring $R$, the conclusion is

$$
\boxed{T_R^2(-m)=0\quad\text{for every }m\ge9.}
\tag{2}
$$

The new assertion is the endpoint $m=9$; the earlier [Koszul cutoff](finite-base-cone-high-weight-koszul-cancellation.md) already gives the range $m\ge10$.

In particular, (1) holds when the ample model comes from a smooth strict Calabi–Yau threefold and

$$
1\le\beta\le5,\quad
V=H^3\ge360,\quad
0\le c_2(X)H\le2V+24,
\quad\text{all base points smooth or cDV}.
\tag{3}
$$

In this scope, every nonzero zero of the weight-minus-three primary quadratic obstruction integrates to a canonical Gorenstein Fano fourfold extension. It satisfies $27V\le V_4$, with the already adopted absolute Fano volume bound $V_4$. A weight-minus-one direction now needs a compatible jet only through order eight. The theorem neither supplies a tangent nor proves that its primary quadratic has a nonzero zero.

## The top first-syzygy strand

Let $Q$ be a connected Artin Gorenstein algebra with socle degree five, generated in weights at most three. Assume $a=\dim Q_1\ge2$ and

$$
(\operatorname{ann}_Q Q_1)_1=0.
\tag{4}
$$

Take a minimal weighted polynomial presentation, with generator spaces $U_1,U_2,U_3$. Write

$$
C=Q_3/(Q_1Q_2)\simeq U_3,\qquad \dim C=\beta.
$$

Condition (4) and Gorenstein duality imply

$$
Q_4=Q_1Q_3.
\tag{5}
$$

Indeed, the annihilator of $Q_1Q_3\subset Q_4$ under the perfect pairing $Q_1\otimes Q_4\to Q_5$ consists of those $x\in Q_1$ with $xQ_1=0$ in $Q_2$, since $Q_2\otimes Q_3\to Q_5$ is perfect.

In the Koszul complex on the weighted generators, the degree-nine part of the second term has exactly four summands:

$$
(K_2)_9=
Q_5\otimes(U_1\wedge U_3)
\oplus Q_5\otimes\bigwedge^2U_2
\oplus Q_4\otimes(U_2\wedge U_3)
\oplus Q_3\otimes\bigwedge^2U_3.
\tag{6}
$$

The first two summands are boundaries. For a basis vector $x\in U_1$, choose an independent $\ell\in U_1$ and $b\in Q_4$ such that $\ell b$ is a prescribed socle element and $xb=0$. Perfect duality permits this. Then $\partial(b[\ell]\wedge[x]\wedge[z])$ is that socle element times $[x]\wedge[z]$; the other terms vanish. For the $U_2\wedge U_2$ summand, use $b[\ell]\wedge[y]\wedge[y']$, whose other coefficients have degree six and vanish.

By (5), write each coefficient of the third summand as a sum of products $xb$ with $x\in Q_1$ and $b\in Q_3$. The boundary of $b[x]\wedge[y]\wedge[z]$ eliminates it modulo the already eliminated $Q_5\otimes(U_1\wedge U_3)$ summand. Finally, the boundary of $b[x]\wedge[z]\wedge[w]$, for $b\in Q_2$, removes $Q_1Q_2\otimes\bigwedge^2U_3$ from the last summand, again modulo those socle boundaries.

The remaining coefficients lie in $C$. The only boundaries with nonzero projection to $C\otimes\bigwedge^2C$ come from $1\otimes\bigwedge^3U_3$; all others have decomposable cubic coefficients. Thus

$$
\boxed{
\operatorname{Tor}_2^P(Q,\mathbf C)_9
\simeq
\frac{C\otimes\bigwedge^2C}{\operatorname{im}(\bigwedge^3C)},
\qquad
\dim\operatorname{Tor}_2^P(Q,\mathbf C)_9
=\frac{\beta(\beta^2-1)}3.
}
\tag{7}
$$

The alternating map from $\bigwedge^3C$ is injective in characteristic zero. Formula (7) counts the top minimal first syzygies; it is not yet a computation of cotangent cohomology.

Choose cubic generator lifts $z_1,\ldots,z_\beta$. Since $Q_6=0$, their products $F_{ij}=z_i z_j$ are relations. They represent the minimal sextic space $\operatorname{Sym}^2C$, as in the [sextic relation theorem](square-zero-base-sextic-tangent-generation.md#an-artin-image-rank-lemma). The corresponding degree-nine syzygies

$$
S_{ijk}=z_i[F_{jk}]-z_j[F_{ik}]
\tag{8}
$$

span the quotient of degree-nine first syzygies by polynomial multiples of lower-degree syzygies. This is the usual syzygy representative of the quotient in (7), and also follows directly by the preceding Koszul reduction.

## A common annihilator kills the top cotangent value

Suppose the cubic lifts can be chosen with a common nonzero linear annihilator:

$$
0\ne x\in Q_1,\qquad xz_i=0\text{ in }Q_4
\quad\text{for every }i.
\tag{9}
$$

Write $R_i=xz_i$ for the quartic relations. A bracket $[R_i]$ denotes any degree-four expression for that relation in the chosen free relation module; redundant quartic generators may equivalently be added. Define degree-seven syzygies

$$
U_{x;jk}=x[F_{jk}]-z_k[R_j],
\qquad V_{ij}=z_i[R_j]-z_j[R_i].
$$

In the actual first-syzygy module there is the identity

$$
\boxed{xS_{ijk}=z_iU_{x;jk}-z_jU_{x;ik}+z_kV_{ij}.}
\tag{10}
$$

A degree-minus-nine homomorphism from the first-syzygy module modulo the Koszul syzygies to $Q$ vanishes on every degree-seven syzygy and every lower-degree generator. Its value on $S_{ijk}$ is a scalar. Equation (10) makes that scalar times $x$ zero in $Q_1$, so the scalar is zero. Formula (7) therefore kills all its degree-nine generator values. Since no relation has degree nine or higher, the degree-minus-nine relation-module coboundaries also vanish. The absolute cotangent-cohomology presentation used in the earlier cutoff gives

$$
\boxed{T_Q^2(-9)=0.}
\tag{11}
$$

This is why nonzero degree-nine first syzygies for $\beta\ge2$ do not imply a nonzero top obstruction group. Their constant values are incompatible with the lower syzygies multiplied by the common $x$.

## The actual finite-base reduction supplies the annihilator

Choose three general linear parameters with complete intersection $Z=Z_{\mathrm{base}}\sqcup\Gamma$, and an invertible quadratic parameter $\eta$. Set $Q=R/(s_1,s_2,s_3,\eta)$ and $F_j=\operatorname{im}(R_j\to H^0(Z,jA))$. The established trace description gives

$$
F_3=\ker[\operatorname{Tr}:H^0(Z,3A)\to\mathbf C],
\qquad Q_3=F_3/(\eta F_1),
\qquad C\simeq H^0(B,3A).
$$

Fix one residual point $p\in\Gamma$. Every primitive cubic class has a trace-zero lift supported on $Z_{\mathrm{base}}\sqcup\{p\}$: extend a lift from the base and adjust its value at $p$ to correct the trace. Choose a lift basis in this way. The linear sections restrict to the residual base ideal $J_B=I_{B/Z_{\mathrm{base}}}$, whose length is $M$. Consequently the kernel

$$
K=\ker\!\left[F_1\longrightarrow H^0(J_B(A))\oplus A_p\right]
\tag{12}
$$

has dimension at least $a-M-1\ge1$. Every $x\in K$ kills all the chosen cubic lifts already on $Z$. Choose $x\ne0$. It remains nonzero in $Q_1=F_1$ and proves (9).

The residual general-position condition in (1) gives (4), in fact the stronger assertion that a nonzero linear element has at most one linear annihilator. Thus (11) applies to the actual mixed parameter reduction.

## Inject the top full-ring obstruction

It remains to pass from $Q$ back to the full ring; vanishing for an arbitrary Artin reduction alone would not justify that step. The earlier relation and first-syzygy bounds give a free cotangent-complex model whose homological-degree-one generators have internal weights at most six and whose degree-two generators have internal weights at most nine. For example, use the beginning of a free differential graded algebra resolution: degree-one generators kill the defining equations, and degree-two generators kill their first syzygies modulo the Koszul ones.

In internal weight minus nine, the degree-one term of its dual complex is zero, for coefficients in either $R$ or $Q$. Its degree-two term consists only of constants on generators of internal weight nine. Coefficient reduction $R\to Q$ is injective on this entire term, since $R_0=Q_0=\mathbf C$. It follows directly, including the outgoing differential, that

$$
T_R^2(R)_{-9}\hookrightarrow T_R^2(Q)_{-9}.
\tag{13}
$$

The quotient by the regular parameter sequence has relative cotangent complex

$$
\mathbb L_{Q/R}\simeq
\left(Q(-1)^{\oplus3}\oplus Q(-2)\right)[1].
$$

Its Ext groups in degrees two and three vanish. The cotangent transitivity triangle therefore identifies

$$
T_R^2(Q)\simeq T_Q^2(Q).
\tag{14}
$$

Equations (11), (13) and (14) prove the new endpoint in (2). This argument uses constant top values and the full cotangent complex; it does not assume an unrestricted injection in every weight or iterate an unproved base-change statement.

## Integration consequence

Under (3), Lech gives $M\le55$, and the numerical calculation in the multiplicity note proves (1). The successive intrinsic obstruction for an initial weight-minus-$q$ class lies in $T_R^2(-nq)$ at order $n\ge2$. Equation (2) leaves only $nq\le8$.

| Initial weight | Possible obstruction order |
| --- | --- |
| $q=3$ | $n=2$ |
| $q=2$ | $n=2,3,4$ |
| $q=1$ | $n=2,\ldots,8$ |

Thus a nonzero zero of $\kappa_2:T_R^1(-3)\to T_R^2(-6)$ integrates by the existing [intrinsic extension theorem](nef-big-negative-weight-extension-integration.md). In particular, $\dim T_R^1(-3)>\dim T_R^2(-6)$ guarantees such a zero and yields the stated bounded Fano-extension branch. Neither the dimension inequality nor a nonzero zero is proved here. The new result removes the separate cubic obstruction and shortens the remaining finite jet problem.

## The degree-nine tail of the lower obstruction

There is a compatible extension of the same argument to the lower obstruction groups. Strengthen (1) to

$$
a\ge M+3,\qquad d\ge2a+1.
\tag{15}
$$

These conditions hold in the smooth-or-cDV scope with $V\ge366$. Let $N_R$ be the first-syzygy module modulo the Koszul syzygies for a fixed weighted presentation, and let $(N_R)_{\le8}$ denote its submodule generated in weights at most eight. For $m=6,7,8,9$, an actual homogeneous map satisfies

$$
\boxed{
\theta\in\operatorname{Hom}_R(N_R,R)_{-m},\qquad
\theta((N_R)_{\le8})=0
\quad\Longrightarrow\quad\theta=0.
}
\tag{16}
$$

The $m=9$ case is the preceding theorem at the level of syzygy values. For coefficient reduction in the other cases, use the [regular-parameter syzygy calculation](cubic-cone-tangent-parameter-residue.md#a-constant-detector-for-the-weight-eight-obstruction):

$$
N_Q\simeq N_R\otimes_R Q.
\tag{17}
$$

One way to see (17) is to write $N_R$ as the first homology of the Koszul complex on the defining equations. Adding one parameter $u$ gives the tensor product with its Koszul complex. The first-homology exact sequence has last term the $u$-annihilator of $R$, which is zero by regularity; hence the new first homology is $N_R/uN_R$. Iterating along the regular sequence proves (17). Added relation/parameter and parameter/parameter syzygies are Koszul and contribute no new values.

Thus the reduced map is zero on all syzygies through degree eight. By (7), only the triple-cubic syzygies (8) remain. Equation (10) implies that every reduced degree-nine value is annihilated by every $x\in K$ from (12). The kernel $K$, of dimension at least two under (15), is fixed before the quadratic parameter varies. Every original degree-nine value has the same property: its expression in the top generators differs only by lower syzygies, whose values are zero.

For $m=8$ these values are linear. The residual linear-general-position estimate says that a nonzero element of $Q_1$ has at most one independent linear annihilator. Hence all reduced values vanish. Each actual value then lies in the chosen three-dimensional linear parameter span; varying that span makes the actual value zero. This is the constant-detection corollary in the cited note.

For $m=7$, suppose one actual degree-nine value is a nonzero quadratic $q\in R_2$. Choose the linear parameters generally so that $q$ is nonzero at every residual point, and choose $0\ne x\in K$. Reducing for every general invertible quadratic parameter gives $xq\in\eta F_1$. The [fixed quadratic value lemma](fixed-quadratic-value-parameter-exclusion.md) contradicts this, since the image of the quadratic parameter space on $\Gamma$ has dimension at least $d-a>a$. Therefore every actual quadratic value is zero.

For $m=6$, an actual top value $q\in R_3$ is cubic. Choose its residual restriction everywhere nonzero, and retain the point $p$ used in (12). Then $w=xq$ is zero at $p$ and nonzero somewhere else on $\Gamma$. The syzygy identity gives $w\in\eta F_2$ for every general invertible $\eta$. The [inverse-parameter lemma](cubic-cone-tangent-parameter-residue.md#an-inverse-parameter-lemma) rules out exactly this zero/nonzero pattern. This proves (16).

Consequently the obstruction groups in these weights are detected by their compatible syzygy values through degree eight, modulo the restrictions of relation-module coboundaries. More explicitly, for $m\ge7$ the relation degrees at most six make those coboundaries zero. For $m=6$, if the lower values of a representative agree with a relation-module coboundary, subtract it; (16) then kills the whole representative. No surjectivity onto arbitrary lower value tuples is asserted.

This removes an independent top-syzygy tail from the quadratic target $T_R^2(-6)$ as well as from the higher weights. It does not bound the remaining lower value spaces, prove that the primary obstruction vanishes, or establish the required dimension inequality.

## Lower-weight continuation

Under (15), the [degree-eight](finite-base-degree-eight-obstruction-vanishing.md) and [degree-seven](finite-base-degree-seven-obstruction-vanishing.md) annihilator theorems strengthen (2) to $T_R^2(-m)=0$ for every $m\ge7$. In the smooth-or-cDV branch with $V\ge366$, all tangent weights $m\ge4$ vanish as well. Weight one now needs a compatible jet only through order six; weight two retains orders two and three; weight three retains only its primary quadratic.

The [Cartier cyclotomic restriction](cartier-cone-cyclotomic-constant-obstruction.md) puts every cubic primary zero in the kernel of the cubic constant map. The [quartic tangent detector](cubic-weight-quartic-detection.md) identifies that kernel by compatible quartic linear values modulo cubic translations. For such a tangent, [the primary calculation](cubic-primary-obstruction-constant-vanishing.md) makes every degree-six constant obstruction value zero. The remaining obstruction is its compatible degree-seven linear residue modulo sextic relation coboundaries. None of these follow-ups proves that residue zero.
