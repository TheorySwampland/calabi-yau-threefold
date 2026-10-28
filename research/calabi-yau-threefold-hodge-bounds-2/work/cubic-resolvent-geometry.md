# Cubic resolvent geometry

Date: 2026-10-28. Status: new representation, irregularity, and local-discrepancy deductions with proofs below; pending separate mathematical review. These results do not bound the canonical volume or the geometric genus of the quadratic resolvent and do not settle the unrestricted Hodge question.

Let $X$ be a strict smooth projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and suppose $K\subset F$ is a non-Galois extension of degree three with a rationally connected smooth projective model. Write

$$
G=\operatorname{Gal}(L/K)=S_3,\qquad H=\operatorname{Gal}(L/F)=C_2,\qquad M=L^{A_3},
$$

where $L$ is the normal closure. Choose a smooth projective $G$-model $Y$ of $L$ resolving the conjugate maps to $X$. The quadratic resolvent means the field $M$, or any smooth projective model $T$ of it. All Hodge numbers in this note refer to smooth projective models.

## Result

Put $m=p_g(T)$ and $q=q(Y)$. The following conclusions hold.

* The holomorphic form representations are

$$
H^0(Y,\Omega_Y^1)=\operatorname{sgn}^{\oplus q},\qquad
H^0(Y,\Omega_Y^2)=\operatorname{sgn}^{\oplus h^{2,0}(Y)},\qquad
H^0(Y,K_Y)=\operatorname{Std}\oplus\operatorname{sgn}^{\oplus m}.
\tag{1}
$$

* The irregularities satisfy

$$
\boxed{q(L)=q(M)\le2.}
\tag{2}
$$

* At a target divisor with inertia $C_2$, let $A_u$ and $A_r$ be the source log discrepancies of the unramified and ramified cubic sheets. Then

$$
\boxed{A_r\le2A_u,\qquad A_r<2A_u\Longrightarrow A_r\text{ is odd}.}
\tag{3}
$$

* At a target divisor with inertia $C_3$, its unique source valuation has log discrepancy $A$ satisfying

$$
\boxed{3\nmid A.}
\tag{4}
$$

* Consequently, the complete list of extraction over a nonnegative canonical norm coefficient is

$$
\begin{array}{c|c|c}
\text{inertia}&\text{source discrepancy}&\text{norm coefficient}\\ \hline
C_2&(A_u,A_r)=(1,2)&0\\
C_2&(A_u,A_r)=(2,1)&0\\
C_3&A=2&1/3.
\end{array}
\tag{5}
$$

The discrepancy-$3$ totally ramified case, which the degree-three norm formula alone would allow over coefficient zero, cannot occur. The listed patterns are necessary possibilities; no existence assertion for every local pattern is needed here.

## Holomorphic form representation

For any subgroup $J\le G$, invariant holomorphic forms on $Y$ identify with holomorphic forms on a smooth projective model of $L^J$. One can see the needed regularity directly: a descended rational form with a pole along a divisor downstairs still has a pole after finite pullback in characteristic zero. Regularity upstairs therefore excludes every codimension-one pole downstairs; on a smooth model the form extends across codimension two. Resolve the relevant rational maps first, which does not change holomorphic forms.

For $J=H$, the strict Calabi–Yau hypotheses give invariant dimensions zero in degrees one and two and one in degree three. For $J=G$, rational connectedness gives invariant dimension zero in every positive degree. The irreducible complex $S_3$ representations are the trivial representation, the sign representation, and the two-dimensional standard representation. Their $H$-fixed dimensions are respectively one, zero, and one. This proves (1), except for the identification of $m$. Taking $A_3$-invariants leaves exactly the sign summands, which proves that $m=p_g(T)$ and that $q(Y)=q(T)$.

If $\Omega_1,\Omega_2,\Omega_3$ are the conjugate pullbacks of a chosen nonzero volume form on $X$, their trace vanishes and they span the standard summand:

$$
\Omega_1+\Omega_2+\Omega_3=0.
\tag{6}
$$

The identities in this section do not require the cover of $X$ to be unramified.

## Irregularity bound

