# Quartic detection of a cubic-weight cone tangent

Date: 2026-10-25. Status: new full-section-ring deduction, pending separate mathematical review. The quintic quadratic residue of a weight-minus-three tangent is determined by its lower equation values. Polarizing after multiplication by a common linear annihilator, and then varying the quadratic parameter, removes that residue. The existing sextic-tail theorem then leaves only quartic linear values modulo cubic translations in the kernel of the cubic constant map.

## Result

Use the Calabi–Yau, birational finite-base, exact cubic quotient, and residual linear-general-position setting of [finite-base multiplicity vanishing](finite-base-multiplicity-sextic-vanishing.md). In particular, $R$ is the full normal section ring, not an arbitrary Artin algebra. Write

$$
R=P/I,\qquad
P=\mathbf C[x_i,y_j,z_k],\qquad
\deg x_i=1,\quad\deg y_j=2,\quad\deg z_k=3
\tag{1}
$$

for a minimal weighted presentation. Put

$$
r=\dim R_1,\qquad a=r-3,\qquad
\beta=\operatorname{length}B>0,\qquad
M=\operatorname{length}Z_{\mathrm{base}}-\beta,
\qquad d=\operatorname{length}\Gamma,
\tag{2}
$$

where $Z=Z_{\mathrm{base}}\sqcup\Gamma$ is the complete intersection of three general linear sections. Assume

$$
\boxed{a\ge\max\{3,M+2\},\qquad d\ge2a+1.}
\tag{3}
$$

**Theorem.** An actual conormal homomorphism satisfies

$$
\boxed{
\varphi\in\operatorname{Hom}_R(I/I^2,R)_{-3},\qquad
\varphi(I_{\le4})=0
\quad\Longrightarrow\quad\varphi=0.
}
\tag{4}
$$

The assertion is about the actual map, before quotienting by ambient derivations. In particular it removes every quintic quadratic value once the quartic linear values vanish. It neither lifts an arbitrary Artin tangent nor assumes that a single Artin quotient detects a full-ring tangent.

Let $E_j=(I/P_+I)_j$ be the minimal equation space and let $c_3$ be the cubic constant map on $T_R^1(-3)$. For fixed minimal equation lifts, (4) gives

$$
\boxed{
\ker c_3\hookrightarrow
\frac{\operatorname{Hom}_{\mathbf C}(E_4,R_1)}
{\{(D F)_{F\in E_4}:D\in\bigoplus_{k=1}^{\beta}\mathbf C\,\partial_{z_k}\}}.
}
\tag{5}
$$

The translation subspace in the denominator has dimension exactly $\beta$. Consequently

$$
\boxed{
\dim\ker c_3\le r\dim E_4-\beta,\qquad
\dim T_R^1(-3)\le\dim E_3+r\dim E_4-\beta.
}
\tag{6}
$$

Only quartic tuples satisfying the actual full syzygies occur in (5). The theorem does not show that those compatible tuples are translations, make $c_3$ injective, or solve the primary quadratic obstruction.

## Supported cubics and one fixed annihilator

Choose a general three-dimensional parameter space $S\subset R_1$, and retain the notation

$$
F_i=\operatorname{im}\bigl(R_i\longrightarrow H^0(Z,iA)\bigr),
\qquad J_B=I_{B/Z_{\mathrm{base}}}.
$$

The trace description gives $F_3=\ker\operatorname{Tr}_Z$, $F_2=F_1^\perp$, and an injective restriction of $F_1$ to the residual section $\Gamma$. Fix a point $p\in\Gamma$. Define

$$
\mathcal E_p=
\{z\in F_3:\operatorname{Supp}z\subset Z_{\mathrm{base}}\sqcup\{p\}\},
\qquad
K=\ker\!\left[F_1\longrightarrow H^0(J_B(A))\oplus A_p\right].
\tag{7}
$$

The value at $p$ corrects the trace of any base lift, so $\mathcal E_p$ surjects onto the primitive cubic space $C\simeq H^0(B,3A)$. Moreover,

