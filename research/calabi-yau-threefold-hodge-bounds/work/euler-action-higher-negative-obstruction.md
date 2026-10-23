# Euler action on the first surviving negative obstruction

Date: 2026-10-23. Status: new conditional integration mechanism, pending separate mathematical review. The actual vector fields $f\mathcal E$ on the punctured cone constrain higher obstruction equations once the lower equations vanish throughout the ordinary polarized family. This yields an actual Fano extension under two multiplication-surjectivity conditions; the next multiplication is automatic from $V_2=0$. It does not claim that arbitrary higher operations are linear over the section ring.

## Integration criterion

Let $X$ be a smooth strict projective Calabi–Yau threefold with a very ample line bundle $H$. Set

$$
R_k=H^0(X,kH),\quad B_k=H^1(X,\Omega_X^1(kH)),\quad
V_i=H^1(X,T_X(-iH)),\quad Q_k=B_k/(R_kB_0).
\tag{1}
$$

Work in a smooth locally complete ordinary polarized deformation family near $(X,H)$. Assume the relevant finite-weight cohomology bundles of the Picard-marked Atiyah complex commute with base change and have locally constant dimensions. It suffices to restrict to their common constant-rank open set, as in [generic-moduli-primary-obstruction.md](generic-moduli-primary-obstruction.md#cohomology-at-a-general-polarized-point). Assume also

$$
V_i=0\quad(i\ge2),\qquad V_1\ne0,
\tag{2}
$$

and the two surjections

$$
\boxed{R_1\otimes B_{k-1}+R_k\otimes B_0
\longrightarrow B_k\text{ is surjective},\qquad k=2,3.}
\tag{3}
$$

The products in (3) mean their cohomological multiplication images. Equivalently, $R_1Q_{k-1}=Q_k$. No projective-normality hypothesis is used. Surjectivity persists after shrinking this constant-rank neighborhood.

Then every class of $V_1$ is formally integrable in the Picard-marked negative deformation problem. Every nonzero class produces a normal canonical Gorenstein Fano fourfold containing $X$ as an ample anticanonical Cartier divisor with normal bundle $H$.

Condition (3) is weaker than the vanishing of $B_2,B_3$ or of $Q_2,Q_3$: these groups may be nonzero, provided they are generated in successive degrees by lower cohomology. The analogous degree-four multiplication is automatic by the elementary restriction argument below. The criterion gives an actual extension, not just a new upper bound on the dimensions of possible obstruction spaces. Neither (2) nor (3) is asserted for every polarization.

## Automatic generation in degree four

Choose general sections $s,t\in R_1$ with smooth complete-intersection curve $C=(s=t=0)$. Write $F_k=\Omega_X^1(kH)$. The conormal sequence and adjunction give

$$
0\longrightarrow\mathcal O_C((k-1)H)^{\oplus2}
\longrightarrow F_k|_C
\longrightarrow\mathcal O_C((k+2)H)\longrightarrow0,
\qquad K_C=2H|_C.
$$

For $k\ge4$, both outer terms have zero first cohomology, since their degrees exceed $\deg K_C$. Therefore $H^1(C,F_k|_C)=0$. Put $I_k=F_k\otimes\mathcal I_C$. The Koszul and restriction sequences are

$$
0\longrightarrow F_{k-2}\longrightarrow F_{k-1}^{\oplus2}
\longrightarrow I_k\longrightarrow0,
\qquad
0\longrightarrow I_k\longrightarrow F_k\longrightarrow F_k|_C\longrightarrow0.
$$

The first identifies the cokernel of $B_{k-1}^{\oplus2}\to H^1(I_k)$ with
$\ker[H^2(F_{k-2})\to H^2(F_{k-1})^{\oplus2}]$. The second gives a surjection $H^1(I_k)\to B_k$. Consequently there is a surjection

$$
\ker\!\left[V_{k-2}^*\longrightarrow(V_{k-1}^*)^{\oplus2}\right]
\longrightarrow B_k/(sB_{k-1}+tB_{k-1})
\longrightarrow0,\qquad k\ge4,
$$

where Serre duality gives $H^2(F_j)=V_j^*$. In particular,

$$
\boxed{V_2=0\quad\Longrightarrow\quad
B_4=sB_3+tB_3\subseteq R_1B_3.}
$$

Thus the degree-four version of (3) follows from (2). This argument uses only smoothness, very ampleness and $V_2=0$; it requires neither a minimum polarization nor $V_3=0$. The same conclusion holds throughout any ordinary neighborhood on which $V_2=0$ persists. At $k=3$ the conormal left term is $K_C^{\oplus2}$, so this proof does not supply degree-three generation.

## The geometric degree-zero operator

Write $U=\operatorname{Tot}(H^{-1})\setminus X$, let $\mathcal E$ be its Euler vector field, and let $\mathcal A$ be the simultaneous Atiyah sheaf for the pulled-back Picard marking. The previous [Picard-marking theorem](picard-marked-negative-obstruction.md) gives

$$
H^1(U,\mathcal A)_{-i}=V_i,\qquad
H^2(U,\mathcal A)_{-k}=Q_k^*,
\qquad H^1(U,\mathcal O_U)=H^2(U,\mathcal O_U)=0.
\tag{4}
$$

For each $f\in R_1$, the actual global vector field $f\mathcal E$ has fiber weight $+1$. The Atiyah sequence and $H^1(U,\mathcal O_U)=0$ lift it to a global section $a_f$ of $\mathcal A$ of weight $+1$. Such lifts can be chosen over the ordinary family: positive line-bundle cohomology vanishes, sections of $H$ satisfy base change, and the marking extends uniquely in isomorphism class.

The induced adjoint action on negative degree-two cohomology is

$$
\boxed{[a_f,w]=-k\,fw,
\qquad w\in H^2(U,\mathcal A)_{-k}.}
\tag{5}
$$

Indeed, for a closed vector-field two-cochain $\beta$ of weight $-k$,

$$
[f\mathcal E,\beta]=-k f\beta-\beta(f)\mathcal E.
$$

The scalar cochain $\beta(f)$ is closed and exact because $H^2(U,\mathcal O_U)=0$. Therefore the last term is exact. The marked degree-two cohomology injects into the unmarked one, so the same formula holds for $a_f$. The analogous formula on degree-one cohomology follows from $H^1(U,\mathcal O_U)=0$.

Equation (5) uses a genuine infinitesimal automorphism of the geometric deformation complex. An abstract negative $L_\infty$ model need not possess these positive-weight degree-zero elements with this action.

## Gauge covariance of curvature

Use a weight-preserving transferred $L_\infty$ model of the marked deformation complex. For brackets $l_j$, write its curvature and infinitesimal gauge vector as

$$
\mathcal K(y)=\sum_{r\ge1}\frac1{r!}l_r(y^r),\qquad
\mathcal G_a(y)=\sum_{r\ge0}\frac1{r!}l_{r+1}(a,y^r).
\tag{6}
$$

The $L_\infty$ identities imply the exact covariance identity

$$
d\mathcal K_y\bigl(\mathcal G_a(y)\bigr)
=\pm\sum_{r\ge0}\frac1{r!}
l_{r+2}(a,\mathcal K(y),y^r).
\tag{7}
$$

The sign depends on the convention for the gauge vector and will not matter. One direct derivation is to twist the brackets by $y$. Then $d\mathcal K_y=l_1^y$ on degree-one inputs, $\mathcal G_a(y)=l_1^y(a)$, and the curved $L_\infty$ identity $(l_1^y)^2(a)=\pm l_2^y(a,\mathcal K(y))$ is (7). This is the usual curvature/gauge formalism in [Getzler, *Lie theory for nilpotent $L_\infty$-algebras*, §4](https://arxiv.org/pdf/math/0404003). It remains valid after homotopy transfer; it is not an assertion that the higher brackets are $R$-multilinear.

Apply this identity along the ordinary polarized family. The constant-rank hypothesis permits weightwise splittings of the bounded coherent complexes representing its cohomology, hence relative homotopy transfer over a neighborhood, or over its formal completion. The ordinary family is the zero section $x=0$. Negative tangent coordinates $x$ take values in the vector bundle $V_1$ and have polynomial weight one. There are no other negative tangent coordinates by (2). The obstruction bundles in negative weight are $Q_k^*$.

The linear negative differential is zero in this relative cohomology model. Thus the weight-one obstruction is identically zero, including its derivatives in ordinary parameters. The negative curvature components have the form

$$
\kappa_k(z,x)\in Q_k(z)^*,\qquad
\kappa_k(z,\lambda x)=\lambda^k\kappa_k(z,x),\qquad k\ge2,
\tag{8}
$$

where $z$ denotes ordinary parameters. This relative formulation is essential: vanishing of a lower equation at one fiber would not imply vanishing of its ordinary derivative in (7).

The section $a_f$ is closed along $x=0$. Consequently its gauge vector there is zero. Along the negative slice, weight considerations show that its nonzero tangent components have only weight zero or minus one: they are respectively linear and quadratic in $x$. There is no positive tangent component, since that would have to be independent of $x$, and there is no tangent component of weight at most minus two by (2). Thus (7) only differentiates (8) in ordinary or $V_1$ directions.

## First surviving equation

Suppose that for some $n\ge2$ all equations of weight below $n$ vanish identically over the ordinary neighborhood. Project (7), with $a=a_f$, to obstruction weight $-(n-1)$.

The left side is zero: it differentiates the identically zero weight-$(n-1)$ curvature component, including its ordinary dependence. On the right side, every curvature component below weight $n$ is zero. A component of higher weight, or a weight-$n$ component with an additional negative input, has weight less than $-(n-1)$ and cannot contribute. The sole term is therefore the binary action on $\kappa_n$. Equation (5) gives

$$
\boxed{f\kappa_n(z,x)=0\quad\text{for every }f\in R_1(z).}
\tag{9}
$$

Ordinary inputs are absorbed by twisting along $z$ before the weight projection. Equivalently, (9) is computed at each ordinary base point in its relative cohomology model. No term involving an ordinary derivative of a lower equation is discarded unless that equation vanishes on the whole neighborhood.

The Serre dual of multiplication $f:Q_n^*\to Q_{n-1}^*$ is multiplication $f:Q_{n-1}\to Q_n$. Hence (9) places the first surviving equation in

$$
\boxed{\left(Q_n/(R_1Q_{n-1})\right)^*
=\left(B_n/(R_1B_{n-1}+R_nB_0)\right)^*.}
\tag{10}
$$

This is a statement about the first remaining equation after lower equations vanish. If lower equations survive, (7) retains their derivatives and curvature terms, and (9) is not justified.

## Successive vanishing and algebraization

Start with $n=2$. The relative weight-one equation is zero, and (3), (9) and (10) force $\kappa_2=0$ identically on the neighborhood. Repeat with $n=3$, then apply the automatic degree-four generation with $n=4$. Each use is legitimate because the preceding equations have now been proved identically zero throughout that same neighborhood. Thus

$$
\kappa_2=\kappa_3=\kappa_4=0.
\tag{11}
$$

The very ample jet cutoff gives $B_k=0$ for $k\ge5$, so no further obstruction target survives. Every $x\in V_1$ is therefore a Maurer–Cartan solution in the transferred model and gives a compatible formal deformation of the marked punctured cone. For a fixed nonzero $x$, use the equivariant arc $tx$ with $t$ of weight one.

Forgetting the markings and applying the filling and positive-grading algebraization from [negative-weight-extension-integration.md](negative-weight-extension-integration.md) produces the actual nonconical ample extension. The nonzero first-neighborhood class gives normal bundle $H$, and the accepted ample-extension theorem makes the fourfold canonical Gorenstein Fano. This proves the criterion.

## Application boundary

For an actual very ample minimum selector in the range $c_2(X)H<H^3$, the new ambient negative-tangent theorem provides the tangent vanishing in (2), and the absence of degree-one prime surfaces persists in an ordinary neighborhood as recorded in [generic-moduli-primary-obstruction.md](generic-moduli-primary-obstruction.md). The constant-rank condition can be arranged on its dense open locus. What remains unproved is (3), together with existence of a nonzero $V_1$ direction where needed.

If (3) holds and $V_1\ne0$ at such a general representative, the actual Fano extension places its Hodge numbers, and hence the original deformation class's Hodge numbers, in the accepted bounded extension sector. This is a genuine sufficient route to the desired conclusion. It does not prove that the two multiplication maps are always surjective, does not cover surviving weight-minus-two tangents, and does not make a merely nef-big selector very ample. The unrestricted Hodge-sum proposition remains unresolved.

The [degree-three Lefschetz generator bound](degree-three-lefschetz-generator-bound.md) sharpens the cubic input: for very ample $H$, $c_2(X)H<H^3$ and $V_2=0$, the marked generator dimension $g=\dim B_3/(R_1B_2+R_3B_0)$ satisfies $g\le\max(v_1-1,0)$. The [quartic analysis on the cubic zero locus](cubic-zero-quartic-obstruction.md) shows that $g\le2$ closes the quartic obstruction on every cubic zero. Combining them gives an actual normal-$H$ canonical Gorenstein Fano extension when $1\le v_1\le3$, provided the actual ordinary-family and constant-rank hypotheses hold, $V_i=0$ for every $i\ge2$, and $C_2=B_2/(R_1B_1+R_2B_0)=0$. Full degree-three generation is unnecessary for this corollary.

The remaining degree-two generation condition is isolated in [degree-two-multiplication-residue.md](degree-two-multiplication-residue.md), which gives exact curve-residue sequences and quantitative bounds for $C_2$. Those bounds do not prove $C_2=0$ universally, and Picard marking does not automatically remove the residue. Thus the combined corollary retains this explicit gap as well as its very ample and ordinary-family hypotheses.