The wedge of two holomorphic one-forms belongs to a trivial representation, because both inputs have sign character. There is no trivial representation in $H^0(Y,\Omega_Y^2)$, so

$$
\alpha\wedge\beta=0
\qquad(\alpha,\beta\in H^0(Y,\Omega_Y^1)).
\tag{7}
$$

If $q\le1$, (2) is immediate. Suppose $q\ge2$. Equation (7) says that the differential of the Albanese map has rank at most one. Its image is a curve. The connected Stein factorization gives

$$
f:Y\longrightarrow C,
$$

where $C$ is a smooth projective curve and all holomorphic one-forms on $Y$ come from $C$. Indeed, they come from the Albanese variety and can be restricted along $C\to\operatorname{Alb}(Y)$; conversely, pullback from $C$ is injective. Hence

$$
g(C)=q.
\tag{8}
$$

The group action on $Y$ induces an action on this Stein factorization. The subgroup $A_3$ acts trivially on $H^0(C,K_C)$, by (1). An automorphism of a curve of genus at least two acting trivially on all holomorphic one-forms is the identity, so $A_3$ acts trivially on $C$. Thus it acts along the fibres of $f$.

Let $\chi$ be a nontrivial character of $A_3$. The character projectors split the locally free Hodge bundle as

$$
E=f_*\omega_{Y/C}=E_0\oplus E_\chi\oplus E_{\chi^2}.
\tag{9}
$$

