# Spinor identity at a finite curvilinear vertex

Date: 2026-10-16. Status: new deduction, pending separate mathematical review. This note extends the exact spinor and Serre-curve calculation to a finite curvilinear vertex scheme. Every occurrence of its size below means scheme length. It bounds the moving projection degree and the number of support points, but does not bound their multiplicities.

## Result

Let $X\subset\mathbf P^{r-1}$ be a smooth strict complex projective Calabi–Yau threefold in the complete embedding of a primitive very ample divisor $H$, with $\operatorname{Pic}(X)=\mathbf ZH$. Put

$$
d=H^3,\qquad c=c_2(X)H,\qquad r=\frac{2d+c}{12}.
$$

Suppose a containing rank-six quadric has finite vertex intersection $Z$, and that at every support point $p$ its completed ideal is

$$
I_{Z,p}=(x,y,z^{m_p})\subset\widehat{\mathcal O}_{X,p}\simeq\mathbf C[[x,y,z]],
\qquad m_p\ge1.
\tag{1}
$$

Thus $Z$ is a zero-dimensional local complete intersection and is curvilinear. Reduced points are allowed. Let

$$
N=\operatorname{length}Z=\sum_p m_p,\qquad
\pi:Y=\operatorname{Bl}_Z X\longrightarrow X.
$$

Write $D$ for the exceptional Cartier divisor, characterized by $I_Z\mathcal O_Y=\mathcal O_Y(-D)$. Projection from the quadric vertex resolves to

$$
f:Y\longrightarrow Q^4=\operatorname{Gr}(2,4),\qquad
L=f^*\mathcal O_{Q^4}(1)=\pi^*H-D.
$$

Put $A=f^*U^*$, $B=f^*T$, and $E=(\pi_*A)^{**}$, $F=(\pi_*B)^{**}$. The two chiralities partition the connected components of $Z$ as $Z_+\sqcup Z_-$. Set $n_\pm=\operatorname{length}Z_\pm$. Then the following identities hold with these full lengths:

$$
\boxed{
\begin{aligned}
0&\to F^*\to\mathcal O_X^4\to E\to\mathcal O_{Z_+}\to0,\\
0&\to E^*\to\mathcal O_X^4\to F\to\mathcal O_{Z_-}\to0,\\
c_2(E)H&=\frac{d+n_--n_+}{2},& c_3(E)&=n_-,\\
c_2(F)H&=\frac{d+n_+-n_-}{2},& c_3(F)&=n_+.
\end{aligned}}
\tag{2}
$$

The identifications of the finite cokernels with the displayed structure sheaves are noncanonical. Moreover,

$$
\boxed{
h^0(Y,A)=h^0(Y,B)=4,\qquad
\chi(E)=\chi(F)=\frac{c-d}{12}+\frac N4,
\qquad k:=\frac{d-N}{4}\in\mathbf Z_{>0}.}
\tag{3}
$$

Define $u=h^0(E)-4$, $v=h^0(F)-4$. Then

$$
\boxed{
n_+\ge3u,\qquad n_-\ge3v,\qquad
h^2(E)=v,\quad h^2(F)=u,\quad h^3(E)=h^3(F)=0,
\quad h^1(E)=h^1(F)=:b.}
\tag{4}
$$

Writing $w_+=n_+-3u$, $w_-=n_--3v$, and $t=d-3(r-4)$, one obtains

$$
\boxed{k+3b+w_++w_-=t.}
\tag{5}
$$

In particular,

$$
\boxed{c\ge2d\quad\Longrightarrow\quad 0<d-N=4k\le48.}
\tag{6}
$$

The source $Y$ is normal and Gorenstein. If $P_p\simeq\mathbf P^2$ is its reduced exceptional plane over $p$ and $h=c_1(\mathcal O_{P_p}(1))$, the local divisor identities are

$$
\boxed{D_p=m_pP_p,\qquad K_Y=2D,\qquad
D_p|_{P_p}=-h,\qquad P_p|_{P_p}=-\frac{h}{m_p},\qquad
K_Y|_{P_p}=-2h.}
\tag{7}
$$

