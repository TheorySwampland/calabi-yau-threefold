# Canonical section maximal variation

Date: 2026-10-25. Status: new consequences of negative tangent vanishing, pending independent mathematical review. A nonzero canonical-section first jet need not produce a negative tangent of the threefold cone. In the small-Chern regime it instead gives an injective multiplication map into the ordinary deformation space of the surface cone. Deforming the threefold together with its section is also injective on tangent spaces. Conversely, a split first jet supplies an entire $(r-1)$-dimensional subspace of actual weight-minus-one tangents, with an explicit cyclic-module primary obstruction. A separate calculation on the smooth source gives the exact dimension of the abstract surface deformation space.

## Result

Use the actual minimum-selector setting of the [canonical-section theorem](all-chern-canonical-section-normality.md). Write

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad
R=\bigoplus_{n\ge0}H^0(X,nH),\qquad
V=H^3,\quad c=c_2(X)H,\quad r=h^0(X,H).
\tag{1}
$$

Here $X$ is a smooth strict Calabi–Yau threefold, $Y$ is its canonical ample model, and $H$ is integral, nef and big. Let $s\in R_1$ be general. The actual divisor $S=(s=0)\subset X$ and its canonical model $D=(s=0)\subset Y$ are normal Du Val surfaces, and

$$
B=R/(s)=R(D,K_D)=R(S,K_S),\qquad
K_S=H|_S,\qquad \dim B_1=r-1.
\tag{2}
$$

The two surface models are kept separate below. Let $\eta_s\in T_B^1(-1)$ be the first-jet class of $R/(s^2)$, and use the full cotangent complex to define $T_R^i(k)$ and $T_B^i(k)$.

Assume only

$$
T_R^1(-1)=0.
\tag{3}
$$

Then multiplication by the actual first jet is injective:

$$
\boxed{B_1\longrightarrow T_B^1(0),\qquad
t\longmapsto t\eta_s\quad\text{is injective}.}
\tag{4}
$$

In particular $\eta_s\ne0$ when $r\ge2$. More precisely, with

$$
K_s^0=\ker\!\left[s:T_R^2(-1)\longrightarrow T_R^2(0)\right],
\tag{5}
$$

there is a natural filtration of $T_B^1(0)$ with successive quotients $B_1$, $T_R^1(0)$ and $K_s^0$. Consequently

$$
\boxed{\dim T_B^1(0)
=r-1+\dim T_R^1(0)+\dim K_s^0.}
\tag{6}
$$

The tangent space for graded deformations of the actual pair $(R,\mathbf C s)$ embeds in $T_B^1(0)$, with image the first two steps of this filtration. Thus the section and ambient deformation parameters remain distinguishable to first order after passing to the canonical surface ring.

For the smooth source, a parallel statement needs the source hypothesis

$$
H^1(X,T_X(-H))=0.
\tag{7}
$$

Under (7), put

$$
d_s=\dim\operatorname{coker}\!\left[
s:H^1(X,\Omega_X^1)\longrightarrow H^1(X,\Omega_X^1(H))
\right].
\tag{8}
$$

Then the abstract deformation tangent space of the actual divisor $S$ satisfies

$$
\boxed{\dim\operatorname{Ext}_S^1(\Omega_S^1,\mathcal O_S)
=r-1+h^{2,1}(X)+d_s.}
\tag{9}
$$

The Kodaira–Spencer map of the fixed-$X$ family $|H|$ is injective at $S$. Allowing first-order deformations of $(X,H)$ as well gives an injective tangent map of dimension $r-1+h^{2,1}(X)$. These statements concern abstract deformations of $S$, not an unproved identification with deformations of $D$.

## The degree-zero cotangent sequence

