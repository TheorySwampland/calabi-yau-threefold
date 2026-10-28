# Singular curve incidence and the disjoint-family gap

Date: 2026-10-28. Starting state: `54d1800`. Status: new normalization-incidence and finite-family obstructions, with proofs below; pending separate mathematical review. No admissible high-multiplicity or overlapping-centre construction is obtained. The frozen [positive-canonical-centre note](positive-canonical-centre.md) is unchanged.

## Result

Retain the first many-point blowup of the actual nonfibred minimum selector $H$ on a smooth strict Calabi–Yau threefold $X$:

$$
V=H^3,\quad m=\lfloor V^{1/4}\rfloor\ge27,\quad
N=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor,
\quad a:T=\operatorname{Bl}_{Q}X\longrightarrow X.
$$

With exceptional planes $E_i$, put

$$
L=a^*H-(m-2)\sum_iE_i,\qquad
A=L-K_T=a^*H-m\sum_iE_i,
$$

$$
\delta_0=L^3-A^3=N(6m^2-12m+8),\qquad
\omega=A^3=V-Nm^3.
\tag{1}
$$

The points are chosen very general, including the simultaneous incidence conditions proved below. Both $L$ and $A$ are nef and big by the frozen construction.

There are two main conclusions.

**One centre.** Let $C\subset T$ be a smooth connected positive-canonical-degree centre, and suppose its weight-$b$ blowup, $b\ge1$, has both

$$
L_b=\pi^*L-bF,\qquad A_b=\pi^*A-(b+1)F
\tag{2}
$$

nef, with $A_b^3>0$. Write $s_i=E_iC$, $s=\sum_i s_i$, $q=AC$, and $k_4=\#\{i:s_i\ge4\}$. If the source image $a(C)$ is singular, then

$$
\boxed{
\delta_b\ge N(12m-16)
+\frac32(N-k_4)(m-2)^2
+\left(3-\frac2{b+1}\right)q,
\quad \delta_b=L_b^3-A_b^3.
}
\tag{3}
$$

Thus a hypothetical one-step reduction $\delta_b=o(V^{3/4})$ requires multiplicity at least four at $N-o(N)$ of the original points. The blowup weights must tend to infinity, and the old-plane square bounds must be asymptotically saturated. A singularity at only a few packed points does not suffice.

**A disjoint family.** Let $C_j\subset T$ be any finite family of pairwise disjoint smooth connected centres, each meeting at least one old plane. Suppose the normalization map of each source image $a(C_j)$ is an immersion and has at most two branches over each original point; equivalently, the image is smooth away from ordinary nodes among those points. Blow up all $C_j$ with arbitrary positive integral weights $b_j$. If the final $L_{\rm fin}$ and $A_{\rm fin}=L_{\rm fin}-K$ are nef and $A_{\rm fin}^3>0$, then, for $m\ge48^3$,

$$
\boxed{
\delta_{\rm fin}\ge
\delta_0-\frac{47}{128}\omega-\frac{189}{64}Nm^2
-\frac{18m\omega}{\lambda},
\qquad \lambda=\frac{V^{1/3}}3.
}
\tag{4}
$$

The bound is independent of the number of centres and their weights. In particular, uniformly over this class of admissible families,

$$
\boxed{
\liminf_{V\to\infty}\frac{\delta_{\rm fin}}{V^{3/4}}
\ge\frac{101}{64}>1.
}
\tag{5}
$$

Equivalently, for every $\varepsilon>0$, all sufficiently large $V$ satisfy $\delta_{\rm fin}\ge(101/64-\varepsilon)V^{3/4}$. Since $L_{\rm fin}^3>\delta_{\rm fin}$, such disjoint families cannot collectively move the objective below the first $V^{3/4}$ scale. A sequence of blowups at these disjoint strict transforms is the same simultaneous operation, so it is included.

The normalization theorem below also retains ramified branches. The finite-family assertion (4) uses the stated smooth-or-nodal source-image hypothesis; it does not silently apply that assertion to every normalization map.

## The exact normalization correction

Let $C\subset T$ be a smooth centre not contained in the old planes and meeting at least one of them. The map

$$
\nu=a|_C:C\longrightarrow C_0:=a(C)\subset X
$$

is the normalization of its integral image. It is an embedding away from the original points. For each active point $q_i$, let $r_i$ be the number of its normalization branches, and write their old-plane intersection multiplicities as $e_{i\alpha}\ge1$. Thus

