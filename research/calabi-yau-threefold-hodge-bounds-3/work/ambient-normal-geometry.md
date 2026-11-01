# Ramification modification of the source normal bundle

Date: 2026-11-01. Fifth-batch continuation from `fcac848`. Status: new exact-sequence and geometric-obstruction deductions in the actual smooth ambient scope, pending independent mathematical review. No smaller source polarization, bounded-degree covering curve, or uniform Hodge bound is obtained.

The negative determinant of the twisted source normal bundle is exactly a ramification elementary modification of a globally generated sheaf. Its first nef boundary on the projective bundle is canonically nonnegative, so the natural first-wall construction supplies no $K$-negative Mori ray. The positive part of the dual normal bundle also cannot map into the source tangent bundle. These restrictions identify what is missing from attempts to turn the ambient normal sign into a contraction or foliation. An actual ambient-padding construction further shows that this sign can be made more negative without changing the source or its polarization.

## Actual ambient and notation

Use the smooth connected multiquadratic Fano cover from [even-source-operation.md](even-source-operation.md):

$$
\pi_Y:Y\longrightarrow\mathbf P^{n-1},\qquad
z_p^2=F_p(x),\quad 1\le p\le\Delta,
$$

where $\deg x_i=1$, $\deg z_p=2$, and $\deg F_p=4$. Its unchanged smooth source is $X\hookrightarrow Y$. Put

$$
L=\pi_Y^*\mathcal O(1),\qquad L_X=L|_X=2H,
\qquad f=\pi_Y|_X,
$$

$$
F=N_{X/Y}\otimes\mathcal O_X(-L_X),
\qquad r=\operatorname{rk}F=n-4,
\qquad a=4-2\Delta.
$$

The construction assumes ample $H$ and $n\ge8\Delta+12$ in the exact reduced genus-one conductor sector. In particular,

$$
K_Y=(2\Delta-n)L,
\qquad \det F=\mathcal O_X(aL_X).
\tag{1}
$$

Every $z_p|_X$ is a nonzero actual section of $\mathcal O_X(2L_X)$: its class is a primitive normalization generator. Let

$$
Z_p=(z_p|_X=0)
$$

be its effective Cartier zero divisor. It may be singular or nonreduced; its class is exactly $2L_X$. These ample divisors are different objects from the one-dimensional conductor curves.

## The normal bundle is an exact ramification modification

Let

$$
N_f=\operatorname{coker}\bigl(T_X\longrightarrow f^*T_{\mathbf P^{n-1}}\bigr).
$$

The differential is injective as a sheaf because $f$ is generically an immersion. The sheaf $N_f$ need not be locally free on the conductor, and no such local freeness is assumed.

**Theorem.** There is an exact sequence

$$
\boxed{
0\longrightarrow F\longrightarrow N_f(-L_X)
\longrightarrow\bigoplus_{p=1}^{\Delta}\mathcal O_{Z_p}(3L_X)
\longrightarrow0.
}
\tag{2}
$$

The middle sheaf is globally generated, has rank $r$, and has determinant $\mathcal O_X(4L_X)$.

**Proof.** In the weighted affine chart of the cover, a tangent vector consists of a base vector $v$ and root-coordinate vectors $w_p$ satisfying

$$
dF_p(v)=2z_pw_p.
$$

Smoothness of the cover means that the active branch gradients are independent wherever the corresponding $z_p$ vanish. Therefore the differential of its finite projection gives the exact sequence on $Y$

$$
0\to T_Y\to\pi_Y^*T_{\mathbf P^{n-1}}
\to\bigoplus_p\mathcal O_{(z_p=0)}(4L)\to0.
\tag{3}
$$

The target twist records that $2z_p$ multiplies the vertical tangent summand $\mathcal O_Y(2L)$ into $\mathcal O_Y(4L)$.

Restriction of (3) to $X$ introduces no $\operatorname{Tor}_1$: for each target summand its two-term resolution restricts to multiplication by the nonzero section $z_p|_X$, which is a nonzerodivisor on the integral smooth $X$. Quotient the restricted sequence by the common subsheaf $T_X$. Since $X\hookrightarrow Y$ is a regular embedding, its quotient in $T_Y|_X$ is the normal vector bundle. Twisting by $-L_X$ proves (2).

The pulled-back ordinary Euler sequence gives a surjection

$$
\mathcal O_X^n\twoheadrightarrow
f^*T_{\mathbf P^{n-1}}(-L_X)
\twoheadrightarrow N_f(-L_X).
$$

