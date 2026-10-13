# Primitive elementary transform and restriction

Date: 2026-10-14. Status: new deductions, complete in the stated scope and pending review. The argument uses ordinary Bogomolov–Gieseker, its equality case, and Nakano vanishing. No maximal-variation theorem is used. Earlier notes remain unchanged.

## Setup and result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, let $H$ be very ample, and assume $\operatorname{Pic}(X)=\mathbf ZH$. Write

\[
d=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2d+c}{12},\qquad h=h^{2,1}(X),
\]

\[
V_m=H^1(X,T_X(-mH)),\quad v_m=\dim V_m,\quad
a_k=h^0(X,\Omega_X^1(kH)),\quad s=a_1,\quad
b_k=h^1(X,\Omega_X^1(kH)).
\]

Every divisor $S\in|H|$ is integral. For every integer $m\ge0$ one has the uniform restriction criterion

\[
\boxed{c\le\left(m+\frac13\right)d
\quad\Longrightarrow\quad
H^0(S,T_X(-mH)|_S)=0
\text{ for every }S\in|H|.}
\tag{1}
\]

This includes singular divisors. Consequently, under the numerical hypothesis in (1), the multiplication pairing

\[
V_{m+1}\otimes H^0(X,H)\longrightarrow V_m
\]

has no nonzero decomposable element in its kernel. If $v_{m+1}>0$, then

\[
\boxed{v_m\ge v_{m+1}+r-1.}
\tag{2}
\]

For $m=0$, $v_0=h$. If $c\le d/3$ and $v_1>0$, Riemann–Roch and (2) give

\[
\boxed{s-b_1\ge\frac23(d-c)-2.}
\tag{3}
\]

For $c<d/3$, restriction of $\Omega_X^1$ is stable on every smooth $S\in|H|$. If $S$ is very general and $C\in|K_S|$ is smooth, a second elementary transform proves that $\Omega_X^1|_C$ is stable. In particular,

\[
H^0(C,T_X|_C)=H^0(C,\Omega_X^1|_C)=H^0(C,T_S|_C)=0.
\tag{4}
\]

The section estimates and numerical consequences of this curve restriction are recorded below. The endpoint $c=d/3$ in (1) does not by itself prove the curve-stability assertion (4).

## Determinant gap

Strictness gives $H^0(X,\Omega_X^1)=H^0(X,\Omega_X^2)=0$, while the volume form identifies $T_X\simeq\Omega_X^2$. Both $\Omega_X^1$ and $T_X$ are $H$-stable. Indeed, a rank-$j$ subsheaf, $j=1,2$, with determinant $aH$ and $a\ge0$ would produce a nonzero section of the corresponding exterior power twisted by $-aH$. Multiplication by a nonzero section of $aH$ would contradict one of these vanishings. Thus every proper subsheaf has determinant at most $-H$.

More generally, suppose $E$ is an $H$-stable rank-three bundle with $c_1(E)=0$ on a smooth polarized variety with $\operatorname{Pic}=\mathbf ZH$. If a full-rank subsheaf $G\subset E$ has $c_1(G)=-H$, then $G$ is stable: for a proper rank-$j$ subsheaf $A\subset G$, the determinant gap gives

\[
\mu_H(A)\le-\frac{H^n}{j}
\le-\frac{H^n}{2}
<-\frac{H^n}{3}=\mu_H(G).
\tag{5}
\]

This primitive integral gap is the reason a degree-one restriction argument is effective here.

Every effective prime divisor on $X$ has class $aH$ with $a>0$, by intersection with $H^2$. The sum of the component multiplicities of an effective $H$-divisor is therefore one. This proves the integrality assertion preceding (1).

## Transform on an arbitrary divisor

Fix $S\in|H|$ and $m\ge0$. A nonzero section of $T_X(-mH)|_S$ is a nonzero homomorphism

\[
\Omega_X^1\longrightarrow i_*\mathcal O_S(-mH).
\]

Since $S$ is integral, its image is $Q=i_*\mathcal I_{Z,S}(-mH)$ for a subscheme $Z\subset S$ of dimension at most one. Let $z=[Z]_1H\ge0$ be the degree of its dimension-one cycle, with the value zero when that cycle is empty. Put

\[
0\longrightarrow G\longrightarrow\Omega_X^1
\longrightarrow Q\longrightarrow0.
\tag{6}
\]

The sheaf $G$ is reflexive. At points of codimension at least two, $Q$ has depth at least one because it is torsion free on the integral divisor; the depth lemma makes $G$ satisfy $S_2$. It is torsion free, and $X$ is smooth. At codimension-one points it is locally free.