The restriction involving $P_p$ is a rational divisor class.

## Local blowup

Work after completion at $p$, which is faithfully flat. Put

$$
R=\mathbf C[[x,y,z]],\qquad S=\mathbf C[[x,y,w]],\qquad w\longmapsto z^m.
$$

The $S$-module $R$ is finite free of rank $m$. The blowup of $(x,y,z^m)$ is the flat base change of the ordinary point blowup of $\operatorname{Spec}S$. Blowing up commutes with this flat base change by [Stacks, Lemma 31.33.3](https://stacks.math.columbia.edu/tag/0805). Higher direct images commute with it by [Stacks, Lemma 30.5.2](https://stacks.math.columbia.edu/tag/02KH).

The chart corresponding to the generator $x$ has equations

$$
y=xu,\qquad z^m=xv.
$$

It is the hypersurface $z^m=xv$ with the extra coordinate $u$. The $y$ chart is analogous, and the $z^m$ chart is smooth, with $x=z^m u$, $y=z^m v$. Hence the blowup is normal and Gorenstein; for $m>1$ the first two charts have the product of an $A_{m-1}$ surface singularity with a smooth curve.

Because the ideal is a regular sequence, its exceptional Cartier scheme is a projective plane over $R/I$, and its reduced support is $P_p\simeq\mathbf P^2$. Generically along $P_p$, the equation $z^m=xv$ has $v$ invertible, so $\operatorname{ord}_{P_p}(x)=m$. Thus $D_p=mP_p$. The tautological exceptional line bundle satisfies $\mathcal O_{P_p}(-D_p)=\mathcal O_{\mathbf P^2}(1)$.

On the smooth $z^m$ chart, pullback of the local volume form is

$$
\pi^*(dx\wedge dy\wedge dz)=z^{2m}\,du\wedge dv\wedge dz.
$$

Thus the relative canonical divisor is $2mP_p=2D_p$. Since the blowup is normal, this computation in codimension one determines it globally. It proves (7), using $K_X=0$ and the disjointness of the exceptional supports.

Flat base change also gives the precise direct-image vanishings needed below:

$$
\pi_*\mathcal O_Y=\pi_*\mathcal O_Y(D_p)=\mathcal O_X,
\qquad \pi_*\mathcal O_Y(-D_p)=I_{Z,p},
$$

with vanishing higher direct images for these three sheaves near $p$. In particular, $R^j\pi_*\mathcal O_Y=0$ for $j>0$ and $H^1(\pi^{-1}\operatorname{Spec}R,\mathcal O_Y(D_p))=0$.

## Spinor pushdown

The six projection sections generate $I_Z$. At $p$ their classes span the three-dimensional space $I_{Z,p}/\mathfrak m_pI_{Z,p}$. Consequently $f|_{P_p}$ is a linear embedding of $\mathbf P^2$ in $\mathbf P^5$. Its image lies in $Q^4$, so it is a maximal isotropic plane.

The restrictions of the spinor pair to this reduced plane are

$$
(A|_{P_p},B|_{P_p})=
(\mathcal O\oplus\mathcal O(1),Q_{\mathbf P^2})
\quad\text{or}\quad
(Q_{\mathbf P^2},\mathcal O\oplus\mathcal O(1)).
\tag{8}
$$

This defines the chirality at $p$. We describe one of the bundles as $C$.

If $C|_{P_p}=\mathcal O\oplus\mathcal O(1)$, choose a canonical section nonzero in the trivial summand. It is nowhere zero on $P_p$, and hence on the inverse image of a sufficiently small neighborhood of $p$, by properness. Its quotient is the line bundle $\mathcal O_Y(-D_p)$. The just-proved $H^1(\mathcal O_Y(D_p))=0$ splits this extension, giving

$$
C\simeq\mathcal O_Y\oplus\mathcal O_Y(-D_p),\qquad
\pi_*C\simeq R\oplus I,\qquad
(\pi_*C)^{**}\simeq R^2.
\tag{9}
$$

The hull quotient is $R/I$, of length $m$.

If $C|_{P_p}=Q_{\mathbf P^2}$, choose three canonical sections whose restrictions form a basis of $H^0(Q_{\mathbf P^2})$. They generate $C$ near the whole fiber. The kernel of their evaluation is $\mathcal O_Y(D_p)$, so

$$
0\longrightarrow\mathcal O_Y(D_p)
\xrightarrow{(a,b,c)}\mathcal O_Y^3\longrightarrow C\longrightarrow0.
\tag{10}
$$

The functions $a,b,c$ belong to $I$. Their restrictions to the exceptional plane are independent linear coordinates, so their classes generate $I/\mathfrak m I$. Nakayama's lemma gives $(a,b,c)=I$. After an invertible change of the three generators they are $(x,y,z^m)$. Pushing down (10) gives

$$
\pi_*C\simeq M_m:=\operatorname{coker}\bigl(R\xrightarrow{(x,y,z^m)}R^3\bigr).
\tag{11}
$$

This module is reflexive: it has depth two at the closed point and is locally free elsewhere. Its only nonzero positive sheaf Ext is

$$
\operatorname{Ext}^1_R(M_m,R)=R/I.
\tag{12}
$$

The local sequence and the direct-image vanishings prove $R^j\pi_*C=0$ for $j>0$. Dualizing (10) and using the surjection $R^3\to I$ similarly proves $R^j\pi_*C^*=0$ for $j>0$, and identifies $\pi_*C^*$ with the dual of the reflexive hull. The split model (9) has the same properties.

Thus the [clean spinor pushdown calculation](clean-vertex-spinor-defect.md) extends with $\mathbf C_p$ replaced by $\mathcal O_{Z,p}$. Globally it gives the sequences in (2), together with

$$
\mathcal E xt^1(E,\mathcal O_X)=\mathcal O_{Z_-},\qquad
\mathcal E xt^1(F,\mathcal O_X)=\mathcal O_{Z_+},
$$

and vanishing higher sheaf Ext groups. No deformation of $Z$ to distinct reduced points is being assumed.

## Chern identity and canonical section

The Chern calculation depends on the finite defects only through their lengths. For example, $E^*\simeq E(-H)$ and derived duality give $c_3(E)=n_-$. The degree-two part of the two canonical sequences gives $c_2(E)+c_2(F)=H^2$, and their degree-three part gives

$$
c_2(E)H-c_2(F)H=n_--n_+.
$$

These prove the Chern formulas in (2), and Riemann–Roch gives

$$
\chi(E)=\chi(F)=\frac{c-d}{12}+\frac N4
=r-\frac{d-N}{4}.
\tag{13}
$$

In particular, $d-N$ is divisible by four.

The exceptional intersection calculation now uses length: $D_p^3=m_p$. Indeed, the exceptional Cartier scheme is $\mathbf P^2$ over the length-$m_p$ scheme $\operatorname{Spec}(R/I)$, and its square tautological intersection has degree $m_p$. Mixed intersections with a pulled-back divisor from $X$ vanish. Hence

$$
L^3=d-N.
\tag{14}
$$

The image $W=f(Y)$ is nondegenerate in $\mathbf P^5$, because the six original projection forms are independent on the complete embedding of $X$. If $Z$ is nonempty, it contains the plane $f(P_p)$; a two-dimensional $W$ would equal that plane, contradicting nondegeneracy. If $Z$ is empty, $L=H$ is ample and $f$ is finite onto its image. Thus always $\dim W=3$. Write $W\sim aH_{Q^4}$, and let $e$ be the generic degree of $f$. Then

$$
d-N=L^3=2ea>0.
\tag{15}
$$

The primitive argument in [the canonical section theorem](clean-vertex-canonical-section-bound.md) applies on this normal $Y$. Its ingredients remain valid as follows.

* The canonical inclusions $E^*,F^*\hookrightarrow\mathcal O_X^4$ and nondegeneracy of $W$ give $H^0(E^*)=H^0(F^*)=0$. Primitive determinant and generic generation then exclude two independent sections with zero wedge, exactly as there.
* The bundles $A,B$ are globally generated on $Y$. Their tautological intersections are still $\xi^4=0$ and $\xi^3p^*L=ea>0$, because $c_2(A)L=c_2(B)L=ea$. The projective-bundle formula applies to vector bundles on this integral base; smoothness of $Y$ is unnecessary.
* Their classifying images have dimension three, since the canonical four sections recover $f$. The Segre line-family argument and the primitive exclusion using two general ruling fibers therefore apply without change; both concern the rational map on the smooth $X$ away from the finite center.
* In the smooth-quadric alternative, the Plücker calculation would make $L$ twice a line bundle on $Y$. Restricting to $Y\setminus\pi^{-1}(Z)\simeq X\setminus Z$ would make $H$ twice a line bundle there. Line bundles on $X\setminus Z$ extend uniquely to the smooth $X$, contradicting primitivity. Thus the smooth-base decomposition of $\operatorname{Pic}(Y)$ used in the clean proof is not needed.

Consequently $h^0(Y,A)=h^0(Y,B)=4$. Equations (13)–(15) prove (3).

## Global cohomology

Put $E'=\pi_*A$ and $F'=\pi_*B$. Their global section dimensions are four, and the exact sequences

$$
0\to F^*\to\mathcal O_X^4\to E'\to0,
\qquad
0\to E^*\to\mathcal O_X^4\to F'\to0
$$

give $H^1(E^*)=H^1(F^*)=0$. Serre duality makes the map $H^3(F^*)\to H^3(\mathcal O_X^4)$ dual to the injection of the four canonical sections into $H^0(F)$, hence surjective. Therefore

$$
h^2(E')=h^0(F)-4=v,\qquad H^3(E')=0.
$$

Replacing $E'$ by $E$ does not change its cohomology in degrees at least two, since $E/E'$ has finite length. The symmetric argument treats $F$. Equal Euler characteristics then give $h^1(E)=h^1(F)=b$ and

$$
r-k=4+u+v-b.
\tag{16}
$$

Thus the cohomological assertions in (4) retain the full nonreduced defect.

## Smooth Serre curve with a multiple divisor

A general canonical section of $F$ gives an exact sequence

$$
0\longrightarrow\mathcal O_X\longrightarrow F\longrightarrow I_C(H)\longrightarrow0.
\tag{17}
$$

The curve is smooth away from the finite center by Bertini for the generated bundle. At a point of $Z_-$, the canonical image in the locally free $F$ has a nonzero trivial summand, so a general section is nowhere zero there. At a point of $Z_+$, its module is $M_m$ in (11).

For this latter module, take a general section whose representing vector has nonzero third coordinate modulo the maximal ideal. After a local change of basis, its quotient is the ideal $(a,b)$, where $a,b$ are two combinations of $x,y,z^m$ with independent first jets. They are regular parameters, so $C$ is smooth through $p$. The remaining generator restricts to a function of order $m$ on this smooth curve, because

$$
\operatorname{length}R/(a,b,c)=\operatorname{length}R/I=m.
$$

For $m=1$, a general pair of the three parameter generators has the same conclusion. Thus $C$ is globally smooth and contains $Z_+$ as the effective divisor

$$
\Delta_+=\sum_{p\in Z_+}m_p p.
$$

It avoids the support of $Z_-$. The second-Chern formula gives $HC=2k+n_+>0$, so it is nonempty. Twisting (17) by $-H$ and using $F(-H)=F^*$, Kodaira vanishing, and $H^1(F^*)=0$ gives $H^0(\mathcal O_C)=\mathbf C$. Therefore $C$ is connected and integral.

Dualizing (17), the extension class is a section of $\omega_C(-H)$ with cokernel of length $m_p$ at each $p\in Z_+$. Hence

$$
\omega_C\simeq\mathcal O_C(H)(\Delta_+).
\tag{18}
$$

Global Ext, Kodaira vanishing, and the canonical sequences identify

$$
H^0(E)/\mathbf C^4
\simeq\operatorname{Ext}^1_X(F,\mathcal O_X)
\simeq H^0(C,\mathcal O_C(\Delta_+))/\mathbf C\sigma,
\tag{19}
$$

where $\sigma$ has divisor $\Delta_+$. In the comparison with $F'$, the finite quotient $F/F'$ has zero $\operatorname{Ext}^1$ and $\operatorname{Ext}^2$ against $\mathcal O_X$, regardless of its nonreduced structure. It follows that

$$
h^0(C,\mathcal O_C(\Delta_+))=u+1.
\tag{20}
$$

The evaluation image in the point defect is the principal-part image

$$
H^0(C,\mathcal O_C(\Delta_+))
\longrightarrow H^0(\Delta_+,\mathcal O_C(\Delta_+)|_{\Delta_+}),
\tag{21}
$$

up to a choice of trivialization over each Artinian component. Here the nonreduced structure matters for global generation: at $m_p p$, a nonzero principal part need not be a generator. Generation requires a principal part whose image modulo the maximal ideal is nonzero, equivalently a unit after trivialization. Thus $E$ is globally generated exactly when $|\Delta_+|$ has no base point. The parallel construction using a general canonical section of $E$ gives a connected smooth curve and the divisor $\Delta_-$ for $F$.

## Length-sensitive section inequality

Set $n=n_+$ and $M=\mathcal O_C(H)$. Equations (18)–(20) and Riemann–Roch on the connected smooth curve give

$$
\deg M=2k+n,\qquad g(C)=k+n+1,\qquad h^0(M)=k+u+1.
\tag{22}
$$

The line bundle $M$ is very ample, since it is the restriction of the given embedding. The proof of the [clean Serre-curve inequality](clean-vertex-spinor-section-bound.md) uses only these numerical identities, Clifford's theorem, and Castelnuovo's genus bound. It does not require a reduced divisor. Here is the calculation with length retained.

For $u>0$, Clifford gives $n\ge2u$. If $n\le3u-1$, put $s=k+u$ and $\alpha=n-2u$. Then $s\ge2$ and $0\le\alpha\le s-2$. The complete system $|M|$ embeds $C$ in $\mathbf P^s$ with degree $2s+\alpha$. Castelnuovo's bound in this range is

$$
g(C)\le s+2\alpha+1,
$$

whereas (22) gives $g(C)=s+u+\alpha+1>s+2\alpha+1$. This contradiction proves $n_+\ge3u$; the other curve gives $n_-\ge3v$. The case $u=0$ or $v=0$ is immediate.

Finally, $d=4k+N$ and (16) yield

$$
d-3(r-4)=k+3b+(n_+-3u)+(n_--3v).
$$

This proves (5). Since $c-2d=48-4t$, the hypothesis $c\ge2d$ gives $t\le12$, and all terms on the right are nonnegative with $k\ge1$. This proves (6). Without that Chern hypothesis the same calculation gives $c\le d+N+48$.

## Multiplicity remaining

In the branch $c\ge2d$, (15) gives $ea\le24$. The primitive ruling argument also makes the maximal-plane loci of $W$ finite. The plane-count and normalization-branch proof in [the clean primitive degree theorem](clean-vertex-primitive-degree-bound.md) now bounds the number of distinct support points of $Z$: it uses normality of $Y$ and the reduced exceptional planes mapping isomorphically to maximal planes, both proved above. In particular,

$$
|\operatorname{Supp}Z|\le1\,327\,104.
$$

That is a support bound, not a length bound. The effective exceptional Cartier divisor is $D=\sum m_pP_p$, and the spinor Euler characteristics and projection identity involve $N=\sum m_p$. Counting the prime divisors $P_p$ does not bound their coefficients $m_p$. No deformation from $Z$ to a reduced vertex scheme is assumed, and no bound on these coefficients follows merely from flatness of the local length.

Thus the remaining finite-curvilinear issue is an upper bound on the multiplicities $m_p$, or a global exclusion of their growth. Formula (7) supplies the canonical and normal-divisor data for such an argument while preserving the unbounded coefficient explicitly.