Thus the middle sheaf is globally generated. Its determinant is computed off the codimension-at-least-two conductor locus, where it is the usual normal bundle of an immersion. The tangent determinant of $X$ is trivial, so

$$
\det N_f(-L_X)=nL_X-rL_X=4L_X.
$$

Determinants extend across that locus on the smooth source. $\square$

In particular the change from $4L_X$ to $(4-2\Delta)L_X$ is exactly the sum of the Cartier supports $Z_p$ in (2). It is not an additional negative source divisor hidden in the weighted Euler sequence.

## What the negative determinant produces on actual curves

Choose a general smooth complete-intersection curve $C$ from two members of $|L_X|$. Since the complete quadratic map is finite and birational, Bertini applies; the pair can be chosen so that $C$ avoids the finite union of conductor curves. It can also be chosen not to lie in any $Z_p$. On this curve the middle term of (2) is a globally generated vector bundle, and restriction remains exact:

$$
0\to F|_C\to N_f(-L_X)|_C\to T_C\to0,
$$

where $T_C$ is a torsion sheaf of total length

$$
\ell(T_C)=\sum_p Z_pC=2\Delta L_XC.
$$

Hence

$$
\deg N_f(-L_X)|_C=4L_XC,
\qquad \deg F|_C=(4-2\Delta)L_XC.
\tag{4}
$$

For $\Delta\ge3$, every such general curve has negative determinant for $F|_C$. Its last Harder–Narasimhan quotient has negative slope, and nonnefness yields a negative line quotient after some finite curve cover. This improves the existence statement to a moving family of actual source curves avoiding the conductor. It still does not bound their degree: here

$$
HC=H(2H)^2=4V.
$$

Nor does the negative quotient remain negative after untwisting. The normal bundle itself has positive determinant degree

$$
\deg N_{X/Y}|_C=(n-2\Delta)L_XC>0.
\tag{5}
$$

The determinant argument forces only the average normalized slope

$$
\frac{4-2\Delta}{n-4},
$$

whose absolute negative value is less than $1/4$ under $n\ge8\Delta+12$. A quotient of $F|_C$ would need degree below $-L_XC$ per rank to remain negative after tensoring back by $L_X$. Nothing in (4) forces that stronger gap.

## The first nef boundary is not a Mori contraction boundary

Assume $\Delta\ge3$. Use the quotient projective bundle

$$
p:\mathbf P_X(F)\longrightarrow X,
\qquad\xi=c_1(\mathcal O_{\mathbf P(F)}(1)).
$$

Its relative tautological class is ample. Define the finite real threshold

$$
t_0=\inf\{t\in\mathbf R:\xi+t p^*L_X\text{ is nef}\},
\qquad D_0=\xi+t_0p^*L_X.
$$

**Theorem.** The canonical class is nonnegative on the entire $D_0$-null face of the closed cone of curves:

$$
\boxed{K_{\mathbf P(F)}\gamma\ge0
\quad\text{whenever }\gamma\in\overline{\operatorname{NE}}(\mathbf P(F)),\ D_0\gamma=0.}
\tag{6}
$$

**Proof.** For any integral curve $B\subset X$, nefness of $\xi+t p^*L_X$ makes its top self-intersection on $\mathbf P_B(F|_B)$ nonnegative. The projective-bundle formula gives

$$
\int_{\mathbf P_B(F|_B)}(\xi+t p^*L_X)^r
=\deg F|_B+rtL_XB
=(a+rt)L_XB.
$$

Thus $t_0\ge-a/r$. The canonical formula is

$$
K_{\mathbf P(F)}=-r\xi+p^*(K_X+\det F)
=-rD_0+(a+rt_0)p^*L_X.
\tag{7}
$$

Both the final coefficient and $p^*L_X$ are nonnegative on the closed cone of curves. On its $D_0$-null face, (7) proves (6). $\square$

No vertical curve is null for $D_0$, because its restriction to a fibre is $\mathcal O(1)$. A boundary class need not be represented by an actual curve, but (6) covers that possibility as well. Therefore the proposed operation of twisting $F$ to its first nef boundary does not supply a $K$-negative extremal ray to which Mori length bounds or bend-and-break can be applied. Adding a nef generalized summand cannot change this sign on the same face. A different effective boundary with controlled negative intersection, or a different geometric construction, would be required.

## The positive dual part is conormal, not a source foliation