The local freeness follows from torsion-freeness over the smooth curve. The bundle $E$ is nef by the usual direct-image semipositivity theorem; for an explicit primary source, [Fujino, *Semipositivity theorems for moduli problems*, Theorem 4.2](https://www.math.kyoto-u.ac.jp/~fujino/semi-positivity9.pdf) applies because the smooth $Y$ is semismooth. The morphism need not be smooth. Its direct summands are quotient bundles and are therefore nef, so their degrees are nonnegative.

Projection formula and the fact that $A_3$ acts trivially on $C$ identify the nontrivial character spaces of canonical forms with

$$
H^0(Y,K_Y)_\chi=H^0(C,K_C\otimes E_\chi),\qquad
H^0(Y,K_Y)_{\chi^2}=H^0(C,K_C\otimes E_{\chi^2}).
\tag{10}
$$

Each of these spaces has dimension exactly one, since the standard representation occurs once and restricts to $\chi\oplus\chi^2$. In particular $r_\chi:=\operatorname{rank}E_\chi\ge1$. Riemann–Roch on $C$ gives

$$
1=h^0(C,K_C\otimes E_\chi)
\ge\deg E_\chi+r_\chi(g(C)-1)
\ge g(C)-1.
\tag{11}
$$

Thus $g(C)\le2$, proving (2). If $q=2$, equality throughout (11) forces both $E_\chi$ and $E_{\chi^2}$ to be degree-zero line bundles, and $h^1(C,K_C\otimes E_\chi)=h^1(C,K_C\otimes E_{\chi^2})=0$. By Serre duality they are nontrivial line bundles. The residual involution on $C$ has quotient genus zero, because it acts as minus one on $H^0(C,K_C)$.

This argument bounds the irregularity of both $L$ and $M$. It does not bound $m=p_g(T)$, and it does not assert that the rational map from $X$ to $C/H$ becomes a Calabi–Yau fibration: the horizontal-valuation condition remains a separate issue.

## Local inertia calculation

Fix a prime divisor $B$ on a smooth projective model $S$ of $K$. Use a smooth $G$-model containing a prime $P$ above it, and write $w=\operatorname{ord}_P$. Every inertia group is cyclic and is therefore $1$, $C_2$, or $C_3$.

For a conjugate source valuation $v_i$ obtained by restricting $w$ to the corresponding conjugate field, the volume-form order is

$$
\operatorname{ord}_P\Omega_i=r(w/v_i)A_X(v_i)-1.
\tag{12}
$$

Here $A_X(v_i)$ means the discrepancy after transporting the conjugate field back to $F$. It is a positive integer, and it equals one exactly for a prime represented on $X$. Formula (12) follows by multiplying the source order $A_X(v_i)-1$ by the ramification index and adding the characteristic-zero different.

For the inertia-character calculation, take a uniformizer $z$ at $P$ on which a generator of inertia of order $r$ acts by $z\mapsto\zeta z$. It acts trivially on the residue field. The leading coefficient of a top form of order $a$ consequently has inertia character

$$
\zeta^{a+1}.
\tag{13}
$$

### Inertia of order two

The cubic cover has one unramified valuation and one valuation of ramification index two, both with residue degree one. To include the residue-field issue explicitly: the decomposition group normalizes the inertia subgroup, and the normalizer of a transposition in $S_3$ is that subgroup itself. Thus the relevant decomposition group is $C_2$.

Choose indices so inertia fixes $\Omega_u$ and interchanges $\Omega_{r,1},\Omega_{r,2}$. Formula (12) gives the three orders

$$
2A_u-1,\qquad A_r-1,\qquad A_r-1.
\tag{14}
$$

In a sum of three nonzero local sections equal to zero, the minimum order cannot occur only once. Equation (6) therefore gives $A_r\le2A_u$.

If the inequality is strict, the leading terms of $\Omega_{r,1}$ and $\Omega_{r,2}$ cancel in their sum, whereas their difference has order $A_r-1$ and inertia character minus one. Formula (13) then gives $(-1)^{A_r}=-1$. This proves (3). If equality holds, $A_r=2A_u$ is even and the leading terms belong to the invariant line; no parity contradiction occurs.

### Inertia of order three

The inertia action is transitive on the three cubic sheets. There is a unique cubic source valuation, with ramification index three and residue degree one; write its discrepancy as $A$. The residue degree in $L/K$ is also one: tame inertia is central in its decomposition group because its tangent eigenvalues lie in the fixed constant field $\mathbf C$, and the centralizer of $C_3$ in $S_3$ is $C_3$. Formula (12) gives

$$
\operatorname{ord}_P\Omega_i=A-1
\qquad(i=1,2,3).
\tag{15}
$$

The leading-term map from the standard representation is nonzero and has inertia character $\zeta^A$ by (13). The standard representation restricted to $C_3$ is $\chi\oplus\chi^2$ and has no invariant vector. The character $\zeta^A$ therefore cannot be trivial. This proves (4).

### Trivial inertia

All cubic ramification indices equal one, but the residue degrees can be $1+1+1$, $2+1$, or $3$. Formula (12) remains valid, with a discrepancy repeated according to its residue degree when viewing the three geometric sheets. In particular no splitting assumption is needed for the norm table below.

## Norm table and extraction defect

Let $\Gamma$ be the canonical norm sub-boundary from [the norm calculation](volume-reduction.md#norm-coefficient-and-discrepancy). If $v_i$ are the cubic valuations above $B$, with residue degrees $f_i$, its coefficient is

$$
\gamma_B=1-\frac13\sum_i f_iA_X(v_i).
\tag{16}
$$

Let $B_2$ and $B_3$ be the reduced divisors of inertia order two and three on $S$, and define the effective extraction defect

$$
D=\sum_{B\subset S}\left(\frac13\sum_{v_i\mid B}f_i(A_X(v_i)-1)\right)B.
\tag{17}
$$

Its support is exactly the full extraction image $E_S$, including mixed sheets. Equations (16)–(17) yield

$$
\boxed{\Gamma=\frac13B_2+\frac23B_3-D,\qquad
K_S+\frac13B_2+\frac23B_3\sim_{\mathbf Q}D.}
\tag{18}
$$

The coefficient calculations are as follows.

| Inertia | Norm coefficient | Consequence of extraction and $\gamma_B\ge0$ |
| --- | --- | --- |
| $1$ | $1-\frac13\sum_i f_iA_i$, with $\sum_i f_i=3$ | Impossible: one $A_i>1$ already gives $\gamma_B\le-1/3$. |
| $C_2$ | $1-(A_u+A_r)/3$ | The only extracted possibilities are $(1,2)$ and $(2,1)$, both with coefficient zero. |
| $C_3$ | $1-A/3$ | Extraction gives $A\ge2$, nonnegativity gives $A\le3$, and (4) excludes $A=3$. Thus $A=2$ and $\gamma_B=1/3$. |

This proves (5). Notice that the two zero-coefficient cases have different canonical-pencil behavior: for $(A_u,A_r)=(1,2)$ all three conjugate forms have order one; for $(2,1)$ the orders are three, zero, zero. Neither case can be discarded by looking only at negative norm coefficients.

## Resolvent canonical identity

Let $\pi:T_0\to S$ and $p:Z\to S$ be the normalizations in $M$ and $L$. The quadratic resolvent ramifies exactly along $B_2$ in codimension one. The cyclic cover $Z\to T_0$ of degree three ramifies above $B_3$. Compatible canonical divisors satisfy

$$
K_{T_0}=\pi^*\left(K_S+\frac12B_2\right),\qquad
K_Z=p^*\left(K_S+\frac12B_2+\frac23B_3\right).
\tag{19}
$$

Combining these finite ramification identities with (18) gives

$$
\boxed{K_{T_0}+\frac23\pi^*B_3
\sim_{\mathbf Q}\pi^*\left(\frac16B_2+D\right),\qquad
K_Z\sim_{\mathbf Q}p^*\left(\frac16B_2+D\right).}
\tag{20}
$$

Thus both the ordinary transposition branch divisor and the extraction defect contribute to the canonical class of the normal closure. The double resolvent does not turn the signed norm identity into a log Calabi–Yau identity with a uniformly controlled effective boundary.

Equation (20) is an identity on the actual normalizations. Their singularities need not be canonical, so it does not identify the canonical volume or Kodaira dimension of a smooth model with the Iitaka dimension of its displayed right-hand divisor. Any such identification would require a separate discrepancy argument. No singularity assertion is inferred from the equations alone.

## Location of the remaining defect

The standard subsystem defines the $S_3$-equivariant canonical pencil of the [companion cubic reduction](cubic-field-reduction.md). Resolve its quotient map on $S$ so that

$$
j:S\longrightarrow\mathbf P^1/S_3\simeq\mathbf P^1
$$

is a morphism. The projective action of $S_3$ on the pencil is faithful. If a prime of $Y$ is horizontal over the pencil, inertia must be trivial: a nonidentity Möbius transformation cannot fix its nonconstant residue coordinate. Moreover, the ratios of the three conjugate forms have order zero there, so all three orders, and hence all three conjugate source discrepancies, coincide.

Consequently, at a target divisor horizontal over $j$, either every cubic sheet is represented on $X$, or every sheet is exceptional with a common discrepancy $A\ge2$. In the latter case

$$
\gamma_B=1-A\le-1,\qquad \operatorname{coeff}_B D=A-1.
\tag{21}
$$

In particular every extraction component with nonnegative norm coefficient is vertical over $j$; more precisely, the patterns in (5) occur above branch values of the projective $S_3$ quotient. On a model where $j$ is a morphism, the reduced sum of these nonnegative-coefficient extraction components has Iitaka dimension at most one. Indeed, its rational sections have no poles on the normal proper generic fibre of the connected Stein factorization of $j$, so their ratios lie in the function field of that base curve.

This does not prove nonbigness of the full extraction support. Adding a divisor supported in finitely many fibres to another nonbig divisor can produce a big divisor, and resolving a rational pencil can introduce horizontal exceptional divisors that are exceptional over every conjugate copy of $X$. The latter are exactly the missing horizontal prime inequalities in the section-transfer argument. The companion cubic note records the base-locus mechanism explicitly.

## Scope

The useful new controls are the uniform irregularity bound (2), the restrictions (3)–(5), and the precise defect decomposition (18)–(20). The supplied 2026 minimal-model and abundance theorems remain available for an effective pair once its relevant adjoint has nonmaximal Iitaka dimension, as in [the extraction-support theorem](extraction-support-bound.md). None of the present calculations forces that nonmaximal dimension.

The unresolved quantities are the sign multiplicity $m=p_g(M)$, the size and singularity of the transposition branch support, and the horizontal extraction defect created by the common base locus of the canonical pencil. The cubic resolvent therefore narrows the obstruction but does not presently provide a uniform Hodge bound for all non-Galois cubic maps, much less a bounded-degree map for every strict Calabi–Yau threefold.
