# A uniform negative-degree bound for section-ring cotangent cohomology

Date: 2026-10-23. Status: a new algebraic deduction from Cohen–Macaulay duality, a multiplication-table Gröbner basis, and the presentation formula for cotangent cohomology; pending independent mathematical review. The result controls the full affine-cone deformation and obstruction modules, including contributions from singular curves and special points. No smoothness, semismallness, or local complete intersection hypothesis is required for the ample model.

## Result

Let $Y$ be a connected normal projective Gorenstein threefold over $\mathbf C$, let $A$ be ample Cartier, and assume

$$
\omega_Y\simeq\mathcal O_Y,\qquad
H^1(Y,A^n)=H^2(Y,A^n)=0\quad(n\in\mathbf Z).
\tag{1}
$$

Let $b$ be a positive integer for which $bA$ is globally generated, and form the full section ring

$$
R=\bigoplus_{n\ge0}H^0(Y,A^n),\qquad
T_R^i=\operatorname{Ext}_R^i(L_{R/\mathbf C},R).
\tag{2}
$$

The grading is the original $A$-grading, without passage to a Veronese ring. Then

$$
\boxed{
T_R^1(-m)=0\quad(m>8b),\qquad
T_R^2(-m)=0\quad(m>12b).
}
\tag{3}
$$

In particular, the sufficient obstruction-group condition for integrating a degree-$-1$ cone tangent class,

$$
T_R^2(-k)=0\quad(k\ge2),
$$

reduces to the finite condition

$$
\boxed{T_R^2(-k)=0\quad(2\le k\le12b).}
\tag{4}
$$

There is also direct finite-jet algebraization: every graded flat deformation of $R$ over $\mathbf C[t]/(t^{12b+1})$, with $\deg t=1$, extends to a finitely generated graded flat $\mathbf C[t]$-algebra. This is proved below by lifting its finite multiplication table. Thus solving the individual obstruction equations through order $12b$ suffices, even if the groups in (4) do not all vanish.

There is a sharper bound when small-degree algebra generators are known. If a homogeneous system of parameters has total degree $\sigma$ and $R$ is generated in degrees at most $d$, the Tor argument below gives $T_R^1(-m)=0$ for $m>\sigma+d$ and $T_R^2(-m)=0$ for $m>\sigma+2d$. For the canonical ample model of a smooth strict Calabi–Yau threefold and a nef and big Cartier polarization, the following constants apply.

| Hypothesis on the polarization | Degree input | Vanishing of $T_R^1(-m)$ | Vanishing of $T_R^2(-m)$ | Remaining degree-one obstruction test |
| --- | ---: | ---: | ---: | --- |
| General nef and big Cartier polarization | $b=1536$ | $m\ge12289$ | $m\ge18433$ | $2\le k\le18432$ |
| Birational complete system with finite base on the ample model | Parameters $(1,1,1,2)$; $d\le3$; subsequent Koszul cancellation | $m\ge7$ | $m\ge10$ | $2\le k\le9$ |
| Globally generated polarization | $b=1$ | $m\ge9$ | $m\ge13$ | $2\le k\le12$ |

These bounds do not bound the dimensions of the surviving graded pieces or prove that a nonzero tangent class exists.

## A bounded homogeneous basis over a polynomial subring

The full section-ring comparison gives

$$
H_{R_{>0}}^j(R)=0\quad(j<4),\qquad
H_{R_{>0}}^4(R)_n\simeq H^3(Y,A^n).
\tag{5}
$$