Let $E\subset F^*$ be the positive part of its Harder–Narasimhan filtration with respect to $L_X$. Its least slope is positive. The tangent bundle $T_X$ is slope-polystable of slope zero: the Ricci-flat metric is Hermitian–Einstein on the tangent bundle, and the standard correspondence gives polystability. This implication is recalled, for example, in [Biswas–Dumitrescu, *Holomorphic Cartan geometries and Calabi–Yau manifolds*](https://www.sciencedirect.com/science/article/pii/S0393044010000136), using Yau's theorem.

It follows that

$$
\boxed{\operatorname{Hom}(E,T_X)=0.}
\tag{8}
$$

Indeed, a nonzero image would simultaneously be a positive-slope quotient of $E$ and a subsheaf of the slope-zero polystable tangent bundle, which is impossible. The naturally available inclusion is instead

$$
E\subset F^*=N_{X/Y}^*(L_X)
\subset\Omega_Y|_X(L_X).
$$

Its composite to $\Omega_X(L_X)$ is zero by the conormal sequence. Thus positive conormal slope does not furnish a positive tangent distribution, let alone an integrable foliation. An actual extension and integrability mechanism would be extra input.

## Ambient padding leaves the source fixed

There is also a direct test of what the normal sign alone can detect. Keep the same $X$, the same $H$, and the same double image $W\subset\mathbf P^{n-1}$. Choose $s\ge0$ and nonzero quadratic source polynomials

$$
q_1,\ldots,q_s\in C_2.
$$

Adjoin new weight-two ambient coordinates $y_j$, with the source embedding prescribed by $y_j=q_j$. Add equations

$$
y_j^2=q_j(x)^2+G_j(x),
\qquad G_j\in H^0(\mathcal I_W(4)),
$$

and retain the original $\Delta$ equations, also allowing their already authorized quartic perturbations.

**Proposition.** If

$$
\boxed{n\ge8\Delta+s+12,\qquad n>2(\Delta+s),}
\tag{9}
$$

a general simultaneous choice gives a smooth connected Fano cover $Y^{[s]}\to\mathbf P^{n-1}$ of degree $2^{\Delta+s}$ containing the unchanged source. Its twisted normal determinant is

$$
\boxed{\det N_{X/Y^{[s]}}(-L_X)=(4-2\Delta-2s)L_X.}
\tag{10}
$$

**Proof.** The double image has the same embedding-dimension bound $7\Delta+8$ as in the actual ambient theorem; adding ambient roots does not change it. The varying quartic gradients along $W$ therefore supply a conormal space of dimension at least $n-7\Delta-9$. There are now at most $\Delta+s$ active branch equations at a point. The bad-gradient incidence at that point has codimension at least

$$
n-7\Delta-9-(\Delta+s)+1=n-8\Delta-s-8\ge4.
$$

Incidence over the three-dimensional $W$ does not dominate the parameter space. Off $W$, the same basepoint-free quartic Bertini argument as in the inherited ambient theorem makes every branch intersection transverse. Thus a general cover is smooth everywhere.

Its algebra remains free over the polynomial base with squarefree root monomials as a basis. Consequently it is finite flat of the stated degree and connected. Adjunction gives

$$
K_{Y^{[s]}}=(2\Delta+2s-n)L,
$$

which is anti-ample by (9). Its dimension remains $n-1$, so the source normal rank stays $n-4$; adjunction and twisting give (10). All equations hold on the original source by construction. $\square$

The ambient sign orbit still has trivial source stabilizer if the chosen $q_j$ are nonzero source functions: a stabilizer would act identically over the birational image $W$, whereas changing one nonzero root changes its value on the source. Thus even that orbit property does not remove this padding freedom.

The newly added roots are deliberately **not primitive normalization generators**. The actual conductor quotient and its generator count remain the original $\Delta$. This proposition is not an enlargement of that count and is not a counterexample family of Calabi–Yau sources. It shows that the degree of ambient ramification and the negative twisted-normal determinant can change while $X$, its complete polarization, and all Hodge numbers remain fixed. A normal-bundle argument seeking an intrinsic bound must therefore use the primitive conductor structure in an essential way.

## Remaining geometric input

The exact sequence (2) explains the negative determinant and gives actual moving curves with negative twisted-normal quotients. Equations (6) and (8) block the two immediate routes from those quotients to a Mori contraction or a source foliation. The padding proposition separates this extrinsic negativity from the intrinsic normalization-generator count.

A successful continuation would need a property of the actual primitive mixed relations that forces a stronger quotient or an integrable source distribution, or a different adjoint construction with a genuinely negative extremal face. None of these follows from the Fano label, the weighted Euler sequence, or the determinant sign. The original complete source polarization remains $H$; no smaller complete Cartier divisor in its Calabi–Yau flop class is produced here.
