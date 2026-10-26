# Quadratic contact with the adjacent index-two prime

Date: 2026-10-27. Status: new canonical contact and actual quadratic-restriction constraint, pending separate mathematical review. In the log-canonical elliptic-centre branch, every hyperplane containing the adjacent surface pulls back with multiplicity at least two along its prime. The index-two character imposes third-order contact on its first normal derivative. If the unnormalized first image is normal at the generic point of the adjacent surface, the proposed nonzero-restriction construction cannot produce a rank-six relation with vertex avoiding the normal-jet line. A good relation with zero restriction remains possible, and must compress the adjacent surface to a line or plane.

## Setting and conclusion

Retain the actual log-canonical branch of [the first-image theorem](elliptic-first-image-singularity.md). Thus the smooth elliptic complete-base curve has

$$
L=H|_C,\quad \deg L=1,\quad
N^*_{C/X}=T^{\oplus2},\quad
T=\mathcal O_C(p)L^{-1}\ne\mathcal O_C,\quad T^2=\mathcal O_C.
\tag{1}
$$

The actual second normal jet is nonzero. Let $Y_0$ be the complete first image, $Y$ its normalization, and $W\to Y$ a resolution retaining the first two blowups. Their exceptional divisors are

$$
D=C\times\mathbf P^1,\qquad G=\mathbb F_1,
\qquad A=D\cap G,
\qquad A^2=-1,
$$

and write $h$ for a ruling fibre of $G$. The adjacent prime on $Y$ is $P$, with image $P_0\subset Y_0$. Near the generic point of the actual image line $\ell$,

$$
K_Y=2P,\qquad \operatorname{ind}(P)=2.
\tag{2}
$$

Put

$$
S=H^0(X,H),\qquad
F_m=H^0(X,I_C^m(H)),\qquad
U=S/F_2,\qquad \dim U=2,
$$

and let $\theta:F_2\to\operatorname{Sym}^2\mathbf C^2$ be the actual second normal jet after its one-dimensional elliptic factor is removed. Write $k=\operatorname{rank}\theta\in\{1,2,3\}$ and

$$
\Lambda=\langle P_0\rangle\simeq\mathbf P^{k+1}.
$$

The conclusions concerning the original projective image, as opposed to its normalization, are as follows.

* The plane case $k=1$ forces $Y_0$ to be nonnormal at the generic point of $P_0$. No birationality of $P\to P_0$ is assumed here; its possible degree is one, two, or three, as in the corrected first-image table.
* If $P_0$ is an integral quadric and $Y_0$ is normal at its generic point, every actual quadratic relation restricts to zero on $\Lambda$.
* If $P_0$ is the cubic scroll and $Y_0$ is normal at its generic point, every actual quadratic relation restricts on $\Lambda$ to a multiple of the scroll relation $b_0b_2-b_1^2$. A rank-six relation with a nonzero such restriction necessarily has a vertex point on $\ell$.
* In the nonnormal cubic surface row, every quadratic restriction is zero simply because an integral cubic hypersurface in $\mathbf P^3$ has no quadratic equation.

Consequently, under the stated generic normality condition, a rank-six relation whose support surjects onto $U$ must have zero restriction to $\Lambda$. Its actual second-jet image then has rank at most one, and its coordinate map sends $G$ to a line or plane. These statements do not assert that such a relation exists or exclude one with zero restriction.

## The span intersection contains a canonical double prime

The hyperplanes containing $P_0$ are exactly

$$
\boxed{I_{\Lambda}(1)=F_3.}
\tag{3}
$$

Indeed, restriction to $A$ first kills the quotient $U$, and restriction to $G$ then kills exactly the second normal jet $\theta$. The kernel of this jet on $F_2$ is the actual third ideal-power space $F_3$.

Every section in $F_3$ has multiplicity at least two along $G$ after the two blowups. To check this on the actual source, choose local coordinates with $C=(u,v)$ and parameter $t$ on $C$ at $p$. Its cubic normal coefficient is a section of

$$
\operatorname{Sym}^3N^*_{C/X}\otimes L
\simeq (LT)^{\oplus4}
\simeq\mathcal O_C(p)^{\oplus4}.
$$

Every such coefficient vanishes at $p$, so locally

$$
s\in tI_C^3+I_C^4\qquad(s\in F_3).
\tag{4}
$$

In a chart of the first blowup, write $u=z$, $v=zw$. After subtracting the first exceptional divisor, (4) lies in $z^2(t,z)$ and hence has order at least three along the second centre $(t,z)$. Subtracting the second exceptional divisor once leaves order at least two. Thus

$$
\boxed{\operatorname{ord}_G(s_{H_2})\ge2\qquad(s\in F_3).}
\tag{5}
$$

On the normal target, (5) and (2) give an actual ideal inclusion near the generic point of $\ell$:

$$
\boxed{I_{\Lambda}\mathcal O_Y\subseteq\mathcal O_Y(-2P)
=\mathcal O_Y(-K_Y).}
\tag{6}
$$

