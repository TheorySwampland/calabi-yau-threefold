# Rational nonnormal type-III obstruction

Date: 2026-10-16; scope corrected 2026-10-27. Status: new exploration result, pending independent mathematical review. The calculation concerns the explicit smooth-centre rational nonnormal conic geometry below and proves nonsmoothability on every projective smoothing component in that scope. It does not identify the entire global deformation germ of the compact target or classify arbitrary nonnormal primitive divisors.

## Statement

Let $f:X\to Y$ be a primitive type-III contraction from a smooth projective strict Calabi–Yau threefold in the explicit smooth-centre nonnormal conic scope of [the conductor theorem](nonnormal-type-iii-conductor.md#result). Thus $f$ is the ordinary blowup of a smooth centre, $E\to C$ is a flat plane-conic bundle with generic geometric fibre a line pair, and its normalization and conductor have the geometry stated below. Suppose the normalization is ruled over a rational curve. Then $C\simeq\mathbf P^1$, the normalization cover has two branch points, and $E\simeq\overline F_{3;2}$ with $E^3=7$.

Nonnormality and a rational normalized ruling alone do not supply these hypotheses. [Brown–Wemyss, Proposition 9.14 and Remark 9.17](https://arxiv.org/pdf/2610.31073#page=50) invalidate the unrestricted smooth-centre classification through a local algebraic blowup; no compact realization is asserted there.

The formal neighbourhood $\widehat Y_C$ has a miniversal formal deformation with base

\[
\boxed{
\operatorname{Spf}
\frac{\mathbf C[[A,B,p,q]]}
{(A^2,B^2,pA+qB)}.
}
\tag{1}
\]

Every deformation over a reduced formal base retains a singular curve. In particular, $Y$ has no projective smoothing, on any component of its deformation space.

Together with [nonnormal type-III conductor and smoothing](nonnormal-type-iii-conductor.md), this removes the rational degree-seven residual within the standard nonnormal conic scope. The previous result gives positive gain on every component when the normalization curve has larger genus than the image curve, and deformation equivalence in its elliptic étale case. These statements do not exhaust singular-centre primitive Type III contractions.

## Geometric input

The normalization is $S\simeq\mathbf F_3$. Its conductor is the negative section, mapping two-to-one to the smooth double curve of $E$, which in turn maps isomorphically to $C$. The cover of $C$ has two simple branch points, corresponding to the two double-line fibres of $E\to C$. Elsewhere the conic fibres are pairs of lines. The target has generic transversal $A_2$ singularities, and $f$ is the blowup of the reduced curve $C$.

The normalization, double cover, and exceptional surface are the specific rational nonnormal conic case in [Wilson, *Symplectic Deformations of Calabi–Yau Threefolds*, §4, p. 22](https://arxiv.org/pdf/alg-geom/9707007#page=22). The assumed blowup and hypersurface presentation are used in [Gross, *Primitive Calabi–Yau Threefolds*, proof of Theorem 1.4, pp. 7–8](https://arxiv.org/pdf/alg-geom/9512002#page=7). [Gross, Example 1.5, p. 11](https://arxiv.org/pdf/alg-geom/9512002#page=11) confirms that this exceptional geometry is genuine, without making it an exhaustive nonnormal classification.

No global deformation is inferred from Wilson's smoothing of a neighbourhood of $E$ or from the almost-complex patching used for his Gromov–Witten calculation.

## Branch-point equation

At a branch point, the target has the exact analytic normal form

\[
u^2-tv^2+w^3=0,
\qquad C=\{u=v=w=0\}.
\tag{2}
\]

To prove this, choose a local hypersurface presentation along $C$. The normal quadratic form has rank one at the branch point and rank two nearby. Its discriminant has a simple zero. The parameterized Morse lemma in the nondegenerate variable therefore puts the equation into $u^2+G(v,w,t)$ with quadratic part $-tv^2$ and with $w$ the remaining normal direction.

The coefficient of $w^3$ is nonzero. Otherwise the blowup of $C$ would be singular at the point of the exceptional conic corresponding to this direction: the quadratic derivatives, its base derivative, and the exceptional-coordinate derivative would all vanish there. This uses smoothness of $X$.

Weierstrass preparation in $w$, followed by multiplication by a unit and a square-root rescaling of $u$, gives

\[
u^2+w^3+a_2(v,t)w^2+a_1(v,t)w+a_0(v,t).
\]

The singular curve and its quadratic form imply $a_2\in(v)$ and $a_1,a_0\in(v^2)$. Removing the $w^2$ term preserves these divisibilities. The remaining expression is

\[
u^2+w^3+v^2\bigl(b(v,t)+c(v,t)w\bigr),
\]

with $\partial b/\partial t$ nonzero at the origin. The coordinate change $t'=-b-cw$ proves (2).

Thus the local deformation module at either branch point is

\[
\mathcal T^1_{Y,C}
\simeq
\frac{\mathbf C\{t,v,w\}}{(tv,v^2,w^2)}.
\tag{3}
\]

Its point-supported torsion has basis $v,vw$, hence length two. The four torsion directions at the two branch points will become the four parameters in (1).

## Conormal bundle

Put $V=I_C/I_C^2$. The conic calculation gives

\[
\operatorname{rank}V=3,
\qquad \deg V=5,
\qquad R:=K_C\otimes\det V\simeq\mathcal O_C(3).
\tag{4}
\]

Here $R$ is the line of initial quadratic relations. These identities follow from $V\simeq p_*\omega_E^{-1}$ and Riemann–Roch, as in the cotangent calculation of [nonnormal type-III conductor and smoothing](nonnormal-type-iii-conductor.md).

Let $H\subset V$ be the saturated rank-two image of the quadratic relation, and put $W=V/H$. The binary quadratic form on $H$ has two simple discriminant zeros. Since its discriminant is a section of $(\det H)^2\otimes R^{-2}$, one obtains

\[
\deg H=4,\qquad W\simeq\mathcal O_C(1).
\]

Write $H=\mathcal O_C(a)\oplus\mathcal O_C(4-a)$ with $a\le2$. If $a\le1$, the coefficient of the square of the first summand vanishes, so the discriminant is the square of the cross coefficient. That contradicts the two simple branch points. Hence $H=\mathcal O_C(2)^{\oplus2}$. The extension of $W$ by $H$ splits because $H^1(\mathcal O_C(1))=0$. Therefore

\[
\boxed{V=\mathcal O_C(1)\oplus\mathcal O_C(2)^{\oplus2}.}
\tag{5}
\]

Choose homogeneous base coordinates $(s:t)$ and normal coordinates $(x,y,z)$ corresponding to the three summands. A constant change in $(y,z)$ and a projective change on $C$ put the quadratic relation into $sy^2+tz^2$. The cubic coefficient on the remaining normal direction is nowhere zero, by the same smooth-blowup argument used above. It is a section of $W^3\otimes R^{-1}\simeq\mathcal O_C$, so rescaling $x$ makes it $x^3$.

## Formal neighbourhood model

Let

\[
M=\operatorname{Tot}\bigl(\mathcal O_C(-1)\oplus\mathcal O_C(-2)^{\oplus2}\bigr),
\]

and complete it along its zero section. Then

\[
\boxed{
\widehat Y_C\simeq
\{sy^2+tz^2+x^3=0\}\subset\widehat M_C.
}
\tag{6}
\]

This is a formal statement. Convergence of its coordinate changes is not needed below.

First construct a formal embedding. If $\operatorname{gr}^n\mathcal O_Y=I_C^n/I_C^{n+1}$, its quadratic presentation has exact sequence

\[
0\longrightarrow R\otimes\operatorname{Sym}^{n-2}V
\longrightarrow\operatorname{Sym}^nV
\longrightarrow\operatorname{gr}^n\mathcal O_Y
\longrightarrow0
\]

for $n\ge2$, and the evident descriptions for $n=0,1$. Every summand of $V$ has positive degree. It follows that

\[
H^1(T_C\otimes\operatorname{gr}^n\mathcal O_Y)=0,
\qquad
H^1(V^*\otimes\operatorname{gr}^n\mathcal O_Y)=0\quad(n\ge2).
\]

The first vanishing extends the identity of $C$ to a formal retraction onto $C$, order by order. The second lifts $V$ to compatible generators of the completed ideal. They give a surjection from the completed symmetric algebra of $V$ to $\widehat{\mathcal O}_{Y,C}$.

Its kernel is a Cartier ideal: locally this is a hypersurface presentation in a smooth four-dimensional formal space. The ideal line is the extension of $R$. Since $H^1(\operatorname{Sym}^nV)=0$ for all $n\ge1$, line bundles on $\widehat M_C$ are determined by their restriction to $C$. Thus the equation is a formal section of $\mathcal O_M(-3)$ with the quadratic and cubic parts just determined.

It remains to remove higher terms globally. Use the quotient coordinates for $M$, with degrees

\[
\deg(s,t,x,y,z)=(1,1,-1,-2,-2).
\]

The equation $F_0=sy^2+tz^2+x^3$ has degree $-3$. Global changes of its equation modulo ambient coordinate changes are computed by the degree-$-3$ part of

\[
\frac{\mathbf C[s,t,x,y,z]}
{(F_{0,s},F_{0,t},F_{0,x},F_{0,y},F_{0,z})}
=
\frac{\mathbf C[s,t,x,y,z]}
{(y^2,z^2,x^2,sy,tz)}.
\tag{7}
\]

That degree part has precisely the basis $xy,xz$. Indeed, a surviving monomial has exponents at most one in $x,y,z$; degree $-3$ leaves $xy,xz$, while every possible coefficient of $yz$ or $xyz$ contains $s$ or $t$ and is killed by $sy,tz$.

Give $x$ weight two, $y,z$ weight three, and $s,t$ weight zero. The equation has weight six, whereas $xy,xz$ have weight five. All the remaining terms in the central equation have weight at least seven. Formula (7) removes each such term by a global coordinate change of positive weight, successively in increasing weight. The changes converge in the formal normal-direction topology and prove (6). Global quotient vector fields suffice here: the Euler sequence and $H^1(\widehat M_C,\mathcal O_M)=0$ lift every global ambient vector field to the quotient-coordinate calculation.

## Ambient deformation

Write $\mathcal O_M(k)$ for the pullback of $\mathcal O_C(k)$. Formal coherent cohomology is computed from the summands of $\operatorname{Sym}^{\bullet}V$. In particular,

\[
H^1(\mathcal O_M)=0,
\qquad H^1(T_M)=\mathbf C^2,
\qquad H^1(T_M(3))=0,
\tag{8}
\]

and all the relevant degree-two cohomology groups vanish because the underlying proper support is a curve. For the middle assertions one can use the quotient Euler sequence

\[
0\longrightarrow\mathcal O_M
\longrightarrow\mathcal O_M(1)^{\oplus2}\oplus\mathcal O_M(-1)
\oplus\mathcal O_M(-2)^{\oplus2}
\longrightarrow T_M\longrightarrow0.
\]

Only the constant terms in the last two summands contribute to $H^1(T_M)$, giving two copies of $H^1(\mathcal O_C(-2))$.

These two directions are realized by affine-bundle torsors. On $U_0=\{s\ne0\}$ put $t=t/s$, and on $U_\infty=\{t\ne0\}$ put $v=s/t=1/t$. The transition is

\[
x_\infty=t x,
\qquad y_\infty=t^2y+A t,
\qquad z_\infty=t^2z+B t.
\tag{9}
\]

The resulting smooth formal family has tangent basis $A,B$ and no obstruction. More explicitly, consider a small extension of Artin bases with kernel $J$. Once an ambient deformation over the smaller base has the form (9), choose arbitrary lifts of $A,B$. The difference between this candidate and a prescribed ambient lift is a vector-field Čech cocycle with coefficients in $J$. Its class lies in the two-dimensional $H^1(T_M)\otimes J$ of (8). Changing $A,B$ by elements of $J$ removes its class, and local coordinate changes remove the remaining coboundary. This proves formal versality of (9) by induction.

Every abstract deformation of (6) can be embedded into a deformation of this ambient space, compatibly with an embedding already chosen over a smaller Artin base. Use the two affine charts above. Each local hypersurface deformation embeds in a formally smooth chart by lifting its four coordinate generators and its single relation. On the overlap, lift the images of the four coordinates under the prescribed hypersurface identification to the ambient ring. The resulting ambient map reduces to the existing invertible coordinate map, hence is invertible over the Artin base. With a two-chart cover there is no triple-overlap condition; take the inverse map for the reverse transition. This glues an ambient deformation containing the prescribed hypersurface deformation.

Two choices of ambient lifts that agree on the hypersurface differ, across a small extension, by vector fields vanishing on $Y$. Their gluing ambiguity lies in $H^1(T_M\otimes I_Y)=H^1(T_M(3))=0$. Thus the ambient lifting can be made compatible throughout the induction. The Cartier equation line extends uniquely up to isomorphism, since $H^1(\mathcal O_M)=H^2(\mathcal O_M)=0$.

Thus it suffices to deform a Cartier equation of degree $-3$ inside (9). This permits the two affine torsor directions; it does not assume that the original curve has already deformed as a section.

## Exact equation and obstruction

In the ambient torsor (9), consider the local equations

\[
\begin{aligned}
F_0&=y^2+t z^2+x^3+p xy+q xz+2Bz,\\
F_\infty&=v y_\infty^2+z_\infty^2+x_\infty^3
+p x_\infty y_\infty+q x_\infty z_\infty-2A y_\infty.
\end{aligned}
\tag{10}
\]

Direct substitution gives the exact overlap discrepancy

\[
\frac{F_\infty}{t^3}-F_0
=\frac{(pA+qB)x}{t}-\frac{A^2}{t^2}+\frac{B^2}{t}.
\tag{11}
\]

The equation line on the central hypersurface is $\mathcal N=\mathcal O_Y(-3)$. The sequence

\[
0\longrightarrow\mathcal O_M
\xrightarrow{\,F_0\,}\mathcal O_M(-3)
\longrightarrow\mathcal N\longrightarrow0
\]

and (8) identify its first cohomology as

\[
H^1(\mathcal N)
=H^1(\mathcal O_M(-3))
=H^1(\mathcal O_C(-3))\oplus
xH^1(\mathcal O_C(-2))
\simeq\mathbf C^3.
\tag{12}
\]

The three Laurent terms $t^{-2},t^{-1},x/t$ in (11) are a basis of this group. Thus (10) glues precisely when

\[
A^2=B^2=pA+qB=0.
\tag{13}
\]

Over the formal base (1), the equations therefore define a flat Cartier family: locally they are monic cubic polynomials in $x$. The four tangent directions are independent. At $t=0$, the local torsion directions in (3) are supplied by $B,q$; at $v=0$, they are supplied by $A,p$.

## Formal versality

The preceding family captures every formal deformation, not merely a family of compatible embedded deformations. Here is an induction on small extensions that verifies this.

The restriction sequence for $T_M$, together with $H^1(T_M(3))=H^2(T_M(3))=0$, gives

\[
H^1(T_M|_Y)=H^1(T_M)=\mathbf C^2,
\]

and every global vector field on $T_M|_Y$ lifts to $M$. Formula (7) gives

\[
\operatorname{coker}\bigl(H^0(T_M|_Y)\to H^0(\mathcal N)\bigr)
=\mathbf C\{xy,xz\}.
\tag{14}
\]

The two ambient directions $A,B$ lift to hypersurface deformations to first order, since (11) is quadratic. Hence the ordinary embedding-deformation sequence shows that the abstract first-order deformation space has dimension four, with basis $A,B,p,q$.

Now let $R'\twoheadrightarrow R$ be a small extension of local Artin algebras, with kernel $J$ annihilated by the maximal ideal. Suppose a deformation over $R'$ has already been put into (10) over $R$. Extend its ambient embedding as above and choose the torsor parameters $A,B$ over $R'$ furnished by (9). Choose arbitrary lifts of $p,q$.

The candidate equations (10) differ on the overlap by (11), whose coefficients now lie in $J$. Any other local lifts of the hypersurface equation change that discrepancy by a Čech coboundary in $\mathcal N\otimes J$. Since the given abstract deformation exists, the three classes in (12) must vanish. Therefore the chosen parameters satisfy (13) in $R'$.

With these relations imposed, (10) is an actual global lift. The difference between it and the prescribed lift, with ambient deformation fixed, is a global equation deformation modulo ambient vector fields. By (14) it is absorbed by changing $p,q$ by elements of $J$. This preserves (13), because $J$ is annihilated by the maximal ideal.

The induction proves formal versality. The tangent map is an isomorphism, so the base is miniversal, proving (1). In particular, no unexamined higher-order correction or gluing parameter can remove the three relations in (13).

## Exclusion of every smoothing component

The reduced base of (1) is the smooth $(p,q)$-plane. Indeed, $A^2=B^2=0$ forces $A=B=0$ in every reduced parameter algebra. After imposing these equalities, the ambient torsor becomes the original vector bundle and the equation is

\[
y^2+t z^2+x^3+p xy+q xz=0.
\tag{15}
\]

Every derivative of (15) vanishes along its zero section $x=y=z=0$. Hence every deformation induced from a reduced formal base remains singular along a copy of $C$.

Suppose a projective smoothing of the compact $Y$ existed. Complete its base at the central point and restrict to the formal neighbourhood of $C$. Formal versality, applied successively to $\mathbf C[\tau]/(\tau^n)$, expresses that restriction by a compatible formal map from (1) to $\mathbf C[[\tau]]$. Since this ring is reduced, $A=B=0$, so the relative singular locus contains a formal curve isomorphic to $C\times\operatorname{Spf}\mathbf C[[\tau]]$.

No algebraization of this formal curve is needed for the contradiction. Let $\Sigma$ be the relative nonsmooth locus of the projective base-changed family. If the generic fibre were smooth, the noetherian scheme $\Sigma$ would be supported on the special fibre, so some power $\tau^N$ would annihilate $\mathcal O_\Sigma$. The same would hold after completion along $C$. But the formal curve just constructed is a closed subscheme of that completed nonsmooth locus, and its structure sheaf $\mathcal O_C[[\tau]]$ is flat over $\mathbf C[[\tau]]$. No power of $\tau$ annihilates it. This is the required contradiction.

The argument applies to any smoothing arc and makes no selection of a component. It proves the required all-component nonsmoothability without asserting convergence of the formal normal form or the existence of a global holomorphic deformation to a normal exceptional divisor.

## Scope

The formal base (1) belongs to the neighbourhood of $C$. The compact target may have additional locally trivial deformation directions and restrictions on the map to this base. Those can only reduce the available neighbourhood deformations; they cannot create a smoothing absent from the formally versal family.

The parameters $p,q$ can change the transversal singularity from $A_2$ to $A_1$ and can make the exceptional conic bundle normal. This is consistent with the normal degree-seven obstruction, but that earlier result is not an input to the proof above.

Follow-up (2026-10-23). The [relative flop obstruction](primitive-type-iii-cube-flop-invariance.md) and [small smooth deformation persistence](rational-null-prime-deformation-persistence.md) show that this same primitive rational degree-seven residual cannot enter the low-degree smoothing range through those operations in their proved scope: relative flops keep the full-ring target fixed, while small smooth deformations preserve the cube even if normality changes. The [residual numerical analysis](residual-ruled-divisor-numerical-obstruction.md) identifies the remaining limitation of the available numerical constraints. No universal obstruction to nonprimitive or simultaneous transitions, or to changes of target or polarization, follows.
