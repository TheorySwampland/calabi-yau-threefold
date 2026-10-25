# The remaining cubic tangent residue

Date: 2026-10-23. Status: a new full-section-ring tail-vanishing lemma and a precise remaining detection problem, pending separate mathematical review. Vanishing of cubic constants has not been shown to make a weight-minus-three tangent an ambient derivative. The parameter argument does show that quartic linear and quintic quadratic values determine such a tangent modulo cubic-generator translations: there is no further independent sextic cubic residue.

## Setting and result

Use the Calabi–Yau, birational finite-base, exact cubic quotient, and residual linear general position setting of [finite-base multiplicity vanishing](finite-base-multiplicity-sextic-vanishing.md). Write

$$
R=P/I,\qquad P=\mathbf C[x_i,y_j,z_k],
\qquad \deg x_i=1,\quad\deg y_j=2,\quad\deg z_k=3,
$$

for a minimal polynomial presentation, and put

$$
a=h^0(Y,A)-3,\qquad
M=\operatorname{length}Z_{\mathrm{base}}-\operatorname{length}B,
\qquad d=\operatorname{length}\Gamma.
$$

Assume

$$
a\ge M+2,\qquad d\ge2a-1.
\tag{1}
$$

The established presentation has equations of weight at most six, and its minimal sextic space is canonically \(\operatorname{Sym}^2 C\), where \(C=H^0(B,3A)\) is the primitive cubic space. Under (1), an actual conormal homomorphism satisfies

$$
\boxed{
\varphi\in\operatorname{Hom}_R(I/I^2,R)_{-3},
\quad \varphi(I_{\le5})=0
\quad\Longrightarrow\quad \varphi=0.
}
\tag{2}
$$

This statement concerns a map on the full section ring. It does not lift a tangent from an Artin quotient.

Only constant translations of the cubic variables occur as ambient derivations in weight minus three:

$$
\operatorname{Der}_{\mathbf C}(P,R)_{-3}
=\bigoplus_k\mathbf C\,\partial_{z_k}.
\tag{3}
$$

Minimal cubic equations do not contain a linear \(z_k\)-term, so these translations have zero cubic constant values. Consequently the cubic constant map \(c_3\) is well defined on \(T_R^1(-3)\). Fix minimal equation lifts, and let \(E_j=(I/P_+I)_j\). Restriction to the equations of weights four and five gives an injection

$$
\boxed{
\ker c_3\hookrightarrow
\frac{
\operatorname{Hom}_{\mathbf C}(E_4,R_1)
\oplus\operatorname{Hom}_{\mathbf C}(E_5,R_2)}
{\{((D F)_{F\in E_4},(D F)_{F\in E_5}):
D\in\bigoplus_k\mathbf C\,\partial_{z_k}\}}.
}
\tag{4}
$$

Only tuples compatible with all actual syzygies occur in this injection. No surjectivity is asserted. Formula (4) is invariant under changing the fixed presentation by the corresponding change of coordinates. The remaining issue is whether the compatible tuples in (4) all lie in its displayed derivative subspace.

## An inverse-parameter lemma

Fix three general linear parameters. On their finite intersection \(Z=Z_{\mathrm{base}}\sqcup\Gamma\), let

$$
F_i=\operatorname{im}\bigl(R_i\longrightarrow H^0(Z,iA)\bigr).
$$

The complete-intersection trace pairing gives \(F_2=F_1^\perp\), with \(F_1\subset H^0(Z,A)\) and \(F_2\subset H^0(Z,2A)\). Restriction identifies \(F_1\) with an \(a\)-dimensional linear evaluation space on \(\Gamma\).

Let \(w\in H^0(Z,4A)\) be fixed. Suppose

$$
w/\eta\in F_2
\quad\text{for every general }\eta\in F_2
\text{ which is invertible on }Z.
\tag{5}
$$

