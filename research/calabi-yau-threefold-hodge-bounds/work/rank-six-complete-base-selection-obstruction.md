# Rank-six complete-base selection obstruction

Date: 2026-10-23. Status: new deductions, pending separate mathematical review. A rank-five or rank-six relation whose coordinate ideal has the same integral closure as the complete base ideal reduces to rank three or four when $c_2H\ge2H^3$ and $H^3>168$. For a minimum positive movable-volume polarization on a nonfibred class, ranks three and four are excluded at arbitrary Picard rank. Consequently every low-rank relation in the remaining high-volume class must fail the complete-base reduction condition. This is a selection obstruction, not a proof that a suitable relation can always be selected.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Let $H$ be nef and big, with no fixed prime divisor, and suppose its complete system is birational. Put

$$
d=H^3,\qquad c=c_2(X)H\ge2d,\qquad
r=h^0(X,H)=\frac{2d+c}{12},\qquad
j=\frac{c-2d}{4}=3r-d\ge0.
\tag{1}
$$

Suppose a quadratic relation of rank five or six has coordinate space $W\subset H^0(X,H)$, with base ideal $J$. Let $I$ be the complete base ideal. Then

$$
\boxed{\overline J=\overline I
\quad\Longrightarrow\quad
d\le168\ \text{or an actual rank-three or rank-four relation exists in }H^0(X,H).}
\tag{2}
$$

There is no Picard-rank, very-ampleness, local-complete-intersection, reduced-base or smooth-product assumption in (2).

In particular, let $H$ be a smooth nef representative of the minimum positive integral movable volume in a class with no fibred smooth flop model. The accepted [minimum-volume birationality theorem](minimum-volume-birationality.md) supplies the complete-system assumptions when $d\ge730$. Ranks at most four are excluded for this selector by the argument below. If also $c\ge2d$, the basic determinantal count produces a relation of rank five or six, but

$$
\boxed{\text{every such relation has }\overline J\ne\overline I.}
\tag{3}
$$

Thus an expected-dimensional, generically reduced rank-six relation component cannot occur in this remaining class. The precise scheme-theoretic statement appears at the end; components whose general member has rank five are retained explicitly.

## Resolved complete system

Assume $\overline J=\overline I$ and choose a smooth common principalization

$$
\pi:Y\to X,\qquad
I\mathcal O_Y=J\mathcal O_Y=\mathcal O_Y(-F),\qquad
M=\pi^*H-F.
$$

The divided coordinates generate $M$, and completeness gives $H^0(Y,M)=H^0(X,H)$. Hence $M$ is free and big and its complete map is birational. Write

$$
m=M^3>0,\qquad \beta=d-m\ge0,\qquad
t=\frac{K_YM^2}{2}.
\tag{4}
$$