$$
s_i=\sum_{\alpha=1}^{r_i}e_{i\alpha},\qquad
s=\sum_i s_i,\qquad r=\sum_i r_i.
$$

Let $R$ be the zero divisor of $d\nu$ after saturating its image in $\nu^*T_X$. Then

$$
\boxed{\tau:=\deg R=s-r.}
\tag{6}
$$

Indeed, in a point-blowup chart $a(x,u,v)=(x,xu,xv)$, a branch with $x=z^e$ times a unit has derivative with common zero of exact order $e-1$. The leading derivative of its first coordinate is nonzero after dividing by $z^{e-1}$ in characteristic zero. There are no other zeros, since $a$ is an isomorphism away from the old planes.

The relevant vector bundle is the saturated normal quotient

$$
\mathcal E=\operatorname{coker}\bigl(T_C(R)\longrightarrow\nu^*T_X\bigr),
\qquad
\boxed{\det\mathcal E=K_C(-R).}
\tag{7}
$$

The full cokernel of $d\nu$ instead has torsion of length $\tau$. Formula (6) is a ramification correction, not the conductor or the delta invariant of $C_0$.

Let $d_i=2$ when there is one saturated tangent line over $q_i$, and $d_i=3$ when at least two such tangent lines differ. Put $D=\sum_i d_i$. For an embedded strict transform on the first point blowup, distinct normalization branches over the same $q_i$ have distinct points on $E_i$, hence distinct saturated tangent lines. In this setting $d_i=2$ if $r_i=1$, and $d_i=3$ if $r_i\ge2$.

**Normalization-incidence bound.** The original points can be chosen simultaneously so that every centre under discussion satisfies

$$
\boxed{2g(C)-2\ge2D+\tau-4.}
\tag{8}
$$

To see the uniformity, parameterize smooth source curves and maps to the fixed projective $X$, birational onto their images, with the branch marks grouped by their equal target images. There are countably many finite-type incidence spaces: one can use finite-type atlases of stable-map spaces, indexed by genus and degree. Stratify their reduced spaces into smooth locally closed strata of constant differential rank for evaluation to the product of active target points. As in the [smooth-image incidence argument](positive-canonical-centre.md#a-smooth-source-image-retains-the-earlier-scale), exclude the image closures of all strata whose rank is less than the target dimension. This excludes only a countable union of proper closed subsets, simultaneously for every active subset of $Q$.

At every remaining incidence point, including special maps inside a component, the target evaluation differential is surjective. First-order deformations of the unmarked smooth-source map are governed by the full normal cokernel of $d\nu$: the map of sheaves $T_C\to\nu^*T_X$ is injective, so its two-term deformation complex has this cokernel as its only cohomology sheaf. Project these deformation classes to $H^0(C,\mathcal E)$. Movements of the branch marks disappear after quotienting by the saturated tangent lines.

At $q_i$, the resulting normal evaluations contain the image of

$$
T_{q_i}X\longrightarrow
\bigoplus_{\alpha}T_{q_i}X/\ell_{i\alpha}.
$$

Its kernel is $\bigcap_\alpha\ell_{i\alpha}$, so its rank is exactly $d_i$. Therefore $h^0(\mathcal E)\ge D$, and $\mathcal E$ is generically generated. This does not require independence of singularity-smoothing conditions.

Saturating a nonzero section of $\mathcal E$ gives line bundles $M,Q'$ with nonzero sections and $M\otimes Q'=K_C(-R)$. Both are special: $K_CM^{-1}=Q'(R)$ and $K_C(Q')^{-1}=M(R)$ have sections. The elementary Clifford bound for either line bundle gives

