# A nef-big pencil criterion and a complete-map bound

Date: 2026-10-22. Status: new geometric deductions, using the accepted smooth movable realization and semiampleness inputs without a new audit. The new pencil argument adapts the destabilization method of Paoletti to a nef and big divisor; its conclusion is a nonbig integral movable class, rather than extension of the original pencil as a morphism on the original threefold.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $L$ be an integral nef big divisor with

$$
V=L^3,\qquad m=c_2(X)L>0,\qquad r=h^0(X,L).
$$

Nef-big vanishing and Riemann–Roch give

$$
2V+m=12r,\qquad m\in2\mathbf Z_{>0},\qquad V\le6r-1.
\tag{1}
$$

Assume the complete system $|L|$ has no fixed divisor. There are two uniform conclusions.

1. If its image has dimension two and a general member $S\in|L|$ is smooth, then either a smooth flop model of $X$ admits a fibration or

    $$
    \boxed{V\le53.}
    \tag{2}
    $$

2. If its map is generically finite of degree $\delta\ge7$, then

    $$
    \boxed{r\le20,\qquad V\le119.}
    \tag{3}
    $$

Both volume bounds put $X$ in the accepted birational and Hodge-bounded branch. These statements apply in particular to the positive intrinsic Chern minimizer considered in [minimal-chern-section-reduction.md](minimal-chern-section-reduction.md), but they do not require its minimality.

The substantive ingredient for (2) is the following lemma, stated more generally so that its role is explicit.

**Nef-big pencil lemma.** Let $X$ be a smooth projective threefold over $\mathbf C$, let $L$ be integral, nef and big, and let $S\in|L|$ be smooth and irreducible. Suppose $S$ has a nonconstant morphism $\varphi:S\to\mathbf P^1$, with fibre class $F$, and put $f=L\cdot F$. If

$$
\boxed{f<\sqrt{L^3}-1,}
\tag{4}
$$

then $X$ has a nonzero integral movable divisor $D$ satisfying

$$
LD^2=0,\qquad \operatorname{vol}(D)=0.
\tag{5}
$$

For a smooth Calabi–Yau threefold, the accepted rational movable realization and semiampleness inputs therefore give a fibred smooth flop model.

## Primary input and scope