Normality justifies the passage from the divisorial order to the inclusion; $2P$ is Cartier there. Thus the pullback of the linear-span intersection contains the canonical double prime $2P$. This is not an assertion that the corresponding intersection downstairs is reduced, or that $Y_0=Y$.

There is also an exact local generation test. If the actual third normal jet

$$
j_3:F_3\longrightarrow H^0(C,\operatorname{Sym}^3N^*_{C/X}\otimes L)
\tag{7}
$$

is nonzero, some generator in (3) has $D$-order exactly two. Divide it by a local equation of $2P$, whose pullback has divisor $2G+2D$. The quotient is regular by (6) and has exceptional order zero, so it is a unit on the transverse local target. Hence (6) is equality there. If $j_3=0$, every such quotient has positive exceptional order and belongs to the maximal ideal. Therefore

$$
\boxed{I_{\Lambda}\mathcal O_{Y,\eta}=\mathcal O_{Y,\eta}(-2P)
\quad\Longleftrightarrow\quad j_3\ne0,}
\tag{8}
$$

where $\eta$ is the generic point of $\ell$. The implication uses the generic nonvanishing of a nonzero binary cubic; it makes no claim at its special zeros on the line.

## Canonical third-order normal contact

On the transverse simple elliptic resolution, write $E$ for the elliptic exceptional curve and $F$ for the trace of $G$. The established data are

$$
E^2=-1,\qquad \mathcal O_E(-E)=L,\qquad
F\cap E=\{p\},\qquad L^2\simeq\mathcal O_E(2p),\qquad
L\not\simeq\mathcal O_E(p).
\tag{9}
$$

Let $f$ be any regular function on the normal transverse target that vanishes on the prime $P$. Its pullback vanishes on $F$ and has positive order $n$ along $E$.

The case $n=1$ is impossible: the leading coefficient is a nonzero section of $L$, whose unique zero is different from $p$, whereas vanishing on $F$ makes that coefficient vanish at $p$. If $n=2$, its leading coefficient belongs to $H^0(E,L^2(-p))$. This is the one-dimensional space generated by a section with divisor $2p$, by (9).

Choose regular parameters $E=(w=0)$ and $F=(t=0)$ at their intersection. In the order-two case write

$$
f=w^2t\,b(t,w).
$$

The double zero of its leading coefficient gives $b(t,0)\in(t)$. Hence $b(0,w)\in(w)$, and its first coefficient normal to $F$ is divisible by $w^3$. For $n\ge3$ this divisibility is immediate. Thus

$$
\boxed{
f\in I_P\quad\Longrightarrow\quad
\text{its first coefficient normal to }G\text{ vanishes to order at least three along }A.
}
\tag{10}
$$

This uses the actual nontrivial two-torsion character. It does not assume a weighted-homogeneous equation or identify a scheme-theoretic fibre with the reduced elliptic curve.

## First normal coefficient of an intrinsic equation

Let $f$ be an intrinsic quadratic equation of $P_0$ in $\Lambda$, lifted by the chosen actual coordinates. Evaluate it on the actual first sections. Its value vanishes on $G$; let $\partial_G f$ be its first normal coefficient there. Every actual quadratic relation $q$ satisfies

$$
\boxed{\partial_G(q|_\Lambda)=0.}
\tag{11}
$$

Indeed, $q-q|_\Lambda$ is a sum of products having one factor in $F_3$. Each such term has $G$-order at least two by (5).

At the generic point of $P_0$, the ideal of $P_0$ in $Y_0$ is generated by the linear equations of $\Lambda$ and its intrinsic equations inside $\Lambda$. If $Y_0$ is normal there, this local ring is a discrete valuation ring, and its maximal ideal cannot be generated entirely by functions of order at least two.

For a plane there are only the linear equations, contradicting (5). This proves the plane nonnormality assertion, including the corrected possible finite degrees on the prime.

For an integral quadric there is one additional equation $f_2$. Generic normality forces

$$
\operatorname{ord}_G(f_2)=1.
$$

Therefore (11) forces every quadratic restriction to be zero. The argument includes a quadric cone; no smoothness of the quadric is needed for this vanishing statement. For an integral cubic hypersurface the corresponding intrinsic equation has degree three, and there is no nonzero quadratic restriction in the first place.

## The cubic-scroll derivative is a binary quartic

Now suppose $k=3$. The actual restriction to $G$ is the complete cubic-scroll system, so it is free everywhere on $G$. The remaining resolution may be taken outside $D\cup G$. Thus

$$
H_2|_G=A+2h,\qquad N^*_{G/W}=\mathcal O_G(A+h).
\tag{12}
$$

Choose scroll coordinates $x,y,b_0,b_1,b_2$ with intrinsic equations

$$
f_0=xb_1-yb_0,\qquad
f_1=xb_2-yb_1,\qquad
f_2=b_0b_2-b_1^2.
\tag{13}
$$

Their first normal coefficients are global sections of

$$
\mathcal O_G(2H_2-G)=\mathcal O_G(3A+5h).
$$

