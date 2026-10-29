# Ramification of a moving crossing centre

Date: 2026-10-28. Assigned baseline: `bd9e8da`. Status: a new covering-family ramification bound, a uniform one-step exclusion, and a finite disjoint-family exclusion with unbounded source multiplicities, proved below; pending separate mathematical review. The accepted [crossing-curve theorem](crossing-centre-production.md) is unchanged. No smaller-gap construction or universal overlapping-chain bound is obtained.

## Result

Retain the actual first packing of the nonfibred minimum selector $H$ on a smooth strict projective Calabi–Yau threefold $X$:

$$
V=H^3\ge27^4,\qquad
m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor,
\qquad a:T\longrightarrow X.
\tag{1}
$$

The centre of $a$ is the very-general ordered tuple $q_1,\ldots,q_N$, with exceptional planes $E_i$. The actual integral nef-big pair is

$$
L=a^*H-(m-2)\sum_iE_i,\qquad
A=L-K_T=a^*H-m\sum_iE_i,
$$

$$
\delta_0=L^3-A^3=N(6m^2-12m+8),
\qquad \omega=A^3=V-Nm^3.
\tag{2}
$$

Let $C\subset T$ be a smooth connected curve with $K_TC>0$. Put $C_0=a(C)$ and let $\nu:C\to C_0$ be its normalization. At every active $q_i$, let $r_i$ be the number of normalization branches and let $e_{i\alpha}\ge1$ be their intersection orders with $E_i$. Write

$$
s_i=\sum_{\alpha=1}^{r_i}e_{i\alpha},\qquad
s=\sum_i s_i,\qquad r=\sum_i r_i,\qquad
\tau=s-r,
$$

$$
q=AC\ge0,\qquad n=\deg N_{C/T}=2g(C)-2-2s.
\tag{3}
$$

Blow up this **one** smooth centre, with exceptional divisor $F$, and take an integer $b\ge1$:

$$
L_b=\pi^*L-bF,\qquad
A_b=L_b-K_{T_C}=\pi^*A-(b+1)F.
\tag{4}
$$

Require both $L_b,A_b$ to be nef and $A_b^3>0$. Set $t=b+1$ and $\delta_b=L_b^3-A_b^3$.

**Theorem.** The very-general tuple can be chosen simultaneously so that every such centre satisfies

$$
\boxed{n\ge\tau-2\min_{s_i>0}s_i.}
\tag{5}
$$

Suppose, in addition, that its **total** number of normalization branches obeys

$$
\boxed{r\le3N.}
\tag{6}
$$

Then uniformly over the source, the centre, all its multiplicities, and the positive integral weight,

$$
\boxed{
\liminf_{V\to\infty}\frac{\delta_b}{V^{3/4}}
\ge\frac{45}{32}>1.
}
\tag{7}
$$

Precisely, for every $\epsilon>0$, there is a volume threshold independent of those choices above which $\delta_b\ge(45/32-\epsilon)V^{3/4}$. Since $L_b^3>\delta_b$, this class of one-step operations cannot produce a bounded objective or an objective $o(V^{3/4})$.

Condition (6) includes at most three branches over each packed point, with **arbitrary ramification orders** and no bound on the old-plane intersection multiplicities. It also permits larger branch counts at some points compensated by smaller counts at others. It is not a restriction to a list of singularity types. Nonspeciality of $H|_{C_0}$ does not invalidate the argument; the theorem therefore treats a sector left open by the preceding cohomological exclusion.

For a singular source image, the proof gives the finite inequality

$$
\boxed{
\begin{aligned}
\delta_b\ge\delta_0-6\min\Bigl\{
&\frac{b^2}{t^2}Nm^2,\\
&\frac{2b^2}{t^3}\omega+3Nb^2
+\frac{2m^2b^2}{t^2}
\Bigr\}
+\left(3-\frac2t\right)q.
\end{aligned}}
\tag{8}
$$

The comparison target throughout is the actual canonical gap $\delta_b$ of (4). An arbitrary sequence of overlapping centres is not being substituted for this one-step operation.

**Disjoint-family consequence.** Let any finite family of pairwise disjoint smooth centres on $T$ meet the old planes, with at most two normalization branches over each active point for each source image. Give them arbitrary positive integral weights and require both final divisors to be nef, with positive final adjoint cube. The same mechanism and the retained one-point Seshadri bound give