The sequence defining $\mathcal O_S$ and the leading cycle of $\mathcal O_Z$ give

\[
\operatorname{ch}_1(Q)=H,\qquad
\operatorname{ch}_2(Q)=-\left(m+\frac12\right)H^2-[Z]_1.
\]

Consequently

\[
c_1(G)=-H,\qquad c_2(G)H=c-md-z.
\tag{7}
\]

The determinant gap (5) makes $G$ stable. Bogomolov–Gieseker therefore gives

\[
0\le\Delta(G)H=6(c-md-z)-2d,
\]

or

\[
\boxed{c\ge\left(m+\frac13\right)d+z.}
\tag{8}
\]

No smoothness or normality of $S$ is needed. For the characteristic-zero Bogomolov–Gieseker inequality in all dimensions, one may use [Langer, Theorem 7, with zero Higgs field](https://link.springer.com/article/10.1007/s00222-014-0534-z).

## Equality exclusion

Assume $c=(m+1/3)d$ and a section as above exists. Equation (8) forces $z=0$ and $\Delta(G)H=0$. [Bando–Siu, Corollary 3, printed p.40](https://people.math.harvard.edu/~siu/bando_joint_paper/bando2.jpg), states that a polystable reflexive sheaf with equality is locally free and its Einstein–Hermitian metric is projectively flat. Hence $G$ is a projectively flat bundle.

The subscheme $Z$ is now zero dimensional. In fact it is empty. If it were nonempty, $\mathcal I_{Z,S}$ would have depth one at a point of $Z$, since the Cartier surface $S$ is Cohen–Macaulay of depth two. But (6), with $G$ and $\Omega_X^1$ locally free, gives a length-one locally free resolution of $Q$ on the smooth threefold and hence depth at least two. This is impossible.

Dualizing (6) thus gives

\[
0\longrightarrow T_X\longrightarrow F:=G^*
\longrightarrow i_*\mathcal O_S((m+1)H)\longrightarrow0.
\tag{9}
\]

Here $\det F=\mathcal O_X(H)$. Its projectively flat Hermitian metric has scalar curvature. Rescaling the metric using a positive metric on the determinant gives

\[
i\Theta(F)=\frac13i\Theta(\mathcal O_X(H))\otimes\operatorname{Id}_F.
\]

This curvature is Nakano positive, so $H^2(X,F)=0$ by $K_X\simeq\mathcal O_X$ and [Nakano vanishing, Demailly (4.9), printed p.30](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/cime1994.pdf#page=30).

On the other hand,

\[
H^1(S,\mathcal O_S((m+1)H))=0.
\]

This follows from $0\to\mathcal O_X(mH)\to\mathcal O_X((m+1)H)\to\mathcal O_S((m+1)H)\to0$, using Kodaira vanishing when $m>0$ and $H^2(X,\mathcal O_X)=0$ when $m=0$. Thus (9) injects

\[
H^2(X,T_X)\hookrightarrow H^2(X,F)=0.
\]

The source has dimension $h^{1,1}(X)=1$, a contradiction. This proves the endpoint in (1), for every $m\ge0$ and every integral $H$-divisor. No assumption on $\pi_1(X)$ enters.

## Every-section multiplication

The restriction sequence for $T_X(-mH)$ and (1) shows that multiplication by each nonzero $\sigma\in H^0(X,H)$ injects $V_{m+1}$ into $V_m$. If $v_{m+1}>0$, the projective kernel of the bilinear map avoids the Segre variety

\[
\mathbf P(V_{m+1})\times\mathbf P(H^0(X,H)),
\]

whose dimension is $v_{m+1}+r-2$. The projective dimension theorem yields (2). This uses all divisors, so singular hyperplanes cause no missing case.

At $m=0$, Riemann–Roch reads

\[
s-b_1+v_1=\frac d2-\frac{3c}{4}+h-1.
\]

If $v_1>0$, substitution of $h-v_1\ge r-1$ gives (3). If $v_1=0$, the displayed Riemann–Roch equality is retained; the stronger lower bound (3) is not asserted in that branch.

## Stable curve restriction

We first record the general elementary restriction statement used here. Let $Y$ be a smooth polarized surface or threefold with $\operatorname{Pic}(Y)=\mathbf ZL$, and let $E$ be a stable rank-three bundle with $c_1(E)=0$. Put $d_Y=L^{\dim Y}$ and $c_Y=c_2(E)L^{\dim Y-2}$. Then

\[
c_Y<d_Y/3\quad\Longrightarrow\quad E|_D
\text{ is stable for every smooth }D\in|L|.
\tag{10}
\]

Indeed, a rank-one torsion-free quotient $Q$ of $E|_D$ with nonpositive degree gives $G=\ker(E\to i_*Q)$ with $c_1(G)=-L$ and $c_2(G)L^{\dim Y-2}\le c_Y$. The determinant gap makes $G$ stable, contradicting $\Delta(G)L^{\dim Y-2}\ge0$. If the destabilizing subsheaf has rank one instead of rank two, apply the same argument to $E^*$. Saturation ensures that the relevant rank-one quotient is torsion free. This covers both possible ranks.

Apply (10) to $\Omega_X^1$. For $c<d/3$, its restriction $E=\Omega_X^1|_S$ is stable on every smooth $S\in|H|$. Choose $S$ very general. The accepted [Noether–Lefschetz input](canonical-surface-negative-tangent-bound.md) gives $\operatorname{Pic}(S)=\mathbf ZK$, where $K=K_S=H|_S$, and $c_2(E)=c$. Apply (10) again to obtain stability of $E|_C$ for every smooth $C\in|K|$. It has degree zero, so it and its dual have no sections. Since $T_S|_C\subset T_X|_C$, this proves (4).

## Direct curve section count

Continue with $c<d/3$, and put $M=K|_C$. Adjunction gives $K_C=2M$, $\deg M=d$, and $g(C)=d+1$. Curve duality and (4) imply

\[
H^1(C,E|_C(kM))^*
=H^0(C,E^*|_C((2-k)M))=0\qquad(k\ge2).
\]

At $k=2$ this is stability of the degree-zero dual; for $k>2$ it is stability at negative slope. Riemann–Roch on the curve therefore gives

\[
h^0(C,E|_C(kM))=3(k-1)d\qquad(k\ge2).
\tag{11}
\]

The accepted [first-twist section identity](negative-weight-section-count.md) and conormal sequence give $h^0(S,E(K))=s+1$. Restricting successive twists on $S$ to $C$ and using (11) yields

\[
h^0(S,E(kK))\le s+1+\frac32k(k-1)d\qquad(k\ge1).
\]

Restricting successive twists on $X$ to $S$ now gives

\[
\boxed{a_k\le ks+(k-1)+\frac{k(k^2-1)}2d\qquad(k\ge2).}
\tag{12}
\]

In particular,

\[
a_4\le4s+30d+3,\qquad
\sum_{k=1}^4a_k\le10s+45d+6.
\tag{13}
\]

The rank-three surface determinant argument in [the earlier conditional note](canonical-surface-maximal-variation.md), equation (5), is now applicable without a maximal-variation hypothesis. In fact (1) supplies its condition $(V_X)$ even at $c=d/3$. Thus

\[
\boxed{s\le\left\lfloor\frac{10d+c}{8}\right\rfloor
\qquad(c\le d/3).}
\tag{14}
\]

For $d>128$, [the weight-two obstruction result](weighted-obstruction-duality-model.md) gives $h+v_2\le a_4-32d+3c+1$. Consequently (12)–(14) give the unconditional necessary bounds

\[
\boxed{h+v_2\le4s-2d+3c+4
\le3d+\frac72c+4
\qquad(d>128,\ c<d/3).}
\tag{15}
\]

For $d>625$, the accepted [negative-direction dimension criterion](negative-direction-dimension-criterion.md), with the Riemann–Roch cancellation recorded in [the earlier section count](negative-weight-section-count.md), gives

\[
4h+b_1\le\sum_{k=1}^4a_k-50d+\frac{15}{2}c+4.
\]

Together with (13) and (14), this yields

\[
\boxed{4h+b_1\le10s-5d+\frac{15}{2}c+10
\le\frac{15}{2}d+\frac{35}{4}c+10
\qquad(d>625,\ c<d/3).}
\tag{16}
\]

These bounds are linear in the still-unbounded polarization degree. They do not prove an absolute Hodge bound or a positive universal lower bound for $c/d$.

## Curve defect at intermediate charge

There is a separate unconditional estimate that does not assume $c<d/3$. Keep a very general $S$ with $\operatorname{Pic}(S)=\mathbf ZK$, and let $C\in|K|$ be smooth. Put $q_C=h^0(C,T_S|_C)$.

If $q_C>0$, all sections generate rank one at the generic point, because $\det(T_S|_C)$ has degree $-d$. Let their saturated image be a line bundle $A\subset T_S|_C$ of degree $e\ge0$. Then $q_C=h^0(C,A)$. The dual quotient gives a locally free elementary transform

\[
0\longrightarrow F\longrightarrow\Omega_S^1
\longrightarrow i_*A^{-1}\longrightarrow0,
\qquad c_1(F)=0,\quad c_2(F)=c-e.
\]

This rank-two bundle is stable. A line subsheaf of nonnegative determinant would yield a section of $\Omega_S^1(-aK)$ for $a\ge0$, contrary to $q(S)=0$ or negative Kodaira–Akizuki–Nakano vanishing. Bogomolov–Gieseker gives

\[
e\le c.
\tag{17}
\]

One can also bound the number of sections directly. If $q_C\ge2$, remove the base divisor of $A$ to obtain a globally generated line bundle $B$ of degree $b\le e$ with $h^0(B)=q_C$. Its evaluation kernel on $S$ is a locally free sheaf

\[
0\longrightarrow M_B\longrightarrow H^0(C,B)\otimes\mathcal O_S
\longrightarrow i_*B\longrightarrow0,
\qquad\operatorname{rk}M_B=q_C,quad c_1(M_B)=-K,quad c_2(M_B)=b.
\]

It is stable. Every proper rank-$j$ subsheaf has determinant at most zero since it lies in a trivial bundle. Determinant zero would make its generic Plücker point constant. Its saturation in the trivial bundle is then $W\otimes\mathcal O_S$ for a nonzero constant subspace $W\subset H^0(C,B)$, differing from the original subsheaf only in codimension two. The evaluation of $W$ in $B$ would vanish generically on $C$, hence everywhere. This contradicts the independence of the chosen global sections. Thus the determinant is at most $-K$, and its slope is at most $-d/j<-d/q_C$.

Bogomolov–Gieseker now gives $2q_Cb\ge(q_C-1)d$. With (17), and including the cases $q_C=0,1$ separately, this proves

\[
\boxed{q_C\le\left\lfloor\frac{d}{d-2c}\right\rfloor
\qquad(0\le c<d/2).}
\tag{18}
\]

For $c<d$, equation (17) also kills every section of $T_S|_C(-jM)$, $j\ge1$. Indeed, multiplying such a section by a nonzero section of $jM$ places its generic image in $A$, so it lies in the negative-degree line $A(-jM)$. Hence the earlier surface-cotangent recurrence has only one defect, at twist two. Writing $u_k=h^0(S,\Omega_S^1(kK))$, curve Riemann–Roch gives

\[
u_k\le s+(k^2-1)d+q_C\qquad(k\ge2).
\]

The conormal and restriction sequences then yield

\[
a_4\le4s+3r+30d-1+3q_C.
\]

Thus the same weight-two obstruction bound gives

\[
\boxed{h+v_2\le4s-\frac32d+\frac{13}{4}c+3q_C
\qquad(d>128,\ c<d).}
\tag{19}
\]

Equation (18) bounds the defect in (19) when $c<d/2$. In the smaller range $c<d/3$, the stable restriction argument already gives $q_C=0$ and the stronger direct-curve bound (15).

## Direct threefold determinant bound

For completeness, there is another unconditional section estimate using only $\operatorname{Pic}(X)=\mathbf ZH$. Set $P=\Omega_X^1(H)$. A rank-one subsheaf has determinant $aH$ with $a\le0$, since $H^0(\Omega_X^1)=0$. A rank-two subsheaf has determinant $bH$ with $b\le1$, since $\bigwedge^2P=T_X(2H)$ and $H^0(T_X)=0$. The same assertions for larger twists follow by multiplication by a nonzero section of a positive multiple of $H$.

If every three independent sections of $P$ are generically independent, its determinant map has no decomposable kernel. The dimension of $\operatorname{Gr}(3,s)$ gives

\[
3s-8\le h^0(X,3H)=4d+3r,
\qquad
s\le\frac{36d+2c+64}{24}.
\tag{20}
\]

If three independent sections generate rank two, saturate their image to $A\subset P$ and put $t=h^0(A)\ge3$. No rank-one subsheaf has two sections, so the rank-two determinant map gives $2t-3\le h^0(\det A)$. This forces $\det A=H$ and $t\le(r+3)/2$. The rank-one torsion-free quotient has double dual $2H$, whence

\[
s\le\frac{r+3}{2}+h^0(X,2H)
=d+\frac52r+\frac32
=\frac{34d+5c+36}{24}.
\tag{21}
\]

If $s<3$, both displayed bounds are automatic. The valid combined bound is the maximum of the two branches, not (21) alone:

\[
\boxed{s\le\left\lfloor\max\left\{
\frac{36d+2c+64}{24},\frac{34d+5c+36}{24}
\right\}\right\rfloor.}
\tag{22}
\]

It may be combined by taking the minimum with the unconditional surface bound $(38d+c+36)/24$ from the earlier note. In the range $c\le d/3$, (14) is stronger. These determinant estimates and (18) are retained as independent section constraints; none assumes maximal variation.