By (10) each is divisible by the cube of the equation of $A$. After division, write the resulting sections of $\mathcal O_G(5h)$ as $d_0,d_1,d_2$. They are binary quintics on the ruling base.

The two scroll syzygies give

$$
b_2d_0-b_1d_1+yd_2=0,
\qquad
b_1d_0-b_0d_1+xd_2=0.
\tag{14}
$$

Use the usual scroll parametrization

$$
x=s\xi,\qquad y=s\zeta,\qquad
b_0=t\xi^2,\quad b_1=t\xi\zeta,\quad b_2=t\zeta^2.
$$

The coefficients of the two independent fibre coordinates $s,t$ in (14) vanish separately. Consequently

$$
\boxed{
(d_0,d_1,d_2)=(\xi\kappa_4,\zeta\kappa_4,0),
\qquad \kappa_4\in H^0(\mathbf P^1,\mathcal O(4)).
}
\tag{15}
$$

This is an actual normal-contact invariant of the chosen complete first image, up to its coordinate and trivialization changes. Its vanishing is intrinsic. If $Y_0$ is normal at the generic point of $P_0$, then $\kappa_4\ne0$: otherwise all three intrinsic quadrics, as well as the linear equations in (3), would have order at least two and could not generate the maximal ideal of that discrete valuation ring.

Combining (11) with (15) therefore proves

$$
\boxed{
\kappa_4\ne0
\quad\Longrightarrow\quad
q|_\Lambda\in\mathbf C f_2
\text{ for every actual quadratic relation }q.
}
\tag{16}
$$

Generic normality is a sufficient condition for $\kappa_4\ne0$, not asserted to be necessary. Conversely, an actual relation whose restriction has a nonzero $f_0$ or $f_1$ component forces $\kappa_4=0$ and hence nonnormality of $Y_0$ at the generic point of $P_0$.

## Rank-six incidence and the zero-restriction alternative

The restriction $f_2$ in (13) has rank three on the five-dimensional vector space underlying $\Lambda$, with radical exactly the two-dimensional vector space of the actual line $\ell$.

Suppose a rank-six form $q$ restricts to a nonzero multiple of $f_2$. If its vertex avoided $\ell$, projection of that five-dimensional space to the nondegenerate six-dimensional support quotient would be injective: the kernel of projection is contained in the radical of the restricted form, namely $\ell$. Its image would then be a five-dimensional subspace whose restricted form has a two-dimensional radical. This is impossible in a nondegenerate six-dimensional space, since the orthogonal complement of a five-dimensional subspace has dimension one. Therefore

$$
\boxed{
\operatorname{rank}q=6,\quad q|_\Lambda\in\mathbf C^\times f_2
\quad\Longrightarrow\quad
\operatorname{Vert}(q)\cap\ell\ne\varnothing.
}
\tag{17}
$$

In fact a form with this restriction and vertex avoiding $\ell$ would need rank at least seven.

It remains possible that $q|_\Lambda=0$. Let $W\subset S$ be the actual six-dimensional support. The image of the vector space underlying $\Lambda$ in the nondegenerate support quotient is then totally isotropic, so has dimension at most three. Equivalently,

$$
\operatorname{rank}(W\to S/F_3)\le3.
$$

If the desired support preservation $W\twoheadrightarrow U$ also holds, the exact actual jet filtration gives

$$
\boxed{
\operatorname{rank}\theta(W\cap F_2)\le1.
}
\tag{18}
$$

The restricted coordinate space on $G$ has dimension two or three. It generates the full linear series on $A$, so the image contains the line $\ell$. If its dimension is two the image of $G$ is that line; if it is three the image is a plane, since an irreducible curve containing a line would equal that line and have only two independent linear coordinates. Thus

$$
\boxed{
q|_\Lambda=0,\quad W\twoheadrightarrow U
\quad\Longrightarrow\quad
G\text{ maps to a line or a plane under the six actual coordinates}.
}
\tag{19}
$$

These are statements about the actual subsystem. They do not replace it by a general projection or assert birationality of the resulting map on $G$.

## Scope of the selection obstruction

In the quadric row with generic normality, (11) forces zero restriction. In the cubic-scroll row with $\kappa_4\ne0$, (16)–(17) force zero restriction for any rank-six relation whose vertex avoids $\ell$. The nonnormal cubic row has zero restriction automatically. In each of these cases such a relation must satisfy (18)–(19).

Thus the generic simple elliptic geometry does not supply the desired good relation. It instead prevents the nonzero-restriction route under the indicated first normal generation condition, while identifying the possible escape: a relation with zero restriction that retains both first jets but at most one second-jet direction. Alternatively, a relation with a nonzero cross-scroll restriction forces a specific failure of generic normality of the original projective image.

No claim that $Y_0$ is normal at the generic adjacent prime is made. The frozen first-image theorem establishes normality only after passing to $Y$. No conclusion is drawn that all rank-six vertices meet $\ell$, and no volume or Hodge bound follows from this note alone.
