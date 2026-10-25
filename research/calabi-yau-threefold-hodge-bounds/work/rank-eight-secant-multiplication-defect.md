# Rank-eight secant multiplication defect

Date: 2026-10-25. Status: new incidence and intersection deductions, pending separate mathematical review. The multiplication-tangent criterion for selecting the complete base does not automatically select an embedding. A mandatory secant functional removes one normal condition from the rank-eight kernel incidence. In the actual minimum-selector case, a self-transverse immersion into a six-quadric must instead carry a quadratic number of identified pairs when the volume grows.

## Secant tangent formula

Let $X$ be a smooth integral projective threefold, let $H$ be very ample, and put

$$
V_1=H^0(X,H),\quad n=\dim V_1,\quad
\mu:\operatorname{Sym}^2V_1\longrightarrow H^0(X,2H),\quad
A=\operatorname{im}\mu,\quad K=\ker\mu.
\tag{1}
$$

Let $q\in K$ have rank eight, and let $W\subset V_1$ be its eight-dimensional support. The accepted [rank-eight tangent calculation](rank-eight-tangent-base-selection.md#tangent-computation) gives the affine tangent space

$$
L_q=K\cap WV_1.
\tag{2}
$$

Suppose distinct points $x,y\in X$ have nonzero proportional $W$-evaluations. Choose trivializations of $H_x,H_y$ making these evaluations equal to $w\in W^*\setminus\{0\}$. With $a,b\in V_1^*$ the resulting complete evaluation functionals, put

$$
p=a-b\ne0,\qquad V_0=\ker p,\qquad W\subset V_0.
\tag{3}
$$

Directional differentiation by $p$ defines a surjection

$$
E_p:WV_1\longrightarrow W,\qquad
E_p\!\left(\sum_i w_i u_i\right)=\sum_i p(u_i)w_i,
\qquad \ker E_p=WV_0.
\tag{4}
$$

Here polynomial multiplication fixes the convention; replacing this derivative by symmetric-matrix contraction only changes a nonzero scalar. Define the actual multiplication defect

$$
\Delta_{q,p}=\dim\frac{\mu(WV_1)}{\mu(WV_0)}.
\tag{5}
$$

Then

$$
\boxed{\operatorname{rank}(E_p|_{L_q})=8-\Delta_{q,p},
\qquad \Delta_{q,p}\ge1.}
\tag{6}
$$

Indeed, subtracting the dimensions of $K\cap WV_1$ and $K\cap WV_0$ gives the equality. For positivity, evaluation difference in degree two,

$$
\lambda=\operatorname{ev}_{x,2}-\operatorname{ev}_{y,2},
\tag{7}
$$

annihilates $\mu(WV_0)$, while

$$
\lambda(\mu(vu))=w(v)p(u)\qquad(v\in W,\ u\in V_1).
\tag{8}
$$

This is nonzero for suitable $v,u$, so it supplies a nonzero functional on the quotient in (5). In particular

$$
\boxed{E_p(L_q)\subset\ker(w:W\to\mathbf C),\qquad
\operatorname{rank}(E_p|_{L_q})\le7.}
\tag{9}
$$

The fixed-secant kernel condition therefore does not retain eight independent infinitesimal conditions after imposing the actual quadratic equations of $X$.

There is an equivalent dual description. The annihilator of $E_p(L_q)$ consists of $\alpha\in W^*$ for which the functional
$\tau\mapsto\alpha(E_p\tau)$ factors through $\mu(WV_1)$. If the expected-dimension criterion gives $\mu(WV_1)=A$, this factorization is a uniquely determined $\lambda_\alpha\in A^*$ satisfying

$$
\lambda_\alpha(\mu(vu))=\alpha(v)p(u).
\tag{10}
$$

Equation (8) supplies the compulsory solution $\alpha=w$. Extra solutions measure additional secant excess. Surjectivity of $\mu(WV_1)\to A$ alone does not exclude them.

The same formula applies to a failed tangent separation. If $df_x(v)=0$, normalize a derivative of the complete evaluation at $x$ by subtracting its scalar multiple of $\operatorname{ev}_x$, obtaining $0\ne p\in V_1^*$ with $p|_W=0$. The correspondingly normalized derivative of degree-two evaluation supplies $\lambda$ in (8). Very ampleness of the complete system ensures $p\ne0$.

## Projective separation has six normal directions

The nonsingular restriction of $q$ identifies $W^*$ with $W$. Since $q$ vanishes at $x$ and $y$, the common projected point $[w]$ lies on the smooth quadric $Q^6\subset\mathbf P(W^*)$. The infinitesimal separation of the two projected points is the class of $q^{-1}E_p(\tau)$ modulo the common evaluation line. By (9) it lies in

$$
T_{[w]}Q^6\simeq w^{\perp_q}/\mathbf Cw,
\qquad \dim T_{[w]}Q^6=6.
\tag{11}
$$

If $\Delta_{q,p}=1$, equation (9) is equality and the parameter derivative surjects onto this six-dimensional space. In general (5), rather than the dimension of the ambient rank-eight determinantal variety, controls this assertion.

There is a further restriction in the small second-Chern pairing range. Suppose $X$ is Calabi–Yau, write $c=c_2(X)H$, and assume $\mu(WV_1)=H^0(X,2H)$. Riemann–Roch gives projective expected relation dimension $D=c/2-29$. At a smooth point of that dimension, $\dim L_q=D+1$, and the radial direction $q$ lies in $\ker E_p$. Consequently $\operatorname{rank}(E_p|_{L_q})\le D$ and $\Delta_{q,p}\ge\max\{1,37-c/2\}$. The parameter derivative alone cannot supply six separation directions when $c<70$, while the sufficient condition $\Delta_{q,p}=1$ requires $c\ge72$. The full incidence differential below also uses the point variables, so these observations are not obstructions to self-transversality itself.

This explains the dimension count geometrically. The space of ordered distinct pairs on a threefold has dimension six. Six independent separation conditions therefore permit a finite nonempty set of identified pairs for a general parameter. They do not imply avoidance. The [three-condition theta-star calculation](endpoint-theta-rank-eight-secant-condition.md) is a restricted-family instance of the same phenomenon.

For precision, let $T$ be a smooth family of rank-eight relations whose coordinates have no base point on $X$. Locally in $T$, identify the varying nonsingular quadrics with a fixed $Q^6$. The pair incidence is locally the zero locus of the six components of

$$
f_t(x)-f_t(y)
\tag{12}
$$

in local coordinates on $Q^6$. If this differential has rank six at every point of the off-diagonal incidence, its local dimension is $\dim T$. For the nonreduced length-two incidence, the corresponding equation is $df_t(v)=0$ over $\mathbf P(TX)$, whose dimension is five. If that six-component differential also has rank six at every zero, this boundary incidence has dimension at most $\dim T-1$.

Properness of the length-two incidence over $T$, using the projective Hilbert scheme of length-two subschemes, then shows that a general $f_t$ is an immersion with only finitely many identified pairs. Generic smoothness of the off-diagonal incidence over $T$ makes its general pair intersections transverse. These conclusions require the displayed maximal-rank hypotheses; the expected-dimension condition on the relation scheme does not establish them. Nor does this argument exclude an image point with more than two branches, although every unordered branch pair is still counted.

## Expected dimension does not force an embedding

The already recorded [universal quadratic construction](universal-finite-quadric-map.md#quadratic-construction) gives a direct test of the proposed stronger inference, without adding a Calabi–Yau example. Take $X=\mathbf P^3$, $H=\mathcal O(2)$ and

$$
W=\langle x_0^2,x_1^2,x_2^2,x_3^2,
x_0x_1,x_1x_2,x_2x_3,x_3x_0\rangle.
\tag{13}
$$

The rank-eight relation in that note has support $W$. Every quartic monomial either has a square factor or is $x_0x_1x_2x_3$, which has one of the displayed edge factors. Consequently

$$
\mu(WV_1)=H^0(\mathbf P^3,\mathcal O(4)).
\tag{14}
$$

Here $n=10$ and $\dim A=35$. The rank-eight relation scheme is therefore smooth of its expected dimension

$$
8n-29-\dim A=16
\tag{15}
$$

at this relation. Thus it lies on an actual generically reduced expected-dimensional component.

There is also a concrete failure of the maximal parameter-derivative condition. At $[1:0:0:0]$, the $x_2$-direction is killed by the projected map; its functional $p$ extracts the coefficient of $x_0x_2$. In (10), comparison of the quartic monomial decompositions forces $\alpha$ to vanish on the four edge quadrics and on $x_1^2,x_3^2$. The two coordinates on $x_0^2,x_2^2$ remain free, witnessed by coefficient extraction at $x_0^3x_2,x_0x_2^3$. Hence $\Delta_{q,p}=2$ and $E_p(L_q)$ has dimension six. For the displayed relation in the cited construction, $q(w)$ lies in this image, so the projective separation derivative has rank five. This is a pointwise tangent failure despite (14), without claiming that every nearby map fails to immerse.

Nevertheless no morphism with hyperplane pullback $\mathcal O(2)$ can embed $\mathbf P^3$ in a smooth $Q^6$. If such an embedding existed and its two ruling degrees were $a,b$, then $a+b=8$ and self-intersection would give $2ab=c_3(N)$. Writing $h=c_1(\mathcal O_{\mathbf P^3}(1))$,

$$
c(N)=\frac{(1+2h)^8}{(1+4h)(1+h)^4},
\qquad \int_{\mathbf P^3}c_3(N)=36.
\tag{16}
$$

But $a+b=8$ gives $2ab\le32$, a contradiction. Therefore even a general relation in this expected-dimensional component cannot supply an embedding. Its base selection remains valid. This source is not Calabi–Yau and its polarization is divisible; it does not refute a theorem using the actual minimum-selector hypothesis.

## A minimum-selector ruling floor

Return to a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Assume $H$ is its actual minimum positive integral movable-volume selector and is very ample. Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad e=\int_Xc_3(X).
\tag{17}
$$

Suppose eight independent sections give a morphism $f:X\to Q^6$, with ruling degrees $a+b=V$. The [smooth product-surface construction](rank-eight-ruling-pencil-extension-bound.md#smooth-product-surface) supplies, for either ruling degree $a$, a smooth $S\in|H|$ and a rank-two bundle on $S$ with determinant $P=H|_S$, second Chern class at most $a$, generation away from finitely many points, and no section after twisting by $-P$.

The surface argument there, combined with the new [minimum-specific pencil inequality](minimum-selector-linear-pencil-transfer.md#the-ambient-pencil-kernel), gives

$$
\boxed{a,b\ge\left\lceil\frac{3V}{16}\right\rceil.}
\tag{18}
$$

For completeness, if $a\ge V/4$ there is nothing to show. Otherwise the bundle has positive discriminant. Its unstable quotient has moving determinant $M$ with
$0<f_0=PM<V/2$ and at least two independent sections. The actual minimum gives $f_0\ge V/4$, including a pencil with finite base. Chern classes and Hodge index give

$$
a\ge f_0-M^2\ge f_0-\frac{f_0^2}{V}
\ge\frac{3V}{16}.
\tag{19}
$$

The last inequality uses monotonicity on $[V/4,V/2]$. Apply the same construction to the other ruling. No minimum property for a multiple of $H$ is used.

## The double-pair charge

Suppose, additionally, that $f$ is an immersion and its distinct branches meet transversely. Let $\delta$ be the number of unordered identified pairs, counting every unordered branch pair at a multiple image point. These pairs are isolated, and properness makes their number finite. A positive-degree covering of its image would have nontransverse coincident tangent spaces over a general image point, so $f$ is generically one-to-one.

The normal bundle has rank three and

$$
\int_Xc_3(N_f)=24V-6c-e.
\tag{20}
$$

Self-intersection of the immersed cycle gives

$$
\boxed{2ab=24V-6c-e+2\delta.}
\tag{21}
$$

One way to see the correction is to perturb one copy of the immersion: intersections near the diagonal count the top Chern class of the normal bundle, while each unordered transverse pair contributes twice. The complex intersection signs are positive. This is the ordinary self-transverse specialization of the double-point formula; see [Eccles–Grant, *Self-intersections of immersions and Steenrod operations*, introduction, page 2](https://eprints.maths.manchester.ac.uk/1791/1/EcclesGrant1111.pdf#page=3).

The accepted [Euler lower bound](fixed-chern.md#small-positive-pairing) is $e\ge-6c$ for the very ample $H$ in (17). Combining (18)–(21), with $\ell=\lceil3V/16\rceil$, gives

$$
\boxed{
\delta\ge ab-12V
\ge\ell(V-\ell)-12V
\ge\frac{39}{256}V^2-12V.
}
\tag{22}
$$

Here $\ell\le V/2$ follows from (18) and $a+b=V$, so the last comparison uses the increasing function $t(V-t)$ on $[3V/16,V/2]$.

Thus a sequence of such actual minimum-selector immersions with unbounded volume must acquire a quadratic number of identified pairs. The clean-embedding equation is recovered only when $\delta=0$. The secant incidence cannot discard this correction merely because its general fiber is finite.

In particular, an embedding in this actual minimum-selector sector forces $V\le75$. For $V\ge79$, the final expression in (22) is positive; for $76\le V\le78$, one has $\ell=15$ and $\ell(V-\ell)-12V=3(V-75)>0$. If $c>0$, the accepted strict bound $e>-6c$, together with the evenness of $e+6c$, improves (22) by $1$. It also excludes $V=75$, giving $V\le74$ in that case.

The inequality does not prove that a given rank-eight relation component supplies an immersion, nor does it bound $\delta$ from above. It instead gives a concrete cost that any successful projection-selection argument in this sector must control. Nonnormal isolated identifications in the image also do not constitute a normal conifold contraction and cannot be smoothed using the unit's cDV transition theorem without additional geometry.