$$
\dim K\ge a-M-1\ge1,
\qquad K\mathcal E_p=0\text{ already on }Z.
\tag{8}
$$

The subspace $K$ is fixed before choosing the quadratic parameter.

For each general quadratic section $\eta\in F_2$ invertible on $Z$, set

$$
Q=R/(S,\eta),\qquad
Q_2=F_2/\mathbf C\eta,\qquad Q_3=F_3/(\eta F_1).
\tag{9}
$$

The Artin algebra $Q$ is Gorenstein with socle degree five. Choose a linear space $Z_3\subset\mathcal E_p$ of primitive cubic lifts whose image is $C$. It can be chosen with

$$
Z_3\not\subseteq(\operatorname{ann}_Q Q_1)_3.
\tag{10}
$$

This is the supported-lift construction from [cubic-annihilator quintic vanishing](cubic-annihilator-quintic-tangent-vanishing.md#add-one-residual-point-to-the-cubic-support): for a linear section nonzero at $p$, the function $x^2/\eta$ is nilpotent on the base and nonzero at $p$, so the perfect trace pairing detects a trace-zero supported lift with nonzero linear multiplication. If that lift has zero primitive class, add it to one basis lift. This change does not affect (8). The lift basis may depend on $\eta$; the common space $K$ does not.

## Polarize after multiplying by the annihilator

Let $\varphi$ satisfy the hypothesis of (4). Quotient its actual first-order deformation by the lifted regular parameters $(S,\eta)$. Their weights are one and two, so their degree-minus-three values are zero. This gives a conormal map $\psi$ on $Q$ which vanishes on all equations of weight at most four.

Choose a nonzero socle generator $s\in Q_5$, choose $y_0\in Q_2$ and $z_0\in Z_3$ with $y_0z_0=s$, and use $h=y_0z_0$ as its fixed polynomial representative. Write $yz=\langle y,z\rangle s$ in $Q_5$, and let

$$
G(y,z)=yz-\langle y,z\rangle h
\tag{11}
$$

be the resulting quintic relation. For a fixed $x\in K$, define the bilinear map

$$
B_x:Q_2\times Z_3\longrightarrow Q_3,
\qquad B_x(y,z)=x\,\psi(G(y,z)).
\tag{12}
$$

If $\langle y,z\rangle=0$, the product $yz$ is a relation, and so is the quartic $xz$. The actual relation syzygy gives

$$
x\psi(yz)=y\psi(xz)=0.
\tag{13}
$$

Thus $B_x$ vanishes on the zero set of the socle pairing. For each nonzero $z\in Z_3$ there is a vector $w_{x,z}\in Q_3$ with

$$
B_x(y,z)=\langle y,z\rangle w_{x,z}.
\tag{14}
$$

The pairing functionals of two independent cubic lifts are independent, by perfectness of $Q_2\otimes Q_3\to Q_5$. Comparing (14) for the two lifts and their sum forces their vectors $w_{x,z}$ to agree. In a one-dimensional lift space the same conclusion is immediate. Finally $G(y_0,z_0)=0$, while $\langle y_0,z_0\rangle=1$, so this common vector is zero. Hence

$$
\boxed{x\psi(G(y,z))=0
\quad\text{for every }x\in K,\ y\in Q_2,\ z\in Z_3.}
\tag{15}
$$

The distinction from the weight-minus-four proof is that $\psi(G)$ is now quadratic and need not vanish merely because it has several linear annihilators. Equation (15) retains that quadratic value and constrains it for every quadratic parameter.

The relations (11) span the full minimal quintic equation space. This is the [dual Koszul spanning argument](cubic-annihilator-quintic-tangent-vanishing.md#these-relations-span-the-minimal-quintic-space), whose only lift condition is (10). Briefly, a dual quintic cycle annihilating all these relations would send every chosen primitive cubic $z$ to the same scalar multiple of $z$, while that value must be annihilated by $Q_1$. Condition (10) makes the scalar zero, and the perfect primitive pairings kill the rest of the dual cycle. Therefore (15), together with the vanishing of lower relation values, says that $K$ annihilates every induced minimal quintic value.

## Vary the quadratic parameter for an actual value

Suppose an original minimal quintic equation has nonzero value $q\in R_2$ under $\varphi$. Choose the linear parameters $S$ generally enough that $q$ is nonzero at every residual point of $\Gamma$. This is possible because the degree-one map is birational and a general complementary linear section avoids the image of the divisor of $q$ outside the base.

Fix $p$, $K$, and $0\ne x\in K$ as in (7)–(8). For every general invertible quadratic parameter $\eta$, the induced quintic value is the reduction of this same actual $q$. Expressing an original quintic equation in the spanning set (11) only adds multiples of lower relations, whose values are zero. Thus (15) gives

$$
\boxed{xq\in\eta F_1\subset F_3
\quad\text{for every general invertible }\eta\in F_2.}
\tag{16}
$$

Both $x$ and $q$ were fixed before $\eta$ varied. Apply [the fixed-quadratic-value exclusion](fixed-quadratic-value-parameter-exclusion.md). For completeness, linear general position leaves at most $a-1$ residual zeros of $x$. If there are $t$ such zeros, an equality $xq=\eta g$ with $g\in F_1$ and invertible $\eta$ forces $g$ to have those same zeros. The possible $g$ form a space of dimension $a-t$. Away from those zeros, $\eta$ is determined by $g$; at them its values have at most $t$ free parameters. Therefore the bad locus of residual quadratic-parameter values has dimension at most $a$.

On the other hand, trace duality gives

$$
\dim\operatorname{im}(F_2\longrightarrow H^0(\Gamma,2A))\ge d-a>a.
\tag{17}
$$

Its general invertible member cannot belong to the bad locus. This contradicts (16). Hence every actual quintic value is zero. The [sextic-tail theorem](cubic-cone-tangent-parameter-residue.md#eliminate-the-sextic-cubic-tail), whose numerical assumptions are weaker than (3), now eliminates every sextic value. There are no equations above weight six, proving (4).

## Cubic translation and the dimension bound

The only ambient derivations of weight minus three are $D=\sum_k\lambda_k\partial_{z_k}$. A minimal cubic equation contains no linear cubic-variable term, so these derivations have zero cubic constant value. Thus $c_3$ is well defined on $T_R^1(-3)$.

If a class in $\ker c_3$ has quartic values agreeing with one such $D$, subtract its induced conormal map. The difference vanishes through weight four, so (4) makes it zero. This proves (5).

Suppose the quartic restriction of $D$ itself is zero. The same argument gives $D(I)\subset I$, so $D$ descends to a derivation of $R$. It fixes the parameter subring

$$
\mathbf C[s_1,s_2,s_3,\eta]\subset R,
\tag{18}
$$

because these elements have degrees one and two. The homogeneous parameter sequence makes $R$ finite over this polynomial subring. Since $R$ is a domain and the ground field has characteristic zero, the induced extension of fraction fields is finite separable. A derivation of it that vanishes on the smaller field is zero. Hence $D$ vanishes on $R$, and its constant values $D(z_k)=\lambda_k$ are all zero. The translation restriction is therefore injective and its image has dimension $\beta$. This proves (6).

The argument also shows why the derivative quotient in (5) cannot be omitted. A nonzero cubic translation is a nonzero actual conormal map and must have a nonzero quartic linear restriction, even though it represents the zero tangent class.

## Uniform range and residual question

For smooth-or-cDV base points, base length $1\le\beta\le5$, and

$$
V=H^3\ge360,\qquad0\le c_2(X)H\le2V+24,
\tag{19}
$$

the existing Lech and Riemann–Roch estimates give $M\le55$, $\operatorname{length}Z_{\mathrm{base}}\le60$, and

$$
a\ge V/6-3\ge57\ge M+2,
\qquad
d\ge V-60\ge2a+1.
\tag{20}
$$

For the last comparison use $a\le V/3-1$; the displayed volume range more than suffices. Thus the theorem covers the established finite-base high-volume range, with the birationality, residual position, and exact cubic quotient hypotheses retained.

The remaining kernel of $c_3$ consists entirely of compatible quartic linear tuples modulo the now faithful cubic-translation subspace. Quintic quadratic and sextic cubic values carry no independent data once those lower values are fixed. The rectangular multiplier obstruction described in [the earlier cubic residue note](cubic-cone-tangent-parameter-residue.md#why-the-quartic-step-does-not-repeat-the-preceding-argument) remains a real limitation of the available argument: this theorem does not make those quartic multipliers constant or identify all quartic equations with supported cubic-product rows.

The [top-obstruction cutoff](top-cone-obstruction-linear-annihilator.md), strengthened by [degree-eight obstruction vanishing](finite-base-degree-eight-obstruction-vanishing.md), says that a nonzero primary quadratic zero in $T_R^1(-3)$ integrates. The [Cartier cyclotomic obstruction](cartier-cone-cyclotomic-constant-obstruction.md#the-cubic-primary-zero-locus) further proves, under the Chern ceiling, that every such zero belongs to $\ker c_3$: an integrable nonzero cubic constant would force $c_2(X)H=2V+36$. Thus every surviving nonzero primary zero has a nonzero compatible quartic tuple in the quotient (5). This identifies the quartic residue as the remaining cubic-weight integration problem, rather than merely one possible residue among several.

Neither a nonzero primary zero nor an absolute dimension bound for the surviving compatible quartic space is supplied here. The new bound (6) is a presentation bound; it is not a uniform Hodge bound.

The [supported multiplier calculation](quartic-multiplier-scroll-and-transition.md) gives a smaller quantitative test on part of these data: its supported-cubic rows have at most $\beta M$ parameters modulo translations when $M>0$, and at most one for a fixed supporting residual point when $M=0$. A nonscalar row forces the residual points onto a rational normal scroll. These rows have not been proved to detect every quartic equation, and changing support leaves pure linear-and-quadratic quartic transition values.

The [primary constant calculation](cubic-primary-obstruction-constant-vanishing.md) further shows that every class in $\ker c_3$ has primary obstruction with zero degree-six constants. Under $a\ge M+3$ and $d\ge2a+1$, its remaining obstruction is detected by compatible linear values on degree-seven syzygies modulo relation-module coboundaries. For a fixed representative, those linear values lie in the span of its quartic tangent values. Thus the unresolved primary equation is a quadratic condition on the compatible quartic data in (5); neither the supported-row bound nor the constant calculation proves that it has a nonzero zero.

## Parameter-base continuation

The [parameter-base kernel theorem](parameter-base-cubic-kernel-bound.md) closes detection of all quartic values when $M=0$. Under $a\ge\beta+4$ and $d\ge2a+1$, it proves $\dim\ker c_3\le3$, with zero kernel if the general residual section is not contained in a rational normal curve. Its proof uses compatibility across all supporting residual points, local derivations on the residual Laurent components, and variation of the actual linear parameter space. It does not lift arbitrary finite-section tangents.

In the established nonfibred high-Chern minimum-selector branch with $V\ge730$, the [minimum-selector follow-up](parameter-base-minimum-cubic-kernel-vanishing.md) excludes that residual rational normal curve through the accepted canonical-image scroll and free-pencil argument. Hence $M=0$ gives $\ker c_3=0$ and no nonzero cubic-weight primary zero in that scope. The whole tangent group may still consist of obstructed constant directions. The remaining quartic-transition problem in this branch has $M>0$.

For that remaining branch, the [normalization-conductor interface](cubic-generator-conductor-detection.md) gives a complementary detector by all pure linear-and-quadratic equations. Its bounded parameter-module complement supplies two independent conductor sections once $r\ge11352$ in the stated small-base range; atomicity then removes divisorial conductor, so this all-pure-equation restriction is injective. The threshold is $r\ge120$ when $M=0$. This does not assert generation or detection by pure quartics alone, and it does not remove the remaining mixed/pure quartic compatibility problem.