$$
h^0(\mathcal E)\le h^0(M)+h^0(Q')
\le\frac{\deg M+\deg Q'}2+2
=g+1-\frac\tau2.
$$

For completeness, the line-bundle bound follows from multiplication into $H^0(K_C)$ and Riemann–Roch: the multiplication image has dimension at least the sum of the two section dimensions minus one, by the vanishing-order sumset argument in the frozen note. Combining this with $h^0(\mathcal E)\ge D$ proves (8).

## The normalization-to-gap interface

For one centre, retain $q=AC$ and put $t=b+1$. Adjunction on $T$ gives

$$
n:=\deg N_{C/T}=2g-2-2s.
$$

Equations (6) and (8) imply the actual lower bound

$$
\boxed{n\ge P:=2D-s-r-4.}
\tag{9}
$$

The new exceptional surface and positive adjoint cube give

$$
tn\le2q,\qquad
0<A_b^3=\omega-3t^2q+t^3n\le\omega-t^2q.
\tag{10}
$$

If $P>0$, these force

$$
q\ge tP/2,\qquad \omega>t^3P/2.
\tag{11}
$$

This is the precise quantitative role of branch incidence and ramification. It is not obtained by replacing the normalization genus by arithmetic genus. For smooth-or-nodal source images, if $k$ is the number of active points, then $s\le2k$ and (9) gives

$$
\boxed{n\ge2k-4\ge s-4.}
\tag{12}
$$

The latter inequality is the form used for the whole disjoint family.

## A secant line forces high multiplicity everywhere

For one centre, $Z_i=C\cap E_i$ is a zero-dimensional scheme of length $s_i$. If $s_i\ge2$, there is a line $\ell\subset E_i\simeq\mathbf P^2$ whose intersection with $Z_i$ has length at least two. Use a line through two distinct support points, or a tangent line to the length-two quotient of a nonreduced local component. The latter component is curvilinear because it is a Cartier zero scheme on the smooth curve $C$.

The restriction of the centre ideal to $\ell$ is an invertible ideal of some degree $w\ge2$. The universal property of the blowup lifts $\ell$ to the strict-transform curve, and the new exceptional divisor has degree $w$ on it. Thus the two nef tests give

$$
0\le (m-2)-bw,\qquad 0\le m-(b+1)w.
$$

In particular,

$$
\boxed{s_i\ge2\text{ for some }i\quad\Longrightarrow\quad
b\le\frac{m-2}{2}.}
\tag{13}
$$

This argument includes nonreduced intersections; it does not presume that all branches are transverse.

The frozen [old-plane square calculation](positive-canonical-centre.md#the-old-plane-supplies-a-one-step-floor) gives

$$
b^2s_i\le(m-2)^2,
\qquad
\delta_b-\delta_0\ge c_bq-6b^2s,
\quad c_b=3-\frac2{b+1}.
\tag{14}
$$

If the source image is singular, some $s_i\ge2$, so (13) applies. On each of the $N-k_4$ planes with $s_i\le3$, it improves the first bound in (14) to $b^2s_i\le\tfrac34(m-2)^2$. On the remaining planes keep the original bound. Hence

$$
b^2s\le N(m-2)^2-\frac14(N-k_4)(m-2)^2.
$$

Substitute this in (14) to obtain (3). In particular, if every $s_i\le3$ and the image is singular,

$$
\delta_b\ge N\left(\frac32m^2+6m-10\right)>V^{3/4}
\qquad(m\ge27).
\tag{15}
$$

If all $s_i\le1$, the image is smooth and the stronger frozen smooth-image estimate applies instead.

There is an exact asymptotic consequence for any hypothetical one-step sequence with $\delta_b=o(V^{3/4})$. Equation (3), $N\sim m$ and $V^{3/4}\sim m^3$ force

$$
\boxed{k_4=N-o(N),\qquad q=o(V^{3/4}).}
\tag{16}
$$

Moreover the second old-plane square bound gives $(b+1)^2s\le Nm^2$. If $b$ stayed bounded, (14) would give a fixed positive multiple of $Nm^2$ as a gap lower bound. Therefore $b\to\infty$. Equation (14) and its upper capacity then force

$$
\boxed{
\frac{b^2s}{Nm^2}\longrightarrow1,
\qquad
\frac{(b+1)^2s}{Nm^2}\longrightarrow1.
}
\tag{17}
$$

These are necessary consequences of the actual two nef conditions. They supply neither the required space curves nor global nefness for a proposed set of tangent directions on the old planes.

## The disjoint-family budget

Now let $C_j$ be as in the family statement. Put

$$
s_j=\sum_iE_iC_j>0,\quad q_j=AC_j,\quad
n_j=\deg N_{C_j/T},\quad t_j=b_j+1\ge2.
$$

Because the centres are disjoint, their exceptional divisors are disjoint and all cube changes add. Define the adjoint-volume loss and the gap loss at the $j$th centre by

$$
\ell_j=3t_j^2q_j-t_j^3n_j,
$$

$$
R_j=(3b_j^2+3b_j+1)n_j+6b_j^2s_j
-3(2b_j+1)q_j.
\tag{18}
$$

Then

$$
A_{\rm fin}^3=\omega-\sum_j\ell_j>0,
\qquad
\delta_{\rm fin}=\delta_0-\sum_jR_j.
\tag{19}
$$

Restriction of the final nef adjoint to each new exceptional surface gives $t_jn_j\le2q_j$. Consequently

$$
\ell_j\ge t_j^2q_j\ge0,
\qquad \sum_j\ell_j<\omega.
\tag{20}
$$

Restriction to the old exceptional planes gives a second independent budget:

$$
\boxed{\sum_jt_j^2s_j\le Nm^2.}
\tag{21}
$$

Indeed $A_{\rm fin}^2E_i'=m^2-\sum_jt_j^2(E_iC_j)\ge0$. The analogous $L$ inequality shows $b_j\le m-2$, hence $t_j<m$, for every centre.

The source minimum supplies one more geometric input. The [minimum-selector degree estimate](selector-volume-deficit.md#the-minimum-selector-one-point-positivity-bound), built into the simultaneous very-general choice of $Q$, gives

$$
h_j:=H\cdot a(C_j)\ge\lambda=V^{1/3}/3.
$$

Since $h_j=q_j+ms_j$,

$$
\boxed{q_j\ge\lambda-ms_j.}
\tag{22}
$$

This is a degree bound for actual source curves meeting the selected points. It is not a lattice assumption on a proposed intersection table.

## Uniform control of the gap loss

Set

$$
\alpha=\frac{47}{128},\qquad \beta=\frac{189}{64}.
$$

For each centre the normalization estimate (12) gives $n_j\ge s_j-4$. Together with $t_jn_j\le2q_j$, a direct calculation gives

$$
\boxed{R_j\le\alpha\ell_j+\beta t_j^2s_j+\frac94t_j^3.}
\tag{23}
$$

Here is the scalar estimate, retaining the geometric inequalities from which it comes. Omit subscripts, put $b=t-1$, and use $q\ge tn/2$ in $R-\alpha\ell-\beta t^2s$. Its upper bound is

$$
\left(6b^2-\beta t^2-\frac{3b+1}{2}-\frac{\alpha t^3}{2}\right)s
+2(3b+1)+2\alpha t^3,
$$

where $n\ge s-4$ was then used with a negative coefficient. The coefficient of $s$ is nonpositive because

$$
\beta+\frac{\alpha t}{2}
-\left(6-\frac{27}{2t}+\frac7{t^2}\right)
=\frac{(t-8)^2(47t-28)}{256t^2}\ge0
\qquad(t\ge2).
$$

Also $2(3b+1)+2\alpha t^3\le\tfrac94t^3$, proving (23).

The error sum in (23) is uniformly smaller than the first gap scale. Assume $m\ge48^3$, so $\lambda/(2m)\ge8$. For a centre with $s_j\le\lambda/(2m)$, (20) and (22) imply

$$
t_j^3<m t_j^2\le\frac{2m}{\lambda}\ell_j.
$$

For a centre with $s_j>\lambda/(2m)$, use $n_j\ge s_j-4\ge s_j/2$ and $t_jn_j\le2q_j$. Then $q_j\ge t_js_j/4$, so

$$
t_j^3\le\frac{4\ell_j}{s_j}<\frac{8m}{\lambda}\ell_j.
$$

Summing both cases yields

$$
\boxed{\sum_jt_j^3\le\frac{8m\omega}{\lambda}.}
\tag{24}
$$

Now sum (23), and apply the independent budgets (20), (21), and (24). Formula (19) gives exactly (4).

Finally, $m-3\le N\le m+1$, and

$$
\omega<4m^3+8m^2+4m+12.
$$

Thus $\delta_0/V^{3/4}\to6$, $Nm^2/V^{3/4}\to1$, $\limsup\omega/V^{3/4}\le4$, and $m\omega/(\lambda V^{3/4})\to0$. Equation (4) therefore gives

$$
6-4\alpha-\beta
=6-\frac{47}{32}-\frac{189}{64}
=\frac{101}{64},
$$

which proves (5).

## Remaining production issue

Normalization ramification is now tracked exactly, and a one-step reduction below the first scale must have high multiplicity at almost every original point with nearly saturated exceptional-plane square budgets. Smooth-or-nodal source images also fail to beat the scale collectively through any finite disjoint family, even when the number of centres and their weights vary.

The proof does not cover a later centre meeting an earlier new exceptional divisor, nor a disjoint family with uncontrolled higher-multiplicity source images. Those operations change or evade the normal-incidence and additive budgets used above. No centre in that surviving regime has been shown to satisfy both global nef-big conditions, and no unrestricted obstruction excludes it. The actual construction of such a centre or overlapping sequence remains the production problem; no further curve subcase catalogue is asserted here.