At one such \(\eta\), differentiate (5) in an arbitrary direction \(h\in F_2\). This gives \(wh/\eta^2\in F_2\). Hence multiplication by the regular function \(f=w/\eta^2\) preserves \(F_2\), and trace duality shows that it also preserves \(F_1\):

$$
fF_2\subset F_2,\qquad fF_1\subset F_1.
\tag{6}
$$

The induced endomorphism of \(F_1\) has every residual evaluation vector as an eigenvector, with eigenvalue \(f(p)\). Linear general position and \(d\ge a+1\) force this endomorphism to be scalar: choose \(a\) evaluation vectors as a basis and an additional one with all coordinates nonzero. Thus \(f|_\Gamma\) is constant.

In particular, (5) is impossible when \(w|_\Gamma\) has both a zero and a nonzero value. This argument varies a fixed section \(w\); it makes no rank assertion about arbitrary elements of a single Artin reduction.

## Eliminate the sextic cubic tail

Suppose \(\varphi\) satisfies the premise of (2), and suppose one of its sextic values is a nonzero \(q\in R_3\). Choose the general linear parameters so that \(q\) is nonzero at every residual point. This is possible because the degree-one map is birational and a general complementary linear section avoids the image of the proper divisor of \(q\).

Fix \(p\in\Gamma\). The trace-zero cubic sections supported on \(Z_{\mathrm{base}}\cup\{p\}\) surject onto \(C\): extend the desired base data and correct its trace by the value at \(p\). Choose primitive cubic lifts in this space, independently of the quadratic parameter. Also choose

$$
0\ne x\in
\ker\!\left[
F_1\longrightarrow H^0(Z_{\mathrm{base}},J_B(A))\oplus A_p
\right].
\tag{7}
$$

Such an \(x\) exists because the kernel has dimension at least \(a-M-1\ge1\). It vanishes at \(p\), and \(xz=0\) already on \(Z\) for every chosen cubic lift \(z\).

For every general invertible quadratic parameter \(\eta\), form \(Q=R/(s_1,s_2,s_3,\eta)\). The actual map \(\varphi\) induces a conormal map on this flat parameter quotient. Parameter equations have zero values by degree, and every relation of weight at most five has zero value. In \(Q\), the identities

$$
x\,\varphi(zz')=\varphi\bigl(z'(xz)\bigr)=0
\tag{8}
$$