[Paoletti, *Free pencils on divisors*, Theorem 3.1](https://arxiv.org/pdf/alg-geom/9303005#page=9), assumes that the ambient divisor is ample in dimension at least three and obtains an extension of the pencil under (4). That theorem does not directly cover a nef big $L$. We use its rank-two elementary transform and the Bogomolov instability statement in Theorem 2.3, then supply the perturbation, boundedness and nonbigness argument below.

The canonical-pencil decomposition used for (2) is [Beauville, *L’application canonique pour les surfaces de type général*, §1.1 and Lemma 1.2](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf#page=3). His Proposition 2.1 gives a free pencil of genus at most five when $\chi(\mathcal O_S)\ge21$. The stronger threefold identity (1) permits an earlier threshold here; we derive it directly.

For (3), we use the usual degree inequality for an irreducible projective variety in its linear span, recorded as $(*)$ in [Eisenbud–Green–Hulek–Popescu, *Small Schemes and Varieties of Minimal Degree*, p. 1](https://arxiv.org/pdf/math/0404517#page=1).

## Movable degree control

Two elementary intersection facts will be used in the new pencil lemma. If $D$ is a rational movable class, $E$ is an effective rational divisor and $B$ is nef, then

$$
BDE\ge0.
\tag{6}
$$

Indeed, take a general member of a movable multiple of $D$ avoiding the prime components of $E$ and intersect properly. The resulting curve cycle is effective. Continuity gives the corresponding closed-cone assertion.

Since $L$ is big, choose a rational ample $A_0$ and an effective rational $E_0$ with $L\equiv A_0+E_0$. For any movable $D$, (6) gives

$$
L^2D\ge LA_0D\ge A_0^2D.
\tag{7}
$$

Thus a bound for $L^2D$ bounds a fixed ample degree. An ample-degree slice of the pseudoeffective divisor cone is compact, so it contains only finitely many integral numerical classes. For a direct coordinate argument, take an integral ample multiple $B$ of $A_0$ and a divisor basis $e_i$. Choose $k$ with $kB\pm e_i$ ample. Then $|Be_iD|\le kB^2D$ on the pseudoeffective cone, while the Hodge index theorem makes the linear functionals $Be_i$ a coordinate system.

A second consequence is

$$
D\text{ big and movable}\quad\Longrightarrow\quad LD^2>0.
\tag{8}
$$

To see this, write $D\equiv A_1+E_1$ with $A_1$ ample rational and $E_1$ effective. Equation (6) and nefness give

$$
LD^2=LDA_1+LDE_1
\ge LA_1^2+LA_1E_1
\ge LA_1^2>0.
$$

The final inequality holds because $L$ is nonzero and nef. These arguments use actual movability; they do not apply to arbitrary effective divisors.

## Destabilization near the nef class

Let $i:S\hookrightarrow X$, put $A=\varphi^*\mathcal O_{\mathbf P^1}(1)$, and let $W\subset H^0(S,A)$ be the two-dimensional generating pencil. Form the elementary transform

$$
0\longrightarrow\mathcal E
\longrightarrow W\otimes\mathcal O_X
\longrightarrow i_*A
\longrightarrow0.
\tag{9}
$$

Because $S$ is a smooth Cartier divisor and $A$ is a line bundle generated by $W$, the kernel is a rank-two vector bundle. Its Chern classes and discriminant are

$$
c_1(\mathcal E)=-L,\qquad c_2(\mathcal E)=[F],
\qquad \Delta(\mathcal E)=L^2-4[F].
\tag{10}
$$

Write $V=L^3$. Since $\sqrt V-1\le V/4$, hypothesis (4) implies $\Delta(\mathcal E)L=V-4f>0$.

Fix an integral ample $H$ and choose positive rational $\epsilon\downarrow0$. The rational polarization $H_\epsilon=L+\epsilon H$ is ample, and $\Delta(\mathcal E)H_\epsilon>0$ for all sufficiently small $\epsilon$. Apply rank-two Bogomolov instability after clearing its denominator. There is a saturated invertible subsheaf

$$
\mathcal O_X(-D_\epsilon)\subset\mathcal E
$$

with $D_\epsilon$ integral and

$$
(L-2D_\epsilon)H_\epsilon^2>0,
\qquad
(L-2D_\epsilon)^2H_\epsilon
\ge\Delta(\mathcal E)H_\epsilon.
\tag{11}
$$

The second inequality follows also from the codimension-two effective scheme in the rank-one quotient of the destabilizing sequence.

The inclusion into $W\otimes\mathcal O_X\simeq\mathcal O_X^2$ is saturated as well. Any common divisorial zero of its two sections must lie on $S$, since (9) is an isomorphism off $S$. Saturation inside $\mathcal E$ and the local elementary-transform form along the irreducible divisor $S$ show that a common divisor would give an inclusion $\mathcal O_X(L-D_\epsilon)\subset\mathcal O_X^2$. This would make $D_\epsilon-L$ effective, contradicting the first inequality in (11).

Consequently the two resulting sections of $\mathcal O_X(D_\epsilon)$ have no common divisor. They are independent: otherwise their lack of a common divisor would give a constant nonzero vector in $W$ whose section of $A$ vanishes identically, contrary to the definition of the pencil. Hence $D_\epsilon$ is a nonzero integral movable class. Its two sections define an effective codimension-two base scheme $Z_\epsilon$ with

$$
D_\epsilon^2=[Z_\epsilon].
\tag{12}
$$

The first inequality in (11) bounds the degree:

$$
0<L^2D_\epsilon
\le H_\epsilon^2D_\epsilon
<\tfrac12 LH_\epsilon^2.
\tag{13}
$$

All mixed intersections used in the middle inequality are nonnegative. The right side stays bounded as $\epsilon\downarrow0$. Equation (7) and compactness of an ample-degree slice therefore leave only finitely many numerical classes for $D_\epsilon$.

Pass to a subsequence with one fixed numerical class $D$, represented by any one of these actual integral movable pencil divisors. Taking limits in (11) gives

$$
0<a:=L^2D\le V/2,
\qquad
f\ge a-b,\qquad b:=LD^2\in\mathbf Z_{\ge0}.
\tag{14}
$$

The nonnegativity of $b$ follows from (12) and nefness of $L$. The nef limit of the Hodge index inequality gives

$$
a^2\ge Vb.
\tag{15}
$$

If $b\ge1$, equations (14)–(15) imply $\sqrt V\le a\le V/2$ and

$$
f\ge a-b\ge a-\frac{a^2}{V}\ge\sqrt V-1.
\tag{16}
$$

For the last inequality, $a-a^2/V$ is increasing on the indicated interval. This contradicts (4). Therefore $b=0$. Equation (8) excludes bigness of $D$, proving the nef-big pencil lemma.

This proof allows the pencil on $X$ to have a base curve annihilated by $L$. Amplitude would exclude such a curve, as in Paoletti’s extension theorem. Here it suffices that $D$ is movable and nonbig: on a smooth Calabi–Yau threefold, [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) and accepted semiampleness turn it into a proper fibration after smooth flops.

## A smooth canonical section of a surface image

Assume that the image of $|L|$ has dimension two and that a general $S\in|L|$ is smooth. Bertini irreducibility applies since the system has no fixed divisor and is not composed with a pencil. Adjunction and nef-big vanishing give

$$
K_S=L|_S,\qquad K_S^2=V,
\qquad q(S)=0,\qquad p_g(S)=r-1,
\qquad\chi(\mathcal O_S)=r.
\tag{17}
$$

For completeness, $q(S)=0$ follows from $0\to\mathcal O_X(-L)\to\mathcal O_X\to\mathcal O_S\to0$ and $H^2(X,\mathcal O_X(-L))\simeq H^1(X,\mathcal O_X(L))^*=0$. The canonical restriction sequence and $H^1(X,\mathcal O_X)=0$ identify the complete canonical system of $S$ with the restriction of $|L|$.

The surface is minimal of general type because $K_S$ is nef and big. Its canonical image is a curve, obtained by intersecting the surface image of $X$ with the corresponding hyperplane. Since $q(S)=0$, the connected canonical pencil has rational base. Write

$$
K_S\sim Z+aF,\qquad a=p_g(S)-1=r-2,
\tag{18}
$$

where $Z$ is the fixed part and $F$ is a general member of the moving pencil on $S$. Initially that pencil may have base points. Movability on the surface and nefness of $K_S$ give

$$
V\ge a^2F^2,\qquad V\ge a(K_SF),\qquad F^2\in\mathbf Z_{\ge0}.
\tag{19}
$$

If $r\le9$, equation (1) gives $V\le53$. Suppose $r\ge10$. Then

$$
a^2=(r-2)^2>6r-1\ge V.
$$

Equation (19) forces $F^2=0$, so the moving pencil has no base points. Its general fibre is smooth. Adjunction and (19) now give

$$
f:=L\cdot F=K_SF=2g(F)-2>0,
\qquad
f\le\frac{6r-1}{r-2}<8.
\tag{20}
$$

Thus $f$ is an even integer at most six. If $V>49$, then $f<\sqrt V-1$, and the nef-big pencil lemma supplies a fibred smooth flop model. Therefore, in the nonfibred case, $r\ge10$ gives the sharper bound $V\le49$. Together with the $r\le9$ case, this proves (2).

The smooth-section hypothesis remains explicit. Resolving a singular member changes its canonical divisor by discrepancies; it does not automatically preserve the equalities in (17)–(18). This note neither asserts that every relevant system has a smooth member nor treats arbitrary singular canonical sections.

## A complete map of degree at least seven

Suppose the complete map is generically finite of degree $\delta$ onto the integral threefold $Z\subset\mathbf P^{r-1}$. Resolve its base ideal and write

$$
\pi^*L=M+E,
$$

with $M$ base point free and $E$ effective. Volume monotonicity and nefness give

$$
V\ge M^3=\delta\deg Z.
$$

Completeness makes the image nondegenerate, so $\deg Z\ge r-3$. Combining with (1),

$$
\delta(r-3)\le V\le6r-1,
\qquad
(\delta-6)r\le3\delta-1.
\tag{21}
$$

For $\delta\ge7$, the right-hand ratio is

$$
r\le\frac{3\delta-1}{\delta-6}
=3+\frac{17}{\delta-6}\le20.
$$

Equation (1) then yields $V\le119$, proving (3). This argument needs no smooth member of $|L|$.

## Remaining map branch

For the fixed-divisor-free Chern-minimizing system of [minimal-chern-section-reduction.md](minimal-chern-section-reduction.md), the map analysis now gives actual uniform bounded-volume or fibred branches beyond the complete-pencil case. A putative unbounded nonfibred sequence must retain either a surface image whose general divisor cannot be used as a smooth canonical section, or a generically finite complete map of degree at most six.

The first residual branch requires control of the singular section and its discrepancies, or a substitute for the surface-pencil construction. The second requires information beyond the degree lower bound for its image. Neither gap is a consequence of the earlier Hilbert-basis or intrinsic-Chern finiteness statements, and no unrestricted Hodge bound is asserted.

## Follow-up

The [canonical-section extension](canonical-section-pencil-descent.md) now allows a normal Du Val general member, with volume bound 83 for positive Chern pairing and 84 when zero pairing is allowed. It also proves rational connectedness of large-section images in degrees four through six; the [bounded-degree morphism theorem](bounded-degree-rationally-connected-map.md) closes those branches when the system is globally generated. The [minimum-volume selector](section-preserving-volume-replacement.md) has no fixed divisor above volume six.

The [reflexive normalization-pencil criterion](reflexive-normalization-pencil-criterion.md) further allows a rational pencil on a resolution of an arbitrary integral member, without descent or a smoothness hypothesis. Its sufficient inequality is $f+\delta_L<\sqrt{L^3}-1$, where $\delta_L$ is the polarization degree of the normalization-defect cycle. For a normal member, $\delta_L=0$. Direct nef Bogomolov instability gives the same nonbig movable class, and a normal whole even-cover anti-divisor consequently lies in the fibred bounded branch.