$$
\boxed{\liminf_{V\to\infty}
\frac{\delta_{\rm fin}}{V^{3/4}}\ge\frac14.}
$$

This bound is uniform in the number of centres and their weights. No lower bound on the number of active packed points per centre is imposed. Ramification orders are unrestricted. Its finite inequality and proof follow below.

## A source family supplies the ramification divisor

The original point tuple can satisfy one additional countable collection of generality conditions. Parameterize maps from smooth connected curves to $X$, birational onto their images, with ordered marked branches grouped by equal target images. Retain the genus, degree, branch numbers and exact ramification orders. There are countably many finite-type incidence spaces; use finite-type atlases and stratify their reduced spaces into smooth strata of constant target-evaluation rank. This is the same simultaneous incidence construction used in [singular-centre-production.md](singular-centre-production.md#the-exact-normalization-correction), with the orders at the marked branches retained in the strata.

Exclude the closures of all nondominant evaluation images, for every active subset of the packed tuple. Above the remaining very-general tuples, evaluation to the product of the active target points is a submersion at every incidence point, including special curves in a component. This generality condition concerns source maps. Nearby members of the incidence family need not remain admissible blowup centres; their final nefness is not used.

Fix an active index $j$. In the stratum through the given map $\nu$, keep all target points $q_i$ with $i\ne j$ fixed. Evaluation of the remaining marked group to $X$ is still submersive. Choose one branch over $q_j$ and its saturated tangent line $\ell\subset T_{q_j}X$. Select two parameter directions whose evaluations project to a basis of $T_{q_j}X/\ell$.

A smooth two-dimensional local slice $B$ with these tangent directions carries the actual smooth family of source curves

$$
p:\mathcal C\longrightarrow B
\qquad\text{and evaluation}\qquad
f:\mathcal C\longrightarrow X.
\tag{9}
$$

The original $C$ is its central fibre. Marked branches give disjoint sections after passing to a local finite cover if necessary. Both $B$ and $\mathcal C$ are smooth near that fibre. Let $\Omega_X$ be the nowhere-vanishing source three-form. The chosen parameter directions make $f$ generically finite and make

$$
f^*\Omega_X|_C
\tag{10}
$$

a nonzero section of $K_C$, up to the one-dimensional constant factor coming from $K_B$ at the central parameter. Thus its zero divisor is effective of degree $2g(C)-2$.

Here is a direct local verification, including ramified branches. Near a marked section choose fibre coordinate $z$ vanishing on that section and base coordinates $u,v$. At the chosen moving branch,

$$
f(z,u,v)=q_j(u,v)+z^e a(u,v)+O(z^{e+1}),
\qquad a(0,0)\ne0.
\tag{11}
$$

The vector $a(0,0)$ spans $\ell$. The leading coefficient of the Jacobian determinant along the central fibre is a nonzero multiple of

$$
z^{e-1}\det\left(a(0,0),
\frac{\partial q_j}{\partial u}(0,0),
\frac{\partial q_j}{\partial v}(0,0)\right).
$$

It is nonzero by the choice of the slice. Therefore the entire central fibre is not contained in the ramification divisor, even when $e>1$. This justifies restriction in (10) for the original curve.

## Fixed and moving branches have different exact costs

At a branch over a fixed target point $q_i$, the entire family preserves ramification order at least $e=e_{i\alpha}$. In local coordinates centred at $q_i$,

$$
f(z,u,v)=z^e a(u,v)+O(z^{e+1}).
$$

Its fibre derivative has order at least $e-1$, while both parameter derivatives have order at least $e$. Hence

$$
\operatorname{ord}_{p_{i\alpha}}
\bigl(f^*\Omega_X|_C\bigr)\ge3e_{i\alpha}-1
\qquad(i\ne j).
\tag{12}
$$

At every branch over the moving point $q_j$, the parameter derivatives may have order zero, but the fibre derivative still vanishes to order at least $e_{j\alpha}-1$. Thus

$$
\operatorname{ord}_{p_{j\alpha}}
\bigl(f^*\Omega_X|_C\bigr)\ge e_{j\alpha}-1.
\tag{13}
$$

All marked points on the normalization are distinct. Summing (12)–(13) in the effective divisor of (10) gives

$$
\begin{aligned}
2g(C)-2
&\ge\sum_{i\ne j,\alpha}(3e_{i\alpha}-1)
+\sum_\alpha(e_{j\alpha}-1)\\
&=3s-r-2s_j\\
&=2s+\tau-2s_j.
\end{aligned}
\tag{14}
$$

Subtracting $2s$ and choosing $j$ with minimal positive $s_j$ proves (5).

The ramification at the moving group cannot be discarded: it contributes the second sum in (14). The argument also does not identify the derivative-zero length $\tau$ with the delta invariant or conductor of the source singularity. It uses the actual normalization map and its branch orders.

## The final nef tests turn ramification into a volume cost

The actual exceptional surface of the curve blowup gives

$$
tn\le2q,
\qquad
0<A_b^3=\omega-3t^2q+t^3n
\le\omega-t^2q.
\tag{15}
$$

Consequently

$$
\omega>t^2q\ge\frac{t^3n}{2}.
\tag{16}
$$

This inequality remains valid when the lower bound for $n$ is negative; no positive-normal-degree assumption has been inserted.

Restriction of the final nef adjoint to the strict transform of each old plane gives

$$
t^2s_i\le m^2,
\qquad t^2s\le Nm^2.
\tag{17}
$$

Under (6), the new ramification bound gives

$$
n\ge s-r-2\min_{s_i>0}s_i
\ge s-3N-\frac{2m^2}{t^2}.
\tag{18}
$$

Combining (16)–(18),

$$
\boxed{
b^2s<\frac{2b^2}{t^3}\omega+3Nb^2
+\frac{2m^2b^2}{t^2},
\qquad
b^2s\le\frac{b^2}{t^2}Nm^2.
}
\tag{19}
$$

The frozen one-step gap identity and the exceptional nef inequality in [positive-canonical-centre.md](positive-canonical-centre.md#the-necessary-curve-data) give

$$
\delta_b\ge\delta_0+\left(3-\frac2t\right)q-6b^2s.
\tag{20}
$$

Equations (19)–(20) prove the finite bound (8). These are constraints on an actual admissible centre, not a construction from proposed intersection numbers.

## Uniform passage to the first sublinear scale

If $C_0$ is singular, some $s_i\ge2$. A secant or tangent line through a length-two subscheme of $C\cap E_i$ gives the retained line restriction

$$
\boxed{b\le\frac{m-2}{2}.}
\tag{21}
$$

This includes nonreduced curvilinear intersections. Its proof is [the old-plane secant argument](singular-centre-production.md#a-secant-line-forces-high-multiplicity-everywhere); no transversality of all the branches is required.

Normalize the possible gap consumption by

$$
Z=\frac{b^2s}{Nm^2},\qquad R_m=\frac{\omega}{Nm^2}.
$$

Then (19) becomes

$$
\boxed{
Z\le\min\left\{
\frac{(t-1)^2}{t^2},
2R_m\frac{(t-1)^2}{t^3}
+3\frac{b^2}{m^2}
+\frac{2}{N}\frac{b^2}{t^2}
\right\}.
}
\tag{22}
$$

The actual packing satisfies

$$
N\sim m,\qquad V^{3/4}\sim m^3,\qquad
\limsup R_m\le4,
\qquad
\frac{\delta_0}{V^{3/4}}\longrightarrow6.
\tag{23}
$$

Consider any sequence of admissible singular-image centres with $V\to\infty$ and (6). After passing to a subsequence, either $t$ is a fixed integer or $t\to\infty$.

For fixed $t$, (22)–(23) give

$$
\limsup Z\le
\min\left\{
\frac{(t-1)^2}{t^2},
\frac{8(t-1)^2}{t^3}
\right\}
\le\frac{49}{64}.
\tag{24}
$$

The first expression increases up to the crossing value $t=8$; the second decreases for $t\ge8$. Their common value there is $49/64$.

If $t\to\infty$, the first term of the second expression in (22) tends to zero, as does its last term. Equation (21) bounds its middle term by $3/4+o(1)$. Hence

$$
\limsup Z\le\frac34<\frac{49}{64}.
\tag{25}
$$

Every sequence therefore has $\limsup Z\le49/64$. If the asserted uniform estimate failed, a sequence witnessing failure would contradict this argument, so uniformity follows as well. Finally, $q\ge0$ and (20), (23) give

$$
\liminf\frac{\delta_b}{V^{3/4}}
\ge6-6\frac{49}{64}=\frac{45}{32}.
\tag{26}
$$

For a smooth source image, [the retained smooth-image theorem](positive-canonical-centre.md#a-smooth-source-image-retains-the-earlier-scale) gives $\delta_b\ge\delta_0-24m^{7/3}$, whose normalized lower limit is six. Thus (7) includes that case too.

## A disjoint family with arbitrary ramification

Let $C_j\subset T$ be a finite pairwise disjoint family of smooth connected centres, each meeting an old plane. Use subscripts $j$ for their quantities in (3), and let $k_j$ be the number of active packed points for $C_j$. Assume

$$
r_{ij}\le2\quad\text{at every active point},
\qquad b_j\ge1,\qquad t_j=b_j+1.
\tag{27}
$$

The final pair is obtained by these disjoint blowups, with the same original traces $L,A$. It is assumed nef, with positive final adjoint cube. Put

$$
\begin{aligned}
\ell_j&=3t_j^2q_j-t_j^3n_j,\\
R_j&=(3b_j^2+3b_j+1)n_j+6b_j^2s_j
-3(2b_j+1)q_j.
\end{aligned}
\tag{28}
$$

These are the actual adjoint-volume loss and gap loss. Disjointness gives

$$
\delta_{\rm fin}=\delta_0-\sum_jR_j,
\qquad
\sum_j\ell_j<\omega,
\qquad
\ell_j\ge t_j^2q_j\ge0,
\qquad
\sum_jt_j^2s_j\le Nm^2.
\tag{29}
$$

The restriction to each new exceptional surface gives $t_jn_j\le2q_j$, and a line on an active old plane gives $t_j<m$. These use only the final pair: the other disjoint blowups do not change the corresponding new exceptional surface. The exact identities and independent budgets are those of [the retained disjoint-family calculation](singular-centre-production.md#the-disjoint-family-budget).

Set

$$
\lambda=V^{1/3}/3.
$$

The one-point Seshadri estimate already used to construct the packing is

$$
\epsilon(H;q_i)\ge\lambda
\tag{30}
$$

at every selected very-general point; see [minimum-degree-production.md, equation (17)](minimum-degree-production.md#producing-the-nef-comparison-class). In particular $HC_{0j}\ge\lambda s_{ij}$, since $s_{ij}$ is the source multiplicity at that point. This full multiplicity form will handle centres meeting only a few packed points.

### A centre meeting at least eight points

Under (27), the earlier normalization-incidence bound is

$$
n_j\ge r_j+2k_j-s_j-4.
$$

Indeed the saturated normal evaluation rank at an active point is $r_{ij}+1$ when $r_{ij}$ is one or two. The new bound (5) is

$$
n_j\ge s_j-r_j-2s_{\min,j}.
$$

Add the first inequality to twice the second. Since $r_j\le2k_j$ and $s_{\min,j}\le s_j/k_j$, every $k_j\ge8$ satisfies

$$
3n_j\ge s_j-4s_{\min,j}-4
\ge\frac12s_j-4,
\qquad
\boxed{n_j\ge\frac{s_j}{6}-\frac43.}
\tag{31}
$$

This bound retains all ramification; the old smooth-or-nodal hypothesis is not being invoked.

For such a centre, the following loss estimate holds:

$$
\boxed{R_j\le\frac1{16}\ell_j
+\frac{11}{2}t_j^2s_j+t_j^3.}
\tag{32}
$$

To verify it, omit subscripts. In $R-\ell/16-(11/2)t^2s$, first use $q\ge tn/2$ and then (31). The coefficient of $s$ in the resulting upper bound is

$$
-\frac{t(t-48)^2+48t-1184}{192}\le0
\qquad(t\in\mathbf Z_{\ge2}).
$$

For $2\le t\le24$, its numerator is at least $624t-1184>0$; for $t\ge25$, both displayed summands before subtracting $1184$ already give positivity. The remaining term is

$$
2t-\frac43+\frac{t^3}{24}\le t^3,
$$

which proves (32).

For sufficiently large $V$, impose $\lambda/(2m)\ge16$. The total cubic error in (32) is then controlled by the same actual adjoint loss:

$$
\boxed{\sum_{k_j\ge8}t_j^3
\le\frac{48m\omega}{\lambda}.}
\tag{33}
$$

If $s_j\le\lambda/(2m)$, the weaker consequence $HC_{0j}\ge\lambda$ of (30) gives $q_j\ge\lambda/2$. Since $t_j<m$, this yields $t_j^3\le(2m/\lambda)\ell_j$. Otherwise $s_j>\lambda/(2m)\ge16$, and (31) gives $n_j\ge s_j/12$. Thus $q_j\ge t_js_j/24$ and $t_j^3\le24\ell_j/s_j<(48m/\lambda)\ell_j$. Summing and using (29) proves (33).

### A centre meeting at most seven points

Here the full one-point bound (30) gives

$$
HC_{0j}\ge\lambda\max_i s_{ij}
\ge\frac\lambda7s_j,
\qquad
q_j\ge\left(\frac\lambda7-m\right)s_j.
\tag{34}
$$

The coefficient is positive for sufficiently large $V$, and in particular under the condition used for (33). No normal-degree lower bound is needed in this part. From (29),

$$
\sum_{k_j\le7}t_j^2s_j
\le\frac{\omega}{\lambda/7-m}.
\tag{35}
$$

The one-step exceptional inequality gives $R_j\le6b_j^2s_j-(3-2/t_j)q_j\le6t_j^2s_j$, so

$$
\boxed{\sum_{k_j\le7}R_j
\le\frac{6\omega}{\lambda/7-m}.}
\tag{36}
$$

Thus the number of such centres can be arbitrary; their entire contribution is smaller than the first gap scale. This is where retaining the multiplicity in the original Seshadri estimate removes a lower bound on the number of active points.

### The combined family bound

Sum (32) for $k_j\ge8$, use (29), (33), and then add (36). The exact resulting estimate is

$$
\boxed{
\delta_{\rm fin}\ge\delta_0-\frac{\omega}{16}
-\frac{11}{2}Nm^2
-\frac{48m\omega}{\lambda}
-\frac{6\omega}{\lambda/7-m}.
}
\tag{37}
$$

Since $\lambda\asymp m^{4/3}$ and $\omega=O(m^3)$, the final two terms are $O(m^{8/3})$ and $O(m^{5/3})$, respectively. The packing limits (23) therefore give

$$
\boxed{
\liminf\frac{\delta_{\rm fin}}{V^{3/4}}
\ge6-\frac4{16}-\frac{11}{2}=\frac14.
}
\tag{38}
$$

The constants and errors do not depend on the number of centres. This proves the stated disjoint-family consequence with arbitrary ramification and arbitrary active-point counts.

## Scope of the remaining operation

The new ingredient is the ramification divisor of an actual generically finite evaluation map after fixing all but one target point. It converts the number and ramification of normalization branches into a normal-degree lower bound. Together with the actual new exceptional surface and old-plane restrictions, it excludes every one-step asymptotic gap collapse satisfying $r\le3N$, even when each old point has unbounded multiplicity.

The family consequence also extends the earlier smooth-or-nodal exclusion to every finite disjoint family with at most two branches per active point, allowing arbitrary ramification. A unibranch singularity of arbitrarily large multiplicity, for example, contributes one to $r$ but contributes its full order to the ramification estimate. No uniform analytic classification of those singularities is used.

Neither result identifies the number of normalization branches with the old-plane intersection length. In particular they do not cover all ordinary high-multiplicity multiple-branch source images. Nor can (15) or the additive identities (29) be applied unchanged to a later centre meeting an earlier new exceptional divisor: its current canonical degree and the volume interaction change. The accepted fixed-source capacity still applies to those chains, but a full interacting ramification budget has not been obtained here.

Actual low-degree nonspecial centres with sufficiently many branches, zero-weight preparations, a changed trace, and models not dominating the packed blowup remain possible directions. None is supplied with both final nef-big conditions and a smaller objective by this note. The unrestricted adjoint-minimum and Hodge-bound problems remain open.