therefore annihilate all induced sextic values. Here \(zz'\) is a relation because it lies above the degree-five socle. The canonical sextic identification and the vanishing of all lower relation values identify these values with the reductions of the actual sextic values. In particular,

$$
xq\in\eta F_2
\quad\text{for every general invertible }\eta\in F_2.
\tag{9}
$$

The section \(w=xq\) is fixed before \(\eta\) varies. Its residual restriction vanishes at \(p\), but is not identically zero: \(F_1\) restricts injectively to \(\Gamma\), \(x\ne0\), and \(q|_\Gamma\) is everywhere nonzero. The inverse-parameter lemma contradicts (9). Hence every sextic value vanishes. All equations have weight at most six, proving (2); subtracting a derivative which matches the quartic and quintic values proves (4).

## Why the quartic step does not repeat the preceding argument

Let the cubic constants of a weight-minus-three map vanish, and pass to a mixed Artin quotient \(Q\). For a primitive cubic lift \(z\) and a subspace \(K\subset(\operatorname{ann}_Q z)_1\), put

$$
A_z:K\longrightarrow Q_1,\qquad A_z(x)=\varphi(xz).
$$

Unlike the weight-minus-four argument, these quartic values are linear sections and need not vanish. Actual Koszul syzygies give

$$
xA_z(y)-yA_z(x)=0\text{ in }Q_2,
\qquad x,y\in K.
\tag{10}
$$

Write \(V=F_1\). When \(\dim K\ge3\), equation (10) removes its possible \(\mathbf C\eta\)-term before quotienting. Indeed, its coefficient is a fixed alternating form \(c\in\bigwedge^2 K^*\). At each residual point, if \(u_p\) is evaluation on \(K\) and \(v_p\) is evaluation after \(A_z\), then \(u_p\wedge v_p=\eta(p)c\). A nonzero \(c\) would force every \(u_p\) into a fixed two-dimensional space, contradicting that the residual evaluations span \(K^*\).

Thus, away from common zeros of \(K\), there are scalars \(\lambda_p\) with

$$
A_z(x)(p)=\lambda_p x(p)\quad(x\in K).
\tag{11}
$$

At common zeros of \(K\), equation (10) imposes no condition on \(A_z(x)(p)\). Even when there are no common zeros, (11) is a rectangular multiplier \(K\to V\), not an endomorphism of \(V\). Linear general position does not force it to be scalar.

For an explicit limitation of that inference, take \(a\ge4\), distinct numbers \(t_1,\ldots,t_d\), and \(\alpha\notin\{t_i\}\). Let \(V\) be the evaluations of polynomials of degree at most \(a-1\), and let \(K\) be the evaluations of \((t-\alpha)g(t)\) with \(\deg g\le a-2\). The evaluation points lie in linear general position on a rational normal curve. The map

$$
A\bigl((t-\alpha)g\bigr)=g
\tag{12}
$$

satisfies every commutator in (10), but has the nonconstant multiplier \(\lambda_i=(t_i-\alpha)^{-1}\). This is a counterexample only to the proposed linear-algebra inference; it is not a Calabi–Yau example or an actual section-ring tangent.

The missing global step is to force the quartic multipliers to be the constants supplied by cubic translations, while also controlling their common-zero values and the compatible quintic quadratic values. Normality of \(R\) alone cannot be applied to equalities obtained only after the linear parameter quotient. If those two sets of values match a single ambient derivative, (2) removes the sextic tail automatically.

The conditions (1) hold in the previously established smooth-or-cDV finite-base range \(\operatorname{length}B\le5\), \(V\ge360\), and \(0\le c_2(X)H\le2V+24\). The note does not establish injectivity of \(c_3\), produce a nonzero cubic-weight tangent, or solve its obstruction equation.

## A constant detector for the weight-eight obstruction

Strengthen (1) to \(a\ge M+3\), retaining \(d\ge2a-1\). Let \(G_8=\operatorname{Tor}_2^P(R,\mathbf C)_8\) be the space of minimal first syzygies of weight eight in the fixed minimal polynomial presentation. Then constant evaluation on these syzygies is an injective map

$$
\boxed{
s_8:T_R^2(-8)\hookrightarrow
\operatorname{Hom}_{\mathbf C}(G_8,\mathbf C),
\qquad
\dim T_R^2(-8)\le\dim G_8.
}
\tag{13}
$$

The statement detects obstruction classes; it does not assert that the obstruction group vanishes.

Write \(E_R\to I\) for the free relation presentation, \(Z_R\) for its syzygy module, and \(N_R=Z_R/Z_{\mathrm{Kos}}\). Since all relation weights are at most six, the relation-module coboundary term in weight minus eight is zero. Thus the absolute presentation formula gives

$$
T_R^2(-8)=\operatorname{Hom}_R(N_R,R)_{-8}.
\tag{14}
$$

Let \(h\) belong to the kernel of \(s_8\). It vanishes on every syzygy of weight at most eight: lower weights have negative target degree, and the weight-eight constants vanish by hypothesis. Only linear values on weight-nine generators can remain.

The regular parameter quotient introduces no extra constant syzygy value. More explicitly, present \(Q=R/(s_1,s_2,s_3,\eta)\) over the same \(P\), adding these four parameter equations to the original equations. For one parameter \(u\) regular on the current quotient, tensor the Koszul complex on its defining equations with the two-term Koszul complex on \(u\). The homology exact sequence and injectivity of \(u\) on its zeroth homology give

$$
H_1(K(\text{equations},u))
\simeq H_1(K(\text{equations}))/uH_1(K(\text{equations})).
$$

Iterating along the regular sequence identifies

$$
N_Q\simeq N_R\otimes_R Q.
\tag{15}
$$

Here \(H_1\) is exactly the first-syzygy module modulo its Koszul syzygies. In a free resolution, the added mixed equation/parameter and parameter/parameter syzygies are precisely such Koszul syzygies. They therefore cannot supply new degree-eight constants. Coefficient reduction of \(h\) defines \(h_Q:N_Q\to Q\), and it is zero on every syzygy of weight at most eight. Eliminating the parameter variables to obtain a minimal polynomial presentation preserves this assertion.

Use the supported cubic lifts and the common annihilator \(K\) from (7). Its dimension is now at least two. In the notation of [the top-obstruction theorem](top-cone-obstruction-linear-annihilator.md), the degree-nine syzygies \(S_{ijk}\) span modulo lower syzygies, and for every \(x\in K\) the actual identity is

$$
xS_{ijk}
=z_iU_{x;jk}-z_jU_{x;ik}+z_kV_{ij},
\qquad
\deg U_{x;jk}=\deg V_{ij}=7.
\tag{16}
$$

Applying \(h_Q\) kills the right-hand side. Thus every \(h_Q(S_{ijk})\in Q_1\) is annihilated by the entire two-dimensional space \(K\). Residual general position gives at most one independent linear annihilator for a nonzero element of \(Q_1\), so every such value is zero. Together with the vanished lower values, this proves \(h_Q=0\).

Equation (15) now places every original degree-nine linear value of \(h\) in \(\langle s_1,s_2,s_3\rangle\subset R_1\); the quadratic parameter does not change degree one. This holds for all general linear parameter triples. Their spans have zero intersection, so every original value is zero. The first-syzygy generation bound of nine gives \(h=0\), proving (13).

In the established smooth-or-cDV branch with base length at most five and the Chern ceiling, \(V\ge366\) supplies \(a\ge M+3\). Thus the constant detector applies throughout the preceding quartic-tangent range. It leaves the number and actual compatibility of the degree-eight constant values as the remaining obstruction data.

## Quartic-only continuation

The [quartic detector for weight minus three](cubic-weight-quartic-detection.md) strengthens (2) under $a\ge\max\{3,M+2\}$ and $d\ge2a+1$: an actual degree-minus-three conormal map vanishing on every equation through weight four is zero. For each supported primitive cubic lift, polarizing the quintic relation after multiplication by a common linear annihilator makes that annihilator kill every quintic value. Keeping it fixed while varying the quadratic parameter then invokes the fixed-quadratic-value exclusion. The sextic-tail argument above completes the vanishing.

Consequently the compatible quintic quadratic values in (4) carry no independent residue. The kernel of $c_3$ injects into the quartic linear-value space alone modulo cubic translations. Their restriction to quartic equations is faithful, giving $\dim\ker c_3\le r\dim E_4-\beta$. The stated smooth-or-cDV base-length and Chern hypotheses with $V\ge360$ supply the new numerical assumptions. This is a presentation bound; the remaining actual quartic compatibility problem is not solved by it.

The [Cartier cyclotomic obstruction](cartier-cone-cyclotomic-constant-obstruction.md) puts every cubic-weight primary zero in this kernel. The [primary constant calculation](cubic-primary-obstruction-constant-vanishing.md) then removes its degree-six constant obstruction values, leaving compatible degree-seven linear values modulo coboundaries under the stated tail-detection hypotheses. The [supported multiplier bound](quartic-multiplier-scroll-and-transition.md) controls only the supported-cubic part of the quartic values and records the exact lower-generator transition still needed for global detection. No nonzero primary zero or unrestricted Hodge bound is supplied by these reductions.