The first assertion follows directly from (1), saturation of the full section ring, and vanishing of negatively twisted global sections; see [the cone-vertex calculation](semismall-cone-tangent-source-injection.md#the-punctured-full-section-cone). The puncture is a $\mathbf G_m$-torsor over the Gorenstein variety $Y$, so the ring is Cohen–Macaulay away from the vertex as well. Graded local duality and Serre duality give

$$
(\omega_R)_n
\simeq H^3(Y,A^{-n})^*
\simeq H^0(Y,A^n)=R_n.
\tag{6}
$$

The identifications respect multiplication, hence $\omega_R\simeq R$ as graded modules. In particular $R$ is Gorenstein with $a(R)=0$.

Choose four general sections $s_0,\ldots,s_3\in R_b$. Since $bA$ is globally generated and $\dim Y=3$, they have no common zero. They form a homogeneous system of parameters for $R$, so

$$
S=\mathbf C[s_0,s_1,s_2,s_3]\subset R,
\qquad \deg s_\alpha=b,
\tag{7}
$$

is a polynomial ring and $R$ is finite over $S$. Equivalently, the four sections define a finite map to $\mathbf P^3$: a positive-dimensional fibre would contain a curve on which the ample bundle $bA$ has degree zero. The parameters form an $R$-regular sequence because $R$ is Cohen–Macaulay.

The Artinian reduction

$$
B=R/(s_0,s_1,s_2,s_3)
$$

is Gorenstein. The canonical-module formula for quotienting by a homogeneous regular sequence gives $\omega_B\simeq B(4b)$, since $\omega_R\simeq R$. As $B_0=\mathbf C$, graded Artinian duality says that its socle is one-dimensional in degree $4b$ and that

$$
B_n=0\quad(n>4b).
\tag{8}
$$

Lift a homogeneous vector-space basis of $B$, including its unit, to elements of $R$:

$$
e_0=1,e_1,\ldots,e_r,
\qquad d_0=0,\quad 1\le d_i=\deg e_i\le4b\ (i>0).
\tag{9}
$$

These elements form a free $S$-basis of $R$. Indeed graded Nakayama makes the map $\bigoplus_iS(-d_i)\to R$ surjective, and regularity of the four parameters gives

$$
\operatorname{Hilb}_R(z)
=\frac{\operatorname{Hilb}_B(z)}{(1-z^b)^4}.
$$

The source has precisely this Hilbert series, so the kernel is zero. The rank $r+1$ can be large; only the degree bound in (9) is needed below.

## The multiplication-table presentation

Write the products in the basis (9):

$$
e_ie_j=c_{ij}^0(s)+\sum_{k=1}^r c_{ij}^k(s)e_k,
\qquad 1\le i\le j\le r.
\tag{10}
$$

Every nonzero coefficient is homogeneous of degree $d_i+d_j-d_k$, where $d_0=0$. Set

$$
P=S[x_1,\ldots,x_r],\qquad \deg x_i=d_i,
$$

$$
F_{ij}=x_ix_j-c_{ij}^0(s)-\sum_{k=1}^r c_{ij}^k(s)x_k.
\tag{11}
$$

Each $F_{ij}$ is homogeneous of degree $d_i+d_j\le8b$. Order monomials first by ordinary total degree in the $x$-variables, then by an $x$-monomial tie-breaker, and finally by an $s$-monomial order. This is a global monomial order and gives

$$
\operatorname{LM}(F_{ij})=x_ix_j,
\qquad \operatorname{LC}(F_{ij})=1.
\tag{12}
$$

The ordinary $x$-degree comparison is essential: pure lexicographic order on the $x$-variables would not always put a quadratic term above a linear one.

Division by the list (11) leaves a remainder of the form $a_0(s)+\sum_i a_i(s)x_i$. If a polynomial maps to zero under $P\to R$, $x_i\mapsto e_i$, its remainder does too. The $S$-linear independence of (9) forces every $a_i$ to be zero. Consequently

$$
R\simeq P/I,\qquad
I=(F_{ij}),\qquad
\operatorname{in}(I)=(x_1,\ldots,x_r)^2,
\tag{13}
$$

and (11) is a monic Gröbner basis. Arbitrarily large coefficients in the $s$-variables do not affect this conclusion.

## A cubic bound for the first syzygy

Order the relations by their quadratic leading monomials in the following list:

$$
x_1^2,x_1x_2,\ldots,x_1x_r,
x_2^2,x_2x_3,\ldots,x_2x_r,\ldots,x_r^2.
\tag{14}
$$

For the entry $x_ix_j$, $i\le j$, let $J_{<ij}$ be the monomial ideal generated by its predecessors. Then

$$
J_{<ij}:x_ix_j=(x_1,\ldots,x_{j-1}).
\tag{15}
$$

For $q<j$, the sorted monomial $x_ix_q$ is a predecessor and divides $x_qx_ix_j$, proving one inclusion. Conversely a predecessor $x_ax_c$ has either $a<i$, or $a=i$ and $c<j$. Its quotient by its greatest common divisor with $x_ix_j$ is therefore divisible by a variable among $x_1,\ldots,x_{j-1}$, proving the reverse inclusion.

For each $q<j$, ordered division gives

$$
x_qF_{ij}=\sum_{a\le c}h_{ac}^{(ij,q)}F_{ac}.
\tag{16}
$$

The remainder is zero because (11) is a Gröbner basis. Let

$$
E=\bigoplus_{i\le j}P(-d_i-d_j)\epsilon_{ij},
\qquad Z=\ker(E\xrightarrow{(F_{ij})}I).
$$

The relations

$$
\sigma_{ij,q}
=x_q\epsilon_{ij}-\sum_{a\le c}h_{ac}^{(ij,q)}\epsilon_{ac}
\tag{17}
$$

generate $Z$. This is the colon-generator form of Schreyer's theorem, stated in [Berkesch–Schreyer, *Syzygies, finite length modules, and random curves*, Corollary 1.11](https://arxiv.org/pdf/1403.0581#page=7). In this case its generation argument is short: use the induced module order, breaking product ties in favour of the later relation in (14). The leading module monomial of (17) is $x_q\epsilon_{ij}$, because division starts with an earlier relation. For any nonzero syzygy with leading monomial $M\epsilon_{ij}$, its largest product term must cancel against an earlier component, so $M\in J_{<ij}:x_ix_j$. Equation (15) makes the leading monomial divisible by one of those in (17). Division therefore leaves no nonzero syzygy remainder.

Every reduction in (16) preserves the weighted degree $d_q+d_i+d_j$, even though the chosen monomial order is not the weighted order. Thus the displayed generators satisfy

$$
\boxed{\deg\sigma_{ij,q}=d_q+d_i+d_j\le12b.}
\tag{18}
$$

An all-pairs least-common-multiple estimate would give $16b$. The explicit colon calculation improves it to $12b$. No bound on the number of variables or on the rank of $R$ over $S$ is used.

## Passage to the full cotangent cohomology

This step uses the actual presentation formula for cotangent cohomology, rather than identifying a module resolution with the cotangent complex. For any finitely generated $\mathbf C$-algebra $R=P/I$ with $P$ polynomial, one has

$$
T_R^1=\operatorname{coker}\!\left[
\operatorname{Der}_{\mathbf C}(P,R)\longrightarrow
\operatorname{Hom}_P(I,R)\right].
\tag{19}
$$

For the presentation $E\to I$ above, let $Z_{\mathrm{Kos}}\subset Z$ be generated by the Koszul syzygies

$$
F_{ac}\epsilon_{ij}-F_{ij}\epsilon_{ac}.
$$

The quotient $Z/Z_{\mathrm{Kos}}$ is an $R$-module, and

$$
T_R^2=\operatorname{coker}\!\left[
\operatorname{Hom}_P(E,R)\longrightarrow
\operatorname{Hom}_R(Z/Z_{\mathrm{Kos}},R)\right].
\tag{20}
$$

Both formulas, explicitly for an arbitrary finitely generated $\mathbf C$-algebra, appear in [Altmann–Christophersen, *Cotangent cohomology of Stanley–Reisner rings*, Section 2, printed page 3](https://arxiv.org/pdf/math/0006139#page=3). They are compatible with the homogeneous grading. In particular, (20) is not restricted to monomial ideals or Stanley–Reisner rings.

For completeness, $I$ annihilates $Z/Z_{\mathrm{Kos}}$: if $z=\sum a_{ij}\epsilon_{ij}\in Z$, then $\sum a_{ij}F_{ij}=0$ and

$$
F_{ac}z
=\sum a_{ij}(F_{ac}\epsilon_{ij}-F_{ij}\epsilon_{ac})
\in Z_{\mathrm{Kos}}.
$$

Since $I$ is generated in degrees at most $8b$, every homogeneous $P$-linear map $I\to R$ of degree $-m$ is zero for $m>8b$: it sends each generator into a negative graded piece of $R$. Equation (19) proves the first half of (3).

Likewise, (18) says that $Z/Z_{\mathrm{Kos}}$ is generated as an $R$-module in degrees at most $12b$. If $m>12b$, every homogeneous map from this module to $R$ of degree $-m$ is zero. Equation (20) proves the second half of (3). This computes absolute cotangent cohomology because $P=\mathbf C[s_0,\ldots,s_3,x_1,\ldots,x_r]$ is already polynomial over $\mathbf C$. No comparison with a relative obstruction module is required.

More generally, the same proof applies to any connected nonnegative graded algebra that is finite free over a polynomial subring with a homogeneous basis $1,e_1,\ldots,e_r$ of degrees at most $D$. It gives $T_R^1(-m)=0$ for $m>2D$ and $T_R^2(-m)=0$ for $m>3D$. The geometric input above supplies $D=4b$.

## A sharper bound from a weighted Koszul complex

Suppose $R$ is a connected positive graded Cohen–Macaulay Gorenstein algebra with $a(R)=0$. Let $u_1,\ldots,u_\ell$ be a homogeneous system of parameters, let $b_j=\deg u_j>0$, and put

$$
\sigma=\sum_{j=1}^{\ell}b_j,
\qquad Q=R/(u_1,\ldots,u_\ell).
$$

As in (8), $Q$ has top degree $\sigma$. Suppose also that $R$ has homogeneous algebra generators of positive weights $w_1,\ldots,w_N$, all at most $d$. Use these to present $R$ as a quotient of the weighted polynomial ring $P_0=\mathbf C[z_1,\ldots,z_N]$. If $D_i$ denotes the sum of the $i$ largest variable weights, then

$$
\operatorname{Tor}^{P_0}_i(R,\mathbf C)_n=0
\quad(n>\sigma+D_i).
\tag{21}
$$

In particular $D_i\le id$. This gives

$$
\boxed{
T_R^1(-m)=0\quad(m>\sigma+d),\qquad
T_R^2(-m)=0\quad(m>\sigma+2d).
}
\tag{22}
$$

Here is a full proof of (21). Choose homogeneous polynomial lifts of the $u_j$ to $P_0$, and let $F_\bullet\to R$ be its minimal graded free $P_0$-resolution. The total complex

$$
\operatorname{Tot}\bigl(F_\bullet\otimes_{P_0}K_{P_0}(u_1,\ldots,u_\ell)\bigr)
\tag{23}
$$

resolves $Q$, since its homology is that of $K_R(u_1,\ldots,u_\ell)$ and the parameter sequence is $R$-regular. Every matrix entry in (23) has positive degree: this holds for $F_\bullet$ by minimality, and for the Koszul differentials because $b_j>0$. Thus (23) is itself minimal. Its degree-$i$ term contains $F_i\otimes K_0=F_i$ as a graded direct summand. Tensoring with the residue field therefore makes $\operatorname{Tor}^{P_0}_i(R,\mathbf C)$ a graded direct summand of $\operatorname{Tor}^{P_0}_i(Q,\mathbf C)$.

The latter Tor group is also computed by tensoring $Q$ with the Koszul resolution of $\mathbf C$ on the variables $z_1,\ldots,z_N$. Its degree-$i$ term is a direct sum of shifts of $Q$ by sums of $i$ distinct variable weights, so has no graded piece above $\sigma+D_i$. Its homology has the same bound, proving (21).

The degrees of the minimal relation generators are the shifts in $\operatorname{Tor}^{P_0}_1(R,\mathbf C)$; the degrees of the first syzygy generators are the shifts in $\operatorname{Tor}^{P_0}_2(R,\mathbf C)$. Substituting these bounds into (19)–(20) proves (22). This argument does not assert that a module resolution is a cotangent-complex resolution.

Taking four parameters of weight $b$ and the generating set supplied by (9) gives $\sigma=4b$ and $d\le4b$, recovering (3). The multiplication-table proof above additionally supplies the explicit algebra structure used for finite-jet algebraization. Formula (21) can improve (22) further when few generators have the maximal weight.

## Direct algebraization from a finite jet

Let $N=12b+1$, set $B_N=\mathbf C[t]/(t^N)$ with $\deg t=1$, and let $\mathcal R_N$ be a graded flat $B_N$-algebra equipped with $\mathcal R_N/t\mathcal R_N\simeq R$. Choose homogeneous lifts of $s_0,\ldots,s_3$ and of the basis (9), retaining $e_0=1$.

These choices give an isomorphism of $B_N[s_0,\ldots,s_3]$-modules

$$
\mathcal R_N\simeq
\bigoplus_{i=0}^r B_N[s_0,\ldots,s_3](-d_i)e_i.
\tag{24}
$$

Indeed the displayed map is an isomorphism modulo $t$. Its cokernel is zero by nilpotence of $t$. Flatness of $\mathcal R_N$ over $B_N$ then shows that its kernel is also zero modulo $t$, hence zero. This proves freeness without assuming it as extra deformation data.

The multiplication coefficients in this lifted basis are homogeneous polynomials in $s$ and $t$ of weights $d_i+d_j-d_k\le8b$. Since $N>8b$, each has a unique homogeneous polynomial lift to $\mathbf C[s_0,\ldots,s_3,t]$ of the same weight. Use these polynomials to define a commutative multiplication with unit on the free module

$$
\mathcal R=\bigoplus_{i=0}^r
\mathbf C[s_0,\ldots,s_3,t](-d_i)e_i.
\tag{25}
$$

The coefficient of $e_l$ in any associativity defect $(e_ie_j)e_k-e_i(e_je_k)$ has weight

$$
d_i+d_j+d_k-d_l\le12b.
$$

It vanishes modulo $t^N$, because $\mathcal R_N$ was associative. A homogeneous polynomial of weight at most $12b$ divisible by $t^{12b+1}$ is zero. Thus every associativity defect vanishes identically. Equation (25) is consequently an associative finitely generated graded algebra, finite free over $\mathbf C[s,t]$ and flat over $\mathbf C[t]$, whose reduction modulo $t^N$ is the prescribed jet. This proves the asserted direct algebraization.

A degree-$-1$ tangent class is the first-order datum with $\deg t=1$. Its obstruction to passing from order $k-1$ to order $k$ lies in $T_R^2(-k)$. Vanishing of the finite collection in (4) therefore constructs a jet over $B_N$, and the multiplication-table argument algebraizes it. Alternatively, it suffices that the individual obstruction classes vanish along a compatible choice of lifts through order $12b$; whole-group vanishing is a convenient sufficient condition.

The same argument works for a parameter of positive weight $w$: the required finite order is $\lfloor12b/w\rfloor$, and the obstruction groups to inspect are $T_R^2(-kw)$ for $2\le k\le\lfloor12b/w\rfloor$. This is an algebraic extension statement; geometric properties of a projectivized extension require their separate arguments.

## Application to the Calabi–Yau ample model

If $f:X\to Y$ is the ample-model contraction of a nef and big Cartier $H$ on a smooth strict Calabi–Yau threefold, with $H=f^*A$ and $A$ ample Cartier, then canonical singularities, rationality, Kawamata–Viehweg vanishing, and Serre duality give (1). Cartier descent is established in [the nef-big extension note](nef-big-fourfold-extension.md#semiampleness-and-cartier-descent).

The uniform base-point-free theorem permits $b=1536$, as already recorded in [the same note](nef-big-fourfold-extension.md). Specifically, [Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1) gives $2^{n+1}(n+1)!(\lceil a\rceil+n)$; use $n=3$, $a=1$, and $K_X\sim0$. Global generation of $bH=f^*(bA)$ descends to $bA$ because all sections come from $Y$. This yields

$$
T_R^1(-m)=0\quad(m\ge12289),\qquad
T_R^2(-m)=0\quad(m\ge18433).
\tag{26}
$$

There is a much smaller bound in the birational finite-base branch. Suppose the complete system $|A|$ on the normal Gorenstein ample model has finite base scheme and defines a birational rational map onto its three-dimensional image, in addition to the cohomological hypotheses of [birational finite-base quadratic freeness](birational-finite-base-quadratic-freeness.md#result). That theorem gives global generation of $2A$ and [generation of $R$ in degrees at most three](birational-finite-base-quadratic-freeness.md#generation-in-degree-at-most-three).

Choose three general degree-one sections with finite common zero scheme, as in that theorem. Since $2A$ is generated, a degree-two section can be chosen nonvanishing at every point of this finite scheme; it is a unit on each of its local Artin components. The four sections form a homogeneous system of parameters of degrees $(1,1,1,2)$. Thus $\sigma=5$ and $d\le3$ in (22), giving

$$
\boxed{
T_R^1(-m)=0\quad(m\ge9),\qquad
T_R^2(-m)=0\quad(m\ge12).
}
\tag{27}
$$

In this branch degree-one integration needs only the obstruction tests $2\le k\le11$. A jet through order $11$ extends through all higher orders by the second vanishing, and one may then apply the finite multiplication-table algebraization. Direct substitution of $b=2$ into (3) would give the weaker cutoffs $17$ and $25$; the mixed parameter degrees and the smaller algebra generators are responsible for the improvement.

The subsequent [high-weight Koszul cancellation](finite-base-cone-high-weight-koszul-cancellation.md) uses the nonzero degree-one part of this Artin reduction to eliminate the two highest relation and syzygy strands. It strengthens (27) to $T_R^1(-m)=0$ for $m\ge7$ and $T_R^2(-m)=0$ for $m\ge10$. Thus the current finite test in this branch is $2\le k\le9$, and a compatible jet through order nine suffices. The table above records these stronger bounds; equation (27) retains the direct conclusion of the general weighted Tor estimate.

Freeness of $A$ itself, without a birationality assumption, gives $b=1$, cutoffs $m\ge9$ and $m\ge13$, and tests $2\le k\le12$. If $|A|$ is also birational, its generation bound $d\le3$ combines with four degree-one parameters to give cutoffs $m\ge8$ and $m\ge11$ from (22), while the subsequent cancellation gives the stronger pair $m\ge7$ and $m\ge10$. If, in addition, the cubic generator quotient vanishes so that $d\le2$, formula (22) gives cutoffs $m\ge7$ and $m\ge9$.

The intrinsic degree-one integration criterion in [the nef-big deformation note](nef-big-negative-weight-extension-integration.md) can therefore use these finite ranges. Its hypotheses about a nonzero degree-$-1$ tangent class and vanishing of the remaining obstruction groups are not supplied by the present bound. The uniform $m\ge7$ vanishing of the smooth geometric source remains a separate theorem with its own hypotheses. Here the new conclusion is that the full singular-cone tangent and obstruction tails have uniform finite cutoffs, without estimating individual local singularity contributions.

Under the additional minimum-selector ceiling $c_2(X)H\le2H^3+24$, the [cyclotomic restriction](highest-cone-weight-cyclotomic-restriction.md) also eliminates $T_R^1(-6)$ and every constant quintic component of $T_R^1(-5)$. In the residual general-position setting with base length one, the [single-sextic generation theorem](sextic-relation-count-and-single-base-tangent.md) then eliminates the remaining weight-minus-five part, giving full tangent vanishing for $m\ge5$. This last strengthening uses the stated base-length and general-position hypotheses; it is not a consequence of the general weighted degree estimate alone.

Two later results enlarge these scopes. The [ordinary-cotangent HN theorem on a cDV model](cdv-full-cone-negative-tangent-vanishing.md) proves full $T_R^1(-m)=0$ for $m\ge7$ for the actual minimum under $V\ge137$ and the same Chern ceiling, without assuming a finite-base birational first system or an exceptional-curve genus bound. Its numerical criterion is $c<m\delta-\delta^2/V$. Separately, the [geometric sextic-generation theorem](square-zero-base-sextic-tangent-generation.md) extends the weight-minus-five conclusion to arbitrary base length under its residual hypotheses when the local parameter defect is at most one; square-zero parameter bases, and hence curvilinear bases on smooth or cDV points, satisfy that condition. Neither result extends the obstruction cutoff without its existing finite-base hypotheses.

The subsequent [all-Chern quartic-ring cancellation](quartic-ring-negative-cotangent-cutoff.md) now removes that obstruction-scope limitation for the actual minimum. Quartic generation and parameters of weights \((1,1,2,2)\) give relation weights at most eight and first-syzygy weights at most twelve, hence full \(T_R^2(-m)=0\) for every \(m\ge13\), with no finite-base or bounded-generator-count assumption. Its algebraic tangent cutoff is \(m\ge9\); the stronger HN cutoff just cited remains in force when its Chern ceiling holds.