The descended Atiyah triangle from the [cone comparison](semismall-cone-tangent-source-injection.md#the-descended-atiyah-triangle) gives the degree-zero derivation sequence

$$
0\longrightarrow H^0(Y,\mathcal O_Y)
\longrightarrow \operatorname{Der}(R,R)_0
\longrightarrow H^0(Y,T_Y)
\longrightarrow H^1(Y,\mathcal O_Y).
\tag{10}
$$

The tangent pushforward $f_*T_X=T_Y$ and strictness give $H^0(Y,T_Y)=H^0(X,T_X)=0$. Thus $\operatorname{Der}(R,R)_0=\mathbf C E$, where $E$ is the Euler derivation. Apply $R\operatorname{Hom}_R(L_R,-)$ to $0\to R(-1)\xrightarrow{s}R\to B\to0$. By (3), every degree-zero derivation $R\to B$ lifts to a degree-zero derivation $R\to R$. Its value on $s$ is therefore zero in $B$, since $E(s)=s$.

The [cotangent transitivity triangle](https://stacks.math.columbia.edu/tag/08QX), together with $L_{B/R}\simeq B(-1)[1]$, now gives the short exact sequence

$$
0\longrightarrow B_1
\xrightarrow{\ t\mapsto t\eta_s\ }T_B^1(0)
\longrightarrow T_R^1(B)_0\longrightarrow0,
\qquad
T_R^1(B)_0:=\operatorname{Ext}_R^1(L_R,B)_0.
\tag{11}
$$

The indicated first map follows by $B$-linearity from the transitivity boundary sending $1\in B_0$ to $\eta_s\in T_B^1(-1)$. A common overall sign depends on the boundary convention and does not affect injectivity. The coefficient sequence gives a second short exact sequence

$$
0\longrightarrow T_R^1(0)
\longrightarrow T_R^1(B)_0
\longrightarrow K_s^0\longrightarrow0.
\tag{12}
$$

Equations (11) and (12) prove (4) and (6). In particular, this conclusion requires only weight-minus-one vanishing, not vanishing in every negative weight or any assertion about $T_R^2$.

## The actual pair deformation

Let $\mathcal P_s$ be the tangent space of graded flat deformations of $R$ together with a lift of the line $\mathbf C s\subset R_1$. Every first-order graded deformation of $R$ permits such a lift, and the lift of a regular element remains regular with flat quotient. For the trivial ring deformation, different lifts of the line are parameterized by $R_1/\mathbf C s=B_1$. A degree-zero infinitesimal automorphism is a multiple of $E$ and changes $s$ only by a scalar. Hence

$$
0\longrightarrow B_1\longrightarrow\mathcal P_s
\longrightarrow T_R^1(0)\longrightarrow0.
\tag{13}
$$

Taking the quotient by the lifted section defines $\mathcal P_s\to T_B^1(0)$. This map is injective. Indeed, a class in its kernel has ambient class mapping to zero in $T_R^1(B)_0$; (12) makes that ambient class zero. It then belongs to $B_1$, where (11) is injective. Its image is exactly the inverse image of $T_R^1(0)\subset T_R^1(B)_0$ under (11).

This is a statement about actual first-order graded deformations and their quotient, using the cotangent interpretation of deformation classes in [Stacks, Section 92.16](https://stacks.math.columbia.edu/tag/08SM). It does not assert unobstructedness of $R$, of $B$, or of their moduli spaces.

## The abstract divisor on the smooth source

Return to $S\subset X$. Since $S$ is an integral hypersurface in the smooth threefold, its ordinary conormal sequence is exact and is a locally free resolution of $\Omega_S^1$:

$$
0\longrightarrow\mathcal O_S(-K_S)
\longrightarrow\Omega_X^1|_S
\longrightarrow\Omega_S^1\longrightarrow0.
\tag{14}
$$

The degree-minus-one term is injective because it is a line bundle and the hypersurface is generically smooth. Thus the cotangent complex of $S$ is represented by $\Omega_S^1$ even at its Du Val points, and the Ext group in (9) is its abstract deformation tangent space.

Kawamata–Viehweg vanishing and strictness give $H^1(S,\mathcal O_S)=H^1(S,K_S)=0$ and $h^0(S,K_S)=r-1$. From $0\to T_X(-H)\xrightarrow{s}T_X\to T_X|_S\to0$, strictness and (7) give $H^0(S,T_X|_S)=0$. Applying $\operatorname{Hom}_S(-,\mathcal O_S)$ to (14) therefore yields

$$
0\longrightarrow H^0(S,K_S)
\longrightarrow\operatorname{Ext}_S^1(\Omega_S^1,\mathcal O_S)
\longrightarrow H^1(S,T_X|_S)\longrightarrow0.
\tag{15}
$$

The first arrow is the Kodaira–Spencer map for moving the divisor in $X$. The same restriction sequence for $T_X$, together with Serre duality on $X$, gives

$$
0\longrightarrow H^1(X,T_X)
\longrightarrow H^1(S,T_X|_S)
\longrightarrow
\left(\operatorname{coker}\!\left[
s:H^1(X,\Omega_X^1)\longrightarrow H^1(X,\Omega_X^1(H))
\right]\right)^*
\longrightarrow0.
\tag{16}
$$

This proves (9). A first-order deformation of $X$ permits a unique extension of $H$ up to isomorphism because $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, and permits a lift of $s$ because $H^1(X,H)=0$. The analogue of (13), with ambient space $H^1(X,T_X)$, then maps injectively to (15) by the same two-step argument using (16). No assumption about stability or the Picard rank enters.

If $S$ is smooth, surface Riemann–Roch and adjunction sharpen (9) to an exact form count:

$$
\boxed{
h^0(S,\Omega_S^1\otimes K_S)
=h^{2,1}(X)+\frac V2-\frac{3c}{4}-1+d_s.
}
\tag{17}
$$

Indeed $c_2(S)=V+c$, $\chi(\mathcal O_S)=(2V+c)/12=r$, and $\chi(T_S)=2V-10r=V/3-5c/6$. A smooth surface of general type has $H^0(S,T_S)=0$, while Serre duality gives $h^2(T_S)=h^0(\Omega_S^1\otimes K_S)$. Substitute (9). Formula (17) is asserted only for smooth $S$; no unaccounted Du Val correction is suppressed.

## The small-Chern consequence

For the actual minimum selector, the [full-cone HN criterion](cdv-full-cone-negative-tangent-vanishing.md#result) implies (3) whenever

$$
c<\delta-\frac{\delta^2}{V},\qquad
\delta=\frac{2V+c-36}{12}>0.
\tag{18}
$$

In particular the [quantitative small-Chern consequence](quartic-ring-negative-cotangent-cutoff.md#the-very-low-ratio-has-the-opposite-tangent-behaviour) gives (3), and all negative cone tangent vanishings, when $V\ge730$ and $c\le V/8$. On the accepted generic semismall representative with exceptional Stein curves of genus at most one, the [source injection](semismall-cone-tangent-source-injection.md#semismall-injection) also supplies (7). There (17), when $S$ is smooth, gives

$$
h^0(S,\Omega_S^1\otimes K_S)
\ge h^{2,1}(X)+\frac{13V}{32}-1.
\tag{19}
$$

Thus the vanishing regime imposes maximal first-order variation of canonical sections and a large twisted-form space on every smooth such section. It does not force a negative tangent of $R$. The [universal-section calculation](universal-canonical-section-negative-tangent-descent.md) separately identifies which negative surface classes can vary regularly over the full section parameter space; its global compatibility condition is not supplied by the individual nonzero classes in (4).

Neither maximal variation nor the form count here constructs an effective divisor of smaller movable volume. The comparison between the deformations of $S$ and $D$ remains separate when $f|_S$ contracts curves, and no Chern-ratio lower bound or uniform Hodge bound follows from these statements alone.

## The split first jet has a large actual tangent image

Drop hypothesis (3), and instead suppose the actual first jet is split. The [extension-jet construction](canonical-surface-extension-jet-dichotomy.md#the-bockstein-class) supplies a derivation $\delta:R\to B$ of degree minus one with $\delta(s)=1$, and its nonzero coefficient boundary $\eta=\partial\delta\in T_R^1(-2)$ satisfies $s\eta=0$. Then

$$
\boxed{
B_1\hookrightarrow\ker\!\left[s:T_R^1(-1)\longrightarrow T_R^1(0)\right],
\qquad \bar t\longmapsto t\eta.
}
\tag{20}
$$

Indeed $s\eta=0$ makes this map well-defined. If $t\eta=0$, $R$-linearity of the coefficient boundary says that the degree-zero derivation $t\delta:R\to B$ lifts to a degree-zero derivation of $R$. By (10), that lift is a multiple of the Euler derivation and evaluates to zero on $s$ modulo $s$. But $(t\delta)(s)=\bar t$, so $\bar t=0$. The image is annihilated by $s$ because $s\eta=0$.

Thus the weight-minus-two Bockstein has exactly one linear annihilator, and the split case forces

$$
\boxed{
(\operatorname{Ann}_R\eta)_1=\mathbf C s,
\qquad \dim T_R^1(-1)\ge r-1.
}
\tag{21}
$$

This strengthens the existence of a single weight-minus-two tangent. It also explains why weight-minus-one vanishing alone excludes the split case, as was already implicit in (4). No bound on a quadratic equation-constant map is needed for (20).

## The primary obstruction is one cyclic module

Let $p=P(\eta)\in T_R^2(-4)$. The [special primary calculation](canonical-surface-extension-jet-dichotomy.md#a-stronger-primary-annihilator) gives $sp=0$. The primary cup product is $R$-bilinear, as proved from its conormal formula in [the linear-annihilator note](linear-annihilator-quadratic-integration.md#multiplication-of-the-primary-obstruction). Therefore the actual primary obstruction on (20) is

$$
P(t\eta)=t^2p,\qquad
\mathbf C s\subseteq(\operatorname{Ann}_R p)_1.
\tag{22}
$$

The $(r-1)$-dimensional tangent subspace is consequently governed by multiplication in the single cyclic module $Rp$. Its primary equations are not unrelated quadratic maps chosen independently on those tangent directions. Define

$$
\ell_2(p)=\dim\operatorname{im}\!\left[
\operatorname{Sym}^2 B_1\longrightarrow T_R^2(-2),
\quad \bar t\bar u\longmapsto tu p
\right].
\tag{23}
$$

If $\ell_2(p)<r-1$, the at most $\ell_2(p)$ homogeneous quadratic equations on the $(r-1)$-dimensional space $B_1$ have a nonzero common zero over $\mathbf C$. By (20) this gives an actual nonzero tangent $t\eta\in T_R^1(-1)$ with zero primary obstruction. Higher obstructions to this weight-minus-one tangent still require attention.

Writing $A_p=R/\operatorname{Ann}_R p$ when $p\ne0$, one has only the immediate bounds

$$
\ell_2(p)\le\dim(A_p)_2\le\dim B_2
=\frac{14V+3c}{12}.
\tag{24}
$$

The last equality follows from $\dim B_2=h^0(X,2H)-h^0(X,H)$ and Calabi–Yau Riemann–Roch. In the very small-Chern regime it is approximately $7r$, so this upper bound does not supply the strict inequality required after (23).

In the actual Chern-ceiling branch, $Y$ is a local complete intersection. Thus the punctured section cone is also a local complete intersection, and the finite module $T_R^2$ is supported at the vertex. This implies that $Rp$ has finite length. Neither that finite support nor the negative cutoff $T_R^2(-m)=0$ for $m\ge13$ controls (23) sufficiently. To see the limitation of those two inputs, consider the formal graded $R$-module

$$
M=\bigl(B/B_{\ge3}\bigr)e,\qquad \deg e=-4.
\tag{25}
$$

It is finite-dimensional, is annihilated by $s$, and has nonzero pieces only in degrees $-4,-3,-2$. Nevertheless $t^2e\ne0$ for every nonzero $t\in B_1$, because $B$ is a domain and the truncation preserves degree two. This module is not asserted to occur as actual cotangent cohomology or an actual primary-obstruction module. It shows exactly why finite support and the stated negative degree bounds, without an additional property of the special primary, cannot force the desired quadratic zero.

The earlier linear-annihilator integration theorem applies to a weight-minus-three source with generators of weights at most three, equations of degrees at most six, and obstruction vanishing in weights at most minus seven. It therefore does not turn the present weight-minus-one primary zero into an integration under the all-Chern quartic-ring hypotheses. The additional structure available here is instead the [odd-jet obstruction tower](bockstein-odd-jet-obstruction-tower.md): $p$ is a particular cubic-jet Bockstein, and suitable successive odd-jet elimination gives a different, explicit weight-minus-two integration criterion. No required rank bound in (23) or automatic odd-jet elimination is established here.