The [resolved canonical product theorem](rank-eight-resolved-canonical-product.md#canonical-moving-cube-and-fixed-part-intersection) contains a complete-system argument independent of rank eight. On a general smooth $T\in|M|$, it gives

$$
P=M|_T,\qquad D=K_Y|_T\ge0,\qquad K_T=P+D,
$$

$$
q(T)=0,\qquad p_g(T)=r-1,\qquad
H^0(T,K_T)=\delta_D H^0(T,P),\qquad h^0(T,P)=r-1.
\tag{5}
$$

Thus $D$ is the entire canonical fixed divisor, including every exceptional multiplicity. The same argument uses a birational canonical curve and Castelnuovo's bound to prove, whenever $r\ge16$,

$$
\boxed{0\le\beta\le10-j,\qquad
0\le t\le20-2j-2\beta.}
\tag{6}
$$

The earlier note used $d\ge730$ to ensure the needed curve range. Its proof only needs $p_g(T)\ge15$: for $3p_g-7\le m\le3p_g+3$, the quotient in the Castelnuovo division is then three. This is precisely $r\ge16$. When $r\le15$, equation (1) already gives $d\le45$, within (2).

We will also need the exact cohomology correction

$$
\boxed{h^1(Y,M)=t,\qquad h^2(Y,M)=h^3(Y,M)=0.}
\tag{7}
$$

Here is a derivation. Equation (5), together with freeness of $P$, implies $h^0(T,\mathcal O_T(D))=1$. Indeed, multiply a section of $D$ by a section of $P$ nonzero at the generic point of each component of $D$; the fixed-part identity forces divisibility by the defining section of $D$. Their ratio is a global regular function and is constant. Surface Riemann–Roch gives

$$
\chi(T,P)=r-t,
\qquad h^0(P)=r-1,\qquad h^2(P)=h^0(D)=1,
$$

so $h^1(P)=t$. Restriction $0\to\mathcal O_Y\to M\to P\to0$ and $H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0$ give $h^1(Y,M)=t$. The map $H^2(P)\to H^3(\mathcal O_Y)$ is an isomorphism: its dual restricts the defining canonical section of $K_Y$ to the defining section of $D$. Therefore $H^2(Y,M)=0$. Finally $H^3(Y,M)=0$, since an effective divisor of class $K_Y-M$ would have intersection $-d$ with the nef class $(\pi^*H)^2$. This proves (7), and also proves the integrality of $t$ without an unstated parity assumption.

## The resolved spinor pair

The divided rank-six coordinates give a morphism

$$
f:Y\to Q^4\simeq\operatorname{Gr}(2,4),\qquad f^*\mathcal O_{Q^4}(1)=M.
$$

For rank five the image lies in a smooth hyperplane quadric $Q^3\subset Q^4$. In both cases the image has dimension three because $M^3>0$. Pulling back the two spinor bundles gives globally generated rank-two bundles $E,G$ with

$$
\det E=\det G=M,\qquad E^*=E(-M),\qquad G^*=G(-M),
$$

$$
0\to E^*\to\mathcal O_Y^4\to G\to0,
\qquad
0\to G^*\to\mathcal O_Y^4\to E\to0.
\tag{8}
$$

Their second Chern classes satisfy

$$
c_2(E)+c_2(G)=M^2,\qquad
c_2(E)M=c_2(G)M=\frac m2.
\tag{9}
$$

The equality of the two intersection numbers follows by pushing the three-dimensional image cycle to $Q^4$: it is a multiple of the hyperplane class, and the two ruling-plane classes have equal degree against its square. Equivalently, global generation makes the two third Segre numbers nonnegative, whereas their sum is zero by the first equality in (9). Thus

$$
s_3(E)=M^3-2Mc_2(E)=0,
\qquad s_3(G)=0.
\tag{10}
$$

Also $H^0(E^*)=H^0(G^*)=0$. A nonzero section, viewed in the canonical trivial bundle in (8), is a nonzero constant vector and nowhere vanishing. It would give a quotient of the corresponding rank-two bundle onto $\mathcal O_Y$, making its second Chern class zero, contrary to (9). In particular the four canonical sections of each bundle are independent.

## Exact Euler correction

Completeness gives the global analogue of (5):

$$
H^0(Y,K_Y+M)=\delta_{K_Y} H^0(Y,M).
\tag{11}
$$

The proof is the sandwich of section spaces $H^0(M)\subset H^0(K_Y+M)\subset H^0(K_Y+\pi^*H)$, whose two outer spaces have dimension $r$. Wedge products with two generating sections of either rank-two bundle now show

$$
H^0(E(K_Y))=H^0(E),\qquad
H^0(G(K_Y))=H^0(G).
\tag{12}
$$

Indeed, a wedge of a twisted and an untwisted section lies in (11). At the generic point of each component of $K_Y$, use two global sections forming a local basis and divide by the full local equation of $K_Y$. This removes every possible pole of the twisted section.

Write

$$
n=h^0(E),\qquad v=h^0(G),\qquad
b_E=h^1(E),\qquad b_G=h^1(G).
$$

Twisting (8) by $K_Y$, applying (12), and using $H^1(K_Y)=0$, Serre duality gives

$$
h^2(E)=v-4,\qquad h^2(G)=n-4,
\qquad h^3(E)=h^3(G)=0.
\tag{13}
$$

For the final vanishing, a section of $E^*(K_Y)$ maps to $\delta_{K_Y}$ times a constant vector in $H^0(K_Y)^4$. Canceling this common factor in the canonical map identifies it with a section of $E^*$, which is zero. The other bundle is identical.

Put $K=K_Y$ and $c_2Y=c_2(T_Y)$. Since $\chi(\mathcal O_Y)=0$ and the bundles have rank two, (9) gives

$$
\operatorname{ch}(E)+\operatorname{ch}(G)
=4+2M+0\ \text{in codimension two}-\frac{M^3}{6}
\ \text{in codimension three}.
$$

Threefold Riemann–Roch consequently gives

$$
\begin{aligned}
\chi(E)+\chi(G)&=\frac{M(K^2+c_2Y)}6-\frac m6,\\
\chi(M)&=\frac m6-\frac{KM^2}{4}
+\frac{M(K^2+c_2Y)}{12}.
\end{aligned}
$$

Using (7), $\chi(M)=r-t$, and hence

$$
\boxed{\chi(E)+\chi(G)=2r-\frac m2-t.}
\tag{14}
$$

The individual Euler characteristics need not be equal on $Y$. Their sum is the invariant needed here. Combining (13)–(14) yields the exact identity

$$
\boxed{4r-m-2t
=4(n+v-4)-2(b_E+b_G).}
\tag{15}
$$

If both bundles have only their four canonical sections, (15) gives $4r-m-2t\le16$. For $r\ge16$, substitute $m=3r-j-\beta$ and (6) to obtain

$$
\boxed{r+5j+5\beta\le56,\qquad
d\le168-16j-15\beta\le168.}
\tag{16}
$$

The case $r\le15$ already has $d\le45$. Thus $d>168$ forces at least one resolved spinor to have a fifth section.

## An extra zero-Segre section produces lower rank

The following geometric observation replaces the primitive Picard argument in the older four-section theorem.

Let $B$ be a globally generated rank-two bundle on a smooth projective threefold $Y$ with $q(Y)=0$, and put $L=\det B$. Assume $L$ is big,

$$
H^0(B^*)=0,\qquad
L^3-2Lc_2(B)=0,\qquad Lc_2(B)>0.
\tag{17}
$$

Then

$$
\boxed{h^0(B)\ge5\quad\Longrightarrow\quad
\text{a rank-three or rank-four relation in }H^0(Y,L).}
\tag{18}
$$

First suppose $B$ has a subpencil. Saturate the rank-one image of two generically dependent independent sections. The result is a line bundle $A$ with at least two sections and a quotient $\mathcal I_Z(C)$ with $A+C=L$. The quotient is globally generated; $H^0(B^*)=0$ rules out $h^0(C)=1$, since that would make $C$ trivial and give a map $B\to\mathcal O_Y$. Thus $h^0(C)\ge2$ as well. Products of two sections from each factor satisfy their determinant relation. Their span has dimension at least three by the elementary no-zero-products dimension bound. If the span is four the relation has rank four; if it is three its image is a nondegenerate integral plane conic and the relation has rank three. This proves (18) in the subpencil case.

Now assume there is no subpencil. Put $V=H^0(B)$ and $N=\dim V\ge5$. The determinant map has no decomposable nonzero element in its kernel, so its image has dimension at least $2N-3$. Evaluation gives a three-dimensional classifying image $Z\subset\operatorname{Gr}(2,V)$, since its Plücker pullback is the big $L$.

On $\mathbf P_Y(B)$, write $\xi$ for the tautological class. The projective bundle formula and (17) give

$$
\int\xi^4=0,\qquad
\int\xi^3\pi_B^*L=L^3-Lc_2(B)>0.
$$

The tautological image $R\subset\mathbf P(V^*)$ is therefore a nondegenerate threefold, covered by the three-dimensional family of lines $Z$. The classical Segre theorem, stated in [Mezzetti–Portelli, Introduction, pp. 1–2](https://arxiv.org/pdf/math/0003213#page=2), makes $R$ a quadric or a threefold ruled by a curve of planes. A covering component of dimension four would make $R$ a linear $\mathbf P^3$, contrary to nondegeneracy for $N\ge5$.

Use the refinement proved in the [canonical section argument](clean-vertex-canonical-section-bound.md#tautological-image): either $R$ is a smooth quadric threefold, or the general line of $Z$ lies in one plane of a curve of ruling planes. Its proof requires neither primitivity nor a finite map from $Y$. Briefly, a general transverse line lifts with tautological degree one to the normalized universal plane scroll. Covering by such lines forces its base to be $\mathbf P^1$ and its three splitting degrees to be at most one. The only possibilities with at least five sections are $(1,1,1)$ and $(1,1,0)$. The first has only a two-dimensional transverse-line family; the second is a rank-four quadric whose other plane ruling contains those lines. Singular integral quadrics are handled by their plane rulings as well.

If $R$ is a smooth quadric threefold, its line variety is $\mathbf P^3$, with Plücker bundle $\mathcal O_{\mathbf P^3}(2)$. Thus $L=2A$ for the pullback $A$ of $\mathcal O(1)$. Two independent sections $u_0,u_1$ of $A$ give the independent sections $u_0^2,u_0u_1,u_1^2$ of $L$ and a rank-three relation.

In the ruling case, denote the normalization of the ruling parameter by $C$. The line family in a general ruling plane is a Plücker plane $\Lambda_c$. The image $Z$ spans dimension at least $2N-4\ge6$, whereas two general planes $\Lambda_c,\Lambda_{c'}$ span at most five. A Plücker hyperplane therefore contains both planes without containing $Z$.

Resolve the dominant rational parameter map $Y\dashrightarrow C$. Since irregularity is a birational invariant, pullback of one-forms implies $g(C)=0$. Hence $C\simeq\mathbf P^1$. On this resolution the two general full fibre divisors are linearly equivalent to a basepoint-free pencil $A$, and the pulled-back hyperplane section contains their sum. Thus

$$
\mu^*L-2A\sim G\ge0.
$$

Multiplying $u_0^2,u_0u_1,u_1^2$ by the defining section of $G$ gives three independent sections of $\mu^*L$ with a rank-three relation. They descend through $H^0(\mu^*L)=H^0(L)$. This proves (18) without a Picard-number assumption.

Apply (18) to the spinor having a fifth section in (16). Identify $H^0(Y,M)$ with $H^0(X,H)$ and multiply evaluated quadratic identities by the square of the fixed section of $F$. The resulting rank-three or rank-four relation is an actual relation in the original polarization. This proves (2).

## What regeneration does to the vertex

There is an exact simplification of the proposed finite-vertex regeneration on $Y$. For either spinor, four general global sections have rank-at-most-one locus of expected codimension three. Global generation and generic transversality make it finite and reduced, or empty; the lower-rank stratum is absent. Thom–Porteous gives its degree as

$$
\int_Yc_3(-E^*)=\int_Ys_3(E)=0.
$$

Therefore four general sections already generate everywhere. Five sections do so as well.

When there is no subpencil and there are at least five sections, the [five-section determinant lemma](global-section-quadric-regeneration.md#five-sections-produce-six-independent-determinants) makes the six determinants of a general four-space independent. They define a genuine rank-six relation and have no base on $Y$. On $X$, their pulled-back coordinate ideal is again $\mathcal O_Y(-F)$, so its integral closure is the complete base ideal. This preserves the full base on $X$; it does not replace a complete base curve by finitely many points. In the high-volume minimum setting, (2) excludes this situation altogether.

Thus the finite-vertex valuation bounds cannot be inserted merely because general evaluation has expected codimension three. Here the expected zero-cycle has degree zero, and the unresolved base is the exceptional divisor already required to resolve the complete system.

## A minimum movable selector has no rank at most four

Let $H$ attain the minimum positive integral movable volume

$$
v_X=\min\{\operatorname{vol}(A):
0\ne A\in\overline{\operatorname{Mov}}^1(X)\cap N^1(X)_{\mathbf Z}\},
\qquad H^3=v_X,
$$

in a class with no fibred smooth flop model. The accepted [movable realization and minimum argument](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) makes every nonzero integral movable class big, with volume at least $v_X$.

A rank-four relation can be written

$$
s_{00}s_{11}=s_{01}s_{10}
$$

with four independent sections. Remove their divisorial common part $A\ge0$ and resolve the remaining coordinate base. The resolved map lands in the Segre surface $\mathbf P^1\times\mathbf P^1$, whose hyperplane class is $(1,1)$. Pushing the two ruling pencils down to the smooth $X$ gives integral movable divisor classes $D_1,D_2$ with

$$
H\sim A+D_1+D_2.
\tag{19}
$$

Both pencils are nonconstant: a constant projection would place the four-coordinate image in a ruling line and contradict their independence. Thus $D_1,D_2$ are nonzero. General fibres on the resolution contain no exceptional prime, so their pushdowns give the asserted moving classes. The common divisor $A$ is retained; the argument does not assume that this coordinate subsystem has no fixed divisor.

Similarly, a rank-three relation maps to a smooth conic. Its hyperplane line bundle has degree two on its normalization $\mathbf P^1$, giving

$$
H\sim A+2D,\qquad A\ge0,
\quad D\text{ a nonzero integral movable class}.
\tag{20}
$$

Volume monotonicity and the Brunn–Minkowski inequality for the cube root of volume give, in the rank-four case,

$$
v_X=\operatorname{vol}(H)
\ge\operatorname{vol}(D_1+D_2)
\ge\left(\operatorname{vol}(D_1)^{1/3}
+\operatorname{vol}(D_2)^{1/3}\right)^3
\ge8v_X,
$$

a contradiction. Equation (20) gives the same contradiction by homogeneity. Ranks one and two are impossible because the section ring is a domain. This excludes every nonzero rank-at-most-four quadratic relation at arbitrary Picard rank.

## Low-rank existence and forced selection defect

For nef big $H$, vanishing and Riemann–Roch give

$$
h^0(X,2H)=d+2r.
$$

Let $\mathcal A$ be the image of the multiplication map

$$
\mu:\operatorname{Sym}^2H^0(X,H)\to H^0(X,2H),
\qquad \delta=h^0(X,2H)-\dim\mathcal A\ge0.
$$

The projective rank-at-most-six locus has dimension $6r-16$, so the standard linear-section bound gives

$$
\dim\left(\mathbf P\ker\mu\cap\{\operatorname{rank}\le6\}\right)
\ge4r-d-16+\delta
=\frac{c-d-48}{3}+\delta.
\tag{21}
$$

In the minimum setting with $d\ge730,c\ge2d$, this is positive. The preceding exclusion makes every relation it supplies rank five or six. Combining (2) with $d>168$ proves (3).

There is a precise tangent consequence. Let $\mathcal Z_6$ be the scheme-theoretic intersection of $\mathbf P\ker\mu$ with the smooth stratum of rank exactly six. Its expected dimension is

$$
e_6=6r-16-\dim\mathcal A=4r-d-16+\delta.
$$

At a rank-six relation with support $W$, the affine tangent space to the rank stratum is $W H^0(X,H)$. Thus

$$
\dim T_{[q]}\mathcal Z_6
=6r-16-\dim\mu\bigl(W H^0(X,H)\bigr).
\tag{22}
$$

If the multiplication image in (22) were all of $\mathcal A$, the local coordinate ideals would satisfy $JI=I^2$, hence $J$ would be a reduction of $I$. This is the same determinant-integrality argument as in the [rank-eight tangent criterion](rank-eight-tangent-base-selection.md#local-ideal-consequence), with support dimension six. Equation (3) excludes it. Therefore every rank-six point satisfies

$$
\boxed{\dim T_{[q]}\mathcal Z_6\ge e_6+1.}
\tag{23}
$$

At the generic point of a generically reduced component, characteristic zero gives smoothness after removing other components. Hence every nonempty irreducible component of $\mathcal Z_6$ either has dimension greater than $e_6$ or is generically nonreduced.

Equation (21) does not prove that $\mathcal Z_6$ is nonempty. The low-rank locus can have components whose general relation has rank five. Every such relation still fails base reduction by (3). On the exact-rank-five stratum the corresponding expected dimension is

$$
e_5=5r-11-\dim\mathcal A=3r-d-11+\delta=j-11+\delta,
$$

and the same tangent implication holds. When this expected dimension is negative, an excess-dimension statement has no additional force. No rank-five-to-six production is asserted without the extra-section hypothesis that was used above.

## Remaining issue

The resolved complete-base mechanism now gives a strict obstruction rather than a selectable generic model: in the unbounded minimum class, the rank-five and rank-six relations guaranteed by the dimension count must have an extra coordinate base in the sense of integral closure. This includes scheme structure and divisorial valuation orders, not merely additional points of support.

The proof does not bound that extra base, turn the projection into a proper map from the Calabi–Yau threefold, or control generic covering degree. Its new conclusions are the rank reduction (2), the exact exceptional Euler correction (15), and the forced tangent defect (23). A further argument must control the inevitable failure of base reduction or bypass it. The original uniform Hodge-bound proposition remains unresolved.

## Exact-rank existence follow-up

The [degree-divisibility theorem](rank-six-relation-degree-divisibility.md) now removes the rank-five-only possibility in the high-Chern minimum-selector range. If $r\ge19$, the rank-at-most-six linear section cannot be supported entirely on rank five: its degree has too small a two-adic valuation for the square root of the hyperplane bundle on that odd-rank locus. A genuine rank-six family of dimension at least $r+j+\delta-16$ therefore exists, including for a nonfree complete selector and despite excess or nonreduced intersections. The extra-base and tangent-defect conclusions above still apply to it; no favorable coordinate-base structure follows automatically.
